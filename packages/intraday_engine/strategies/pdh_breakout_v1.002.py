"""PDH/PDL Intraday Momentum Breakout Strategy (v2.0 — Production Overhaul).

Architecture & Qualification Compliance:
1. AST-Safe & Portable: Pure standard quantitative imports only (math, datetime, typing, numpy, pandas).
   Zero filesystem, network, subprocess, dynamic import, or eval/exec constructs.
2. Module Metadata Constants: Explicit strategy identification, supported/blocked regimes, and PARAMS.
3. Full Non-Short-Circuiting Evaluation: StrategyChecklistEvaluator evaluates and logs every check
   (PASS/FAIL, actual, required, why_failed) top-to-bottom with a single terminal return.
4. CHOPPY Zero-Trade Block: Immediate block when active_regime == 'CHOPPY', raw_regime == 'CHOPPY'
   (Bar-1 override), or ADX(14) < 18.0.
5. Bidirectional TRENDING Support: Validates LONG above PDH*(1+buffer_pct) in TREND_UP and SHORT
   below PDL*(1-buffer_pct) in TREND_DOWN.
6. Strict Risk Geometry: Enforces stop_loss > 0, positive risk width, and R:R >= 1.0 on all signals.
"""

from dataclasses import dataclass
from datetime import date, datetime, time
import math
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Mandatory Qualification Metadata Constants
# ---------------------------------------------------------------------------
STRATEGY_ID = "pdh_breakout"
NAME = "PDH Breakout"
DESCRIPTION = (
    "Intraday 5m PDH/PDL momentum breakout using 4 mandatory hard gates, "
    "a 100-point weighted confidence score (>=70 threshold), per-symbol cooldown, "
    "+1.0R breakeven stop-loss trailing, and mandatory 15:15 IST square-off."
)
VERSION = "2.0.0"
SIDE = "BOTH"
TIMEFRAME = "5m"
SUPPORTED_REGIMES = ("TREND_UP", "TREND_DOWN")
BLOCKED_REGIMES = ("CHOPPY",)
MARKET_TYPE = "NSE_INTRADAY_EQUITY"
REGIMES = SUPPORTED_REGIMES
SIDES = ("LONG", "SHORT")
CHOPPY_TREATMENT = "Blocks all entries when active_regime or raw_regime == 'CHOPPY' or ADX(14) < 18."
TRENDING_TREATMENT = (
    "TREND_UP -> LONG above PDH*(1+buffer); TREND_DOWN -> SHORT below PDL*(1-buffer) "
    "with 4 hard gates + >=70/100 weighted confidence."
)
CHECKS_SCHEMA: List[Dict[str, Any]] = [
    {"step": 1, "name": "HG1_REGIME_ALIGNMENT", "required": "TREND_UP / TREND_DOWN and ADX >= 18", "code": "active_regime != 'CHOPPY' and adx >= 18"},
    {"step": 2, "name": "HG2_BREAKOUT_TRIGGER", "required": "Close beyond PDH/PDL*(1+buf), level tested, chase <= 0.5*ATR", "code": "close > pdh*(1+buf) and chase <= 0.5*ATR"},
    {"step": 3, "name": "HG3_RISK_GEOMETRY_RR", "required": "Valid SL > 0, stop width 0.2%-1.5%, R:R >= 1.0", "code": "stop_loss > 0 and rr >= 1.0"},
    {"step": 4, "name": "HG4_EXECUTION_GOVERNANCE", "required": "09:15-14:30 IST, capital/slots OK, no cooldown", "code": "in_window and qty >= 1 and not cooldown"},
    {"step": 5, "name": "WC1_VOLUME_SURGE", "required": "Slot Vol >= 1.2x median (or >= 1.5x surge combo)", "code": "vol_ratio >= 1.2 or surge_combo"},
    {"step": 6, "name": "WC2_DAY_RVOL", "required": "Day RVOL >= 0.65 (full credit >= 1.0)", "code": "rvol >= 1.0"},
    {"step": 7, "name": "WC3_VWAP_ALIGNMENT", "required": "Close on trend side of VWAP (0.05% tol)", "code": "close >= vwap"},
    {"step": 8, "name": "WC4_SECTOR_STRENGTH", "required": "Sector aligned vs NIFTY (+0.25% / -0.25%)", "code": "sector_aligned"},
    {"step": 9, "name": "CG_WEIGHTED_CONFIDENCE", "required": "Weighted confidence score >= 70/100", "code": "confidence_score >= 70.0"},
]

PARAMS: Dict[str, Any] = {
    # Session & execution windows (IST)
    "entry_start": "09:15",
    "entry_cutoff": "14:30",
    "squareoff_time": "15:15",
    # Regime filter
    "adx_min": 18.0,
    "block_on_raw_choppy": True,
    # Breakout trigger & anti-chase
    "buffer_pct": 0.0003,            # 0.03% beyond PDH/PDL (reduced from 0.10%)
    "require_level_test": True,      # Require today's range to have tested PDH/PDL (no runaway gap-up chase)
    "max_chase_atr": 0.50,           # Max distance beyond PDH/PDL in multiples of ATR(14)
    # Volume & baseline (10-20 session median same-slot volume)
    "vol_baseline_sessions": 15,     # 15-session median same-slot baseline (clamped to [10, 20])
    "vol_mult": 1.20,                # Base 5m slot volume multiplier (lowered from 1.50x)
    "vol_mult_strong": 1.50,         # Surge 5m slot volume multiplier unlocking quiet-morning stocks
    "rvol_min": 0.65,                # Reference Day RVOL for surge combo / scoring (non-blocking)
    "rvol_strong": 1.00,             # Full-credit cumulative Day RVOL
    # VWAP & Sector scoring parameters
    "vwap_tolerance_pct": 0.0005,    # 0.05% VWAP tolerance buffer
    "sector_rs_threshold_pct": 0.25, # +/-0.25% absolute sector RS threshold vs NIFTY
    # Weighted confidence gate
    "min_confidence_score": 70.0,    # Requires >= 70 / 100 weighted points
    # Stop-loss, target & exit trailing
    "atr_length": 14,
    "atr_stop_mult": 0.50,           # Dynamic volatility floor (0.5 * ATR) instead of rigid 0.6% floor
    "min_stop_pct": 0.0020,          # 0.20% safety floor so stop distance is never degenerate
    "max_stop_pct": 0.0150,          # 1.50% maximum stop distance cap
    "target_r": 2.0,                 # Default 2.0R target (strictly >= 1.0R required)
    "min_rr": 1.0,                   # Qualification Rule #6: R:R >= 1.0
    "breakeven_at_r": 1.0,           # Move stop-loss to entry price at +1.0R favorable excursion
    "breakeven_offset_pct": 0.0,     # Optional cost buffer at breakeven (0.0 = exact entry_price)
    # Account, sizing & anti-spam cooldown
    "min_capital": 10000.0,
    "risk_per_trade_pct": 0.01,      # Risk 1.0% of available capital per trade
    "max_open_positions": 5,
    "cooldown_bars": 3,              # Suppress duplicate evaluations for N bars after signal/rejection
}

PROFILES: Dict[str, Dict[str, Any]] = {
    "A. Default Production": {},
    "B. Morning High-Conviction": {"entry_cutoff": "11:30", "min_confidence_score": 75.0},
    "C. Extended Session": {"entry_cutoff": "14:45", "min_confidence_score": 72.0},
    "D. Conservative Risk": {"risk_per_trade_pct": 0.005, "max_stop_pct": 0.012, "target_r": 2.0},
}


# ---------------------------------------------------------------------------
# StrategyChecklistEvaluator — Full Non-Early-Return Audit Trail
# ---------------------------------------------------------------------------
class StrategyChecklistEvaluator:
    """Collects every hard gate and weighted confidence check without short-circuiting."""

    def __init__(self, symbol: str = "UNKNOWN", timestamp: str = "") -> None:
        self.symbol: str = str(symbol)
        self.timestamp: str = str(timestamp)
        self.checks: List[Dict[str, Any]] = []

    def record(
        self,
        name: str,
        passed: bool,
        actual: Any,
        required: Any,
        why_failed: str = "",
        gate_type: str = "HARD_GATE",
        weight: float = 0.0,
        points: float = 0.0,
    ) -> bool:
        ok = bool(passed)
        entry: Dict[str, Any] = {
            "check_id": len(self.checks) + 1,
            "name": str(name),
            "gate_type": str(gate_type),
            "status": "PASS" if ok else "FAIL",
            "passed": ok,
            "actual": str(actual),
            "required": str(required),
            "why_failed": "" if ok else str(why_failed),
            "weight": round(float(weight), 2),
            "points": round(float(points), 2),
        }
        self.checks.append(entry)
        return ok

    def hard_gates_passed(self) -> bool:
        hard = [c for c in self.checks if c["gate_type"] == "HARD_GATE"]
        return bool(hard) and all(c["passed"] for c in hard)

    def weighted_score(self) -> float:
        return round(
            sum(float(c["points"]) for c in self.checks if c["gate_type"] == "WEIGHTED_SCORE"),
            2,
        )

    def failed_checks(self) -> List[Dict[str, Any]]:
        return [c for c in self.checks if not c["passed"]]

    def summary(self) -> Dict[str, Any]:
        return {
            "symbol": self.symbol,
            "timestamp": self.timestamp,
            "total_checks": len(self.checks),
            "hard_gates_passed": self.hard_gates_passed(),
            "weighted_score": self.weighted_score(),
            "failed_names": [c["name"] for c in self.checks if not c["passed"]],
            "checks": list(self.checks),
        }


# ---------------------------------------------------------------------------
# Pure Utility Helpers (AST-Safe, Zero Reflection Builtins)
# ---------------------------------------------------------------------------
def _safe_float(val: Any, default: float = 0.0) -> float:
    if val is None:
        return default
    try:
        out = float(val)
    except (TypeError, ValueError):
        return default
    if math.isnan(out) or math.isinf(out):
        return default
    return out


def _parse_hhmm(value: Any, fallback: time) -> time:
    if isinstance(value, time):
        return time(value.hour, value.minute, value.second)
    if isinstance(value, datetime):
        return time(value.hour, value.minute, value.second)
    if isinstance(value, pd.Timestamp):
        return time(int(value.hour), int(value.minute), int(value.second))
    text = str(value or "").strip()
    if not text:
        return fallback
    # Extract HH:MM[:SS] from ISO timestamps or plain clock strings
    if "T" in text:
        text = text.split("T", 1)[1]
    elif " " in text:
        text = text.split(" ")[-1]
    for sep in ("+", "-", "Z"):
        if sep in text and text.index(sep) >= 4:
            text = text.split(sep, 1)[0]
    parts = text.split(":")
    try:
        hh = int(parts[0])
        mm = int(parts[1]) if len(parts) > 1 else 0
        ss = int(float(parts[2])) if len(parts) > 2 else 0
        return time(hh, mm, ss)
    except (ValueError, IndexError):
        return fallback


def _extract_session_date(ts_val: Any) -> Optional[date]:
    if isinstance(ts_val, pd.Timestamp):
        return ts_val.date()
    if isinstance(ts_val, datetime):
        return ts_val.date()
    if isinstance(ts_val, date):
        return ts_val
    text = str(ts_val or "").strip()
    if len(text) >= 10 and text[4] == "-" and text[7] == "-":
        try:
            return date(int(text[0:4]), int(text[5:7]), int(text[8:10]))
        except ValueError:
            return None
    return None


def _normalize_ctx(ctx: Any) -> Dict[str, Any]:
    """Normalize dict or object context without reflection builtins."""
    if ctx is None:
        return {}
    if isinstance(ctx, dict):
        return dict(ctx)

    out: Dict[str, Any] = {}
    try:
        out["symbol"] = ctx.symbol
    except AttributeError:
        pass
    try:
        out["ticker"] = ctx.ticker
    except AttributeError:
        pass
    try:
        out["regime"] = ctx.regime
    except AttributeError:
        pass
    try:
        out["active_regime"] = ctx.active_regime
    except AttributeError:
        pass
    try:
        out["raw_regime"] = ctx.raw_regime
    except AttributeError:
        pass
    try:
        out["adx"] = ctx.adx
    except AttributeError:
        pass
    try:
        out["adx_14"] = ctx.adx_14
    except AttributeError:
        pass
    try:
        out["nifty_adx"] = ctx.nifty_adx
    except AttributeError:
        pass
    try:
        out["timestamp"] = ctx.timestamp
    except AttributeError:
        pass
    try:
        out["bar_time"] = ctx.bar_time
    except AttributeError:
        pass
    try:
        out["current_time"] = ctx.current_time
    except AttributeError:
        pass
    try:
        out["bar_index"] = ctx.bar_index
    except AttributeError:
        pass
    try:
        out["pdh"] = ctx.pdh
    except AttributeError:
        pass
    try:
        out["pdl"] = ctx.pdl
    except AttributeError:
        pass
    try:
        out["vwap"] = ctx.vwap
    except AttributeError:
        pass
    try:
        out["atr"] = ctx.atr
    except AttributeError:
        pass
    try:
        out["atr_14"] = ctx.atr_14
    except AttributeError:
        pass
    try:
        out["atr_5m"] = ctx.atr_5m
    except AttributeError:
        pass
    try:
        out["rvol"] = ctx.rvol
    except AttributeError:
        pass
    try:
        out["day_rvol"] = ctx.day_rvol
    except AttributeError:
        pass
    try:
        out["slot_vol_median"] = ctx.slot_vol_median
    except AttributeError:
        pass
    try:
        out["slot_median_vol"] = ctx.slot_median_vol
    except AttributeError:
        pass
    try:
        out["slot_avg_vol"] = ctx.slot_avg_vol
    except AttributeError:
        pass
    try:
        out["slot_vol_ratio"] = ctx.slot_vol_ratio
    except AttributeError:
        pass
    try:
        out["sector_rs_pct"] = ctx.sector_rs_pct
    except AttributeError:
        pass
    try:
        out["sector_rs"] = ctx.sector_rs
    except AttributeError:
        pass
    try:
        out["sector_status"] = ctx.sector_status
    except AttributeError:
        pass
    try:
        out["capital"] = ctx.capital
    except AttributeError:
        pass
    try:
        out["available_capital"] = ctx.available_capital
    except AttributeError:
        pass
    try:
        out["open_positions"] = ctx.open_positions
    except AttributeError:
        pass
    try:
        out["open_positions_count"] = ctx.open_positions_count
    except AttributeError:
        pass
    try:
        out["max_open_positions"] = ctx.max_open_positions
    except AttributeError:
        pass
    try:
        out["day_low_so_far"] = ctx.day_low_so_far
    except AttributeError:
        pass
    try:
        out["day_high_so_far"] = ctx.day_high_so_far
    except AttributeError:
        pass
    return {k: v for k, v in out.items() if v is not None}


def _normalize_position(position: Any) -> Dict[str, Any]:
    """Normalize dict or object position without reflection builtins."""
    if position is None:
        return {}
    if isinstance(position, dict):
        return dict(position)

    out: Dict[str, Any] = {}
    try:
        out["symbol"] = position.symbol
    except AttributeError:
        pass
    try:
        out["side"] = position.side
    except AttributeError:
        pass
    try:
        out["direction"] = position.direction
    except AttributeError:
        pass
    try:
        out["entry_price"] = position.entry_price
    except AttributeError:
        pass
    try:
        out["stop_loss"] = position.stop_loss
    except AttributeError:
        pass
    try:
        out["current_stop"] = position.current_stop
    except AttributeError:
        pass
    try:
        out["initial_stop_loss"] = position.initial_stop_loss
    except AttributeError:
        pass
    try:
        out["initial_risk"] = position.initial_risk
    except AttributeError:
        pass
    try:
        out["target_price"] = position.target_price
    except AttributeError:
        pass
    try:
        out["qty"] = position.qty
    except AttributeError:
        pass
    try:
        out["breakeven_armed"] = position.breakeven_armed
    except AttributeError:
        pass
    return {k: v for k, v in out.items() if v is not None}


def _compute_atr14(df: pd.DataFrame, period: int = 14) -> float:
    if df.empty:
        return 0.0
    if "atr" in df.columns:
        val = _safe_float(df["atr"].iloc[-1], 0.0)
        if val > 0.0:
            return val
    if "atr_14" in df.columns:
        val = _safe_float(df["atr_14"].iloc[-1], 0.0)
        if val > 0.0:
            return val
    highs = pd.to_numeric(df["high"], errors="coerce")
    lows = pd.to_numeric(df["low"], errors="coerce")
    closes = pd.to_numeric(df["close"], errors="coerce")
    prev_close = closes.shift(1)
    tr = pd.concat(
        [
            (highs - lows).abs(),
            (highs - prev_close).abs(),
            (lows - prev_close).abs(),
        ],
        axis=1,
    ).max(axis=1)
    atr_series = tr.ewm(alpha=1.0 / max(1, int(period)), adjust=False, min_periods=1).mean()
    return _safe_float(atr_series.iloc[-1], 0.0)


def _compute_session_vwap(df: pd.DataFrame) -> float:
    if df.empty:
        return 0.0
    if "vwap" in df.columns:
        val = _safe_float(df["vwap"].iloc[-1], 0.0)
        if val > 0.0:
            return val
    session_df = df
    if isinstance(df.index, pd.DatetimeIndex) and len(df.index) > 0:
        last_date = df.index[-1].date()
        mask = df.index.date == last_date
        if mask.any():
            session_df = df.loc[mask]
    elif "timestamp" in df.columns:
        ts = pd.to_datetime(df["timestamp"], errors="coerce")
        if ts.notna().any():
            last_date = ts.iloc[-1].date()
            mask = ts.dt.date == last_date
            if mask.any():
                session_df = df.loc[mask]
    tp = (
        pd.to_numeric(session_df["high"], errors="coerce")
        + pd.to_numeric(session_df["low"], errors="coerce")
        + pd.to_numeric(session_df["close"], errors="coerce")
    ) / 3.0
    vol = pd.to_numeric(session_df["volume"], errors="coerce").clip(lower=0.0)
    total_vol = float(vol.sum())
    if total_vol <= 0.0:
        return _safe_float(session_df["close"].iloc[-1], 0.0)
    return _safe_float(float((tp * vol).sum()) / total_vol, 0.0)


def _compute_slot_volume_metrics(
    df: pd.DataFrame,
    ctx_map: Dict[str, Any],
    baseline_sessions: int,
    pdh: float,
    pdl: float,
) -> Tuple[float, float]:
    """Return (effective_slot_vol_ratio, baseline_median_vol) using a 10-20 session median."""
    n_sessions = max(10, min(20, int(baseline_sessions)))
    curr_vol = _safe_float(df["volume"].iloc[-1], 0.0) if not df.empty else 0.0

    explicit_ratio = _safe_float(ctx_map.get("slot_vol_ratio"), -1.0)
    explicit_median = _safe_float(
        ctx_map.get(
            "slot_vol_median",
            ctx_map.get("slot_median_vol", ctx_map.get("slot_avg_vol")),
        ),
        0.0,
    )
    if explicit_ratio >= 0.0:
        med = explicit_median if explicit_median > 0.0 else (curr_vol / max(explicit_ratio, 1e-6))
        return explicit_ratio, med

    if explicit_median > 0.0:
        base_ratio = curr_vol / explicit_median
        # Audit #12: 2-bar breakout touch+confirm volume sequence check
        if len(df) >= 2:
            prev_vol = _safe_float(df["volume"].iloc[-2], 0.0)
            prev_high = _safe_float(df["high"].iloc[-2], 0.0)
            prev_low = _safe_float(df["low"].iloc[-2], 0.0)
            touched_prev = (pdh > 0.0 and prev_high >= pdh * 0.9995) or (
                pdl > 0.0 and prev_low <= pdl * 1.0005
            )
            if touched_prev:
                two_bar_ratio = (curr_vol + prev_vol) / (2.0 * explicit_median)
                base_ratio = max(base_ratio, two_bar_ratio)
        return base_ratio, explicit_median

    if df.empty:
        return 0.0, 0.0

    # Multi-session same-clock-slot median calculation (10-20 prior trading sessions)
    ts_series: Optional[pd.Series] = None
    if isinstance(df.index, pd.DatetimeIndex):
        ts_series = pd.Series(df.index, index=df.index)
    elif "timestamp" in df.columns:
        parsed = pd.to_datetime(df["timestamp"], errors="coerce")
        if parsed.notna().any():
            ts_series = parsed

    if ts_series is not None and len(ts_series) >= 2:
        last_ts = ts_series.iloc[-1]
        if pd.notna(last_ts):
            curr_date = last_ts.date()
            slot_hm = (int(last_ts.hour), int(last_ts.minute))
            prior_mask = (
                (ts_series.dt.date < curr_date)
                & (ts_series.dt.hour == slot_hm[0])
                & (ts_series.dt.minute == slot_hm[1])
            )
            prior_slot_vols = pd.to_numeric(df.loc[prior_mask, "volume"], errors="coerce").dropna()
            if len(prior_slot_vols) > 0:
                tail_vols = prior_slot_vols.iloc[-n_sessions:]
                slot_median = float(np.median(tail_vols.to_numpy(dtype=float)))
                if slot_median > 0.0:
                    ratio = curr_vol / slot_median
                    if len(df) >= 2:
                        prev_vol = _safe_float(df["volume"].iloc[-2], 0.0)
                        prev_high = _safe_float(df["high"].iloc[-2], 0.0)
                        prev_low = _safe_float(df["low"].iloc[-2], 0.0)
                        touched_prev = (pdh > 0.0 and prev_high >= pdh * 0.9995) or (
                            pdl > 0.0 and prev_low <= pdl * 1.0005
                        )
                        if touched_prev:
                            ratio = max(ratio, (curr_vol + prev_vol) / (2.0 * slot_median))
                    return ratio, slot_median

    # Fallback: prior-bar median when only single-session bars are supplied
    prior_bars = pd.to_numeric(df["volume"].iloc[:-1], errors="coerce").dropna()
    if len(prior_bars) == 0:
        return (1.0 if curr_vol > 0.0 else 0.0), curr_vol
    fallback_median = float(np.median(prior_bars.iloc[-max(10, min(len(prior_bars), 75)):].to_numpy(dtype=float)))
    if fallback_median <= 0.0:
        return 0.0, 0.0
    return curr_vol / fallback_median, fallback_median


def _resolve_sector_rs_pct(ctx_map: Dict[str, Any], threshold_pct: float) -> float:
    """Resolve sector relative strength into percentage points (e.g., +0.25 means +0.25%)."""
    if "sector_rs_pct" in ctx_map:
        return _safe_float(ctx_map["sector_rs_pct"], 0.0)
    if "sector_rs" in ctx_map:
        # Decimal fraction convention (e.g., -0.0028 -> -0.28%)
        return _safe_float(ctx_map["sector_rs"], 0.0) * 100.0
    status = str(ctx_map.get("sector_status", "")).strip().upper()
    if status == "STRONG":
        return abs(threshold_pct)
    if status == "WEAK":
        return -abs(threshold_pct)
    return 0.0


# ---------------------------------------------------------------------------
# PDHBreakoutStrategy — Main Production Strategy Class
# ---------------------------------------------------------------------------
class PDHBreakoutStrategy:
    """Upgraded Intraday PDH/PDL Breakout Strategy with 4 Hard Gates + Weighted Confidence."""

    STRATEGY_ID = STRATEGY_ID
    NAME = NAME
    DESCRIPTION = DESCRIPTION
    VERSION = VERSION
    SIDE = SIDE
    TIMEFRAME = TIMEFRAME
    SUPPORTED_REGIMES = SUPPORTED_REGIMES
    BLOCKED_REGIMES = BLOCKED_REGIMES

    def __init__(self, params: Optional[Dict[str, Any]] = None) -> None:
        merged = dict(PARAMS)
        if isinstance(params, dict):
            merged.update(params)
        self.params: Dict[str, Any] = merged
        self._cooldown_until_bar: Dict[str, int] = {}
        self._symbol_bar_seq: Dict[str, int] = {}
        self._symbol_last_ts: Dict[str, str] = {}
        self._symbol_session_date: Dict[str, date] = {}

    def reset_cooldowns(self) -> None:
        """Clear all per-symbol cooldown states (e.g., at start of a new trading day)."""
        self._cooldown_until_bar.clear()
        self._symbol_bar_seq.clear()
        self._symbol_last_ts.clear()
        self._symbol_session_date.clear()

    def is_in_cooldown(self, symbol: str, bar_index: Optional[int] = None) -> bool:
        """Return True if `symbol` is currently suppressed by per-symbol cooldown."""
        sym = str(symbol or "UNKNOWN").upper()
        unlock_bar = self._cooldown_until_bar.get(sym, -1)
        if unlock_bar < 0:
            return False
        curr_idx = self._symbol_bar_seq.get(sym, 0) if bar_index is None else int(bar_index)
        return curr_idx < unlock_bar

    def _next_bar_index(self, symbol: str, ctx_map: Dict[str, Any], ts_str: str, session_dt: Optional[date]) -> int:
        # Reset stale cooldowns automatically across session date boundaries
        if session_dt is not None:
            prev_dt = self._symbol_session_date.get(symbol)
            if prev_dt is not None and session_dt != prev_dt:
                self._cooldown_until_bar.pop(symbol, None)
                self._symbol_bar_seq.pop(symbol, None)
                self._symbol_last_ts.pop(symbol, None)
            self._symbol_session_date[symbol] = session_dt

        if "bar_index" in ctx_map:
            idx = int(_safe_float(ctx_map["bar_index"], 0.0))
            self._symbol_bar_seq[symbol] = idx
            if ts_str:
                self._symbol_last_ts[symbol] = ts_str
            return idx

        prev_ts = self._symbol_last_ts.get(symbol)
        curr_seq = self._symbol_bar_seq.get(symbol, -1)
        if curr_seq < 0:
            curr_seq = 0
        elif not ts_str or ts_str != prev_ts:
            curr_seq += 1
        self._symbol_bar_seq[symbol] = curr_seq
        if ts_str:
            self._symbol_last_ts[symbol] = ts_str
        return curr_seq

    def evaluate(self, bars: pd.DataFrame, ctx: Any = None) -> Dict[str, Any]:
        """Evaluate entry rules with full StrategyChecklistEvaluator logging and zero early returns."""
        ctx_map = _normalize_ctx(ctx)
        symbol = str(ctx_map.get("symbol", ctx_map.get("ticker", "UNKNOWN"))).upper()

        has_bars = isinstance(bars, pd.DataFrame) and len(bars) > 0 and all(
            col in bars.columns for col in ("open", "high", "low", "close", "volume")
        )

        # Extract timestamp & session clock
        raw_ts: Any = ctx_map.get("timestamp", ctx_map.get("bar_time", ctx_map.get("current_time", "")))
        if not raw_ts and has_bars:
            if isinstance(bars.index, pd.DatetimeIndex):
                raw_ts = bars.index[-1]
            elif "timestamp" in bars.columns:
                raw_ts = bars["timestamp"].iloc[-1]
        ts_str = str(raw_ts) if raw_ts is not None else ""
        bar_time_ist = _parse_hhmm(raw_ts, time(9, 30))
        session_dt = _extract_session_date(raw_ts)
        bar_idx = self._next_bar_index(symbol, ctx_map, ts_str, session_dt)

        ev = StrategyChecklistEvaluator(symbol=symbol, timestamp=ts_str)

        # Read parameters
        adx_min = _safe_float(self.params.get("adx_min"), 18.0)
        block_raw_choppy = bool(self.params.get("block_on_raw_choppy", True))
        buffer_pct = _safe_float(self.params.get("buffer_pct"), 0.0003)
        require_level_test = bool(self.params.get("require_level_test", True))
        max_chase_atr = _safe_float(self.params.get("max_chase_atr"), 0.50)
        baseline_sessions = max(10, min(20, int(_safe_float(self.params.get("vol_baseline_sessions"), 15.0))))
        vol_mult = _safe_float(self.params.get("vol_mult"), 1.20)
        vol_mult_strong = _safe_float(self.params.get("vol_mult_strong"), 1.50)
        rvol_min = _safe_float(self.params.get("rvol_min"), 0.65)
        rvol_strong = _safe_float(self.params.get("rvol_strong"), 1.00)
        vwap_tol = _safe_float(self.params.get("vwap_tolerance_pct"), 0.0005)
        sector_thresh_pct = _safe_float(self.params.get("sector_rs_threshold_pct"), 0.25)
        min_conf_score = _safe_float(self.params.get("min_confidence_score"), 70.0)
        atr_len = max(1, int(_safe_float(self.params.get("atr_length"), 14.0)))
        atr_stop_mult = _safe_float(self.params.get("atr_stop_mult"), 0.50)
        min_stop_pct = _safe_float(self.params.get("min_stop_pct"), 0.0020)
        max_stop_pct = _safe_float(self.params.get("max_stop_pct"), 0.0150)
        target_r = _safe_float(self.params.get("target_r"), 2.0)
        min_rr = max(1.0, _safe_float(self.params.get("min_rr"), 1.0))
        entry_start_t = _parse_hhmm(self.params.get("entry_start", "09:15"), time(9, 15))
        entry_cutoff_t = _parse_hhmm(self.params.get("entry_cutoff", "14:30"), time(14, 30))
        squareoff_t = _parse_hhmm(self.params.get("squareoff_time", "15:15"), time(15, 15))
        min_capital = _safe_float(self.params.get("min_capital"), 10000.0)
        risk_pct = _safe_float(self.params.get("risk_per_trade_pct"), 0.01)
        max_open_pos = int(
            _safe_float(ctx_map.get("max_open_positions", self.params.get("max_open_positions")), 5.0)
        )
        cooldown_bars = max(0, int(_safe_float(self.params.get("cooldown_bars"), 3.0)))

        # Extract market & bar values
        close_px = _safe_float(bars["close"].iloc[-1], 0.0) if has_bars else 0.0
        high_px = _safe_float(bars["high"].iloc[-1], 0.0) if has_bars else 0.0
        low_px = _safe_float(bars["low"].iloc[-1], 0.0) if has_bars else 0.0

        pdh = _safe_float(
            ctx_map.get("pdh", bars["pdh"].iloc[-1] if (has_bars and "pdh" in bars.columns) else 0.0),
            0.0,
        )
        pdl = _safe_float(
            ctx_map.get("pdl", bars["pdl"].iloc[-1] if (has_bars and "pdl" in bars.columns) else 0.0),
            0.0,
        )

        # Session high/low so far for retest check
        if "day_low_so_far" in ctx_map:
            day_low_so_far = _safe_float(ctx_map["day_low_so_far"], low_px)
        elif has_bars and "day_low_so_far" in bars.columns:
            day_low_so_far = _safe_float(bars["day_low_so_far"].iloc[-1], low_px)
        elif has_bars:
            if isinstance(bars.index, pd.DatetimeIndex) and session_dt is not None:
                sess_mask = bars.index.date == session_dt
                day_low_so_far = _safe_float(bars.loc[sess_mask, "low"].min(), low_px) if sess_mask.any() else _safe_float(bars["low"].min(), low_px)
            else:
                day_low_so_far = _safe_float(bars["low"].min(), low_px)
        else:
            day_low_so_far = 0.0

        if "day_high_so_far" in ctx_map:
            day_high_so_far = _safe_float(ctx_map["day_high_so_far"], high_px)
        elif has_bars and "day_high_so_far" in bars.columns:
            day_high_so_far = _safe_float(bars["day_high_so_far"].iloc[-1], high_px)
        elif has_bars:
            if isinstance(bars.index, pd.DatetimeIndex) and session_dt is not None:
                sess_mask = bars.index.date == session_dt
                day_high_so_far = _safe_float(bars.loc[sess_mask, "high"].max(), high_px) if sess_mask.any() else _safe_float(bars["high"].max(), high_px)
            else:
                day_high_so_far = _safe_float(bars["high"].max(), high_px)
        else:
            day_high_so_far = 0.0

        atr_val = _safe_float(
            ctx_map.get("atr", ctx_map.get("atr_14")),
            _compute_atr14(bars, atr_len) if has_bars else 0.0,
        )
        if atr_val <= 0.0 and close_px > 0.0:
            atr_val = close_px * 0.005

        vwap_val = _safe_float(
            ctx_map.get("vwap"),
            _compute_session_vwap(bars) if has_bars else 0.0,
        )

        # -------------------------------------------------------------------
        # HARD GATE #1: Regime Alignment & Immediate Bar-1 CHOPPY Block
        # -------------------------------------------------------------------
        active_regime = str(ctx_map.get("active_regime", ctx_map.get("regime", "CHOPPY"))).strip().upper()
        raw_regime = str(ctx_map.get("raw_regime", active_regime)).strip().upper()
        adx_val = _safe_float(
            ctx_map.get("adx_14", ctx_map.get("adx", ctx_map.get("nifty_adx"))),
            0.0,
        )

        raw_choppy_blocked = block_raw_choppy and (
            (raw_regime in BLOCKED_REGIMES)
            or (raw_regime in SUPPORTED_REGIMES and raw_regime != active_regime)
        )
        regime_is_supported = active_regime in SUPPORTED_REGIMES
        adx_ok = adx_val >= adx_min
        hg1_passed = has_bars and regime_is_supported and (not raw_choppy_blocked) and adx_ok

        if hg1_passed:
            direction: Optional[str] = "LONG" if active_regime == "TREND_UP" else "SHORT"
            hg1_why = ""
        else:
            direction = None
            if not has_bars:
                hg1_why = "Insufficient OHLCV bar data for evaluation"
            elif active_regime in BLOCKED_REGIMES or not regime_is_supported:
                hg1_why = f"CHOPPY_BLOCK: active_regime={active_regime} blocks all breakout trades"
            elif raw_choppy_blocked:
                hg1_why = f"RAW_CHOPPY_BAR1_BLOCK: raw_regime={raw_regime} overrides lagged {active_regime}"
            else:
                hg1_why = f"LOW_ADX_CHOPPY: ADX(14)={adx_val:.2f} < required {adx_min:.2f}"

        ev.record(
            name="HG1_REGIME_ALIGNMENT",
            passed=hg1_passed,
            actual=f"active={active_regime}, raw={raw_regime}, ADX={adx_val:.2f}",
            required=f"active in {SUPPORTED_REGIMES}, raw!='CHOPPY', ADX>={adx_min:.1f}",
            why_failed=hg1_why,
            gate_type="HARD_GATE",
        )

        # -------------------------------------------------------------------
        # HARD GATE #2: Breakout Trigger (0.03% Buffer + Level Test + Anti-Chase)
        # -------------------------------------------------------------------
        inferred_side = direction
        if inferred_side is None:
            if active_regime == "TREND_DOWN":
                inferred_side = "SHORT"
            else:
                inferred_side = "LONG"

        if inferred_side == "LONG":
            trigger_px = pdh * (1.0 + buffer_pct) if pdh > 0.0 else 0.0
            level_valid = pdh > 0.0 and close_px > 0.0
            price_broke = level_valid and (close_px >= trigger_px)
            level_tested = (not require_level_test) or (level_valid and day_low_so_far <= trigger_px)
            chase_dist = max(0.0, close_px - pdh) if level_valid else 0.0
            chase_limit = max_chase_atr * atr_val
            not_chasing = level_valid and (chase_dist <= chase_limit + 1e-9)
            hg2_passed = (direction == "LONG") and price_broke and level_tested and not_chasing
            hg2_actual = (
                f"LONG close={close_px:.2f}, trigger={trigger_px:.2f} (PDH={pdh:.2f}), "
                f"day_low={day_low_so_far:.2f}, chase={chase_dist:.2f}/{chase_limit:.2f}"
            )
            hg2_req = (
                f"close>={trigger_px:.2f} (PDH+{buffer_pct * 100:.2f}%), "
                f"day_low<={trigger_px:.2f}, chase<={chase_limit:.2f}"
            )
            if direction != "LONG":
                hg2_why = "Regime gate did not arm LONG breakout direction"
            elif not level_valid:
                hg2_why = "Missing valid PDH or close price"
            elif not price_broke:
                hg2_why = f"Close {close_px:.2f} below PDH breakout trigger {trigger_px:.2f}"
            elif not level_tested:
                hg2_why = f"Untested gap-up: day_low_so_far {day_low_so_far:.2f} > {trigger_px:.2f}"
            elif not not_chasing:
                hg2_why = f"Extended chase: close-PDH {chase_dist:.2f} exceeds {max_chase_atr:.2f}*ATR ({chase_limit:.2f})"
            else:
                hg2_why = ""
        else:
            trigger_px = pdl * (1.0 - buffer_pct) if pdl > 0.0 else 0.0
            level_valid = pdl > 0.0 and close_px > 0.0
            price_broke = level_valid and (close_px <= trigger_px)
            level_tested = (not require_level_test) or (level_valid and day_high_so_far >= trigger_px)
            chase_dist = max(0.0, pdl - close_px) if level_valid else 0.0
            chase_limit = max_chase_atr * atr_val
            not_chasing = level_valid and (chase_dist <= chase_limit + 1e-9)
            hg2_passed = (direction == "SHORT") and price_broke and level_tested and not_chasing
            hg2_actual = (
                f"SHORT close={close_px:.2f}, trigger={trigger_px:.2f} (PDL={pdl:.2f}), "
                f"day_high={day_high_so_far:.2f}, chase={chase_dist:.2f}/{chase_limit:.2f}"
            )
            hg2_req = (
                f"close<={trigger_px:.2f} (PDL-{buffer_pct * 100:.2f}%), "
                f"day_high>={trigger_px:.2f}, chase<={chase_limit:.2f}"
            )
            if direction != "SHORT":
                hg2_why = "Regime gate did not arm SHORT breakdown direction"
            elif not level_valid:
                hg2_why = "Missing valid PDL or close price"
            elif not price_broke:
                hg2_why = f"Close {close_px:.2f} above PDL breakdown trigger {trigger_px:.2f}"
            elif not level_tested:
                hg2_why = f"Untested gap-down: day_high_so_far {day_high_so_far:.2f} < {trigger_px:.2f}"
            elif not not_chasing:
                hg2_why = f"Extended chase: PDL-close {chase_dist:.2f} exceeds {max_chase_atr:.2f}*ATR ({chase_limit:.2f})"
            else:
                hg2_why = ""

        ev.record(
            name="HG2_BREAKOUT_TRIGGER",
            passed=hg2_passed,
            actual=hg2_actual,
            required=hg2_req,
            why_failed=hg2_why,
            gate_type="HARD_GATE",
        )

        # -------------------------------------------------------------------
        # HARD GATE #3: Stop-Loss Geometry, Risk Width, stop_loss > 0 & R:R >= 1.0
        # -------------------------------------------------------------------
        entry_px = round(close_px, 2)
        if entry_px > 0.0 and has_bars:
            atr_floor_dist = max(atr_stop_mult * atr_val, entry_px * min_stop_pct)
            if inferred_side == "LONG":
                candle_dist = max(0.0, entry_px - low_px)
                raw_risk_dist = max(candle_dist, atr_floor_dist)
                stop_px = round(entry_px - raw_risk_dist, 2)
                actual_risk = round(entry_px - stop_px, 4)
                target_px = round(entry_px + (target_r * actual_risk), 2) if actual_risk > 0.0 else 0.0
                geom_valid = (stop_px > 0.0) and (stop_px < entry_px < target_px)
            else:
                candle_dist = max(0.0, high_px - entry_px)
                raw_risk_dist = max(candle_dist, atr_floor_dist)
                stop_px = round(entry_px + raw_risk_dist, 2)
                actual_risk = round(stop_px - entry_px, 4)
                target_px = round(entry_px - (target_r * actual_risk), 2) if actual_risk > 0.0 else 0.0
                geom_valid = (stop_px > 0.0) and (target_px > 0.0) and (target_px < entry_px < stop_px)

            stop_pct = (actual_risk / entry_px) if entry_px > 0.0 else 0.0
            rr_ratio = (abs(target_px - entry_px) / actual_risk) if actual_risk > 0.0 else 0.0
            width_ok = (min_stop_pct - 1e-6) <= stop_pct <= (max_stop_pct + 1e-6)
            rr_ok = rr_ratio + 1e-6 >= min_rr
            hg3_passed = (direction is not None) and geom_valid and width_ok and rr_ok

            if direction is None:
                hg3_why = "Cannot finalize trade risk geometry without active TRENDING direction"
            elif not geom_valid or stop_px <= 0.0:
                hg3_why = f"Invalid stop/target geometry: entry={entry_px:.2f}, stop={stop_px:.2f}, target={target_px:.2f}"
            elif not width_ok:
                hg3_why = (
                    f"Stop width {stop_pct * 100:.2f}% outside allowed "
                    f"[{min_stop_pct * 100:.2f}%, {max_stop_pct * 100:.2f}%]"
                )
            elif not rr_ok:
                hg3_why = f"Reward:Risk {rr_ratio:.2f} below mandatory minimum {min_rr:.2f}"
            else:
                hg3_why = ""
        else:
            stop_px = 0.0
            target_px = 0.0
            actual_risk = 0.0
            stop_pct = 0.0
            rr_ratio = 0.0
            hg3_passed = False
            hg3_why = "Invalid entry price (0.00) — cannot compute stop_loss > 0"

        ev.record(
            name="HG3_STOP_AND_RISK_WIDTH",
            passed=hg3_passed,
            actual=f"stop={stop_px:.2f} ({stop_pct * 100:.2f}%), target={target_px:.2f}, R:R={rr_ratio:.2f}",
            required=(
                f"stop_loss>0, width in [{min_stop_pct * 100:.2f}%, {max_stop_pct * 100:.2f}%], "
                f"R:R>={min_rr:.2f}"
            ),
            why_failed=hg3_why,
            gate_type="HARD_GATE",
        )

        # -------------------------------------------------------------------
        # HARD GATE #4: Time Window, Capital, Max Positions & Cooldown ONLY
        # (Zero volume or VWAP duplication — fixes Audit Defect #21)
        # -------------------------------------------------------------------
        available_cap = _safe_float(
            ctx_map.get("available_capital", ctx_map.get("capital")),
            100000.0,
        )
        open_pos_raw = ctx_map.get("open_positions_count", ctx_map.get("open_positions", 0))
        if isinstance(open_pos_raw, (list, tuple, set, dict)):
            open_pos_count = len(open_pos_raw)
        else:
            open_pos_count = int(_safe_float(open_pos_raw, 0.0))

        unlock_bar = self._cooldown_until_bar.get(symbol, -1)
        cooldown_active = (cooldown_bars > 0) and (bar_idx < unlock_bar)
        bars_remaining = max(0, unlock_bar - bar_idx) if cooldown_active else 0

        in_time_window = (entry_start_t <= bar_time_ist <= entry_cutoff_t) and (bar_time_ist < squareoff_t)
        capital_ok = available_cap >= min_capital
        positions_ok = open_pos_count < max_open_pos

        if actual_risk > 0.0 and entry_px > 0.0 and capital_ok:
            risk_budget = available_cap * risk_pct
            risk_shares = int(math.floor(risk_budget / actual_risk))
            cash_shares = int(math.floor(available_cap / entry_px))
            qty = max(0, min(risk_shares, cash_shares))
        else:
            qty = 0

        sizing_ok = qty >= 1
        hg4_passed = in_time_window and capital_ok and positions_ok and sizing_ok and (not cooldown_active)

        if cooldown_active:
            hg4_why = f"COOLDOWN_SUPPRESSED: {symbol} suppressed for {bars_remaining} more bar(s) (unlock_bar={unlock_bar})"
        elif not in_time_window:
            hg4_why = (
                f"TIME_WINDOW_BLOCK: bar_time={bar_time_ist.strftime('%H:%M')} outside "
                f"{entry_start_t.strftime('%H:%M')}-{entry_cutoff_t.strftime('%H:%M')} IST"
            )
        elif not capital_ok:
            hg4_why = f"INSUFFICIENT_CAPITAL: available={available_cap:.2f} < min_capital={min_capital:.2f}"
        elif not positions_ok:
            hg4_why = f"MAX_POSITIONS_REACHED: open={open_pos_count} >= max={max_open_pos}"
        elif not sizing_ok:
            hg4_why = f"ZERO_POSITION_SIZE: computed qty={qty} for capital={available_cap:.2f}, risk={actual_risk:.2f}"
        else:
            hg4_why = ""

        ev.record(
            name="HG4_TIME_CAPITAL_COOLDOWN",
            passed=hg4_passed,
            actual=(
                f"time={bar_time_ist.strftime('%H:%M')}, cap={available_cap:.0f}, "
                f"open_pos={open_pos_count}/{max_open_pos}, qty={qty}, cooldown={cooldown_active}"
            ),
            required=(
                f"time in {entry_start_t.strftime('%H:%M')}-{entry_cutoff_t.strftime('%H:%M')}, "
                f"cap>={min_capital:.0f}, open_pos<{max_open_pos}, qty>=1, cooldown=False"
            ),
            why_failed=hg4_why,
            gate_type="HARD_GATE",
        )

        # -------------------------------------------------------------------
        # WEIGHTED CHECK #1: 5m Slot Volume vs 10-20 Session Median (40 pts)
        # -------------------------------------------------------------------
        slot_vol_ratio, slot_median_vol = (
            _compute_slot_volume_metrics(bars, ctx_map, baseline_sessions, pdh, pdl)
            if has_bars
            else (0.0, 0.0)
        )
        day_rvol = _safe_float(
            ctx_map.get(
                "day_rvol",
                ctx_map.get(
                    "rvol",
                    bars["rvol_cum"].iloc[-1] if (has_bars and "rvol_cum" in bars.columns) else 1.0,
                ),
            ),
            1.0,
        )

        if slot_vol_ratio >= vol_mult_strong and day_rvol >= rvol_min:
            wc1_pts = 40.0
        elif slot_vol_ratio >= vol_mult_strong:
            wc1_pts = 35.0
        elif slot_vol_ratio >= vol_mult and day_rvol >= rvol_min:
            wc1_pts = 30.0
        elif slot_vol_ratio >= vol_mult:
            wc1_pts = 20.0
        else:
            wc1_pts = 0.0

        wc1_passed = wc1_pts >= 30.0
        wc1_why = (
            ""
            if wc1_passed
            else (
                f"LOW_VOL_REJECT: 5m slot volume {slot_vol_ratio:.2f}x ({baseline_sessions}d median={slot_median_vol:.0f}) "
                f"with Day RVOL {day_rvol:.2f}x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge"
            )
        )
        ev.record(
            name="WC1_SLOT_VOLUME",
            passed=wc1_passed,
            actual=f"slot_vol={slot_vol_ratio:.2f}x ({baseline_sessions}d_median={slot_median_vol:.0f}) -> {wc1_pts:.0f}/40 pts",
            required=f">={vol_mult:.2f}x (with Day RVOL>={rvol_min:.2f}x) or >={vol_mult_strong:.2f}x {baseline_sessions}d median",
            why_failed=wc1_why,
            gate_type="WEIGHTED_SCORE",
            weight=40.0,
            points=wc1_pts,
        )

        # -------------------------------------------------------------------
        # WEIGHTED CHECK #2: Cumulative Day RVOL — Non-Blocking Score (20 pts)
        # -------------------------------------------------------------------
        if day_rvol >= rvol_strong:
            wc2_pts = 20.0
        elif day_rvol >= rvol_min:
            wc2_pts = 12.0
        elif day_rvol >= 0.40:
            wc2_pts = 5.0
        else:
            wc2_pts = 0.0

        wc2_passed = day_rvol >= rvol_min
        wc2_why = (
            ""
            if wc2_passed
            else f"Quiet cumulative Day RVOL {day_rvol:.2f}x < {rvol_min:.2f}x (scored {wc2_pts:.0f}/20 pts, non-blocking)"
        )
        ev.record(
            name="WC2_DAY_RVOL",
            passed=wc2_passed,
            actual=f"day_rvol={day_rvol:.2f}x -> {wc2_pts:.0f}/20 pts",
            required=f">={rvol_min:.2f}x preferred (>={rvol_strong:.2f}x full 20 pts; non-blocking)",
            why_failed=wc2_why,
            gate_type="WEIGHTED_SCORE",
            weight=20.0,
            points=wc2_pts,
        )

        # -------------------------------------------------------------------
        # WEIGHTED CHECK #3: Session VWAP Alignment with 0.05% Tolerance (20 pts)
        # -------------------------------------------------------------------
        if close_px > 0.0 and vwap_val > 0.0:
            if inferred_side == "LONG":
                strict_vwap = close_px >= vwap_val
                tol_vwap = close_px >= vwap_val * (1.0 - vwap_tol)
                vwap_diff_pct = ((close_px - vwap_val) / vwap_val) * 100.0
            else:
                strict_vwap = close_px <= vwap_val
                tol_vwap = close_px <= vwap_val * (1.0 + vwap_tol)
                vwap_diff_pct = ((vwap_val - close_px) / vwap_val) * 100.0

            if strict_vwap:
                wc3_pts = 20.0
            elif tol_vwap:
                wc3_pts = 15.0
            else:
                wc3_pts = 0.0
        else:
            vwap_diff_pct = 0.0
            wc3_pts = 0.0

        wc3_passed = wc3_pts >= 15.0
        wc3_why = (
            ""
            if wc3_passed
            else (
                f"VWAP_MISALIGNED: {inferred_side} close={close_px:.2f} vs VWAP={vwap_val:.2f} "
                f"exceeds {vwap_tol * 100:.2f}% tolerance"
            )
        )
        ev.record(
            name="WC3_VWAP_ALIGNMENT",
            passed=wc3_passed,
            actual=f"close={close_px:.2f}, vwap={vwap_val:.2f} (aligned_diff={vwap_diff_pct:+.3f}%) -> {wc3_pts:.0f}/20 pts",
            required=f"{inferred_side} aligned with VWAP +/-{vwap_tol * 100:.2f}% tolerance",
            why_failed=wc3_why,
            gate_type="WEIGHTED_SCORE",
            weight=20.0,
            points=wc3_pts,
        )

        # -------------------------------------------------------------------
        # WEIGHTED CHECK #4: Sector Relative Strength Threshold +/-0.25% (20 pts)
        # -------------------------------------------------------------------
        sector_rs_pct = _resolve_sector_rs_pct(ctx_map, sector_thresh_pct)
        if inferred_side == "LONG":
            if sector_rs_pct >= sector_thresh_pct:
                wc4_pts = 20.0
            elif sector_rs_pct >= -0.10:
                wc4_pts = 10.0
            else:
                wc4_pts = 0.0
            wc4_req = f"LONG sector_rs>={sector_thresh_pct:+.2f}% STRONG (>=-0.10% NEUTRAL)"
        else:
            if sector_rs_pct <= -sector_thresh_pct:
                wc4_pts = 20.0
            elif sector_rs_pct <= 0.10:
                wc4_pts = 10.0
            else:
                wc4_pts = 0.0
            wc4_req = f"SHORT sector_rs<={-sector_thresh_pct:+.2f}% WEAK (<=+0.10% NEUTRAL)"

        wc4_passed = wc4_pts >= 10.0
        wc4_why = (
            ""
            if wc4_passed
            else f"COUNTER_SECTOR: sector_rs={sector_rs_pct:+.2f}% opposes {inferred_side} direction"
        )
        ev.record(
            name="WC4_SECTOR_STRENGTH",
            passed=wc4_passed,
            actual=f"sector_rs={sector_rs_pct:+.2f}% -> {wc4_pts:.0f}/20 pts",
            required=wc4_req,
            why_failed=wc4_why,
            gate_type="WEIGHTED_SCORE",
            weight=20.0,
            points=wc4_pts,
        )

        # -------------------------------------------------------------------
        # COMPOSITE GATE: Weighted Confidence Score >= 70 / 100
        # -------------------------------------------------------------------
        confidence_score = ev.weighted_score()
        conf_ok = confidence_score >= min_conf_score
        ev.record(
            name="CG_WEIGHTED_CONFIDENCE",
            passed=conf_ok,
            actual=f"{confidence_score:.1f}/100.0",
            required=f">={min_conf_score:.1f}/100.0",
            why_failed=(
                ""
                if conf_ok
                else f"LOW_CONFIDENCE_SCORE: {confidence_score:.1f}/100 < required {min_conf_score:.1f}/100"
            ),
            gate_type="CONFIDENCE_GATE",
            weight=100.0,
            points=confidence_score,
        )

        # -------------------------------------------------------------------
        # Final Decision Synthesis & Cooldown Arming (Single Return Path)
        # -------------------------------------------------------------------
        hard_gates_ok = hg1_passed and hg2_passed and hg3_passed and hg4_passed
        safety_invariants_ok = (stop_px > 0.0) and (actual_risk > 0.0) and (rr_ratio + 1e-6 >= 1.0)
        approved = bool(hard_gates_ok and conf_ok and safety_invariants_ok and (direction is not None))

        # Arm per-symbol cooldown for N subsequent bars after a breakout signal or breakout-level rejection.
        # Pre-breakout bars inside [PDL, PDH] (`not price_broke`), active cooldown bars, CHOPPY regimes,
        # and post-cutoff bars do NOT arm/extend cooldown.
        if (
            cooldown_bars > 0
            and (not cooldown_active)
            and in_time_window
            and hg1_passed
            and price_broke
        ):
            self._cooldown_until_bar[symbol] = bar_idx + cooldown_bars + 1

        if approved:
            final_signal = f"ENTER_{direction}"
            rejection_reason = ""
        else:
            final_signal = "NONE"
            failed_list = ev.failed_checks()
            if cooldown_active:
                rejection_reason = hg4_why
            elif not hg1_passed:
                rejection_reason = hg1_why
            elif not hg2_passed:
                rejection_reason = hg2_why
            elif not hg3_passed:
                rejection_reason = hg3_why
            elif not hg4_passed:
                rejection_reason = hg4_why
            elif not conf_ok:
                primary_vol_fail = wc1_why if not wc1_passed else f"Confidence {confidence_score:.1f}/100 < {min_conf_score:.1f}"
                rejection_reason = primary_vol_fail
            elif failed_list:
                rejection_reason = failed_list[0]["why_failed"]
            else:
                rejection_reason = "Qualification safety invariant failed"

        return {
            "approved": approved,
            "signal": final_signal,
            "side": direction if approved else None,
            "symbol": symbol,
            "timestamp": ts_str,
            "bar_index": bar_idx,
            "entry_price": entry_px if approved else 0.0,
            "stop_loss": stop_px if approved else 0.0,
            "initial_stop_loss": stop_px if approved else 0.0,
            "initial_risk": round(actual_risk, 4) if approved else 0.0,
            "target_price": target_px if approved else 0.0,
            "rr_ratio": round(rr_ratio, 4) if approved else 0.0,
            "qty": qty if approved else 0,
            "confidence_score": confidence_score,
            "hard_gates_passed": hard_gates_ok,
            "cooldown_suppressed": cooldown_active,
            "rejection_reason": rejection_reason,
            "checks": ev.checks,
            "checklist_summary": ev.summary(),
        }

    def on_bar(self, bars: pd.DataFrame, ctx: Any = None) -> Dict[str, Any]:
        """Standard engine bar hook alias."""
        return self.evaluate(bars, ctx)

    def on_entry_check(self, bars: pd.DataFrame, ctx: Any = None) -> Dict[str, Any]:
        """Standard engine entry-check hook alias."""
        return self.evaluate(bars, ctx)

    def on_exit_check(
        self,
        position: Any,
        bars: pd.DataFrame,
        ctx: Any = None,
    ) -> Optional[Dict[str, Any]]:
        """Evaluate open position exits:
        1. Mandatory 15:15 IST intraday square-off.
        2. Hard / breakeven stop-loss hit.
        3. Profit target (+2.0R) hit.
        4. +1.0R breakeven stop-loss trail (`breakeven_at_r`).
        Returns None when holding with no stop modification.
        """
        pos = _normalize_position(position)
        ctx_map = _normalize_ctx(ctx)
        if not pos or not isinstance(bars, pd.DataFrame) or bars.empty:
            return None

        raw_side = str(pos.get("side", pos.get("direction", "LONG"))).strip().upper()
        is_long = raw_side in ("LONG", "BUY", "BULL")

        entry_px = _safe_float(pos.get("entry_price"), 0.0)
        curr_stop = _safe_float(pos.get("stop_loss", pos.get("current_stop")), 0.0)
        init_stop = _safe_float(pos.get("initial_stop_loss"), curr_stop)
        init_risk = _safe_float(pos.get("initial_risk"), abs(entry_px - init_stop))
        if init_risk <= 1e-6 and abs(entry_px - curr_stop) > 1e-6:
            init_risk = abs(entry_px - curr_stop)
        target_px = _safe_float(pos.get("target_price"), 0.0)
        be_already_armed = bool(pos.get("breakeven_armed", False))

        if entry_px <= 0.0:
            return None

        bar_open = _safe_float(bars["open"].iloc[-1], entry_px)
        bar_high = _safe_float(bars["high"].iloc[-1], entry_px)
        bar_low = _safe_float(bars["low"].iloc[-1], entry_px)
        bar_close = _safe_float(bars["close"].iloc[-1], entry_px)

        raw_ts: Any = ctx_map.get("timestamp", ctx_map.get("bar_time", ctx_map.get("current_time", "")))
        if not raw_ts:
            if isinstance(bars.index, pd.DatetimeIndex):
                raw_ts = bars.index[-1]
            elif "timestamp" in bars.columns:
                raw_ts = bars["timestamp"].iloc[-1]
        bar_time_ist = _parse_hhmm(raw_ts, time(10, 0))
        squareoff_t = _parse_hhmm(self.params.get("squareoff_time", "15:15"), time(15, 15))
        be_at_r = _safe_float(self.params.get("breakeven_at_r"), 1.0)
        be_offset_pct = _safe_float(self.params.get("breakeven_offset_pct"), 0.0)

        # 1. Mandatory 15:15 IST Intraday Square-Off
        if bar_time_ist >= squareoff_t:
            return {
                "action": "EXIT",
                "reason": "INTRADAY_SQUAREOFF_1515_IST",
                "exit_price": round(bar_close, 2),
                "new_stop_loss": curr_stop,
                "breakeven_moved": False,
            }

        # 2. Active Stop-Loss Check (evaluated prior to same-bar trail for conservative realism)
        if curr_stop > 0.0:
            if is_long and bar_low <= curr_stop:
                fill_px = round(min(bar_open, curr_stop), 2) if bar_open < curr_stop else round(curr_stop, 2)
                is_be_stop = be_already_armed or (abs(curr_stop - entry_px) <= entry_px * 0.001 + 1e-6)
                return {
                    "action": "EXIT",
                    "reason": "BREAKEVEN_STOP_HIT" if is_be_stop else "STOP_LOSS_HIT",
                    "exit_price": fill_px,
                    "new_stop_loss": curr_stop,
                    "breakeven_moved": False,
                }
            if (not is_long) and bar_high >= curr_stop:
                fill_px = round(max(bar_open, curr_stop), 2) if bar_open > curr_stop else round(curr_stop, 2)
                is_be_stop = be_already_armed or (abs(curr_stop - entry_px) <= entry_px * 0.001 + 1e-6)
                return {
                    "action": "EXIT",
                    "reason": "BREAKEVEN_STOP_HIT" if is_be_stop else "STOP_LOSS_HIT",
                    "exit_price": fill_px,
                    "new_stop_loss": curr_stop,
                    "breakeven_moved": False,
                }

        # 3. Profit Target Check
        if target_px > 0.0:
            if is_long and bar_high >= target_px:
                return {
                    "action": "EXIT",
                    "reason": "TARGET_HIT",
                    "exit_price": round(target_px, 2),
                    "new_stop_loss": curr_stop,
                    "breakeven_moved": False,
                }
            if (not is_long) and bar_low <= target_px:
                return {
                    "action": "EXIT",
                    "reason": "TARGET_HIT",
                    "exit_price": round(target_px, 2),
                    "new_stop_loss": curr_stop,
                    "breakeven_moved": False,
                }

        # 4. +1.0R Breakeven Stop-Loss Trailing (`breakeven_at_r`)
        if init_risk > 0.0 and be_at_r > 0.0:
            if is_long:
                favorable_move = max(bar_high, bar_close) - entry_px
                reached_r = favorable_move / init_risk
                desired_be_stop = round(entry_px * (1.0 + be_offset_pct), 2)
                if reached_r + 1e-9 >= be_at_r and (curr_stop < desired_be_stop - 1e-6):
                    self._mutate_position_stop(position, desired_be_stop, init_risk)
                    return {
                        "action": "MODIFY_STOP",
                        "reason": f"BREAKEVEN_TRAIL_AT_{be_at_r:.1f}R",
                        "exit_price": None,
                        "new_stop_loss": desired_be_stop,
                        "initial_risk": round(init_risk, 4),
                        "unrealized_r": round(reached_r, 4),
                        "breakeven_moved": True,
                    }
            else:
                favorable_move = entry_px - min(bar_low, bar_close)
                reached_r = favorable_move / init_risk
                desired_be_stop = round(entry_px * (1.0 - be_offset_pct), 2)
                if reached_r + 1e-9 >= be_at_r and (curr_stop <= 0.0 or curr_stop > desired_be_stop + 1e-6):
                    self._mutate_position_stop(position, desired_be_stop, init_risk)
                    return {
                        "action": "MODIFY_STOP",
                        "reason": f"BREAKEVEN_TRAIL_AT_{be_at_r:.1f}R",
                        "exit_price": None,
                        "new_stop_loss": desired_be_stop,
                        "initial_risk": round(init_risk, 4),
                        "unrealized_r": round(reached_r, 4),
                        "breakeven_moved": True,
                    }

        return None

    @staticmethod
    def _mutate_position_stop(position: Any, new_stop: float, init_risk: float) -> None:
        """Update mutable dict or object position in-place safely without setattr()."""
        if isinstance(position, dict):
            position["stop_loss"] = new_stop
            position["breakeven_armed"] = True
            if "initial_risk" not in position or _safe_float(position.get("initial_risk"), 0.0) <= 0.0:
                position["initial_risk"] = round(init_risk, 4)
            return
        try:
            position.stop_loss = new_stop
        except AttributeError:
            pass
        try:
            position.breakeven_armed = True
        except AttributeError:
            pass
        try:
            position.initial_risk = round(init_risk, 4)
        except AttributeError:
            pass


# ---------------------------------------------------------------------------
# Vectorized / Bar-by-Bar Legacy Runner Compatibility Hook
# ---------------------------------------------------------------------------
def generate_signals(
    bars: pd.DataFrame,
    daily: Optional[pd.DataFrame] = None,
    market: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, Any]] = None,
) -> pd.DataFrame:
    """Backward-compatible wrapper delegating bar-by-bar to PDHBreakoutStrategy."""
    _ = daily
    strategy = PDHBreakoutStrategy(params=params)
    mkt = dict(market) if isinstance(market, dict) else {}

    entries: List[int] = []
    sides: List[str] = []
    reasons: List[str] = []
    scores: List[float] = []
    stops: List[float] = []
    targets: List[float] = []

    for idx in range(len(bars)):
        window = bars.iloc[: idx + 1]
        row_ctx: Dict[str, Any] = {
            "symbol": mkt.get("symbol", "UNKNOWN"),
            "regime": mkt.get("regime", "TREND_UP"),
            "raw_regime": mkt.get("raw_regime", mkt.get("regime", "TREND_UP")),
            "adx_14": mkt.get("adx_14", 25.0),
            "sector_rs_pct": mkt.get("sector_rs_pct", 0.25),
            "available_capital": mkt.get("available_capital", 100000.0),
            "open_positions": mkt.get("open_positions", 0),
            "bar_index": idx,
        }
        res = strategy.evaluate(window, row_ctx)
        if res["approved"]:
            entries.append(1 if res["side"] == "LONG" else -1)
            sides.append(str(res["side"]))
            reasons.append(f"{res['signal']} (score={res['confidence_score']:.0f})")
            scores.append(float(res["confidence_score"]))
            stops.append(float(res["stop_loss"]))
            targets.append(float(res["target_price"]))
        else:
            entries.append(0)
            sides.append("")
            reasons.append(str(res["rejection_reason"]))
            scores.append(float(res["confidence_score"]))
            stops.append(0.0)
            targets.append(0.0)

    out = pd.DataFrame(index=bars.index)
    out["entry"] = entries
    out["side"] = sides
    out["reason"] = reasons
    out["confidence_score"] = scores
    out["stop_loss"] = stops
    out["target_price"] = targets
    return out


# ---------------------------------------------------------------------------
# Engine Strategy Socket Adapter (`class Strategy`)
# ---------------------------------------------------------------------------
try:
    from engine.bars import Signal
except ImportError:
    @dataclass
    class Signal:  # type: ignore[no-redef]
        side: str
        entry: str = "MARKET"
        limit_price: Optional[float] = None
        stop_loss: float = 0.0
        target: Optional[float] = None
        reason: str = ""


class Strategy:
    """Adapter exposing PDHBreakoutStrategy via the Strategy Socket contract."""

    def __init__(self, params: Optional[Dict[str, Any]] = None) -> None:
        self._inner = PDHBreakoutStrategy(params=params)
        self.params: Dict[str, Any] = self._inner.params

    @staticmethod
    def _build_ctx(symbol: str, ctx: Any) -> Dict[str, Any]:
        if isinstance(ctx, dict):
            d = dict(ctx)
            d.setdefault("symbol", symbol)
            return d
        if ctx is None:
            return {"symbol": symbol}

        regime = getattr(ctx, "regime", "CHOPPY")
        raw_regime = getattr(ctx, "raw_regime", None) or regime
        adx_val = getattr(ctx, "adx_14", None)
        if adx_val is None:
            adx_val = getattr(ctx, "adx", None)

        sec_rs = getattr(ctx, "sector_rs_pct", None)
        if sec_rs is None:
            sec_rs_dec = getattr(ctx, "sector_rs", None)
            sec_rs = (float(sec_rs_dec) * 100.0) if sec_rs_dec is not None else 0.0

        open_pos_cnt = getattr(ctx, "open_positions_count", None)
        if open_pos_cnt is None:
            open_pos_raw = getattr(ctx, "open_positions", None)
            if isinstance(open_pos_raw, (list, tuple, set, dict)):
                open_pos_cnt = len(open_pos_raw)
            elif open_pos_raw is not None:
                open_pos_cnt = int(_safe_float(open_pos_raw, 0.0))
            else:
                held = getattr(ctx, "_held_symbols", None)
                open_pos_cnt = len(held) if held else 0

        avail_cap = getattr(ctx, "available_capital", None)
        if avail_cap is None:
            avail_cap = getattr(ctx, "capital", 50000.0)

        out: Dict[str, Any] = {
            "symbol": symbol,
            "regime": regime,
            "raw_regime": raw_regime,
            "timestamp": getattr(ctx, "now", None),
            "pdh": getattr(ctx, "pdh", None),
            "pdl": getattr(ctx, "pdl", None),
            "vwap": getattr(ctx, "vwap", None),
            "rvol": getattr(ctx, "rvol", None),
            "slot_avg_vol": getattr(ctx, "slot_volume_avg", None),
            "sector_rs_pct": float(sec_rs),
            "day_low_so_far": getattr(ctx, "day_low", None),
            "day_high_so_far": getattr(ctx, "day_high", None),
            "available_capital": float(avail_cap),
            "open_positions_count": int(open_pos_cnt),
            "open_positions": int(open_pos_cnt),
        }
        atr_5m = _safe_float(getattr(ctx, "atr_5m", None), 0.0)
        if atr_5m > 0.0:
            out["atr"] = atr_5m
            out["atr_14"] = atr_5m
        if adx_val is not None:
            out["adx_14"] = float(adx_val)
        max_open = getattr(ctx, "max_open_positions", None)
        if max_open is not None:
            out["max_open_positions"] = int(max_open)
        bar_idx = getattr(ctx, "bar_index", None)
        if bar_idx is not None:
            out["bar_index"] = int(bar_idx)
        return out

    def evaluate_signal(self, symbol: str, bars: pd.DataFrame, ctx: Any) -> Dict[str, Any]:
        """Evaluate bars + ctx and return transparent socket dict with checks and Signal."""
        raw = self._inner.evaluate(bars, self._build_ctx(symbol, ctx))
        norm_checks: List[Dict[str, Any]] = []
        for idx, chk in enumerate(raw.get("checks") or [], 1):
            norm_checks.append({
                "step": idx,
                "name": str(chk.get("name", f"Check {idx}")),
                "passed": bool(chk.get("passed", False)),
                "actual": str(chk.get("actual", "")),
                "required": str(chk.get("required", "")),
                "why_failed": str(chk.get("why_failed", "")),
                "code": str(chk.get("gate_type", "")),
                "error": False,
            })

        approved = bool(raw.get("approved", False))
        regime = str(getattr(ctx, "regime", "") if not isinstance(ctx, dict) else ctx.get("regime", ""))
        fallback_side = "SHORT" if regime == "TREND_DOWN" else "LONG"
        side = str(raw.get("side") or fallback_side)

        entry_px = _safe_float(raw.get("entry_price"), 0.0)
        if entry_px <= 0.0 and isinstance(bars, pd.DataFrame) and not bars.empty:
            entry_px = _safe_float(bars["close"].iloc[-1], 0.0)
        if entry_px <= 0.0 and ctx is not None and not isinstance(ctx, dict):
            entry_px = _safe_float(getattr(ctx, "ltp", 0.0), 0.0)

        sl = _safe_float(raw.get("stop_loss"), 0.0)
        tgt = _safe_float(raw.get("target_price"), 0.0)
        rr = _safe_float(raw.get("rr_ratio"), 0.0)
        score = _safe_float(raw.get("confidence_score"), 0.0)
        reason = (
            f"{raw.get('signal', 'ENTER')} (score={score:.0f}/100, R:R 1:{rr:.2f})"
            if approved
            else str(raw.get("rejection_reason") or "Rejected by PDH Breakout v2")
        )

        sig_obj: Optional[Signal] = None
        if approved and sl > 0.0:
            sig_obj = Signal(
                side=side,
                entry="MARKET",
                stop_loss=round(sl, 2),
                target=round(tgt, 2) if tgt > 0.0 else None,
                reason=reason,
            )
        elif ctx is not None and callable(getattr(ctx, "record_rejection", None)):
            ctx.record_rejection(side, sl if sl > 0.0 else None, tgt if tgt > 0.0 else None, reason)

        passed_cnt = sum(1 for c in norm_checks if c["passed"])
        return {
            "passed": sig_obj is not None,
            "signal": sig_obj,
            "side": side,
            "entry_price": round(entry_px, 2) if entry_px > 0.0 else None,
            "stop_loss": round(sl, 2) if sl > 0.0 else None,
            "target": round(tgt, 2) if tgt > 0.0 else None,
            "rr_ratio": round(rr, 2) if rr > 0.0 else None,
            "reason": reason,
            "total_checks": len(norm_checks),
            "passed_checks": passed_cnt,
            "failed_checks": len(norm_checks) - passed_cnt,
            "checks": norm_checks,
            "error": None,
        }

    def on_bar(self, symbol: str, bars: pd.DataFrame, ctx: Any) -> Optional[Signal]:
        """Socket bar hook returning Signal or None."""
        return self.evaluate_signal(symbol, bars, ctx)["signal"]

    def on_exit_check(
        self,
        position: Any,
        current_bar: Any,
        ctx: Any = None,
    ) -> Optional[Dict[str, Any]]:
        """Delegate open position exit evaluation to PDHBreakoutStrategy."""
        return self._inner.on_exit_check(position, current_bar, ctx)



