"""Strategy plug: Failed ORH/ORL Mean-Reversion to VWAP (Strategy B for Choppy / Range sessions)."""
from __future__ import annotations

from datetime import time as dtime

from engine.bars import Signal, StrategyChecklistEvaluator

NAME = "vwap_fade"
TIMEFRAME = "5m"
LOOKBACK_BARS = 50
MARKET_TYPE = "NSE_INTRADAY_EQUITY"
REGIMES = ("CHOPPY",)
SIDES = ("LONG", "SHORT")
CHOPPY_TREATMENT = "Active in CHOPPY / MEAN_REVERSION_ONLY regimes: fades failed ORH/ORL breakouts back toward VWAP."
TRENDING_TREATMENT = "Blocks all mean-reversion fade trades during TREND_UP or TREND_DOWN."

PARAMS = {
    "or_start_hhmm": "09:15",
    "or_end_hhmm": "09:30",
    "min_stop_pct": 0.008,
    "max_stop_pct": 0.018,
    "min_rr": 1.5,
    "rvol_min": 0.8,
}

CHECKS_SCHEMA = [
    {"step": 1, "name": "Mean-Reversion Regime", "required": "ctx.regime == 'CHOPPY'",
     "code": "ctx.regime == 'CHOPPY'"},
    {"step": 2, "name": "Opening Range Ready", "required": "09:15-09:30 ORH/ORL built and time >= 09:30",
     "code": "len(or_bars) >= 1 and ctx.now.time() >= OR_END"},
    {"step": 3, "name": "Failed ORH/ORL Rejection", "required": "Wick outside ORH/ORL closing back inside toward VWAP",
     "code": "(high > or_high and close < or_high and close > vwap) or (low < or_low and close > or_low and close < vwap)"},
    {"step": 4, "name": "Stop Cost Floor & R:R", "required": "0.8% <= stop <= 1.8%, R:R >= 1.5, RVOL >= 0.8, fresh symbol",
     "code": "0.008 <= stop_pct <= 0.018 and rr >= 1.5 and ctx.rvol >= rvol_min"},
]

MIN_CONDITION_TEXT = (
    "VWAP Fade requires 4/4 checks: (1) CHOPPY / MEAN_REVERSION_ONLY regime, "
    "(2) 09:15-09:30 OR complete, (3) Failed ORH/ORL wick rejecting back toward VWAP, "
    "(4) Stop width 0.8%-1.8% (cost-safe floor), R:R >= 1.5, RVOL >= 0.8x, fresh symbol."
)


def _hhmm_to_time(val: str) -> dtime:
    hh, mm = str(val).strip().split(":")
    return dtime(int(hh), int(mm))


def _extract_or_levels(bars, ctx, start_s: str, end_s: str) -> tuple[bool, float, float]:
    last = bars.iloc[-1]
    high, low = float(last["high"]), float(last["low"])
    today_dt = ctx.now.date()
    today_bars = bars[bars.index.date == today_dt] if hasattr(bars.index, "date") else bars.tail(1)
    or_s, or_e = _hhmm_to_time(start_s), _hhmm_to_time(end_s)
    or_bars = (
        today_bars[(today_bars.index.time >= or_s) & (today_bars.index.time < or_e)]
        if hasattr(today_bars.index, "time") else today_bars.head(3)
    )
    ready = len(or_bars) >= 1 and ctx.now.time() >= or_e
    or_high = float(or_bars["high"].max()) if len(or_bars) > 0 else float(ctx.day_high or high)
    or_low = float(or_bars["low"].min()) if len(or_bars) > 0 else float(ctx.day_low or low)
    return ready, or_high, or_low


def _detect_fade_setup(close: float, high: float, low: float, vwap: float, or_high: float, or_low: float, p: dict):
    if high > or_high and close < or_high and close > vwap:
        stop = max(high * 1.0005, close * (1.0 + p["min_stop_pct"]))
        return "SHORT", stop, vwap, True, ""
    if low < or_low and close > or_low and close < vwap:
        stop = min(low * 0.9995, close * (1.0 - p["min_stop_pct"]))
        return "LONG", stop, vwap, True, ""
    side = "SHORT" if close >= vwap else "LONG"
    stop = close * (1.0 + p["min_stop_pct"]) if side == "SHORT" else close * (1.0 - p["min_stop_pct"])
    target = close - p["min_rr"] * abs(close - stop) if side == "SHORT" else close + p["min_rr"] * abs(close - stop)
    return side, stop, target, False, f"No failed ORH ({or_high:.2f}) / ORL ({or_low:.2f}) wick toward VWAP ({vwap:.2f})."


class Strategy:
    def __init__(self, params: dict | None = None):
        self.params = dict(PARAMS)
        if params:
            self.params.update(params)

    def evaluate_signal(self, symbol: str, bars, ctx) -> dict:
        p = self.params
        ev = StrategyChecklistEvaluator(NAME)

        mode_ok = ctx.regime == "CHOPPY"
        if getattr(ctx, "validation_unlocked", False) and getattr(ctx, "allowed_mode", ""):
            mode_ok = mode_ok and ctx.allowed_mode == "MEAN_REVERSION_ONLY"
        ev.add_rule(
            1, "Mean-Reversion Regime", mode_ok,
            f"regime={ctx.regime}, mode={getattr(ctx, 'allowed_mode', '') or 'N/A'}",
            "CHOPPY (MEAN_REVERSION_ONLY)",
            "" if mode_ok else f"Regime '{ctx.regime}' is not eligible for VWAP fade.",
        )

        if bars is None or len(bars) == 0:
            ev.add_rule(2, "Opening Range Ready", False, "0 bars", ">= 1 bar", "No 5m bars available")
            ctx.record_rejection("SHORT", 0.0, 0.0, "No 5m bars available")
            return ev.result(side="SHORT", entry_price=ctx.ltp or 0.0, stop_loss=None, target=None, reason="No 5m bars available")

        last = bars.iloc[-1]
        close, high, low = float(last["close"]), float(last["high"]), float(last["low"])
        vwap = float(ctx.vwap or close)
        or_ready, or_high, or_low = _extract_or_levels(bars, ctx, p["or_start_hhmm"], p["or_end_hhmm"])
        ev.add_rule(
            2, "Opening Range Ready", or_ready,
            f"OR {or_low:.2f}-{or_high:.2f}", f"Complete >= {p['or_end_hhmm']}",
            "" if or_ready else "Opening range is not complete yet.",
        )

        side, stop, target, rej_ok, rej_why = _detect_fade_setup(close, high, low, vwap, or_high, or_low, p)
        ev.add_rule(
            3, "Failed ORH/ORL Rejection", rej_ok,
            f"H={high:.2f} L={low:.2f} C={close:.2f} VWAP={vwap:.2f}",
            f"ORH {or_high:.2f} / ORL {or_low:.2f} fade",
            rej_why,
        )

        r_pts = abs(close - stop)
        stop_pct = (r_pts / close) if close > 0 else 1.0
        rr = (abs(target - close) / r_pts) if r_pts > 0 else 0.0
        fresh_ok = not (ctx.traded_today or ctx.has_position(symbol))
        rvol_ok = ctx.rvol >= p["rvol_min"]
        cost_ok = (p["min_stop_pct"] <= stop_pct <= p["max_stop_pct"]) and rr >= p["min_rr"] and rvol_ok and fresh_ok
        whys = []
        if not fresh_ok:
            whys.append("Symbol already traded or held")
        if stop_pct < p["min_stop_pct"] or stop_pct > p["max_stop_pct"]:
            whys.append(f"Stop {stop_pct*100:.2f}% outside {p['min_stop_pct']*100:.1f}%-{p['max_stop_pct']*100:.1f}%")
        if rr < p["min_rr"]:
            whys.append(f"R:R 1:{rr:.2f} < 1:{p['min_rr']:.1f}")
        if not rvol_ok:
            whys.append(f"RVOL {ctx.rvol:.2f}x < {p['rvol_min']:.1f}x")
        ev.add_rule(
            4, "Stop Cost Floor & R:R", cost_ok,
            f"Stop={stop_pct*100:.2f}%, R:R=1:{rr:.2f}, RVOL={ctx.rvol:.2f}x",
            f"Stop 0.8%-1.8%, R:R>={p['min_rr']:.1f}, RVOL>={p['rvol_min']:.1f}x",
            "; ".join(whys),
        )

        all_ok = all(c["passed"] for c in ev.checks)
        reason_txt = (
            f"{side} VWAP fade: OR {or_low:.2f}-{or_high:.2f}, target VWAP {target:.2f}, R:R 1:{rr:.2f}"
            if all_ok else " | ".join(c["why_failed"] for c in ev.checks if not c["passed"] and c["why_failed"])
        )
        res = ev.result(side=side, entry_price=close, stop_loss=stop, target=target, reason=reason_txt)
        if not res["passed"]:
            ctx.record_rejection(side, stop, target, reason_txt)
        return res

    def on_bar(self, symbol: str, bars, ctx) -> Signal | None:
        if ctx.regime != "CHOPPY":
            return None
        return self.evaluate_signal(symbol, bars, ctx)["signal"]

    def on_exit_check(self, position, bars, ctx):
        return None
