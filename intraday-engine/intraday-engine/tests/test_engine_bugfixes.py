"""Deterministic regression tests for the 6 engine-side bugs and v1.002 adapter fixes."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, time as dtime, timedelta
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

import pandas as pd
import pytest

ENGINE_ROOT = Path(__file__).resolve().parent.parent
if str(ENGINE_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT))
if str(ENGINE_ROOT / "vendor") not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT / "vendor"))

from core.strategy_loader import load_strategy
from engine.bars import Context, compute_session_bar_index, prepare_bar_metrics
from engine.config import load_config
from engine.macro_compiler import compile_macro_data, describe_sector_why
from engine.macro_markdown import render_macro_markdown
from engine.macro_pdf import render_macro_pdf
from engine.portfolio import check_entry_gates
from engine.s3_archive import build_all_stocks_rows, build_scan_document, finalize_signal_checks, strategy_meta_dict
from engine.scanner import scan_candidates

IST = ZoneInfo("Asia/Kolkata")
V1002_MOD = load_strategy(ENGINE_ROOT / "strategies" / "pdh_breakout_v1.002.py")


def _make_5m_df(
    base_price: float = 2000.0,
    bar_range: float = 3.5,
    n_prior_days: int = 15,
    last_bar: tuple[float, float, float, float, float] | None = None,
    day_dt: datetime | None = None,
) -> pd.DataFrame:
    """Create multi-session 5m OHLCV bars with controlled intraday range and slot volume."""
    target_open = day_dt or datetime(2026, 11, 19, 9, 15, tzinfo=IST)
    rows = []
    idx = []
    for d_off in range(-n_prior_days, 1):
        d0 = target_open + timedelta(days=d_off)
        n_bars = 20 if d_off < 0 else 6  # up to 09:40 open -> 09:45 boundary
        for b in range(n_bars):
            ts = d0 + timedelta(minutes=5 * b)
            px = base_price - 5.0 + 0.2 * b
            if d_off == 0 and b == n_bars - 1 and last_bar is not None:
                rows.append(last_bar)
            else:
                half = bar_range / 2.0
                rows.append((px, px + half, px - half, px + 0.2, 1000.0))
            idx.append(ts)
    return pd.DataFrame(rows, index=pd.DatetimeIndex(idx), columns=["open", "high", "low", "close", "volume"])


def test_bug1_atr_5m_computed_and_isolated_from_daily_atr():
    """prepare_bar_metrics computes 5m Wilder ATR and v1.002 ignores Daily ctx.atr (88.99)."""
    df = _make_5m_df(
        base_price=2000.0,
        bar_range=10.0,
        last_bar=(1999.5, 2002.0, 1995.0, 2001.0, 2200.0),
    )
    boundary = datetime(2026, 11, 19, 9, 45, tzinfo=IST)
    metrics = prepare_bar_metrics(df, boundary, baseline_sessions=15, atr_period=14)
    assert metrics is not None
    assert "atr_5m" in metrics
    assert 8.0 <= metrics["atr_5m"] <= 12.0

    strat = V1002_MOD.Strategy()
    ctx = Context(
        now=boundary,
        regime="TREND_UP",
        sector="Auto",
        sector_rank=1,
        sector_bias=1,
        pdh=2000.0,
        pdl=1960.0,
        pdc=1990.0,
        vwap=1998.0,
        atr=88.99,  # Daily ATR scale kept intact for scanner.py
        day_open=1995.0,
        day_high=2002.0,
        day_low=1994.0,
        slot_volume_avg=1000.0,
        rvol=1.5,
        ltp=2001.0,
        atr_5m=10.0,
        raw_regime="TREND_UP",
        adx_14=28.0,
        sector_rs_pct=1.54,
        open_positions_count=0,
        max_open_positions=3,
        available_capital=50000.0,
        bar_index=5,
    )
    out = strat.evaluate_signal("M&M", metrics["bars"], ctx)
    assert out["passed"] is True
    assert out["signal"] is not None
    stop_pct = abs(out["entry_price"] - out["stop_loss"]) / out["entry_price"]
    # With Daily atr=88.99, 0.5*ATR=44.50 (2.22%) would have blown past 1.50% max_stop_pct
    assert 0.002 <= stop_pct <= 0.015
    assert ctx.atr == pytest.approx(88.99)


def test_bug2_real_context_fields_and_no_dummy_fallbacks():
    """Verify adx_14 fail-closed, Bar-1 raw_regime veto, real sector_rs_pct, and open_positions_count/3."""
    df_up = _make_5m_df(
        base_price=100.0,
        bar_range=0.8,
        last_bar=(99.9, 100.4, 99.7, 100.2, 2500.0),
    )
    boundary = datetime(2026, 11, 19, 9, 45, tzinfo=IST)

    base_kw = dict(
        now=boundary, regime="TREND_UP", sector="Auto", sector_rank=1, sector_bias=1,
        pdh=100.0, pdl=95.0, pdc=99.0, vwap=99.5, atr=2.8,
        day_open=99.2, day_high=100.4, day_low=98.5,
        slot_volume_avg=1000.0, rvol=1.5, ltp=100.2,
        atr_5m=0.8, raw_regime="TREND_UP", adx_14=28.5, sector_rs_pct=1.54,
        open_positions_count=0, max_open_positions=3, available_capital=50000.0, bar_index=5,
    )

    # A: adx_14=None fails closed at 0.00 (no 25.0 fallback); 16.5 fails; 28.5 passes
    s_none = V1002_MOD.Strategy()
    out_none = s_none.evaluate_signal("TMPV", df_up, Context(**{**base_kw, "adx_14": None}))
    assert out_none["passed"] is False
    assert "ADX=0.00" in out_none["checks"][0]["actual"]

    s_low = V1002_MOD.Strategy()
    out_low = s_low.evaluate_signal("TMPV", df_up, Context(**{**base_kw, "adx_14": 16.5}))
    assert out_low["passed"] is False
    assert out_low["checks"][0]["passed"] is False

    s_ok = V1002_MOD.Strategy()
    out_ok = s_ok.evaluate_signal("TMPV", df_up, Context(**base_kw))
    assert out_ok["passed"] is True
    assert "ADX=28.50" in out_ok["checks"][0]["actual"]

    # B: Bar-1 raw_regime != active_regime veto
    s_raw = V1002_MOD.Strategy()
    df_dn = _make_5m_df(base_price=100.0, bar_range=0.8, last_bar=(95.1, 95.3, 94.6, 94.8, 2500.0))
    out_veto = s_raw.evaluate_signal(
        "TECHM", df_dn, Context(**{**base_kw, "regime": "TREND_DOWN", "raw_regime": "TREND_UP", "ltp": 94.8}),
    )
    assert out_veto["passed"] is False
    assert out_veto["checks"][0]["passed"] is False
    assert "raw=TREND_UP" in out_veto["checks"][0]["actual"]

    # C: Real sector_rs_pct forwarded without ±0.50% dummy hardcode
    out_real_rs = V1002_MOD.Strategy().evaluate_signal(
        "TECHM", df_dn,
        Context(**{**base_kw, "regime": "TREND_DOWN", "raw_regime": "TREND_DOWN", "sector_bias": -1, "sector_rs_pct": -2.16, "ltp": 94.8}),
    )
    wc4_real = next(c for c in out_real_rs["checks"] if c["name"] == "WC4_SECTOR_STRENGTH")
    assert "sector_rs=-2.16%" in wc4_real["actual"]

    out_zero_rs = V1002_MOD.Strategy().evaluate_signal(
        "TECHM", df_dn,
        Context(**{**base_kw, "regime": "TREND_DOWN", "raw_regime": "TREND_DOWN", "sector_bias": -1, "sector_rs_pct": None, "ltp": 94.8}),
    )
    wc4_none = next(c for c in out_zero_rs["checks"] if c["name"] == "WC4_SECTOR_STRENGTH")
    assert "sector_rs=+0.00%" in wc4_none["actual"]

    # D: open_positions_count=3 / max_open_positions=3 enforced in HG4 (not 0/5)
    out_cap = V1002_MOD.Strategy().evaluate_signal(
        "SBIN", df_up, Context(**{**base_kw, "open_positions_count": 3, "max_open_positions": 3}),
    )
    assert out_cap["passed"] is False
    hg4 = next(c for c in out_cap["checks"] if c["name"] == "HG4_TIME_CAPITAL_COOLDOWN")
    assert hg4["passed"] is False
    assert "open_pos=3/3" in hg4["actual"]


def test_bug3_finalize_signal_checks_respects_strategy_passed_with_weighted_fail():
    """Non-blocking WC2 fail must not mask a portfolio Max open positions rejection."""
    cfg = load_config()
    native_checks = [
        {"step": 1, "name": "HG1_REGIME_ALIGNMENT", "passed": True, "actual": "TREND_UP", "required": "TREND", "why_failed": "", "code": "HARD_GATE"},
        {"step": 2, "name": "HG2_BREAKOUT_TRIGGER", "passed": True, "actual": "ok", "required": "ok", "why_failed": "", "code": "HARD_GATE"},
        {"step": 3, "name": "HG3_STOP_AND_RISK_WIDTH", "passed": True, "actual": "ok", "required": "ok", "why_failed": "", "code": "HARD_GATE"},
        {"step": 4, "name": "HG4_TIME_CAPITAL_COOLDOWN", "passed": True, "actual": "ok", "required": "ok", "why_failed": "", "code": "HARD_GATE"},
        {"step": 5, "name": "WC1_SLOT_VOLUME", "passed": True, "actual": "1.8x", "required": ">=1.2x", "why_failed": "", "code": "WEIGHTED_SCORE"},
        {"step": 6, "name": "WC2_DAY_RVOL", "passed": False, "actual": "0.5x", "required": ">=0.65x", "why_failed": "Quiet Day RVOL (non-blocking)", "code": "WEIGHTED_SCORE"},
        {"step": 7, "name": "WC3_VWAP_ALIGNMENT", "passed": True, "actual": "above", "required": "above", "why_failed": "", "code": "WEIGHTED_SCORE"},
        {"step": 8, "name": "WC4_SECTOR_STRENGTH", "passed": True, "actual": "+1.0%", "required": "+0.25%", "why_failed": "", "code": "WEIGHTED_SCORE"},
        {"step": 9, "name": "CG_WEIGHTED_CONFIDENCE", "passed": True, "actual": "80.0/100", "required": ">=70", "why_failed": "", "code": "CONFIDENCE_GATE"},
    ]
    metrics = {"bar_close": 800.0, "bar_volume": 1000.0, "slot_volume_avg": 500.0, "vwap": 798.0, "rvol": 0.5, "day_open": 795.0}
    row = {"symbol": "SBIN", "sector": "PSU Bank", "pdh": 799.0, "pdl": 785.0, "atr": 12.0}
    checks = finalize_signal_checks(
        native_checks, cfg, {"active": "TREND_UP", "adx": 30.0, "breadth": 1.5},
        {"rank": 2, "mark": "STRONG", "rs_pct": 1.0}, metrics, row,
        "LONG", 60, "", "rejected", "Max open positions (3) reached", strategy_passed=True,
    )
    gate_chk = checks[-1]
    assert gate_chk["name"] == "Sizing & Risk Gate"
    assert gate_chk["passed"] is False
    assert "Max open positions (3) reached" in gate_chk["why_failed"]

    sig_entry = {
        "signal_no": "09:45-SBIN-#1", "signal_id": "2026-11-19_09:45_SBIN_LONG_#1",
        "symbol": "SBIN", "sector": "PSU Bank", "side": "LONG", "status": "rejected",
        "reason": "Max open positions (3) reached", "qty": 60, "entry_price": 800.0,
        "stop_loss": 792.0, "target": 816.0, "rvol": 0.5, "slot_mult": 2.0,
        "rr_ratio": 2.0, "risk_rs": 480.0, "reward_rs": 960.0, "checks": checks,
        "passed_checks": 8, "total_checks": 10, "failed_checks": 2,
        "failed_reasons": ["#6 WC2_DAY_RVOL: Quiet Day RVOL (non-blocking)", "#10 Sizing & Risk Gate: Sizing / Portfolio Gate: Max open positions (3) reached"],
    }
    doc, _ = build_scan_document(
        cfg, day="2026-11-19", bar_time="09:45", checked_at="09:45:01", duration_ms=10,
        mode="dryrun", universe_total=72,
        regime_res={"active": "TREND_UP", "raw": "TREND_UP", "adx": 30.0, "breadth": 1.5, "nifty_pct": 0.5, "session_mean": 24000.0, "crosses": 0, "advancers": 45, "decliners": 27},
        sectors=[{"rank": 1, "sector": "PSU Bank", "members": 5, "return_pct": 1.5, "rs_pct": 1.0, "mark": "STRONG"}],
        scanner={"side": "LONG", "shortlist": [], "armed": ["SBIN"]},
        day_levels={"SBIN": row}, prices={"SBIN": 800.0},
        signals_section=[sig_entry], strategy_meta=strategy_meta_dict(cfg),
    )
    compiled = compile_macro_data("2026-11-19", [doc])
    assert "Max open positions (3) reached" in compiled["signal_cards"][0]["kya_kyun_line"]


def test_bug4_session_bar_index_cooldown_15m_not_1hr():
    """Deterministic bar_index makes 3-bar cooldown expire after exact 15m without intermediate calls."""
    market_open = dtime(9, 15)
    assert compute_session_bar_index(datetime(2026, 11, 19, 9, 45, tzinfo=IST), market_open, 5) == 5
    assert compute_session_bar_index(datetime(2026, 11, 19, 9, 50, tzinfo=IST), market_open, 5) == 6
    assert compute_session_bar_index(datetime(2026, 11, 19, 10, 0, tzinfo=IST), market_open, 5) == 8
    assert compute_session_bar_index(datetime(2026, 11, 19, 10, 5, tzinfo=IST), market_open, 5) == 9
    assert compute_session_bar_index(datetime(2026, 11, 19, 10, 20, tzinfo=IST), market_open, 5) == 12

    strat = V1002_MOD.Strategy({**V1002_MOD.PARAMS, "cooldown_bars": 3})
    df_low = _make_5m_df(base_price=100.0, bar_range=0.8, last_bar=(99.9, 100.4, 99.7, 100.2, 200.0))
    df_hi = _make_5m_df(base_price=100.0, bar_range=0.8, last_bar=(99.9, 100.4, 99.7, 100.2, 2500.0))

    def _ctx(hh: int, mm: int, rvol: float) -> Context:
        b = datetime(2026, 11, 19, hh, mm, tzinfo=IST)
        return Context(
            now=b, regime="TREND_UP", sector="PSU Bank", sector_rank=1, sector_bias=1,
            pdh=100.0, pdl=95.0, pdc=99.0, vwap=99.5, atr=2.8,
            day_open=99.2, day_high=100.4, day_low=98.5,
            slot_volume_avg=1000.0, rvol=rvol, ltp=100.2,
            atr_5m=0.8, raw_regime="TREND_UP", adx_14=30.0, sector_rs_pct=1.0,
            open_positions_count=0, max_open_positions=3, available_capital=50000.0,
            bar_index=compute_session_bar_index(b, market_open, 5),
        )

    # 09:45 (bar 5): breakout rejected on volume -> arms 3-bar cooldown (unlock at bar 9)
    r5 = strat.evaluate_signal("UNIONBANK", df_low, _ctx(9, 45, 0.4))
    assert r5["passed"] is False

    # 09:50, 09:55, 10:00 (bars 6, 7, 8): suppressed by cooldown
    for hh, mm in ((9, 50), (9, 55), (10, 0)):
        rc = strat.evaluate_signal("UNIONBANK", df_hi, _ctx(hh, mm, 1.8))
        hg4 = next(c for c in rc["checks"] if c["name"] == "HG4_TIME_CAPITAL_COOLDOWN")
        assert rc["passed"] is False
        assert "COOLDOWN_SUPPRESSED" in hg4["why_failed"]

    # 10:20 (bar 12): even with zero evaluations between 10:00 and 10:20, cooldown is expired
    r12 = strat.evaluate_signal("UNIONBANK", df_hi, _ctx(10, 20, 1.8))
    assert r12["passed"] is True
    assert r12["signal"] is not None


def test_bug5_scanner_excludes_open_traded_and_portfolio_gate_order():
    """Scanner skips open/traded symbols, audit marks ALREADY_OPEN/TRADED_TODAY, and portfolio prioritizes duplicate check."""
    cfg = load_config()
    sectors = [{"rank": 1, "sector": "IT", "members": 5, "return_pct": 1.0, "rs_pct": 1.0, "mark": "STRONG"}]
    kept = {
        "TECHM": {"symbol": "TECHM", "sector": "IT", "pdc": 100.0, "pdh": 102.0, "pdl": 99.0, "atr": 2.0},
        "M&M": {"symbol": "M&M", "sector": "IT", "pdc": 100.0, "pdh": 102.0, "pdl": 99.0, "atr": 2.0},
        "INFY": {"symbol": "INFY", "sector": "IT", "pdc": 100.0, "pdh": 102.0, "pdl": 99.0, "atr": 2.0},
        "SBIN": {"symbol": "SBIN", "sector": "IT", "pdc": 100.0, "pdh": 102.0, "pdl": 99.0, "atr": 2.0},
    }
    prices = {"TECHM": 102.2, "M&M": 102.2, "INFY": 102.2, "SBIN": 102.2}
    scan = scan_candidates(
        "TREND_UP", sectors, kept, prices, nifty_pct=0.0, cfg=cfg,
        bar_time=dtime(10, 0), exclude_symbols={"TECHM", "M&M"},
    )
    sl_syms = {x["symbol"] for x in scan["shortlist"]}
    assert "TECHM" not in sl_syms and "M&M" not in sl_syms
    assert set(scan["armed"]) == {"INFY", "SBIN"}

    # Audit table: SBIN armed on this bar stays ARMED; TECHM->ALREADY_OPEN; PNB->TRADED_TODAY
    kept["PNB"] = {"symbol": "PNB", "sector": "IT", "pdc": 100.0, "pdh": 102.0, "pdl": 99.0, "atr": 2.0}
    prices["PNB"] = 102.2
    rows_all, counts = build_all_stocks_rows(
        kept, prices, sectors,
        {"side": "LONG", "shortlist": [{"symbol": "SBIN", "level": 102.0, "proximity": -0.1, "score": 1.0}], "armed": ["SBIN"]},
        ["SBIN"], bar_time="10:00", cfg=cfg,
        open_symbols={"TECHM", "SBIN"}, traded_symbols={"PNB", "SBIN"},
    )
    by_sym = {r["symbol"]: r for r in rows_all}
    assert by_sym["SBIN"]["stage"] == "ARMED"
    assert by_sym["TECHM"]["stage"] == "ALREADY_OPEN"
    assert by_sym["PNB"]["stage"] == "TRADED_TODAY"
    assert counts["already_open"] == 1 and counts["traded_today"] == 1

    # Portfolio gate checks Already open BEFORE Max open positions (3)
    open_pos = [
        {"symbol": "TECHM", "sector": "IT"},
        {"symbol": "M&M", "sector": "Auto"},
        {"symbol": "PNB", "sector": "PSU Bank"},
    ]
    ok, err = check_entry_gates(
        cfg, open_pos, {"trades_taken": 3, "loss_limit_hit": False},
        "TECHM", "IT", "LONG", 102.2, 102.2, 2.0, {"TECHM", "M&M", "PNB"}, 500.0, True, True,
    )
    assert ok is False
    assert err == "Already open in TECHM"


def test_bug6_report_sector_funnel_cutoff_and_params_consistency():
    """Verify Rank #4 RS copy, 15:30 outside entry window classification, and dynamic v1.002 params in MD/PDF."""
    why4 = describe_sector_why(
        {"rank": 4, "sector": "Realty", "return_pct": 1.60, "rs_pct": 1.40, "mark": "STRONG"}, 0.20,
    )
    assert "Rank #4" in why4 and "STRONG" in why4
    assert "Top-3" not in why4

    @dataclass
    class DummyCfg:
        shortlist_size: int = 15
        proximity_max_atr: float = 0.5
        arm_buffer_pct: float = 0.0003
        no_entry_before: dtime = dtime(9, 30)
        no_new_entries_after: dtime = dtime(14, 30)

    cfg_d = DummyCfg()
    sectors = [{"rank": 1, "sector": "Auto", "members": 5, "return_pct": 1.2, "rs_pct": 1.0, "mark": "STRONG"}]
    kept = {"M&M": {"symbol": "M&M", "sector": "Auto", "pdc": 100.0, "pdh": 101.0, "pdl": 99.0, "atr": 2.0}}
    rows_late, counts_late = build_all_stocks_rows(
        kept, {"M&M": 101.1}, sectors, {"side": "LONG", "shortlist": [], "armed": []}, [],
        bar_time="15:30", cfg=cfg_d,
    )
    assert counts_late["near_level"] == 0
    assert counts_late["outside_window"] == 1
    assert rows_late[0]["stage"] == "OUTSIDE_ENTRY_WINDOW"

    cfg = load_config()
    strat_meta = strategy_meta_dict(cfg, V1002_MOD, V1002_MOD.Strategy())
    doc, _ = build_scan_document(
        cfg, day="2026-11-19", bar_time="15:30", checked_at="15:30:01", duration_ms=10,
        mode="dryrun", universe_total=104,
        regime_res={"active": "TREND_UP", "raw": "TREND_UP", "adx": 30.0, "breadth": 1.4, "nifty_pct": 0.2, "session_mean": 24000.0, "crosses": 0, "advancers": 42, "decliners": 30},
        sectors=sectors, scanner={"side": "LONG", "shortlist": [], "armed": []},
        day_levels=kept, prices={"M&M": 101.1}, signals_section=[], strategy_meta=strat_meta,
    )
    compiled = compile_macro_data("2026-11-19", [doc])
    md_text = render_macro_markdown(compiled)
    pdf_bytes = render_macro_pdf(compiled)

    assert "vwap_filter=None" not in md_text
    assert "Top-3" not in md_text
    assert "Outside Top-5" not in md_text
    assert "Outside Top-15" in md_text
    assert pdf_bytes.startswith(b"%PDF")
