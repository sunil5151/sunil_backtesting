"""On-demand dry run of any selected (or last completed) session with full trade simulation.

Fetches the target session's 5m bars on demand, replays bars through the exact same pure
functions (regime -> sector -> scanner -> strategy -> sizing -> exits), opens & closes simulated
paper positions, calculates Risk-to-Reward (R:R), Net P&L, Trade Journey analysis, and
Check-by-Check breakdown, sends zero broker orders, and discards all 5m bars when done.
"""
from datetime import date, datetime, time as dtime, timedelta
import gc
import time

import pandas as pd

from core.data_router import fetch_backtest_data

from engine.bars import (
    Context,
    compute_rr_metrics,
    compute_session_bar_index,
    evaluate_strategy_bar,
    prepare_bar_metrics,
)
from engine.config import parse_hhmm
from engine.dryrun_range import (
    MAX_DRYRUN_RANGE_DAYS,
    aggregate_multiday_summary,
    build_day_levels,
    reset_strategy_day_state,
    resolve_date_range,
    resolve_nifty_pdc_for_day,
    resolve_target_days,
)
from engine.exits import evaluate_position_exit
from engine.levels import kept_by_symbol, load_or_build_levels
from engine.oa import IST
from engine.portfolio import (
    check_entry_gates,
    compute_position_mtm,
    compute_position_size,
    estimate_round_trip_cost,
    summarize_today,
)
from engine.regime import compute_breadth, evaluate_regime
from engine.s3_archive import (
    build_scan_document,
    compute_check_breakdown,
    finalize_signal_checks,
    flush_day_index,
    make_scan_names,
    make_signal_ids,
    save_activity_s3,
    save_scan_doc,
    strategy_meta_dict,
    summarize_signal_checks,
)
from engine.macro_report import generate_and_save_macro_report
from engine.scanner import scan_candidates
from engine.sector import rank_sectors


def _norm_ist(df):
    if df is None or not hasattr(df, "columns") or len(df) == 0:
        return None
    out = df[["open", "high", "low", "close", "volume"]].copy()
    if out.index.tz is None:
        out.index = out.index.tz_localize(IST)
    else:
        out.index = out.index.tz_convert(IST)
    return out


def _pick_target_day(nifty_df, cfg, now):
    """Pick today if session is finished (after square_off), else the latest completed prior day."""
    today = now.date()
    counts = {}
    for d in nifty_df.index.date:
        counts[d] = counts.get(d, 0) + 1
    full_days = sorted(d for d, n in counts.items() if n >= 15)
    if not full_days:
        return None
    if today in full_days and now.time() >= cfg.square_off:
        return today
    prior = [d for d in full_days if d < today]
    return prior[-1] if prior else full_days[-1]


def get_dryrun_options(cfg, store) -> dict:
    """Return recent selectable weekdays and archived days for the Dry Run Date/Time picker."""
    now = datetime.now(IST)
    today = now.date()
    days = []
    seen = set()
    # Include days already archived locally
    arch_dir = cfg.root / "data" / "scan_archive"
    if arch_dir.exists():
        for p in sorted(arch_dir.iterdir(), reverse=True):
            if p.is_dir() and len(p.name) == 10:
                seen.add(p.name)
                days.append(p.name)
    # Include last 15 weekdays up to today (skipping today if before square_off)
    cur = today if now.time() >= cfg.square_off else (today - timedelta(days=1))
    added = 0
    while added < 15:
        if cur.weekday() < 5:
            ds = cur.isoformat()
            if ds not in seen:
                seen.add(ds)
                days.append(ds)
            added += 1
        cur -= timedelta(days=1)
    days = sorted(set(days), reverse=True)
    default_day = days[0] if days else today.isoformat()
    return {
        "days": days,
        "default_day": default_day,
        "default_start_date": default_day,
        "default_end_date": default_day,
        "max_range_days": MAX_DRYRUN_RANGE_DAYS,
        "default_start_time": f"{cfg.market_open:%H:%M}",
        "default_end_time": f"{cfg.market_close:%H:%M}",
        "preset_times": ["09:15", "09:30", "10:00", "10:30", "11:00", "12:00", "13:00", "14:00"],
    }


def _build_trade_analysis(pos: dict, exit_price: float | None, exit_time: str | None, exit_reason: str | None, net_pnl: float, r_mult: float, costs: float) -> dict:
    """Plain-language post-trade report: What happened vs What should have happened."""
    side = pos["side"]
    entry = float(pos["entry_price"])
    init_stop = float(pos["initial_stop"])
    target = float(pos["target"]) if pos.get("target") is not None else None
    rr = pos.get("rr_ratio")
    rr_txt = f"1:{rr:.2f}" if rr else "N/A"
    risk_rs = pos.get("risk_rs")
    reward_rs = pos.get("reward_rs")
    max_fav_r = float(pos.get("max_favorable_r") or 0.0)
    max_adv_r = float(pos.get("max_adverse_r") or 0.0)
    be_txt = f"Yes (moved SL to ₹{entry:.2f} at {pos.get('breakeven_time')})" if pos.get("breakeven_moved") else "No (never reached +1.0R)"

    sig_summary = (
        f"{pos['bar_time']} {side} {pos['symbol']} x{pos['qty']} @ ₹{entry:.2f} | "
        f"SL ₹{init_stop:.2f} | Target {('₹' + format(target, '.2f')) if target else '–'} | "
        f"R:R {rr_txt} (Risk ₹{risk_rs or 0:.0f} → Reward ₹{reward_rs or 0:.0f})"
    )

    if exit_reason:
        what_happened = (
            f"Peak profit reached +{max_fav_r:.2f}R (₹{pos.get('best_price', entry):.2f}); "
            f"worst drawdown was {max_adv_r:.2f}R (₹{pos.get('worst_price', entry):.2f}). "
            f"+1R Breakeven triggered: {be_txt}. "
            f"Closed via {exit_reason} at {exit_time} @ ₹{exit_price:.2f} → "
            f"Net P&L ₹{net_pnl:+.2f} ({r_mult:+.2f}R) after ₹{costs:.2f} brokerage/STT/GST."
        )
        if exit_reason == "TARGET":
            should_have = f"Strategy plan worked as designed: captured full target {rr_txt} (+₹{net_pnl:.2f} net)."
        elif exit_reason == "BREAKEVEN":
            should_have = (
                f"Trade reached +{max_fav_r:.2f}R so +1R breakeven lock protected capital, "
                f"then pulled back to entry (small cost loss ₹{abs(net_pnl):.2f} instead of -1R)."
            )
        elif exit_reason == "STOP":
            should_have = (
                f"Setup failed and hit initial stop-loss at ₹{init_stop:.2f} (peak was +{max_fav_r:.2f}R). "
                f"Stop capped loss at ₹{abs(net_pnl):.2f}."
            )
        else:
            should_have = (
                f"Neither stop nor target hit before {exit_time}; closed at ₹{exit_price:.2f} "
                f"(Net ₹{net_pnl:+.2f}, {r_mult:+.2f}R)."
            )
    else:
        what_happened = (
            f"Still OPEN at end of window. Peak +{max_fav_r:.2f}R, drawdown {max_adv_r:.2f}R, "
            f"Breakeven: {be_txt}."
        )
        should_have = "Extend end time to 15:15 to observe full exit/square-off outcome."

    return {
        "signal_summary": sig_summary,
        "what_happened": what_happened,
        "what_should_have_happened": should_have,
        "max_favorable_r": round(max_fav_r, 2),
        "max_adverse_r": round(max_adv_r, 2),
        "breakeven_triggered": bool(pos.get("breakeven_moved")),
        "breakeven_time": pos.get("breakeven_time"),
    }


def _update_position_extremes(
    pos: dict,
    b_high: float,
    b_low: float,
    b_close: float,
    entry: float,
    r_per_share: float,
) -> list[float]:
    """Update MFE/MAE price and R-multiple extremes on `pos` and return intrabar probe order."""
    if pos["side"] == "LONG":
        pos["best_price"] = max(float(pos.get("best_price") or entry), b_high)
        pos["worst_price"] = min(float(pos.get("worst_price") or entry), b_low)
        fav_r = (pos["best_price"] - entry) / r_per_share if r_per_share > 0 else 0.0
        adv_r = (pos["worst_price"] - entry) / r_per_share if r_per_share > 0 else 0.0
        probes = [b_low, b_high, b_close]
    else:
        pos["best_price"] = min(float(pos.get("best_price") or entry), b_low)
        pos["worst_price"] = max(float(pos.get("worst_price") or entry), b_high)
        fav_r = (entry - pos["best_price"]) / r_per_share if r_per_share > 0 else 0.0
        adv_r = (entry - pos["worst_price"]) / r_per_share if r_per_share > 0 else 0.0
        probes = [b_high, b_low, b_close]
    pos["max_favorable_r"] = round(max(float(pos.get("max_favorable_r") or 0.0), fav_r), 2)
    pos["max_adverse_r"] = round(min(float(pos.get("max_adverse_r") or 0.0), adv_r), 2)
    return probes


def _probe_position_exit(
    pos: dict,
    probes: list[float],
    b_open: float,
    b_close: float,
    open_ts,
    boundary,
    b_hhmm: str,
    cfg,
    be_at_r: float,
    target_day_str: str,
    store,
) -> tuple[bool, str | None, float]:
    """Probe intrabar prices through `evaluate_position_exit` and resolve exit trigger & fill price."""
    side = pos["side"]
    prev_time = open_ts.time()
    for probe_idx, probe_px in enumerate(probes):
        check_t = boundary.time() if probe_idx == 2 else prev_time
        ev = evaluate_position_exit(
            pos, probe_px, check_t, cfg.square_off,
            breakeven_at_r=be_at_r, tick_age_s=0.0, stale_seconds=cfg.stale_seconds,
        )
        if ev["breakeven_triggered"]:
            pos["stop_loss"] = ev["new_stop"]
            pos["breakeven_moved"] = True
            pos["breakeven_time"] = b_hhmm
            store.add_activity(
                f"[Dry run {target_day_str}] {b_hhmm} {pos['symbol']} reached +{be_at_r:.1f}R: "
                f"stop moved to breakeven ₹{ev['new_stop']:.2f}.",
                "good",
            )
        if ev["new_watermark"] is not None:
            pos["watermark"] = ev["new_watermark"]
        if ev["exit_reason"]:
            exit_reason = ev["exit_reason"]
            if exit_reason == "TARGET" and pos.get("target") is not None:
                exit_price = float(pos["target"])
            elif exit_reason in ("STOP", "BREAKEVEN"):
                stop_lvl = float(pos["stop_loss"])
                if (side == "LONG" and b_open < stop_lvl) or (side == "SHORT" and b_open > stop_lvl):
                    exit_price = b_open
                else:
                    exit_price = stop_lvl
            else:
                exit_price = b_close
            return True, exit_reason, exit_price
    return False, None, b_close


def _close_simulated_position(
    pos: dict,
    exit_price: float,
    exit_reason: str,
    b_hhmm: str,
    r_per_share: float,
    cfg,
    target_day_str: str,
    store,
) -> dict:
    """Finalize P&L, costs, and trade journey analysis for a closed dry-run position."""
    side = pos["side"]
    entry = float(pos["entry_price"])
    sign = 1.0 if side == "LONG" else -1.0
    qty = int(pos["qty"])
    gross_pnl = round(sign * (exit_price - entry) * qty, 2)
    costs = estimate_round_trip_cost(
        entry, exit_price, qty,
        product=cfg.product, exchange=cfg.exchange, gst_rate=cfg.gst_rate,
    )
    net_pnl = round(gross_pnl - costs, 2)
    r_mult = round(sign * (exit_price - entry) / r_per_share, 2) if r_per_share > 0 else 0.0
    closed = {
        **pos,
        "ltp": round(exit_price, 2),
        "exit_price": round(exit_price, 2),
        "exit_time": b_hhmm,
        "exit_reason": exit_reason,
        "gross_pnl": gross_pnl,
        "costs": costs,
        "net_pnl": net_pnl,
        "r_multiple": r_mult,
        "stale_flag": False,
        "status": "CLOSED",
    }
    closed["analysis"] = _build_trade_analysis(pos, exit_price, b_hhmm, exit_reason, net_pnl, r_mult, costs)
    lvl = "good" if net_pnl > 0 else ("warn" if exit_reason == "BREAKEVEN" else "bad")
    store.add_activity(
        f"[Dry run {target_day_str}] {b_hhmm} CLOSED {side} {pos['symbol']} ({exit_reason}) "
        f"In ₹{entry:.2f} → Out ₹{exit_price:.2f} | Net ₹{net_pnl:+.2f} ({r_mult:+.2f}R)",
        lvl,
    )
    return closed


def _step_open_positions(
    sim_open: list,
    sim_closed: list,
    stock_bars: dict,
    open_ts,
    boundary,
    b_idx: int,
    cfg,
    be_at_r: float,
    target_day_str: str,
    store,
):
    """Advance all open dry-run positions across bar [open_ts, boundary] using engine.exits."""
    b_hhmm = boundary.strftime("%H:%M")
    still_open = []
    for pos in sim_open:
        if pos["entry_bar_idx"] >= b_idx:
            still_open.append(pos)
            continue
        df = stock_bars.get(pos["symbol"])
        if df is None:
            still_open.append(pos)
            continue
        bar_rows = df[df.index == open_ts]
        if len(bar_rows) == 0:
            still_open.append(pos)
            continue

        bar = bar_rows.iloc[0]
        b_open = float(bar["open"])
        b_high = float(bar["high"])
        b_low = float(bar["low"])
        b_close = float(bar["close"])
        entry = float(pos["entry_price"])
        r_per_share = abs(entry - float(pos["initial_stop"]))

        probes = _update_position_extremes(pos, b_high, b_low, b_close, entry, r_per_share)
        exited, exit_reason, exit_price = _probe_position_exit(
            pos, probes, b_open, b_close, open_ts, boundary, b_hhmm, cfg, be_at_r, target_day_str, store,
        )

        if exited:
            sim_closed.append(
                _close_simulated_position(pos, exit_price, exit_reason, b_hhmm, r_per_share, cfg, target_day_str, store)
            )
        else:
            pnl_now, r_now = compute_position_mtm(pos, b_close)
            pos["ltp"] = round(b_close, 2)
            pos["pnl_rs"] = pnl_now
            pos["r_mult"] = r_now
            still_open.append(pos)

    return still_open


def _finalize_open_positions(
    sim_open_positions: list,
    stock_bars: dict,
    target_day: date,
    bar_opens: list,
    bar_delta: timedelta,
    last_mv: dict | None,
) -> dict:
    """Update MTM and post-trade analysis for positions still open at the end of the replay window."""
    last_prices_map = {}
    last_boundary = (bar_opens[-1] + bar_delta) if bar_opens else None
    if last_mv and last_boundary is not None:
        for sym, df in stock_bars.items():
            sub = df[(df.index.date == target_day) & (df.index < last_boundary)]
            if len(sub) > 0:
                last_prices_map[sym] = {"ltp": float(sub["close"].iloc[-1])}
    for pos in sim_open_positions:
        ltp = (last_prices_map.get(pos["symbol"]) or {}).get("ltp") or pos["entry_price"]
        pnl_now, r_now = compute_position_mtm(pos, ltp)
        pos["ltp"] = round(float(ltp), 2)
        pos["pnl_rs"] = pnl_now
        pos["r_mult"] = r_now
        pos["analysis"] = _build_trade_analysis(pos, None, None, None, pnl_now, r_now, 0.0)
    return last_prices_map


def _resolve_session_window(
    cfg,
    target_day_req,
    start_time_req,
    end_time_req,
    start_date_req=None,
    end_date_req=None,
) -> tuple:
    """Parse requested dry-run date range and start/end HH:MM window with config fallbacks."""
    req_start, req_end = resolve_date_range(start_date_req, end_date_req, target_day_req)

    start_hhmm = str(start_time_req or f"{cfg.market_open:%H:%M}").strip()
    end_hhmm = str(end_time_req or f"{cfg.market_close:%H:%M}").strip()
    try:
        start_t = parse_hhmm(start_hhmm, "Dry run start time")
    except Exception:
        start_t = cfg.market_open
        start_hhmm = f"{start_t:%H:%M}"
    try:
        end_t = parse_hhmm(end_hhmm, "Dry run end time")
    except Exception:
        end_t = cfg.market_close
        end_hhmm = f"{end_t:%H:%M}"
    if end_t <= start_t:
        end_t = cfg.market_close
        end_hhmm = f"{end_t:%H:%M}"
    return req_start, req_end, start_t, start_hhmm, end_t, end_hhmm


def _fetch_5m_bars_range(link, symbol: str, exchange: str, start_dt: date, end_dt: date):
    """Fetch 5m bars for `[start_dt, end_dt]`, falling back to 28-day chunks for wide spans."""
    raw = fetch_backtest_data(
        link, symbol, exchange, "5m", start_dt.isoformat(), end_dt.isoformat(), source="api",
    )
    df = _norm_ist(raw)
    if (end_dt - start_dt).days > 45:
        need_chunks = df is None or len(df) == 0
        if not need_chunks:
            min_d, max_d = df.index.min().date(), df.index.max().date()
            need_chunks = (min_d > start_dt + timedelta(days=10)) or (max_d < end_dt - timedelta(days=5))
        if need_chunks:
            chunks = []
            cur_start = start_dt
            while cur_start <= end_dt:
                cur_end = min(end_dt, cur_start + timedelta(days=27))
                c_raw = fetch_backtest_data(
                    link, symbol, exchange, "5m", cur_start.isoformat(), cur_end.isoformat(), source="api",
                )
                c_df = _norm_ist(c_raw)
                if c_df is not None and len(c_df) > 0:
                    chunks.append(c_df)
                cur_start = cur_end + timedelta(days=1)
            if chunks:
                merged = pd.concat(chunks)
                return merged[~merged.index.duplicated(keep="last")].sort_index()
    return df


def _fetch_stock_bars(
    cfg,
    link,
    kept_map: dict,
    first_day: date,
    last_day: date,
    range_label: str,
    days_count: int,
    start_hhmm: str,
    end_hhmm: str,
    on_progress,
    stop_event,
) -> dict:
    """Fetch and IST-normalize 5m bars once per symbol across the requested date range + 30d lookback."""
    stock_bars = {}
    syms = sorted(kept_map.keys())
    start_dt = first_day - timedelta(days=30)
    for idx, sym in enumerate(syms, 1):
        if stop_event and stop_event.is_set():
            break
        if on_progress and (idx == 1 or idx % 8 == 0 or idx == len(syms)):
            on_progress(
                f"Dry run {range_label} ({days_count}d, {start_hhmm}–{end_hhmm}): "
                f"fetching 5m bars ({idx}/{len(syms)}: {sym})"
            )
        try:
            df = _fetch_5m_bars_range(link, sym, cfg.exchange, start_dt, last_day)
            if df is not None and len(df) > 0:
                stock_bars[sym] = df
        except Exception:
            continue
    return stock_bars


def _prepare_session_bars(
    cfg,
    link,
    store,
    levels_rows,
    target_day_req,
    start_time_req,
    end_time_req,
    on_progress,
    stop_event,
    start_date_req=None,
    end_date_req=None,
) -> dict | None:
    """Resolve date range & time window, fetch NIFTY + universe 5m bars once, and resolve trading days."""
    now = datetime.now(IST)
    today_dt = now.date()
    req_start, req_end, start_t, start_hhmm, end_t, end_hhmm = _resolve_session_window(
        cfg, target_day_req, start_time_req, end_time_req, start_date_req=start_date_req, end_date_req=end_date_req,
    )

    if not levels_rows:
        levels_rows, _ = load_or_build_levels(cfg, link, store, stop_event=stop_event)
    kept_map = kept_by_symbol(levels_rows, cfg.min_members_per_sector)
    if not kept_map:
        return None

    fetch_end_dt = req_end if req_end else today_dt
    fetch_start_anchor = req_start if req_start else fetch_end_dt
    range_req_lbl = (
        f"{req_start.isoformat()}..{req_end.isoformat()}"
        if (req_start and req_end and req_start != req_end)
        else (req_end.isoformat() if req_end else "last session")
    )
    if on_progress:
        on_progress(f"Dry run ({range_req_lbl}, from {start_hhmm}): fetching NIFTY 5m bars")
    start_nifty_5m = fetch_start_anchor - timedelta(days=14)
    nifty_5m = _fetch_5m_bars_range(link, cfg.index_symbol, cfg.index_exchange, start_nifty_5m, fetch_end_dt)
    if nifty_5m is None or len(nifty_5m) == 0:
        return None

    target_days = resolve_target_days(nifty_5m, cfg, store, req_start, req_end, now, _pick_target_day)
    if not target_days:
        return None
    first_day, last_day = target_days[0], target_days[-1]
    range_label = first_day.isoformat() if len(target_days) == 1 else f"{first_day.isoformat()} → {last_day.isoformat()}"

    nifty_daily = None
    try:
        nifty_daily = fetch_backtest_data(
            link, cfg.index_symbol, cfg.index_exchange, "D",
            (first_day - timedelta(days=10)).isoformat(), last_day.isoformat(), source="api",
        )
    except Exception:
        nifty_daily = None

    stock_bars = _fetch_stock_bars(
        cfg, link, kept_map, first_day, last_day, range_label, len(target_days),
        start_hhmm, end_hhmm, on_progress, stop_event,
    )
    if stop_event and stop_event.is_set():
        del stock_bars
        gc.collect()
        return None

    return {
        "levels_rows": levels_rows,
        "kept_map": kept_map,
        "target_days": target_days,
        "range_label": range_label,
        "today_dt": today_dt,
        "start_t": start_t,
        "start_hhmm": start_hhmm,
        "end_t": end_t,
        "end_hhmm": end_hhmm,
        "nifty_5m": nifty_5m,
        "nifty_daily": nifty_daily,
        "stock_bars": stock_bars,
        "bar_delta": timedelta(minutes=cfg.rescan_minutes),
    }


def _prepare_bar_market_state(
    nifty_5m,
    stock_bars: dict,
    day_levels: dict,
    nifty_pdc: float | None,
    target_day: date,
    boundary,
    cfg,
    regime_state: dict,
    exclude_symbols=None,
) -> tuple[dict | None, dict]:
    """Compute NIFTY return, breadth, regime, sector rankings, and scanner candidates up to `boundary`."""
    n_slice = nifty_5m[nifty_5m.index < boundary]
    if len(n_slice) == 0:
        return None, regime_state
    nifty_ltp = float(n_slice["close"].iloc[-1])
    nifty_pct = round((nifty_ltp - nifty_pdc) / nifty_pdc * 100.0, 2) if nifty_pdc and nifty_pdc > 0 else None

    prices = {}
    for sym, df in stock_bars.items():
        sub = df[df.index < boundary]
        if len(sub) > 0 and sub.index[-1].date() == target_day:
            prices[sym] = float(sub["close"].iloc[-1])

    adv, dec, breadth = compute_breadth(day_levels, prices)
    regime_res, regime_state = evaluate_regime(n_slice, breadth, cfg, regime_state)
    regime_res["advancers"] = adv
    regime_res["decliners"] = dec
    regime_res["nifty_pct"] = nifty_pct

    sectors = rank_sectors(day_levels, prices, nifty_pct, cfg)
    sec_info = {s["sector"]: s for s in sectors}
    scanner = scan_candidates(
        regime_res["active"], sectors, day_levels, prices, nifty_pct, cfg,
        bar_time=boundary.time(), exclude_symbols=exclude_symbols,
    )

    return {
        "nifty_pct": nifty_pct,
        "prices": prices,
        "regime_res": regime_res,
        "sectors": sectors,
        "sec_info": sec_info,
        "scanner": scanner,
    }, regime_state


def _build_armed_context(
    sym: str,
    row: dict,
    s_meta: dict,
    metrics: dict,
    prices: dict,
    boundary,
    regime_res: dict,
    cfg,
    bar_index: int,
    traded_syms: set,
    sim_open_positions: list,
) -> Context:
    """Build strategy `Context` for a single armed symbol at `boundary`."""
    s_rank = int(s_meta.get("rank", 99))
    mark = s_meta.get("mark", "")
    s_bias = 1 if mark == "STRONG" else (-1 if mark == "WEAK" else 0)
    sec_rs = s_meta.get("rs_pct")
    adx_val = regime_res.get("adx")
    return Context(
        now=boundary,
        regime=regime_res["active"],
        sector=row["sector"],
        sector_rank=s_rank,
        sector_bias=s_bias,
        pdh=float(row["pdh"]),
        pdl=float(row["pdl"]),
        pdc=float(row["pdc"]),
        vwap=float(metrics["vwap"]),
        atr=float(row["atr"]),
        day_open=float(metrics["day_open"]),
        day_high=float(metrics["day_high"]),
        day_low=float(metrics["day_low"]),
        slot_volume_avg=float(metrics["slot_volume_avg"]),
        rvol=float(metrics["rvol"]),
        ltp=float(prices.get(sym, metrics["bar_close"])),
        traded_today=(sym in traded_syms),
        _held_symbols={p["symbol"] for p in sim_open_positions},
        atr_5m=float(metrics.get("atr_5m") or 0.0),
        raw_regime=str(regime_res.get("raw") or regime_res["active"]),
        adx_14=float(adx_val) if adx_val is not None else None,
        sector_rs_pct=float(sec_rs) if sec_rs is not None else None,
        open_positions_count=len(sim_open_positions),
        max_open_positions=int(cfg.max_open_positions),
        available_capital=float(cfg.capital),
        bar_index=int(bar_index),
    )


def _open_simulated_position(
    trade_id: int,
    target_day_str: str,
    sym: str,
    sector: str,
    side: str,
    qty: int,
    b_hhmm: str,
    b_idx: int,
    entry_px: float,
    stop_loss: float,
    target: float | None,
    store,
) -> dict:
    """Create a simulated open position object and log the dry-run entry activity."""
    rr_m = compute_rr_metrics(entry_px, stop_loss, target, qty=qty)
    pos_obj = {
        "id": trade_id,
        "day": target_day_str,
        "symbol": sym,
        "sector": sector,
        "side": side,
        "qty": qty,
        "bar_time": b_hhmm,
        "order_time": b_hhmm,
        "entry_bar_idx": b_idx,
        "entry_price": entry_px,
        "stop_loss": float(stop_loss),
        "initial_stop": float(stop_loss),
        "target": float(target) if target is not None else None,
        "watermark": entry_px,
        "best_price": entry_px,
        "worst_price": entry_px,
        "max_favorable_r": 0.0,
        "max_adverse_r": 0.0,
        "breakeven_moved": False,
        "breakeven_time": None,
        "ltp": entry_px,
        "pnl_rs": 0.0,
        "r_mult": 0.0,
        "rr_ratio": rr_m["rr_ratio"],
        "risk_rs": rr_m["risk_rs"],
        "reward_rs": rr_m["reward_rs"],
        "mode": "dryrun",
        "status": "OPEN",
    }
    pos_obj["analysis"] = _build_trade_analysis(pos_obj, None, None, None, 0.0, 0.0, 0.0)
    store.add_activity(
        f"[Dry run {target_day_str}] {b_hhmm} OPENED {side} {sym} x{qty} @ ₹{entry_px:.2f} "
        f"(SL ₹{stop_loss:.2f}, Tgt {('₹' + format(target, '.2f')) if target else '–'}, "
        f"R:R {('1:' + format(rr_m['rr_ratio'], '.2f')) if rr_m['rr_ratio'] else '–'})",
        "good",
    )
    return pos_obj


def _evaluate_armed_symbol(
    sym: str,
    b_idx: int,
    boundary,
    b_hhmm: str,
    bar_t0: float,
    target_day_str: str,
    cfg,
    strategy,
    strategy_mod,
    baseline_sessions: int,
    stock_bars: dict,
    day_levels: dict,
    market_state: dict,
    traded_syms: set,
    sim_open_positions: list,
    sim_closed_trades: list,
    next_trade_id: int,
    sig_idx_1: int,
    store,
) -> dict | None:
    """Evaluate strategy, sizing, and entry gates for one armed symbol; open sim position if passed."""
    atr_period = int((getattr(strategy, "params", None) or cfg.strategy_params or {}).get("atr_length", 14))
    metrics = prepare_bar_metrics(
        stock_bars.get(sym), boundary, baseline_sessions=baseline_sessions, atr_period=atr_period,
    )
    if metrics is None:
        return None

    row = day_levels[sym]
    regime_res = market_state["regime_res"]
    prices = market_state["prices"]
    s_meta = market_state["sec_info"].get(row["sector"], {})
    session_bar_idx = compute_session_bar_index(boundary, cfg.market_open, cfg.rescan_minutes)
    ctx = _build_armed_context(
        sym, row, s_meta, metrics, prices, boundary, regime_res, cfg, session_bar_idx, traded_syms, sim_open_positions,
    )

    gate_reason = ""
    if boundary.time() < cfg.no_entry_before:
        gate_reason = f"Before entry window ({cfg.no_entry_before:%H:%M})"
    elif boundary.time() > cfg.no_new_entries_after:
        gate_reason = f"After entry cutoff ({cfg.no_new_entries_after:%H:%M})"

    sig, eval_out = evaluate_strategy_bar(
        strategy, strategy_mod, sym, metrics["bars"], ctx, cfg,
        regime_res=regime_res, s_meta=s_meta, metrics=metrics, row=row,
        gate_reason=gate_reason,
    )
    ready_time = datetime.now(IST).strftime("%H:%M:%S")
    slot_mult = round(metrics["bar_volume"] / metrics["slot_volume_avg"], 2) if metrics["slot_volume_avg"] > 0 else 0.0

    entry_px = round(metrics["bar_close"], 2)
    side = eval_out.get("side") or (market_state["scanner"]["side"] or "")
    stop_loss = eval_out.get("stop_loss")
    target = eval_out.get("target")
    qty = None
    trade_id = None
    passed = False

    if sig is not None and not gate_reason and not eval_out.get("error"):
        qty_calc, _, size_reason = compute_position_size(cfg, metrics["bar_close"], sig.stop_loss)
        if qty_calc <= 0:
            status, qty, reason = "rejected", 0, size_reason
        else:
            today_sum_now = summarize_today(
                cfg, sim_open_positions, sim_closed_trades, {k: {"ltp": v} for k, v in prices.items()}
            )
            gate_ok, gate_err = check_entry_gates(
                cfg, sim_open_positions, today_sum_now, sym, row["sector"], sig.side,
                entry_px, metrics["bar_close"], float(row["atr"]), traded_syms,
                None, True, True,
            )
            if not gate_ok:
                status, qty, reason = "rejected", qty_calc, gate_err
            else:
                status = "would trade"
                reason = sig.reason
                side = sig.side
                stop_loss = sig.stop_loss
                target = sig.target
                qty = qty_calc
                passed = True
                traded_syms.add(sym)

                trade_id = next_trade_id
                next_trade_id += 1
                pos_obj = _open_simulated_position(
                    trade_id, target_day_str, sym, row["sector"], side, qty,
                    b_hhmm, b_idx, entry_px, stop_loss, target, store,
                )
                sim_open_positions.append(pos_obj)
    else:
        status = "rejected"
        if stop_loss:
            qty, _, _ = compute_position_size(cfg, metrics["bar_close"], stop_loss)
        if gate_reason:
            reason = gate_reason if sig is not None else f"{gate_reason}; {eval_out.get('reason', '')}".strip("; ")
        else:
            reason = eval_out.get("reason") or eval_out.get("error") or "Rejected by strategy"

    sig_no, sig_full_id = make_signal_ids(target_day_str, b_hhmm, sym, side, sig_idx_1)
    checks = finalize_signal_checks(
        eval_out.get("checks"), cfg, regime_res, s_meta, metrics, row,
        side, qty, gate_reason, status, reason, strategy_passed=(sig is not None),
    )
    chk_sum = summarize_signal_checks(checks, min_condition_override=eval_out.get("min_condition"))
    rr_m = compute_rr_metrics(entry_px, stop_loss, target, qty=qty)
    bar_ms = int((time.perf_counter() - bar_t0) * 1000)

    sig_sec = {
        "signal_no": sig_no,
        "signal_id": sig_full_id,
        "symbol": sym,
        "sector": row["sector"],
        "side": side,
        "status": status,
        "reason": reason,
        "qty": qty,
        "entry_price": entry_px,
        "stop_loss": stop_loss,
        "target": target,
        "rvol": metrics["rvol"],
        "slot_mult": slot_mult,
        "rr_ratio": rr_m["rr_ratio"],
        "risk_rs": rr_m["risk_rs"],
        "reward_rs": rr_m["reward_rs"],
        "error": eval_out.get("error"),
        "trade_id": trade_id,
        "checks": checks,
        **chk_sum,
    }
    sig_row = {
        **sig_sec,
        "day": target_day_str,
        "bar_time": b_hhmm,
        "ready_time": ready_time,
        "mode": "dryrun",
        "scan_id": "",
        "scan_file": "",
        "duration_ms": bar_ms,
    }
    return {
        "sig_row": sig_row,
        "sig_sec": sig_sec,
        "event_str": f"{sym} {status} ({reason})",
        "passed": passed,
        "next_trade_id": next_trade_id,
    }


def _evaluate_armed_candidates(
    b_idx: int,
    boundary,
    b_hhmm: str,
    bar_t0: float,
    target_day_str: str,
    cfg,
    strategy,
    strategy_mod,
    baseline_sessions: int,
    stock_bars: dict,
    day_levels: dict,
    market_state: dict,
    traded_syms: set,
    sim_open_positions: list,
    sim_closed_trades: list,
    next_trade_id: int,
    would_count: int,
    rej_count: int,
    signals_out: list,
    store,
) -> tuple[list, list, int, int, int, int]:
    """Evaluate all armed symbols on a bar, stamp scan IDs, and store generated signals."""
    bar_events = []
    bar_sigs_sec = []
    bar_sig_rows = []
    bar_passed_cnt = 0

    # Stop evaluating new entry signals outside the entry window (e.g. after 14:30 IST cutoff)
    if boundary.time() < cfg.no_entry_before or boundary.time() > cfg.no_new_entries_after:
        return bar_events, bar_sigs_sec, bar_passed_cnt, would_count, rej_count, next_trade_id

    open_syms = {p["symbol"] for p in sim_open_positions}
    for sym in market_state["scanner"]["armed"]:
        if sym in traded_syms or sym in open_syms:
            continue
        ev_res = _evaluate_armed_symbol(
            sym, b_idx, boundary, b_hhmm, bar_t0, target_day_str, cfg, strategy, strategy_mod,
            baseline_sessions, stock_bars, day_levels, market_state, traded_syms,
            sim_open_positions, sim_closed_trades, next_trade_id, len(bar_sigs_sec) + 1, store,
        )
        if ev_res is None:
            continue
        next_trade_id = ev_res["next_trade_id"]
        if ev_res["passed"]:
            would_count += 1
            bar_passed_cnt += 1
        else:
            rej_count += 1
        bar_sig_rows.append(ev_res["sig_row"])
        bar_events.append(ev_res["event_str"])
        bar_sigs_sec.append(ev_res["sig_sec"])

    scan_file, scan_id = make_scan_names(
        target_day_str, b_hhmm, len(day_levels), len(bar_sig_rows), bar_passed_cnt
    )
    for sr in bar_sig_rows:
        sr["scan_file"] = scan_file
        sr["scan_id"] = scan_id
        store.add_signal(sr)
        signals_out.append(sr)

    return bar_events, bar_sigs_sec, bar_passed_cnt, would_count, rej_count, next_trade_id


def _format_bar_summary(target_day_str: str, b_hhmm: str, regime_res: dict, sectors: list, scanner: dict) -> str:
    """Format the per-bar dry-run status summary line."""
    strong = [s["sector"] for s in sectors if s["mark"] == "STRONG"]
    weak = [s["sector"] for s in sectors if s["mark"] == "WEAK"]
    sec_txt = (
        (", ".join(strong) + " strong") if regime_res["active"] == "TREND_UP" and strong
        else (", ".join(weak) + " weak") if regime_res["active"] == "TREND_DOWN" and weak
        else "; ".join(p for p in (
            (", ".join(strong) + " strong") if strong else "",
            (", ".join(weak) + " weak") if weak else "",
        ) if p) or "no strong/weak sectors"
    )
    armed_n = len(scanner["armed"])
    armed_txt = f" ({', '.join(scanner['armed'])})" if armed_n else ""
    return f"[Dry run {target_day_str}] {b_hhmm} {regime_res['active']}. {sec_txt}. {armed_n} armed{armed_txt}."


def _archive_bar_scan(
    cfg,
    target_day_str: str,
    b_hhmm: str,
    bar_t0: float,
    universe_total: int,
    market_state: dict,
    day_levels: dict,
    bar_sigs_sec: list,
    strat_meta: dict,
    scan_docs: list,
    index_entries: list,
    open_symbols=None,
    traded_symbols=None,
) -> tuple[dict, str, str]:
    """Build and archive a single bar's scan document and index entry."""
    bar_ms = int((time.perf_counter() - bar_t0) * 1000)
    doc, idx_entry = build_scan_document(
        cfg,
        day=target_day_str,
        bar_time=b_hhmm,
        checked_at=datetime.now(IST).strftime("%H:%M:%S"),
        duration_ms=bar_ms,
        mode="dryrun",
        universe_total=universe_total,
        regime_res=market_state["regime_res"],
        sectors=market_state["sectors"],
        scanner=market_state["scanner"],
        day_levels=day_levels,
        prices=market_state["prices"],
        signals_section=bar_sigs_sec,
        strategy_meta=strat_meta,
        open_symbols=open_symbols,
        traded_symbols=traded_symbols,
    )
    last_all_stocks = {r["symbol"]: r for r in doc.get("all_stocks_table", [])}
    scan_docs.append(doc)
    last_s3_key, ok_s3, msg_s3 = save_scan_doc(cfg, doc, idx_entry, update_index=False)
    last_s3_status = "Saved to S3" if ok_s3 else f"Local only ({msg_s3})"
    index_entries.append(idx_entry)
    return last_all_stocks, last_s3_key, last_s3_status


def _finalize_and_archive_session(
    cfg,
    store,
    target_day_str: str,
    start_hhmm: str,
    end_hhmm: str,
    strat_meta: dict,
    levels_rows: list,
    day_levels: dict,
    bar_opens: list,
    stock_bars: dict,
    replayed_bars_count: int,
    would_count: int,
    rej_count: int,
    sim_open_positions: list,
    sim_closed_trades: list,
    last_prices_map: dict,
    signals_out: list,
    index_entries: list,
    scan_docs: list,
    last_mv: dict | None,
    last_summary: str,
    last_s3_key: str,
    last_s3_status: str,
    timeline: list,
) -> dict:
    """Compute final metrics, flush day index & activity logs, build report card, and generate macro report."""
    sim_today = summarize_today(cfg, sim_open_positions, sim_closed_trades, last_prices_map)
    all_trades = list(reversed(sim_closed_trades)) + list(sim_open_positions)
    wins = sum(1 for t in sim_closed_trades if float(t.get("net_pnl") or 0) > 0)
    losses = sum(1 for t in sim_closed_trades if float(t.get("net_pnl") or 0) <= 0)
    rr_vals = [float(t["rr_ratio"]) for t in all_trades if t.get("rr_ratio")]
    avg_rr = round(sum(rr_vals) / len(rr_vals), 2) if rr_vals else None
    check_breakdown = compute_check_breakdown(signals_out)

    if index_entries:
        flush_day_index(cfg, target_day_str, index_entries)

    if last_mv:
        store.save_decision(
            target_day_str, last_mv["bar_time"],
            last_mv["regime"], last_mv["sectors"], last_mv["scanner"], last_summary,
        )

    report_card = {
        "strategy_name": strat_meta.get("name"),
        "day": target_day_str,
        "start_time": start_hhmm,
        "end_time": end_hhmm,
        "universe_total": len(levels_rows),
        "prefilter_kept": len(day_levels),
        "bars_replayed": replayed_bars_count,
        "signals_generated": len(signals_out),
        "signals_passed": would_count,
        "signals_rejected": rej_count,
        "trades_executed": len(all_trades),
        "open_trades": len(sim_open_positions),
        "closed_trades": len(sim_closed_trades),
        "wins": wins,
        "losses": losses,
        "win_rate_pct": round(wins / len(sim_closed_trades) * 100.0, 1) if sim_closed_trades else 0.0,
        "realized_pnl": sim_today["realized_pnl"],
        "open_mtm": sim_today["open_mtm"],
        "costs": sim_today["costs"],
        "net_pnl": sim_today["net_pnl"],
        "net_r": sim_today["net_r"],
        "avg_rr_ratio": avg_rr,
    }

    summary = {
        "day": target_day_str,
        "start_time": start_hhmm,
        "end_time": end_hhmm,
        "strategy": strat_meta.get("name"),
        "bars": replayed_bars_count,
        "total_day_bars": len(bar_opens),
        "stocks": len(stock_bars),
        "would_trade": would_count,
        "rejected": rej_count,
        "s3_key": last_s3_key,
        "s3_status": last_s3_status,
        "open_positions": sim_open_positions,
        "closed_trades": list(reversed(sim_closed_trades)),
        "today": sim_today,
        "check_breakdown": check_breakdown,
        "timeline": timeline,
        "report_card": report_card,
    }
    store.add_activity(
        f"Dry run complete for {target_day_str} ({start_hhmm}–{end_hhmm}): {replayed_bars_count} bars, "
        f"{would_count} would trade, {rej_count} rejected | Trades: {len(all_trades)}, Net P&L: ₹{sim_today['net_pnl']:+.2f} ({sim_today['net_r']:+.2f}R). Bars discarded.",
        "good" if sim_today["net_pnl"] > 0 else ("info" if would_count == 0 else "warn"),
    )
    save_activity_s3(cfg, target_day_str, store.feed_newest_first())

    macro_res = None
    if scan_docs:
        try:
            macro_res = generate_and_save_macro_report(
                cfg,
                target_day_str,
                docs=scan_docs,
                activity_items=store.feed_newest_first(),
            )
        except Exception as e:
            macro_res = {"ok": False, "day": target_day_str, "error": f"{type(e).__name__}: {e}"}
    summary["macro_report"] = macro_res
    return summary


def _replay_day_bars(
    target_day: date,
    day_idx: int,
    total_days: int,
    bar_opens: list,
    bar_delta: timedelta,
    start_t,
    start_hhmm: str,
    end_t,
    end_hhmm: str,
    cfg,
    store,
    strategy,
    strategy_mod,
    baseline_sessions: int,
    be_at_r: float,
    strat_meta: dict,
    levels_rows: list,
    nifty_5m,
    nifty_pdc: float | None,
    stock_bars: dict,
    day_levels: dict,
    next_trade_id: int,
    on_progress,
    stop_event,
) -> dict:
    """Replay every bar of a single trading day and return raw replay collections."""
    target_day_str = target_day.isoformat()
    regime_state = {"active": "CHOPPY", "pending_raw": None, "pending_count": 0}
    prev_active = None
    traded_syms = set()
    signals_out = []
    last_mv = None
    last_summary = ""
    would_count = 0
    rej_count = 0
    index_entries = []
    scan_docs = []
    last_s3_key = ""
    last_s3_status = ""
    last_all_stocks = {}
    sim_open_positions = []
    sim_closed_trades = []
    timeline = []
    replayed_bars_count = 0
    day_prefix = f"Day {day_idx}/{total_days} {target_day_str}" if total_days > 1 else target_day_str

    for b_idx, open_ts in enumerate(bar_opens):
        if stop_event and stop_event.is_set():
            break
        bar_t0 = time.perf_counter()
        boundary = open_ts + bar_delta
        b_hhmm = boundary.strftime("%H:%M")
        in_window = (boundary.time() >= start_t) and (boundary.time() <= end_t)
        if in_window:
            replayed_bars_count += 1
            if on_progress:
                on_progress(
                    f"Dry run {day_prefix} ({start_hhmm}–{end_hhmm}): Replaying bar {b_hhmm} "
                    f"({b_idx + 1}/{len(bar_opens)}) · {would_count} trade(s) opened"
                )

        if sim_open_positions and boundary.time() >= start_t:
            sim_open_positions = _step_open_positions(
                sim_open_positions, sim_closed_trades, stock_bars,
                open_ts, boundary, b_idx, cfg, be_at_r, target_day_str, store,
            )

        open_syms_pre = {p["symbol"] for p in sim_open_positions}
        market_state, regime_state = _prepare_bar_market_state(
            nifty_5m, stock_bars, day_levels, nifty_pdc, target_day, boundary, cfg, regime_state,
            exclude_symbols=open_syms_pre | traded_syms,
        )
        if market_state is None or not in_window:
            continue

        bar_events, bar_sigs_sec, bar_passed_cnt, would_count, rej_count, next_trade_id = _evaluate_armed_candidates(
            b_idx, boundary, b_hhmm, bar_t0, target_day_str, cfg, strategy, strategy_mod,
            baseline_sessions, stock_bars, day_levels, market_state, traded_syms,
            sim_open_positions, sim_closed_trades, next_trade_id, would_count, rej_count, signals_out, store,
        )

        regime_res = market_state["regime_res"]
        sectors = market_state["sectors"]
        scanner = market_state["scanner"]
        last_summary = _format_bar_summary(target_day_str, b_hhmm, regime_res, sectors, scanner)

        timeline.append({
            "day": target_day_str,
            "bar_time": b_hhmm,
            "regime": regime_res["active"],
            "nifty_pct": market_state["nifty_pct"],
            "armed_count": len(scanner["armed"]),
            "signals_count": len(bar_sigs_sec),
            "passed_count": bar_passed_cnt,
            "open_positions": len(sim_open_positions),
            "closed_trades": len(sim_closed_trades),
        })

        regime_changed = prev_active is not None and regime_res["active"] != prev_active
        prev_active = regime_res["active"]
        is_last = (b_idx == len(bar_opens) - 1)
        if bar_sigs_sec or is_last:
            last_all_stocks, last_s3_key, last_s3_status = _archive_bar_scan(
                cfg, target_day_str, b_hhmm, bar_t0, len(levels_rows),
                market_state, day_levels, bar_sigs_sec, strat_meta, scan_docs, index_entries,
                open_symbols={p["symbol"] for p in sim_open_positions},
                traded_symbols=set(traded_syms),
            )

        if regime_changed or bar_events or is_last or b_idx % 6 == 0:
            line = last_summary + (" — " + "; ".join(bar_events) if bar_events else "")
            store.add_activity(line, "good" if any("would trade" in e for e in bar_events) else "info")

        last_mv = {
            "day": target_day_str, "bar_time": b_hhmm, "nifty_pct": market_state["nifty_pct"],
            "regime": regime_res, "sectors": sectors, "scanner": scanner,
            "stock_reasons": last_all_stocks,
        }

    return {
        "replayed_bars_count": replayed_bars_count,
        "would_count": would_count,
        "rej_count": rej_count,
        "signals_out": signals_out,
        "sim_open_positions": sim_open_positions,
        "sim_closed_trades": sim_closed_trades,
        "index_entries": index_entries,
        "scan_docs": scan_docs,
        "last_mv": last_mv,
        "last_summary": last_summary,
        "last_s3_key": last_s3_key,
        "last_s3_status": last_s3_status,
        "timeline": timeline,
        "next_trade_id": next_trade_id,
    }


def _replay_single_day(
    target_day: date,
    day_idx: int,
    total_days: int,
    cfg,
    store,
    strategy,
    strategy_mod,
    levels_rows: list,
    kept_map: dict,
    nifty_5m,
    nifty_daily,
    stock_bars: dict,
    today_dt: date,
    start_t,
    start_hhmm: str,
    end_t,
    end_hhmm: str,
    bar_delta: timedelta,
    baseline_sessions: int,
    be_at_r: float,
    strat_meta: dict,
    next_trade_id: int,
    on_progress,
    stop_event,
) -> tuple[dict, dict | None, list, list, list, list, int]:
    """Prepare isolated per-day state, replay all bars for `target_day`, and archive that session."""
    target_day_str = target_day.isoformat()
    store.clear_signals_for_day(target_day_str, mode="dryrun")
    reset_strategy_day_state(strategy)

    day_levels = build_day_levels(kept_map, stock_bars, target_day, today_dt, atr_period=cfg.atr_period)
    nifty_pdc = resolve_nifty_pdc_for_day(nifty_daily, nifty_5m, target_day)
    target_nifty = nifty_5m[nifty_5m.index.date == target_day]
    end_cutoff_dt = datetime.combine(target_day, end_t, tzinfo=IST)
    bar_opens = [ts for ts in list(target_nifty.index) if (ts + bar_delta) <= end_cutoff_dt]

    store.add_activity(
        f"Dry run started for {target_day_str} (Window {start_hhmm}–{end_hhmm}, "
        f"{len(bar_opens)} bars, {len(stock_bars)} stocks, strategy: {strat_meta.get('name')}).",
        "info",
    )

    res = _replay_day_bars(
        target_day, day_idx, total_days, bar_opens, bar_delta, start_t, start_hhmm, end_t, end_hhmm,
        cfg, store, strategy, strategy_mod, baseline_sessions, be_at_r, strat_meta,
        levels_rows, nifty_5m, nifty_pdc, stock_bars, day_levels, next_trade_id, on_progress, stop_event,
    )
    last_prices_map = _finalize_open_positions(
        res["sim_open_positions"], stock_bars, target_day, bar_opens, bar_delta, res["last_mv"],
    )
    day_summary = _finalize_and_archive_session(
        cfg, store, target_day_str, start_hhmm, end_hhmm, strat_meta,
        levels_rows, day_levels, bar_opens, stock_bars, res["replayed_bars_count"],
        res["would_count"], res["rej_count"], res["sim_open_positions"], res["sim_closed_trades"],
        last_prices_map, res["signals_out"], res["index_entries"], res["scan_docs"],
        res["last_mv"], res["last_summary"], res["last_s3_key"], res["last_s3_status"], res["timeline"],
    )
    res["scan_docs"].clear()

    return (
        day_summary,
        res["last_mv"],
        res["signals_out"],
        res["sim_open_positions"],
        res["sim_closed_trades"],
        res["timeline"],
        res["next_trade_id"],
    )


def run_dry_session(
    cfg,
    link,
    store,
    strategy,
    levels_rows=None,
    on_progress=None,
    stop_event=None,
    target_day_req=None,
    start_time_req=None,
    end_time_req=None,
    strategy_mod=None,
    start_date_req=None,
    end_date_req=None,
):
    """Replay selected single date or date range across 5m bars with simulated position execution."""
    prep = _prepare_session_bars(
        cfg, link, store, levels_rows, target_day_req, start_time_req, end_time_req,
        on_progress, stop_event, start_date_req=start_date_req, end_date_req=end_date_req,
    )
    if prep is None:
        return None, None, []

    levels_rows = prep["levels_rows"]
    kept_map = prep["kept_map"]
    target_days = prep["target_days"]
    today_dt = prep["today_dt"]
    start_t = prep["start_t"]
    start_hhmm = prep["start_hhmm"]
    end_t = prep["end_t"]
    end_hhmm = prep["end_hhmm"]
    nifty_5m = prep.pop("nifty_5m")
    nifty_daily = prep.pop("nifty_daily")
    stock_bars = prep.pop("stock_bars")
    bar_delta = prep["bar_delta"]
    del prep

    active_params = dict(getattr(strategy, "params", cfg.strategy_params or {})) if strategy is not None else dict(cfg.strategy_params or {})
    baseline_sessions = int(active_params.get("vol_baseline_sessions", 5))
    be_at_r = float(active_params.get("breakeven_at_r", 1.0))
    strat_meta = strategy_meta_dict(cfg, strategy_mod, strategy)

    day_summaries = []
    all_signals = []
    all_open_positions = []
    all_closed_trades = []
    all_timeline = []
    last_mv = None
    next_trade_id = 1
    total_days = len(target_days)

    for day_idx, target_day in enumerate(target_days, 1):
        if stop_event and stop_event.is_set():
            break
        day_sum, day_mv, day_sigs, day_open, day_closed, day_tl, next_trade_id = _replay_single_day(
            target_day, day_idx, total_days, cfg, store, strategy, strategy_mod,
            levels_rows, kept_map, nifty_5m, nifty_daily, stock_bars, today_dt,
            start_t, start_hhmm, end_t, end_hhmm, bar_delta, baseline_sessions,
            be_at_r, strat_meta, next_trade_id, on_progress, stop_event,
        )
        day_summaries.append(day_sum)
        if day_mv:
            last_mv = day_mv
        all_signals.extend(day_sigs)
        all_open_positions.extend(day_open)
        all_closed_trades.extend(day_closed)
        all_timeline.extend(day_tl)

    if not day_summaries:
        del stock_bars, nifty_5m, nifty_daily
        gc.collect()
        return None, None, []

    summary = aggregate_multiday_summary(
        cfg, day_summaries, all_signals, all_open_positions, all_closed_trades, all_timeline,
        len(stock_bars), strat_meta, start_hhmm, end_hhmm, compute_check_breakdown,
    )
    if len(day_summaries) > 1:
        rc = summary.get("report_card") or {}
        td = summary.get("today") or {}
        store.add_activity(
            f"Multi-day Dry run complete for {summary['day']} ({len(day_summaries)} trading days, "
            f"{start_hhmm}–{end_hhmm}): {summary['bars']} bars, {summary['would_trade']} would trade, "
            f"{summary['rejected']} rejected | Trades: {rc.get('trades_executed', 0)}, "
            f"Net P&L: ₹{float(td.get('net_pnl') or 0.0):+.2f} ({float(td.get('net_r') or 0.0):+.2f}R). Bars discarded.",
            "good" if float(td.get("net_pnl") or 0.0) > 0 else ("info" if summary["would_trade"] == 0 else "warn"),
        )

    # Discard all 5m bars from memory (architecture section 11)
    del stock_bars, nifty_5m, nifty_daily
    gc.collect()

    return summary, last_mv, list(reversed(all_signals))
