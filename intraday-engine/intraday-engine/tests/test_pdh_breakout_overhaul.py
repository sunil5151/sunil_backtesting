"""Standalone pytest verification suite for PDH Breakout v2, Engine Regime, and Scanner Funnel fixes."""
from __future__ import annotations

import ast
from dataclasses import dataclass, field
from datetime import datetime, time as dtime, timedelta
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

import pandas as pd
import pytest

# Ensure intraday-engine root is importable regardless of working directory
ENGINE_ROOT = Path(__file__).resolve().parent.parent
if str(ENGINE_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT))
if str(ENGINE_ROOT / "vendor") not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT / "vendor"))

import strategies.pdh_breakout as pdh_mod
from strategies.pdh_breakout import Strategy
from engine.regime import evaluate_regime
from engine.sector import rank_sectors
from engine.scanner import scan_candidates

IST = ZoneInfo("Asia/Kolkata")


@dataclass
class MockContext:
    now: datetime
    regime: str
    sector: str = "Metal"
    sector_rank: int = 1
    sector_bias: int = 1
    pdh: float = 100.0
    pdl: float = 95.0
    pdc: float = 99.0
    vwap: float = 99.5
    atr: float = 2.8
    day_open: float = 99.2
    day_high: float = 101.4
    day_low: float = 98.5
    slot_volume_avg: float = 1000.0
    rvol: float = 1.8
    ltp: float = 101.2
    traded_today: bool = False
    raw_regime: str | None = None
    _held_symbols: set = field(default_factory=set)
    rejected: dict | None = None

    def has_position(self, symbol: str) -> bool:
        return symbol in self._held_symbols

    def record_rejection(self, side: str, stop_loss: float, target: float, reason: str) -> None:
        self.rejected = {
            "side": side,
            "stop_loss": round(float(stop_loss), 2) if stop_loss else None,
            "target": round(float(target), 2) if target else None,
            "reason": reason,
        }


def make_synthetic_case(mode: str, n_prior_days: int = 15) -> tuple[pd.DataFrame, MockContext]:
    """Generate 15 prior sessions + today's 5m OHLCV bars and Context for synthetic testing."""
    base_day = datetime(2026, 11, 13, 9, 15, tzinfo=IST)
    rows = []
    idx = []
    for d_off in range(-n_prior_days, 1):
        day_dt = base_day + timedelta(days=d_off)
        n_bars = 75 if d_off < 0 else 18
        for b in range(n_bars):
            ts = day_dt + timedelta(minutes=5 * b)
            px = 98.5 + (0.01 * b)
            # Inject 1 outlier volume day (-3) to verify median baseline resists single-day spikes
            vol = 25000.0 if (d_off == -3 and b == 17) else 1000.0
            if d_off == 0 and b == n_bars - 1:
                if mode == "TREND_UP":
                    rows.append((100.02, 101.4, 99.9, 101.2, 1600.0))
                elif mode == "TREND_DOWN":
                    rows.append((94.95, 95.1, 93.6, 93.8, 1600.0))
                elif mode == "CHOPPY":
                    rows.append((100.02, 101.4, 99.9, 101.2, 3200.0))
                elif mode == "LOW_VOL_REJECT":
                    rows.append((100.02, 100.8, 99.9, 100.5, 250.0))
                elif mode == "MIDDAY_LOW_RVOL_PASS":
                    # 1.71x slot volume burst on a quiet morning (Day RVOL = 0.69x, like 12:00 TMPV)
                    rows.append((94.95, 95.05, 94.10, 94.20, 1710.0))
                elif mode == "TIGHT_BUFFER_AND_VWAP_TOL":
                    # 0.04% below PDL (passes 0.03% buffer, would fail old 0.10%) & 0.02% above VWAP (within 0.05% tol)
                    rows.append((95.00, 95.10, 94.90, 94.96, 1600.0))
            else:
                rows.append((px, px + 0.4, px - 0.4, px + 0.1, vol))
            idx.append(ts)

    df = pd.DataFrame(rows, index=pd.DatetimeIndex(idx), columns=["open", "high", "low", "close", "volume"])
    last_ts = idx[-1] + timedelta(minutes=5)

    if mode == "TREND_UP":
        ctx = MockContext(
            now=last_ts, regime="TREND_UP", sector="Metal", sector_rank=1, sector_bias=1,
            pdh=100.0, pdl=95.0, pdc=99.0, vwap=99.5, atr=2.8,
            day_open=99.2, day_high=101.4, day_low=98.5,
            slot_volume_avg=1000.0, rvol=1.8, ltp=101.2,
        )
    elif mode == "TREND_DOWN":
        ctx = MockContext(
            now=last_ts, regime="TREND_DOWN", sector="Metal", sector_rank=8, sector_bias=-1,
            pdh=100.0, pdl=95.0, pdc=96.0, vwap=95.4, atr=2.8,
            day_open=95.6, day_high=96.2, day_low=93.6,
            slot_volume_avg=1000.0, rvol=1.8, ltp=93.8,
        )
    elif mode == "CHOPPY":
        ctx = MockContext(
            now=last_ts, regime="CHOPPY", sector="Metal", sector_rank=1, sector_bias=1,
            pdh=100.0, pdl=95.0, pdc=99.0, vwap=99.5, atr=2.8,
            day_open=99.2, day_high=101.4, day_low=98.5,
            slot_volume_avg=1000.0, rvol=1.8, ltp=101.2,
        )
    elif mode == "MIDDAY_LOW_RVOL_PASS":
        ctx = MockContext(
            now=last_ts.replace(hour=12, minute=0), regime="TREND_DOWN", sector="Auto", sector_rank=6, sector_bias=-1,
            pdh=100.0, pdl=95.0, pdc=96.0, vwap=94.80, atr=2.2,
            day_open=95.5, day_high=95.8, day_low=94.10,
            slot_volume_avg=1000.0, rvol=0.69, ltp=94.20,
        )
    elif mode == "TIGHT_BUFFER_AND_VWAP_TOL":
        ctx = MockContext(
            now=last_ts, regime="TREND_DOWN", sector="Energy", sector_rank=5, sector_bias=-1,
            pdh=100.0, pdl=95.0, pdc=95.5, vwap=94.94, atr=2.0,
            day_open=95.3, day_high=95.4, day_low=94.90,
            slot_volume_avg=1000.0, rvol=1.1, ltp=94.96,
        )
    else:  # LOW_VOL_REJECT
        ctx = MockContext(
            now=last_ts, regime="TREND_UP", sector="Metal", sector_rank=1, sector_bias=1,
            pdh=100.0, pdl=95.0, pdc=99.0, vwap=99.5, atr=2.8,
            day_open=99.2, day_high=100.8, day_low=98.5,
            slot_volume_avg=1000.0, rvol=0.4, ltp=100.5,
        )
    return df, ctx


def test_qualification_metadata_and_ast_safety():
    """Verify all 6 Qualification Checklist metadata & AST safety invariants."""
    src = Path(pdh_mod.__file__).read_text(encoding="utf-8")
    ast.parse(src)
    for forbidden in ("placeorder", "placesmartorder", "closeposition", "cancelorder", "time.sleep("):
        assert forbidden not in src

    assert pdh_mod.NAME == "pdh_breakout"
    assert pdh_mod.TIMEFRAME == "5m"
    assert pdh_mod.MARKET_TYPE == "NSE_INTRADAY_EQUITY"
    assert pdh_mod.REGIMES == ("TREND_UP", "TREND_DOWN")
    assert pdh_mod.SIDES == ("LONG", "SHORT")
    assert pdh_mod.PARAMS["buffer_pct"] == pytest.approx(0.0003)
    assert pdh_mod.PARAMS["vol_mult"] == pytest.approx(1.2)
    assert pdh_mod.PARAMS["min_confidence_score"] == 70
    assert len(pdh_mod.CHECKS_SCHEMA) == 7


def test_choppy_market_zero_trade_block():
    """Verify CHOPPY regime and Bar-1 Raw CHOPPY immediately block trades while evaluating all 7 rules."""
    strat = Strategy(pdh_mod.PARAMS)
    df, ctx = make_synthetic_case("CHOPPY")
    out = strat.evaluate_signal("RELIANCE", df, ctx)

    assert out["passed"] is False
    assert out["signal"] is None
    assert strat.on_bar("RELIANCE", df, ctx) is None
    assert out["total_checks"] == 7
    assert out["checks"][0]["passed"] is False

    # Also test Bar-1 Raw Regime == CHOPPY when Active is still TREND_DOWN
    df_dn, ctx_dn = make_synthetic_case("TREND_DOWN")
    ctx_dn.raw_regime = "CHOPPY"
    out_raw_chop = strat.evaluate_signal("RELIANCE", df_dn, ctx_dn)
    assert out_raw_chop["passed"] is False
    assert out_raw_chop["signal"] is None


def test_trend_up_and_trend_down_signals_and_rr():
    """Verify TREND_UP -> LONG and TREND_DOWN -> SHORT pass with valid stop_loss > 0 and R:R >= 1.0."""
    strat = Strategy(pdh_mod.PARAMS)

    df_up, ctx_up = make_synthetic_case("TREND_UP")
    out_up = strat.evaluate_signal("TATASTEEL", df_up, ctx_up)
    assert out_up["passed"] is True
    assert out_up["signal"] is not None
    assert out_up["signal"].side == "LONG"
    assert out_up["signal"].stop_loss > 0
    assert out_up["rr_ratio"] >= 1.0
    assert out_up["confidence_score"] >= 70
    assert out_up["total_checks"] == 7

    df_dn, ctx_dn = make_synthetic_case("TREND_DOWN")
    out_dn = strat.evaluate_signal("HINDALCO", df_dn, ctx_dn)
    assert out_dn["passed"] is True
    assert out_dn["signal"] is not None
    assert out_dn["signal"].side == "SHORT"
    assert out_dn["signal"].stop_loss > out_dn["entry_price"]
    assert out_dn["rr_ratio"] >= 1.0
    assert out_dn["confidence_score"] >= 70


def test_low_volume_rejection_and_full_checklist():
    """Verify LOW_VOL_REJECT is blocked with full 7-check evaluation and rejection recorded on ctx."""
    strat = Strategy(pdh_mod.PARAMS)
    df, ctx = make_synthetic_case("LOW_VOL_REJECT")
    out = strat.evaluate_signal("INFY", df, ctx)

    assert out["passed"] is False
    assert out["signal"] is None
    assert out["total_checks"] == 7
    assert out["confidence_score"] < 70
    assert ctx.rejected is not None
    assert "Volume" in ctx.rejected["reason"] or "Score" in ctx.rejected["reason"]


def test_midday_breakout_with_low_morning_rvol_passes():
    """Verify removing standalone Day RVOL >= 1.0x hard gate unlocks 1.71x slot-volume midday breakouts (0.69x RVOL)."""
    strat = Strategy(pdh_mod.PARAMS)
    df, ctx = make_synthetic_case("MIDDAY_LOW_RVOL_PASS")
    out = strat.evaluate_signal("TMPV", df, ctx)

    assert out["passed"] is True
    assert out["signal"] is not None
    assert out["signal"].side == "SHORT"
    assert out["confidence_score"] == 95  # 35 (Vol >=1.5x) + 10 (RVOL >=0.65x) + 25 (VWAP) + 25 (Sector)


def test_tight_buffer_003pct_and_vwap_tolerance_005pct():
    """Verify 0.03% breakout buffer and 0.05% VWAP tolerance pass clean breakdowns."""
    strat = Strategy(pdh_mod.PARAMS)
    df, ctx = make_synthetic_case("TIGHT_BUFFER_AND_VWAP_TOL")
    out = strat.evaluate_signal("IOC", df, ctx)

    assert out["passed"] is True
    assert out["signal"] is not None
    assert out["confidence_score"] >= 70


def test_per_symbol_cooldown_suppression():
    """Verify duplicate evaluations on the same ticker are suppressed for N=3 bars and re-enabled on bar N+1."""
    strat = Strategy({**pdh_mod.PARAMS, "cooldown_bars": 3})
    df, ctx = make_synthetic_case("LOW_VOL_REJECT")
    t0 = ctx.now

    # Bar 0: initial evaluation (rejected by low volume, arms 3-bar cooldown on ICICIBANK LONG)
    res0 = strat.evaluate_signal("ICICIBANK", df, ctx)
    assert res0["passed"] is False
    assert res0["checks"][3]["passed"] is True  # Cooldown was clear on Bar 0

    # Bars +1, +2, +3 (5m, 10m, 15m later): even with strong volume, Cooldown (Hard Gate #4) suppresses entry
    df_up, ctx_up = make_synthetic_case("TREND_UP")
    for step_bar in (1, 2, 3):
        ctx_step = MockContext(**{**ctx_up.__dict__, "now": t0 + timedelta(minutes=5 * step_bar)})
        res_cd = strat.evaluate_signal("ICICIBANK", df_up, ctx_step)
        assert res_cd["passed"] is False
        assert res_cd["checks"][3]["passed"] is False
        assert "COOLDOWN" in res_cd["checks"][3]["why_failed"]

    # Bar +4 (20m later): Cooldown expired -> valid breakout now passes!
    ctx_bar4 = MockContext(**{**ctx_up.__dict__, "now": t0 + timedelta(minutes=20)})
    res4 = strat.evaluate_signal("ICICIBANK", df_up, ctx_bar4)
    assert res4["passed"] is True
    assert res4["signal"] is not None


def test_on_exit_check_breakeven_trailing_and_1515_squareoff():
    """Verify +1.0R breakeven stop-loss trailing, pullback exit, target hit, and 15:15 IST square-off."""
    strat = Strategy(pdh_mod.PARAMS)
    df, ctx = make_synthetic_case("TREND_UP")

    pos = {
        "symbol": "SBIN",
        "side": "LONG",
        "entry_price": 100.0,
        "stop_loss": 99.0,
        "initial_stop": 99.0,
        "target": 102.0,
        "breakeven_moved": False,
    }

    # 1. Price reaches +1.2R (101.20) at 11:15 IST -> stop trails to 100.00 (breakeven), trade remains open
    ctx.now = datetime(2026, 11, 13, 11, 15, tzinfo=IST)
    ctx.ltp = 101.20
    exit_sig = strat.on_exit_check(pos, df.iloc[:-1], ctx)
    assert exit_sig is None
    assert pos["breakeven_moved"] is True
    assert pos["stop_loss"] == pytest.approx(100.0)

    # 2. Price pulls back to 100.00 at 11:25 IST -> exits at BREAKEVEN
    ctx.now = datetime(2026, 11, 13, 11, 25, tzinfo=IST)
    ctx.ltp = 100.00
    exit_be = strat.on_exit_check(pos, df.iloc[:-1], ctx)
    assert exit_be is not None
    assert "BREAKEVEN" in exit_be.reason

    # 3. Mandatory 15:15 IST square-off
    pos2 = {
        "symbol": "AXISBANK",
        "side": "SHORT",
        "entry_price": 200.0,
        "stop_loss": 202.0,
        "initial_stop": 202.0,
        "target": 196.0,
        "breakeven_moved": False,
    }
    ctx.now = datetime(2026, 11, 13, 15, 15, tzinfo=IST)
    ctx.ltp = 199.20
    exit_sq = strat.on_exit_check(pos2, df.iloc[:-1], ctx)
    assert exit_sq is not None
    assert "SQUARE_OFF" in exit_sq.reason


def test_engine_regime_adx18_and_bar1_choppy_block():
    """Verify engine/regime.py blocks ADX < 18 as CHOPPY and immediately blocks Bar-1 Raw CHOPPY."""
    @dataclass
    class DummyRegimeCfg:
        adx_period: int = 14
        adx_below: float = 18.0
        adx_min_trend: float = 18.0
        crosses_min: int = 4
        crosses_lookback: int = 12
        breadth_low: float = 0.8
        breadth_high: float = 1.25
        confirm_bars: int = 2

    cfg = DummyRegimeCfg()
    # Flat/low-volatility NIFTY bars -> ADX < 18 -> must be CHOPPY even if breadth is directional
    base_ts = datetime(2026, 11, 13, 9, 15, tzinfo=IST)
    idx = [base_ts + timedelta(minutes=5 * i) for i in range(40)]
    bars = pd.DataFrame(
        [(24000.0, 24002.0, 23998.0, 23999.0, 1000.0) for _ in range(40)],
        index=pd.DatetimeIndex(idx),
        columns=["open", "high", "low", "close", "volume"],
    )
    # Even if previous active state was TREND_DOWN, Bar-1 Raw == CHOPPY must immediately flip active to CHOPPY
    prev_state = {"active": "TREND_DOWN", "pending_raw": None, "pending_count": 0}
    res, next_state = evaluate_regime(bars, breadth=0.45, cfg=cfg, prev_state=prev_state)
    assert res["raw"] == "CHOPPY"
    assert res["active"] == "CHOPPY"
    assert next_state["active"] == "CHOPPY"


def test_sector_threshold_and_scanner_top15_and_cutoff():
    """Verify sector threshold classification (no Top-3 cap), Top-15 shortlist, and entry cutoff stop."""
    @dataclass
    class DummyScanCfg:
        min_members_per_sector: int = 2
        rs_threshold_pct: float = 0.25
        sector_top_n: int = 3
        proximity_max_atr: float = 0.5
        shortlist_size: int = 15
        arm_buffer_pct: float = 0.0003
        no_entry_before: dtime = dtime(9, 30)
        no_new_entries_after: dtime = dtime(14, 30)

    cfg = DummyScanCfg()
    # Build 5 weak sectors (all RS <= -0.25%) and 4 stocks per sector (20 stocks total)
    kept_levels = {}
    last_prices = {}
    for s_idx in range(1, 6):
        sec_name = f"Sector_{s_idx}"
        for m_idx in range(1, 5):
            sym = f"SYM_{s_idx}_{m_idx}"
            kept_levels[sym] = {"symbol": sym, "sector": sec_name, "pdc": 100.0, "pdh": 102.0, "pdl": 99.0, "atr": 2.0}
            last_prices[sym] = 98.90 - 0.05 * s_idx  # Below PDL (99.0) and negative return vs NIFTY 0.0%

    sectors = rank_sectors(kept_levels, last_prices, nifty_pct=0.0, cfg=cfg)
    weak_sectors = [s for s in sectors if s["mark"] == "WEAK"]
    # All 5 sectors have RS <= -0.25%, so all 5 must be marked WEAK (not capped at Bottom-3)
    assert len(weak_sectors) == 5

    # Scanner at 11:00 IST must shortlist up to 15 candidates (not capped at 5)
    scan_ok = scan_candidates("TREND_DOWN", sectors, kept_levels, last_prices, nifty_pct=0.0, cfg=cfg, bar_time=dtime(11, 0))
    assert len(scan_ok["shortlist"]) == 15
    assert len(scan_ok["armed"]) == 15

    # Scanner after 14:30 IST cutoff (e.g. 14:35 IST) must stop arming/evaluating new entries
    scan_late = scan_candidates("TREND_DOWN", sectors, kept_levels, last_prices, nifty_pct=0.0, cfg=cfg, bar_time=dtime(14, 35))
    assert scan_late["shortlist"] == []
    assert scan_late["armed"] == []


def test_engine_socket_manager_full_qualification_suite():
    """Verify engine.socket_manager.qualify_strategy_file passes 6/6 checks on strategies/pdh_breakout.py."""
    from engine.config import load_config
    from engine.socket_manager import qualify_strategy_file

    cfg = load_config()
    qual = qualify_strategy_file(cfg, "strategies/pdh_breakout.py")
    assert qual["passed_count"] == 6
    assert qual["failed_count"] == 0
    assert qual["total_count"] == 6
    assert all(c["passed"] for c in qual["checks"])

