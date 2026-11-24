"""Deterministic unit and integration tests for multi-day Dry Run date-range replay."""
from __future__ import annotations

from dataclasses import replace
from datetime import date, datetime, timedelta
import logging
from pathlib import Path
import sys
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pandas as pd
import pytest

ENGINE_ROOT = Path(__file__).resolve().parent.parent
if str(ENGINE_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT))
if str(ENGINE_ROOT / "vendor") not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT / "vendor"))

import engine.dryrun as dryrun_mod
import engine.session as session_mod
from engine.config import load_config
from engine.dryrun_range import (
    MAX_DRYRUN_RANGE_DAYS,
    build_day_levels,
    resolve_date_range,
    resolve_target_days,
)
from engine.store import Store

IST = ZoneInfo("Asia/Kolkata")


def _make_weekdays(end_day: date, count: int) -> list[date]:
    days = []
    cur = end_day
    while len(days) < count:
        if cur.weekday() < 5:
            days.append(cur)
        cur -= timedelta(days=1)
    return sorted(days)


def _build_5m_history(
    days: list[date],
    target_set: set[date],
    *,
    is_index: bool,
    step_offset: float = 0.0,
) -> pd.DataFrame:
    rows = []
    idx = []
    prev_close = 24000.0 if is_index else (1000.0 + step_offset)
    prev_high = prev_close + 5.0
    for d in days:
        n_bars = 24 if d in target_set else 15
        day_high = -1.0
        day_close = prev_close
        for b in range(n_bars):
            ts = datetime.combine(d, datetime.min.time(), tzinfo=IST) + timedelta(hours=9, minutes=15 + 5 * b)
            if is_index:
                if d in target_set:
                    op = prev_close + b * 1.2
                    cl = op + 1.0
                    hi = cl + 0.4
                    lo = op - 0.2
                else:
                    op = prev_close + b * 0.8
                    cl = op + 0.6
                    hi = cl + 0.5
                    lo = op - 0.3
                vol = 0.0
            else:
                if d in target_set:
                    if b < 4:
                        op = prev_close + 0.8 + b * 0.2
                        cl = op + 0.2
                        hi = min(prev_high - 0.2, cl + 0.4)
                        lo = prev_close + 0.4
                        vol = 1000.0
                    elif b == 4:
                        # Clean breakout above actual prior-day high (`prev_high`)
                        op = prev_high - 0.2
                        cl = prev_high + 0.8
                        hi = cl + 0.2
                        lo = op - 0.2
                        vol = 2600.0
                    elif b == 5:
                        # Establish intraday high above close so next session also has ~3.5pt PDH-PDC room
                        op = prev_high + 0.8
                        cl = prev_high + 1.2
                        hi = prev_high + 3.8
                        lo = prev_high + 0.6
                        vol = 1200.0
                    else:
                        op = prev_high + 0.4
                        cl = prev_high + 0.4
                        hi = prev_high + 0.7
                        lo = prev_high + 0.2
                        vol = 1100.0
                else:
                    # Prior baseline session: keep ~10pt intraday range (`~1%` ATR)
                    op = prev_close + (b % 3) * 0.4
                    cl = prev_close + 1.0 if b == n_bars - 1 else op + 0.3
                    hi = prev_close + 5.0 if b == n_bars - 1 else op + 1.5
                    lo = prev_close - 5.0 if b == n_bars - 1 else op - 1.5
                    vol = 1000.0
            day_high = max(day_high, hi)
            day_close = cl
            rows.append((op, hi, lo, cl, vol))
            idx.append(ts)
        prev_close = day_close
        prev_high = day_high
    return pd.DataFrame(rows, index=pd.DatetimeIndex(idx), columns=["open", "high", "low", "close", "volume"])


def test_resolve_date_range_variants():
    assert resolve_date_range("2026-11-10", "2026-11-12", None) == (date(2026, 11, 10), date(2026, 11, 12))
    assert resolve_date_range("2026-11-12", "2026-11-10", None) == (date(2026, 11, 10), date(2026, 11, 12))
    assert resolve_date_range("2026-11-11", "", None) == (date(2026, 11, 11), date(2026, 11, 11))
    assert resolve_date_range(None, None, "2026-11-13") == (date(2026, 11, 13), date(2026, 11, 13))
    assert resolve_date_range(None, None, None) == (None, None)


def test_resolve_target_days_skips_weekends_and_handles_empty(tmp_path):
    store = Store(tmp_path / "t.db", 30)
    try:
        # Thu Nov 12, Fri Nov 13, Mon Nov 16 (skip Sat Nov 14 & Sun Nov 15)
        bar_days = [date(2026, 11, 12), date(2026, 11, 13), date(2026, 11, 16)]
        idx = []
        for d in bar_days:
            for b in range(20):
                idx.append(datetime.combine(d, datetime.min.time(), tzinfo=IST) + timedelta(hours=9, minutes=15 + 5 * b))
        nifty = pd.DataFrame([(24000, 24010, 23990, 24005, 0)] * len(idx), index=pd.DatetimeIndex(idx), columns=["open", "high", "low", "close", "volume"])
        cfg = SimpleNamespace(square_off=datetime.strptime("15:15", "%H:%M").time())
        now = datetime(2026, 11, 20, 16, 0, tzinfo=IST)

        got = resolve_target_days(
            nifty, cfg, store, date(2026, 11, 12), date(2026, 11, 16), now, lambda df, c, n: date(2026, 11, 16),
        )
        assert got == [date(2026, 11, 12), date(2026, 11, 13), date(2026, 11, 16)]

        # Single weekend date falls back to nearest prior trading day
        fallback = resolve_target_days(
            nifty, cfg, store, date(2026, 11, 15), date(2026, 11, 15), now, lambda df, c, n: date(2026, 11, 16),
        )
        assert fallback == [date(2026, 11, 13)]

        # Multi-day range with zero trading days returns empty list
        empty = resolve_target_days(
            nifty, cfg, store, date(2026, 11, 14), date(2026, 11, 15), now, lambda df, c, n: date(2026, 11, 16),
        )
        assert empty == []
    finally:
        store.close()


def test_build_day_levels_no_lookahead_across_days():
    days = _make_weekdays(date(2026, 11, 12), 18)
    target_days = {date(2026, 11, 10), date(2026, 11, 11), date(2026, 11, 12)}
    df = _build_5m_history(days, target_days, is_index=False)
    kept_map = {
        "INFY": {
            "symbol": "INFY", "sector": "IT", "pdh": 9999.0, "pdl": 9999.0, "pdc": 9999.0,
            "atr": 99.0, "atr_pct": 1.0, "avg_vol": 1000.0, "avg_val_cr": 100.0, "kept": True, "drop_reason": "",
        }
    }
    today_dt = date(2026, 11, 20)
    lv1 = build_day_levels(kept_map, {"INFY": df}, date(2026, 11, 10), today_dt, atr_period=14)
    lv2 = build_day_levels(kept_map, {"INFY": df}, date(2026, 11, 11), today_dt, atr_period=14)
    lv3 = build_day_levels(kept_map, {"INFY": df}, date(2026, 11, 12), today_dt, atr_period=14)

    assert lv1["INFY"]["pdh"] < lv2["INFY"]["pdh"] < lv3["INFY"]["pdh"]
    assert lv1["INFY"]["pdc"] < lv2["INFY"]["pdc"] < lv3["INFY"]["pdc"]
    assert lv1["INFY"]["atr"] != 99.0 and lv2["INFY"]["atr"] > 0 and lv3["INFY"]["atr"] > 0
    # Strict no-lookahead: lv1 PDH matches only bars strictly < 2026-11-10
    prior_lv1 = df[df.index.date < date(2026, 11, 10)]
    prev_d1 = prior_lv1.index[-1].date()
    assert lv1["INFY"]["pdh"] == pytest.approx(round(float(prior_lv1[prior_lv1.index.date == prev_d1]["high"].max()), 2))


def test_run_dry_session_multiday_end_to_end(tmp_path, monkeypatch):
    base_cfg = load_config()
    cfg = replace(
        base_cfg,
        root=tmp_path,
        db_file=tmp_path / "engine.db",
        min_members_per_sector=2,
        s3_bucket="",
        aws_access_key_id="",
        aws_secret_access_key="",
    )
    store = Store(cfg.db_file, 30)
    try:
        days = _make_weekdays(date(2026, 11, 12), 19)  # 16 prior days + 3 target days (Nov 10, 11, 12)
        target_days = {date(2026, 11, 10), date(2026, 11, 11), date(2026, 11, 12)}
        nifty_5m = _build_5m_history(days, target_days, is_index=True)
        nifty_daily = nifty_5m.groupby(nifty_5m.index.date).agg(
            {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
        )
        nifty_daily.index = pd.DatetimeIndex([datetime.combine(d, datetime.min.time(), tzinfo=IST) for d in nifty_daily.index])
        stock_dfs = {
            "INFY": _build_5m_history(days, target_days, is_index=False, step_offset=0.0),
            "TCS": _build_5m_history(days, target_days, is_index=False, step_offset=200.0),
        }

        fetch_counts = {}

        def fake_fetch(link, symbol, exchange, interval, start_date, end_date, source="api"):
            key = (symbol, interval)
            fetch_counts[key] = fetch_counts.get(key, 0) + 1
            if symbol == cfg.index_symbol and interval == "5m":
                return nifty_5m
            if symbol == cfg.index_symbol and interval == "D":
                return nifty_daily
            return stock_dfs.get(symbol)

        monkeypatch.setattr(dryrun_mod, "fetch_backtest_data", fake_fetch)
        monkeypatch.setattr(
            dryrun_mod,
            "generate_and_save_macro_report",
            lambda c, day, **kw: {"ok": True, "day": day, "md_file": f"M_{day}.md", "pdf_file": f"M_{day}.pdf"},
        )

        # Load real active strategy socket plug
        from core.strategy_loader import load_strategy
        strat_mod = load_strategy(ENGINE_ROOT / "strategies" / "pdh_breakout.py")
        strategy = strat_mod.Strategy({"cooldown_bars": 2})

        levels_rows = [
            {"symbol": "INFY", "sector": "IT", "pdh": 1000.0, "pdl": 990.0, "pdc": 995.0, "atr": 12.0, "atr_pct": 1.5, "avg_vol": 100000.0, "avg_val_cr": 150.0, "kept": True, "drop_reason": ""},
            {"symbol": "TCS", "sector": "IT", "pdh": 1200.0, "pdl": 1190.0, "pdc": 1195.0, "atr": 14.0, "atr_pct": 1.5, "avg_vol": 100000.0, "avg_val_cr": 150.0, "kept": True, "drop_reason": ""},
        ]

        summary, last_mv, sigs = dryrun_mod.run_dry_session(
            cfg,
            object(),
            store,
            strategy,
            levels_rows=levels_rows,
            start_time_req="09:15",
            end_time_req="11:15",
            strategy_mod=strat_mod,
            start_date_req="2026-11-10",
            end_date_req="2026-11-12",
        )

        assert summary is not None
        assert summary["days_count"] == 3
        assert summary["day"] == "2026-11-10 → 2026-11-12"
        assert summary["days"] == ["2026-11-10", "2026-11-11", "2026-11-12"]
        assert len(summary["per_day"]) == 3
        assert [row["day"] for row in summary["per_day"]] == ["2026-11-10", "2026-11-11", "2026-11-12"]

        # 5m history fetched ONCE per symbol (not once per day)
        assert fetch_counts == {("NIFTY", "5m"): 1, ("NIFTY", "D"): 1, ("INFY", "5m"): 1, ("TCS", "5m"): 1}

        # Signals generated & persisted for all 3 trading days (not truncated to 1 day)
        sig_days = {s["day"] for s in sigs}
        assert sig_days == {"2026-11-10", "2026-11-11", "2026-11-12"}
        for d_str in ("2026-11-10", "2026-11-11", "2026-11-12"):
            assert len(store.get_signals(day=d_str, limit=500)) > 0

        # Daily isolation: both INFY & TCS passed at least once across multiple days (traded_syms reset per day)
        passed_days = {s["day"] for s in sigs if s["status"] == "would trade"}
        assert len(passed_days) == 3
        assert summary["report_card"]["days_count"] == 3
    finally:
        store.close()


def test_controller_request_dryrun_validation_and_signals_pagination(tmp_path, monkeypatch):
    base_cfg = load_config()
    cfg = replace(base_cfg, db_file=tmp_path / "ctrl.db", dryrun_enabled=True)
    store = Store(cfg.db_file, 30)
    try:
        dummy_link = SimpleNamespace(
            on_heartbeat=None,
            reachable=False,
            key_ok=False,
            analyze_on=None,
            hb_ok_at=None,
            latency_ms=None,
            latency_avg_ms=None,
        )
        ctrl = session_mod.Controller(cfg, store, dummy_link, [], [], logging.getLogger("test"))

        ok_rev, msg_rev = ctrl.request_dryrun(start_date="2026-11-15", end_date="2026-11-10")
        assert ok_rev is False and "after" in msg_rev.lower()

        ok_wide, msg_wide = ctrl.request_dryrun(start_date="2026-10-01", end_date="2026-11-15")
        assert ok_wide is False and str(MAX_DRYRUN_RANGE_DAYS) in msg_wide

        launched = []

        class FakeThread:
            def __init__(self, target=None, name=None, daemon=None):
                launched.append((target, name, daemon))

            def start(self):
                pass

        monkeypatch.setattr(session_mod.threading, "Thread", FakeThread)
        ok_7d, msg_7d = ctrl.request_dryrun(
            start_date="2026-11-10", end_date="2026-11-16", start_time="09:15", end_time="15:30",
        )
        assert ok_7d is True
        assert "2026-11-10 → 2026-11-16" in msg_7d
        assert ctrl._dryrun_req["start_date"] == "2026-11-10"
        assert ctrl._dryrun_req["end_date"] == "2026-11-16"
        assert len(launched) == 1

        # Signals pagination & multi-day filtering
        ctrl.busy = ""
        ctrl.signals = [
            {"day": "2026-11-12", "bar_time": "10:00", "symbol": "INFY", "status": "would trade"},
            {"day": "2026-11-12", "bar_time": "09:45", "symbol": "TCS", "status": "rejected"},
            {"day": "2026-11-11", "bar_time": "10:00", "symbol": "INFY", "status": "rejected", "error": "boom"},
            {"day": "2026-11-10", "bar_time": "09:35", "symbol": "SBIN", "status": "would trade"},
        ]
        ctrl._signals_version = 7

        p_all = ctrl.get_signals_page(day="ALL", status="ALL", query="", limit=2, offset=0)
        assert p_all["version"] == 7 and p_all["total"] == 4 and len(p_all["items"]) == 2

        p_day = ctrl.get_signals_page(day="2026-11-11", status="ERR")
        assert p_day["total"] == 1 and p_day["items"][0]["symbol"] == "INFY"

        p_sym = ctrl.get_signals_page(day="ALL", status="PASS", query="infy")
        assert p_sym["total"] == 1 and p_sym["items"][0]["day"] == "2026-11-12"

        sliced, sig_sum = ctrl._build_signals_summary(datetime(2026, 11, 20, 15, 0, tzinfo=IST))
        assert len(sliced) == 4
        assert sig_sum["version"] == 7
        assert sig_sum["distinct_bars"] == 4  # 2026-11-12 10:00 != 2026-11-11 10:00
        assert sig_sum["days"] == ["2026-11-12", "2026-11-11", "2026-11-10"]
        assert sig_sum["day"] == "2026-11-10 → 2026-11-12"
    finally:
        store.close()
