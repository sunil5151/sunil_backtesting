"""Pure helpers for multi-day dry-run date resolution, per-day levels, and aggregation."""
from datetime import date, datetime, timedelta
import math

import pandas as pd

from core.indicator_adapter import get_indicators

MAX_DRYRUN_RANGE_DAYS = 31


def parse_iso_date(value) -> date | None:
    """Parse an ISO YYYY-MM-DD date string or date object into a `date`, or None."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    text = str(value or "").strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def resolve_date_range(start_date_req, end_date_req, target_day_req) -> tuple[date | None, date | None]:
    """Normalize optional start/end/single date requests into an ordered `(start, end)` pair."""
    d_start = parse_iso_date(start_date_req)
    d_end = parse_iso_date(end_date_req)
    d_single = parse_iso_date(target_day_req)

    if d_start is not None and d_end is not None:
        return (d_start, d_end) if d_start <= d_end else (d_end, d_start)
    only = d_start or d_end or d_single
    if only is not None:
        return only, only
    return None, None


def resolve_target_days(
    nifty_5m,
    cfg,
    store,
    req_start: date | None,
    req_end: date | None,
    now: datetime,
    pick_latest_fn,
) -> list[date]:
    """Select sorted trading dates to replay from available NIFTY 5m bars."""
    if req_start is None and req_end is None:
        picked = pick_latest_fn(nifty_5m, cfg, now)
        return [picked] if picked is not None else []

    if req_start == req_end:
        req_day = req_end
        avail_days = sorted({d for d in nifty_5m.index.date if d <= req_day})
        if req_day in avail_days:
            return [req_day]
        if avail_days:
            nearest = avail_days[-1]
            store.add_activity(
                f"Dry run requested {req_day.isoformat()} had no bars (holiday/weekend); "
                f"using nearest prior trading day {nearest.isoformat()}.",
                "warn",
            )
            return [nearest]
        return []

    range_days = sorted({d for d in nifty_5m.index.date if req_start <= d <= req_end})
    if not range_days:
        store.add_activity(
            f"Dry run range {req_start.isoformat()}..{req_end.isoformat()} had no trading days with NIFTY 5m bars.",
            "warn",
        )
    return range_days


def resolve_nifty_pdc_for_day(nifty_daily, nifty_5m, target_day: date) -> float | None:
    """Return strictly prior trading day close (`date < target_day`) from daily or 5m NIFTY bars."""
    if nifty_daily is not None and len(nifty_daily) > 0:
        dates = nifty_daily.index.date if hasattr(nifty_daily.index, "date") else nifty_daily.index
        prev_nd = nifty_daily[[d < target_day for d in dates]]
        if len(prev_nd) > 0:
            return float(prev_nd["close"].iloc[-1])

    if nifty_5m is not None and len(nifty_5m) > 0:
        prior_n = nifty_5m[nifty_5m.index.date < target_day]
        if len(prior_n) > 0:
            return float(prior_n["close"].iloc[-1])
    return None


def build_day_levels(
    kept_map: dict,
    stock_bars: dict,
    target_day: date,
    today_dt: date,
    atr_period: int = 14,
) -> dict:
    """Build strict no-lookahead PDH/PDL/PDC/ATR levels for `target_day` from bars < target_day."""
    ind = get_indicators()
    day_levels = {}
    for sym, row in kept_map.items():
        r = dict(row)
        df = stock_bars.get(sym)
        if target_day != today_dt and df is not None and len(df) > 0:
            prior = df[df.index.date < target_day]
            if len(prior) > 0:
                prev_d = prior.index[-1].date()
                prev_day_bars = prior[prior.index.date == prev_d]
                r["pdh"] = round(float(prev_day_bars["high"].max()), 2)
                r["pdl"] = round(float(prev_day_bars["low"].min()), 2)
                pdc_val = float(prev_day_bars["close"].iloc[-1])
                r["pdc"] = round(pdc_val, 2)

                daily = prior.groupby(prior.index.date).agg(
                    {"high": "max", "low": "min", "close": "last"}
                )
                if len(daily) >= atr_period + 1:
                    atr_s = ind.atr(daily["high"], daily["low"], daily["close"], atr_period)
                    atr_val = float(atr_s.iloc[-1])
                    if not math.isnan(atr_val) and not math.isinf(atr_val) and atr_val > 0:
                        r["atr"] = round(atr_val, 2)
                        if pdc_val > 0:
                            r["atr_pct"] = round(atr_val / pdc_val * 100.0, 2)
        day_levels[sym] = r
    return day_levels


def reset_strategy_day_state(strategy) -> None:
    """Clear per-day cooldown/tracker state on active strategy and any inner wrapped instance."""
    if strategy is None:
        return
    for target in (strategy, getattr(strategy, "_inner", None)):
        if target is None:
            continue
        for method_name in ("reset_cooldowns", "reset_cooldown", "reset_day", "reset"):
            fn = getattr(target, method_name, None)
            if callable(fn):
                fn()
                break


def build_per_day_row(ds: dict) -> dict:
    """Extract a compact per-day performance row from a single-day dry-run summary."""
    rc = ds.get("report_card") or {}
    td = ds.get("today") or {}
    mr = ds.get("macro_report") or {}
    would_cnt = int(ds.get("would_trade") or 0)
    rej_cnt = int(ds.get("rejected") or 0)
    return {
        "day": ds["day"],
        "bars": int(ds.get("bars") or 0),
        "signals": int(rc.get("signals_generated", would_cnt + rej_cnt)),
        "would_trade": would_cnt,
        "rejected": rej_cnt,
        "trades": int(rc.get("trades_executed", td.get("trades_taken") or 0)),
        "wins": int(rc.get("wins") or 0),
        "losses": int(rc.get("losses") or 0),
        "win_rate_pct": float(rc.get("win_rate_pct") or 0.0),
        "net_pnl": float(td.get("net_pnl", rc.get("net_pnl") or 0.0)),
        "net_r": float(td.get("net_r", rc.get("net_r") or 0.0)),
        "costs": float(td.get("costs", rc.get("costs") or 0.0)),
        "loss_limit_hit": bool(td.get("loss_limit_hit", False)),
        "macro_md": str(mr.get("md_file") or ""),
        "macro_pdf": str(mr.get("pdf_file") or ""),
    }


def aggregate_multiday_summary(
    cfg,
    day_summaries: list[dict],
    all_signals: list[dict],
    all_open_positions: list[dict],
    all_closed_trades: list[dict],
    all_timeline: list[dict],
    stock_count: int,
    strat_meta: dict,
    start_hhmm: str,
    end_hhmm: str,
    compute_check_breakdown_fn,
) -> dict:
    """Aggregate one or more per-day summaries into a unified UI/report summary payload."""
    if not day_summaries:
        return {}

    if len(day_summaries) == 1:
        ds = dict(day_summaries[0])
        day_str = ds["day"]
        rc = dict(ds.get("report_card") or {})
        rc.update({"days_count": 1, "start_date": day_str, "end_date": day_str})
        ds["report_card"] = rc
        ds["start_date"] = day_str
        ds["end_date"] = day_str
        ds["days"] = [day_str]
        ds["days_count"] = 1
        ds["per_day"] = [build_per_day_row(ds)]
        return ds

    days_list = [ds["day"] for ds in day_summaries]
    first_day, last_day = days_list[0], days_list[-1]
    range_label = f"{first_day} → {last_day}"
    n_days = len(day_summaries)

    realized_pnl = round(sum(float((ds.get("today") or {}).get("realized_pnl") or 0.0) for ds in day_summaries), 2)
    open_mtm = round(sum(float((ds.get("today") or {}).get("open_mtm") or 0.0) for ds in day_summaries), 2)
    costs = round(sum(float((ds.get("today") or {}).get("costs") or 0.0) for ds in day_summaries), 2)
    net_pnl = round(sum(float((ds.get("today") or {}).get("net_pnl") or 0.0) for ds in day_summaries), 2)
    trades_taken = sum(int((ds.get("today") or {}).get("trades_taken") or 0) for ds in day_summaries)
    open_count = sum(int((ds.get("today") or {}).get("open_count") or 0) for ds in day_summaries)
    closed_count = sum(int((ds.get("today") or {}).get("closed_count") or 0) for ds in day_summaries)

    max_trades = int(cfg.max_trades_per_day) * n_days
    trades_left = max(0, max_trades - trades_taken)
    risk_unit = max(1.0, float(cfg.risk_per_trade_rs))
    net_r = round(net_pnl / risk_unit, 2)
    loss_limit = float(cfg.daily_loss_limit_rs)
    loss_limit_hit = any(bool((ds.get("today") or {}).get("loss_limit_hit")) for ds in day_summaries)
    loss_remaining = round(max(0.0, loss_limit + net_pnl), 2)

    agg_today = {
        "day": range_label,
        "trades_taken": trades_taken,
        "max_trades": max_trades,
        "trades_left": trades_left,
        "open_count": open_count,
        "closed_count": closed_count,
        "realized_pnl": realized_pnl,
        "open_mtm": open_mtm,
        "costs": costs,
        "net_pnl": net_pnl,
        "net_r": net_r,
        "loss_limit_rs": loss_limit,
        "loss_limit_hit": loss_limit_hit,
        "loss_remaining_rs": loss_remaining,
    }

    all_trades = list(reversed(all_closed_trades)) + list(all_open_positions)
    wins = sum(1 for t in all_closed_trades if float(t.get("net_pnl") or 0.0) > 0)
    losses = sum(1 for t in all_closed_trades if float(t.get("net_pnl") or 0.0) <= 0)
    rr_vals = [float(t["rr_ratio"]) for t in all_trades if t.get("rr_ratio")]
    avg_rr = round(sum(rr_vals) / len(rr_vals), 2) if rr_vals else None

    bars_total = sum(int(ds.get("bars") or 0) for ds in day_summaries)
    total_day_bars = sum(int(ds.get("total_day_bars") or 0) for ds in day_summaries)
    would_total = sum(int(ds.get("would_trade") or 0) for ds in day_summaries)
    rej_total = sum(int(ds.get("rejected") or 0) for ds in day_summaries)

    day_pnls = [float((ds.get("today") or {}).get("net_pnl") or 0.0) for ds in day_summaries]
    last_rc = day_summaries[-1].get("report_card") or {}
    last_ds = day_summaries[-1]

    report_card = {
        "strategy_name": strat_meta.get("name"),
        "day": range_label,
        "start_date": first_day,
        "end_date": last_day,
        "days_count": n_days,
        "start_time": start_hhmm,
        "end_time": end_hhmm,
        "universe_total": int(last_rc.get("universe_total") or 0),
        "prefilter_kept": int(last_rc.get("prefilter_kept") or 0),
        "bars_replayed": bars_total,
        "signals_generated": len(all_signals),
        "signals_passed": would_total,
        "signals_rejected": rej_total,
        "trades_executed": len(all_trades),
        "open_trades": len(all_open_positions),
        "closed_trades": len(all_closed_trades),
        "wins": wins,
        "losses": losses,
        "win_rate_pct": round(wins / len(all_closed_trades) * 100.0, 1) if all_closed_trades else 0.0,
        "realized_pnl": realized_pnl,
        "open_mtm": open_mtm,
        "costs": costs,
        "net_pnl": net_pnl,
        "net_r": net_r,
        "avg_rr_ratio": avg_rr,
        "trading_days_profitable": sum(1 for p in day_pnls if p > 0),
        "trading_days_loss": sum(1 for p in day_pnls if p < 0),
        "trading_days_flat": sum(1 for p in day_pnls if p == 0),
    }

    return {
        "day": range_label,
        "start_date": first_day,
        "end_date": last_day,
        "days": days_list,
        "days_count": n_days,
        "start_time": start_hhmm,
        "end_time": end_hhmm,
        "strategy": strat_meta.get("name"),
        "bars": bars_total,
        "total_day_bars": total_day_bars,
        "stocks": stock_count,
        "would_trade": would_total,
        "rejected": rej_total,
        "s3_key": last_ds.get("s3_key", ""),
        "s3_status": last_ds.get("s3_status", ""),
        "open_positions": all_open_positions,
        "closed_trades": list(reversed(all_closed_trades)),
        "today": agg_today,
        "check_breakdown": compute_check_breakdown_fn(all_signals),
        "timeline": all_timeline,
        "per_day": [build_per_day_row(ds) for ds in day_summaries],
        "macro_reports": [ds.get("macro_report") for ds in day_summaries if ds.get("macro_report")],
        "macro_report": last_ds.get("macro_report"),
        "report_card": report_card,
    }
