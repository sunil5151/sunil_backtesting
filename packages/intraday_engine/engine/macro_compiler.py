"""Macro Dry-Run report data compilation (Micro 5m scans + activity log -> structured report dict)."""
from collections import Counter
import os
from typing import Any


def make_macro_filenames(
    day: str,
    start_hhmm: str,
    end_hhmm: str,
    scan_count: int,
    sig_count: int,
    pass_count: int,
) -> tuple[str, str, str]:
    """Build deterministic Macro base name, Markdown filename, and PDF filename."""
    s_clean = str(start_hhmm or "09:15").replace(":", "-")
    e_clean = str(end_hhmm or "15:30").replace(":", "-")
    base_name = (
        f"MACRO_DRYRUN_{day}_{s_clean}_to_{e_clean}_"
        f"{int(scan_count)}Scans_{int(sig_count)}Signals_{int(pass_count)}Passed"
    )
    return base_name, f"{base_name}.md", f"{base_name}.pdf"


def describe_regime_why(mc: dict) -> str:
    """Build exact 'Kyun Samjha' explanation from regime.py rules and market_calculation inputs."""
    act = mc.get("regime") or "CHOPPY"
    raw = mc.get("raw_regime") or "CHOPPY"
    adx = mc.get("adx14")
    cr = mc.get("crosses")
    br = mc.get("breadth")
    sm = mc.get("session_mean")

    hits = []
    if adx is not None and adx < 20:
        hits.append(f"ADX {adx}<20")
    if cr is not None and cr >= 4:
        hits.append(f"Cross {cr}>=4")
    if br is not None and 0.80 <= br <= 1.25:
        hits.append(f"Breadth {br:.3f} in 0.80-1.25")
    hit_n = len(hits)

    parts = []
    if hit_n >= 2:
        parts.append(f"{hit_n}/3 Choppy votes ({', '.join(hits)}) -> Raw=CHOPPY.")
    elif raw == "TREND_UP":
        parts.append(
            f"Choppy {hit_n}/3 (<2); NIFTY > SessMean ({sm}) & Breadth {br} > 1.0 -> Raw=TREND_UP."
        )
    elif raw == "TREND_DOWN":
        parts.append(
            f"Choppy {hit_n}/3 (<2); NIFTY < SessMean ({sm}) & Breadth {br} < 1.0 -> Raw=TREND_DOWN."
        )
    else:
        side_hint = (
            f"NIFTY Close bounced above SessMean {sm} while Breadth {br} < 1.0"
            if (br is not None and br < 1.0)
            else f"NIFTY Close slipped below SessMean {sm} while Breadth {br} > 1.0"
        )
        parts.append(f"Choppy {hit_n}/3 (<2), par {side_hint} -> 'else' branch se Raw=CHOPPY.")

    if adx is not None and adx < 20 and raw != "CHOPPY":
        parts.append(f"[Note: ADX={adx}<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage]")
    if act != raw:
        parts.append(f"[2-Bar Confirm: Raw {raw} abhi 1st bar pe hai, isliye Active {act} raha]")
    return " ".join(parts)


def describe_sector_why(sec_row: dict, nifty_pct: float | None) -> str:
    """Build exact 'Kyun Samjha' explanation for sector classification."""
    rs = float(sec_row.get("rs_pct") or 0.0)
    ret = float(sec_row.get("return_pct") or 0.0)
    mark = sec_row.get("mark") or "NEUTRAL"
    rank = sec_row.get("rank", "-")
    npct = float(nifty_pct or 0.0)
    if mark == "STRONG":
        return f"Rank #{rank} & RS {rs:+.2f}% >= +0.25% (Ret {ret:+.2f}% vs NIFTY {npct:+.2f}%) -> STRONG (LONG allowed)"
    if mark == "WEAK":
        return f"Rank #{rank} & RS {rs:+.2f}% <= -0.25% (Ret {ret:+.2f}% vs NIFTY {npct:+.2f}%) -> WEAK (SHORT allowed)"
    return f"Rank #{rank}, RS {rs:+.2f}% within +/-0.25% threshold -> NEUTRAL (Filtered)"


def format_strategy_params_summary(params: dict[str, Any], sep: str = ", ") -> str:
    """Format non-None strategy parameters compactly in deterministic priority order."""
    if not params:
        return "None"
    priority = [
        "entry_start", "entry_cutoff", "squareoff_time",
        "vwap_filter", "vwap_tolerance_pct", "buffer_pct",
        "vol_mult", "vol_mult_strong", "vol_baseline_sessions",
        "rvol_min", "rvol_strong", "sector_rs_threshold_pct",
        "min_confidence_score", "max_chase_atr",
        "atr_length", "atr_stop_mult", "min_stop_pct", "max_stop_pct",
        "target_r", "min_rr", "breakeven_at_r", "cooldown_bars",
    ]
    ordered = [k for k in priority if k in params and params[k] is not None]
    ordered.extend(k for k in sorted(params) if k not in priority and params[k] is not None)
    return sep.join(f"{k}={params[k]}" for k in ordered) or "None"


def time_bucket(bar_time: str) -> str:
    """Bucket HH:MM IST timestamps into Morning, Midday, Afternoon, or Post-Close."""
    if bar_time < "11:30":
        return "Morning (09:15 - 11:30)"
    if bar_time < "13:30":
        return "Midday (11:30 - 13:30)"
    if bar_time <= "15:30":
        return "Afternoon (13:30 - 15:30)"
    return "Post-Close (> 15:30)"


def _derive_scans_meta(docs: list[dict], index_scans: list[dict] | None = None) -> list[dict]:
    """Build chronological scan metadata rows from INDEX.json entries or full scan docs."""
    by_bar = {m.get("bar_time"): m for m in (index_scans or []) if m.get("bar_time")}
    meta_rows = []
    for d in docs:
        bt = d.get("bar_time", "-")
        existing = by_bar.get(bt)
        if existing:
            meta_rows.append(existing)
            continue
        fc = d.get("funnel_counts", {})
        sigs = d.get("signals_section", [])
        passed = sum(1 for s in sigs if s.get("status") == "would trade")
        ev = len(sigs)
        meta_rows.append({
            "scan_id": d.get("scan_id", ""),
            "scan_file": d.get("scan_file", "-"),
            "day": d.get("day", ""),
            "bar_time": bt,
            "checked_at": d.get("checked_at", "-"),
            "duration_ms": int(d.get("duration_ms") or 0),
            "mode": d.get("mode", "dryrun"),
            "regime": d.get("market_calculation", {}).get("regime", "-"),
            "kept": int(fc.get("prefilter_kept") or len(d.get("all_stocks_table", []))),
            "armed": int(fc.get("armed") or 0),
            "signals_evaluated": int(fc.get("signals_evaluated", ev)),
            "signals_passed": int(fc.get("signals_passed", passed)),
            "signals_rejected": int(fc.get("signals_rejected", max(0, ev - passed))),
            "symbols": [f"{s.get('signal_no')} ({s.get('status')})" for s in sigs],
        })
    return sorted(meta_rows, key=lambda x: x.get("bar_time", ""))


def _compile_bottleneck_rows(all_signals: list[tuple]) -> list[dict[str, Any]]:
    """Aggregate pass/fail counts per check step across all evaluated signals."""
    step_stats: dict[int, dict[str, Any]] = {}
    for bt, _, _, s in all_signals:
        for c in s.get("checks", []):
            st = int(c.get("step") or 0)
            ent = step_stats.setdefault(
                st,
                {"step": st, "name": c.get("name", f"Check {st}"), "pass": 0, "fail": 0, "pre_fail": 0, "post_fail": 0},
            )
            if c.get("passed"):
                ent["pass"] += 1
            else:
                ent["fail"] += 1
                ent["pre_fail" if bt <= "14:15" else "post_fail"] += 1

    bottleneck_rows = []
    for st in sorted(step_stats.keys()):
        e = step_stats[st]
        tot = e["pass"] + e["fail"]
        pct = (e["pass"] / tot * 100.0) if tot else 0.0
        if e["fail"] == 0:
            insight, severity = "100% pass - koi rukawat nahi aayi", "pass"
        elif pct < 25.0:
            insight = f"MAIN BOTTLENECK ({e['fail']} fails: {e['pre_fail']} <=14:15, {e['post_fail']} >14:15)"
            severity = "fail"
        else:
            insight = f"Moderate filter ({e['fail']} fails: {e['pre_fail']} <=14:15, {e['post_fail']} >14:15)"
            severity = "warn"
        bottleneck_rows.append({
            "step": e["step"], "name": e["name"], "pass": e["pass"], "fail": e["fail"],
            "pct": pct, "insight": insight, "severity": severity,
        })
    return bottleneck_rows


def _compile_executive_summary(
    day: str,
    sorted_docs: list[dict],
    all_signals: list[tuple],
    activity_items: list[dict] | None,
) -> dict[str, Any]:
    """Compile Section 1 executive KPIs, time-of-day buckets, and check bottleneck stats."""
    act_lines_day = [it.get("text", "") for it in (activity_items or []) if day in str(it.get("text", ""))]
    dry_complete_lines = [t for t in act_lines_day if "Dry run complete" in t]
    trade_lines = [t for t in act_lines_day if ("OPENED" in t or "CLOSED" in t or "breakeven" in t)]

    sim_lines = []
    if trade_lines or dry_complete_lines:
        for t in reversed(trade_lines):
            sim_lines.append(f"Trade Event: {t}")
        for t in dry_complete_lines[:2]:
            sim_lines.append(f"Session Summary Log: {t}")
    else:
        sim_lines.append(
            "Is testing window me 0 signals ne 8/8 checks pass kiye, isliye 0 simulated paper orders open hue (Net P&L: Rs.0.00 / 0.00R)."
        )

    reg_counts = Counter(d.get("market_calculation", {}).get("regime", "-") for d in sorted_docs)
    regimes_observed_str = ", ".join(f"{k}:{v}" for k, v in reg_counts.items())

    buckets, bucket_pass, bucket_scans = Counter(), Counter(), Counter()
    for d in sorted_docs:
        bucket_scans[time_bucket(d.get("bar_time", ""))] += 1
    for bt, _, _, s in all_signals:
        tb = time_bucket(bt)
        buckets[tb] += 1
        if s.get("status") == "would trade":
            bucket_pass[tb] += 1

    tod_order = ["Morning (09:15 - 11:30)", "Midday (11:30 - 13:30)", "Afternoon (13:30 - 15:30)", "Post-Close (> 15:30)"]
    tod_rows = []
    for tb in tod_order:
        sc, sg, ps = bucket_scans.get(tb, 0), buckets.get(tb, 0), bucket_pass.get(tb, 0)
        if sc or sg:
            tod_rows.append([tb, str(sc), str(sg), str(ps), str(sg - ps), f"{(ps / sg * 100 if sg else 0):.1f}%"])

    return {
        "has_trade_outcome": bool(trade_lines or dry_complete_lines),
        "sim_lines": sim_lines,
        "regimes_observed_str": regimes_observed_str,
        "tod_rows": tod_rows,
        "bottleneck_rows": _compile_bottleneck_rows(all_signals),
    }


def _compile_regime_dissection(sorted_docs: list[dict], scan_count: int) -> tuple[list[str], list[dict]]:
    """Compile Section 2 regime quirks and per-bar market regime table rows."""
    low_adx_trend = [
        d for d in sorted_docs
        if (d.get("market_calculation", {}).get("adx14") or 99) < 20
        and d.get("market_calculation", {}).get("regime") != "CHOPPY"
    ]
    mismatch_raw = [
        d for d in sorted_docs
        if d.get("market_calculation", {}).get("regime") != d.get("market_calculation", {}).get("raw_regime")
    ]
    else_choppy = [
        d for d in sorted_docs
        if d.get("market_calculation", {}).get("raw_regime") == "CHOPPY"
        and (
            (1 if (d.get("market_calculation", {}).get("adx14") or 99) < 20 else 0)
            + (1 if (d.get("market_calculation", {}).get("crosses") or 0) >= 4 else 0)
            + (
                1
                if d.get("market_calculation", {}).get("breadth") is not None
                and 0.80 <= d.get("market_calculation", {}).get("breadth") <= 1.25
                else 0
            )
        ) < 2
    ]

    quirk_lines = [
        f"1. Low-ADX Trend Calls: Is period me {len(low_adx_trend)}/{scan_count} scans me ADX(14) < 20 tha, fir bhi engine ne market ko TREND mana (kyunki Crosses < 4 aur Breadth 0.80-1.25 ke bahar tha, so sirf 1/3 choppy vote laga).",
        f"2. Raw vs Active (2-Bar Delay): {len(mismatch_raw)}/{scan_count} scans me Raw Regime Active Regime se alag tha ({', '.join(d['bar_time'] + ' (' + d['market_calculation']['regime'] + ' vs raw ' + d['market_calculation']['raw_regime'] + ')' for d in mismatch_raw) or 'None'}).",
        f"3. 'Else' Branch CHOPPY Triggers: {len(else_choppy)}/{scan_count} scans me Choppy Votes < 2 hone ke bawajood Raw=CHOPPY aaya kyunki NIFTY Close Session Mean ke doosri taraf gaya jabki Breadth alag side thi ({', '.join(d['bar_time'] for d in else_choppy) or 'None'}).",
        "4. Note on Missing Bar Gaps: Jahan 5m bar par 0 stocks ARMED the (ya regime CHOPPY tha), wahan S3 me alag signal-scan JSON save nahi hota (isliye activity feed me unka summary dikhta hai, aur last bar hamesha save hota hai).",
    ]

    reg_rows = []
    for d in sorted_docs:
        mc = d.get("market_calculation", {})
        act, raw = mc.get("regime", "-"), mc.get("raw_regime", "-")
        npct, adx, sm, cr, br = mc.get("nifty_pct"), mc.get("adx14"), mc.get("session_mean"), mc.get("crosses"), mc.get("breadth")
        reg_rows.append({
            "bar_time": d.get("bar_time", "-"),
            "nifty_str": f"{npct:+.2f}%" if npct is not None else "-",
            "adx_str": f"{adx:.2f}" if adx is not None else "-",
            "sm_str": f"{sm:.1f}" if sm is not None else "-",
            "cross_str": str(cr if cr is not None else "-"),
            "breadth_str": f"{br:.3f} ({mc.get('advancers')}/{mc.get('decliners')})" if br is not None else "-",
            "act": act,
            "raw": raw,
            "kya": f"Active: {act}\n(Raw: {raw})",
            "why": describe_regime_why(mc),
        })
    return quirk_lines, reg_rows


def _compile_sector_dissection(sorted_docs: list[dict], pass_docs: list[dict]) -> tuple[list[list[str]], list[dict]]:
    """Compile Section 3 sector frequency summary and key-bar snapshots."""
    sec_freq: dict[str, dict[str, Any]] = {}
    for d in sorted_docs:
        for sr in d.get("sectors_calculation", []):
            e = sec_freq.setdefault(sr["sector"], {"STRONG": 0, "WEAK": 0, "NEUTRAL": 0, "rs_list": []})
            mk = sr.get("mark") or "NEUTRAL"
            e[mk] = e.get(mk, 0) + 1
            e["rs_list"].append(float(sr.get("rs_pct") or 0.0))

    sector_summary_rows = []
    for nm, e in sorted(
        sec_freq.items(),
        key=lambda kv: sum(kv[1]["rs_list"]) / max(1, len(kv[1]["rs_list"])),
        reverse=True,
    ):
        rsl = e["rs_list"]
        avg_rs = sum(rsl) / max(1, len(rsl))
        sector_summary_rows.append([
            nm, str(e["STRONG"]), str(e["WEAK"]), str(e["NEUTRAL"]),
            f"{min(rsl):+.2f}% to {max(rsl):+.2f}%" if rsl else "-", f"{avg_rs:+.2f}%",
        ])

    mid_doc = pass_docs[0] if pass_docs else sorted_docs[len(sorted_docs) // 2]
    snap_docs, seen_bt = [], set()
    for d in [sorted_docs[0], mid_doc, sorted_docs[-1]]:
        bt = d.get("bar_time")
        if bt not in seen_bt:
            seen_bt.add(bt)
            snap_docs.append(d)

    sector_snapshots = []
    for sd in snap_docs:
        npct = sd.get("market_calculation", {}).get("nifty_pct") or 0.0
        reg_act = sd.get("market_calculation", {}).get("regime", "-")
        rows = [
            {
                "rank": f"#{sr.get('rank', '-')}",
                "sector": sr.get("sector", "-"),
                "members": str(sr.get("members", "-")),
                "ret_str": f"{float(sr.get('return_pct') or 0):+.2f}%",
                "rs_str": f"{float(sr.get('rs_pct') or 0):+.2f}%",
                "mark": sr.get("mark") or "NEUTRAL",
                "why": describe_sector_why(sr, npct),
            }
            for sr in sd.get("sectors_calculation", [])
        ]
        sector_snapshots.append({
            "bar_time": sd.get("bar_time", "-"), "regime": reg_act, "nifty_pct": npct, "rows": rows,
        })
    return sector_summary_rows, sector_snapshots


def _compile_scanner_funnel(sorted_docs: list[dict], pass_docs: list[dict], kept_per_scan: int) -> dict[str, Any]:
    """Compile Section 4 scanner funnel summary, armed leaderboards, and all-stock dissection rows."""
    focus_doc = sorted_docs[-1]
    inactive_stages = {"REGIME_CHOPPY", "OUTSIDE_ENTRY_WINDOW", "ALREADY_OPEN", "TRADED_TODAY"}
    if all(r.get("stage") in inactive_stages for r in focus_doc.get("all_stocks_table", [])) and pass_docs:
        focus_doc = pass_docs[0]
        focus_note = (
            f"Showing active TREND scan @ {focus_doc['bar_time']} "
            f"(kyunki closing scan @ {sorted_docs[-1]['bar_time']} par koi actionable candidate nahi tha)."
        )
    else:
        focus_note = f"Showing full {kept_per_scan}-stock dissection for closing scan @ {focus_doc['bar_time']} IST."

    arm_freq, short_freq = Counter(), Counter()
    for d in sorted_docs:
        for r in d.get("all_stocks_table", []):
            if r.get("stage") == "ARMED":
                arm_freq[r["symbol"]] += 1
            elif r.get("stage") == "SHORTLIST":
                short_freq[r["symbol"]] += 1

    stock_rows = []
    for r in focus_doc.get("all_stocks_table", []):
        ltp_s = f"{r['ltp']:.2f}" if r.get("ltp") is not None else "-"
        stock_rows.append({
            "try_order": f"#{r.get('try_order', '-')}",
            "symbol": r.get("symbol", "-"),
            "sector": r.get("sector", "-"),
            "sector_mark": r.get("sector_mark", "-"),
            "stage": r.get("stage", "-"),
            "ltp_s": ltp_s,
            "pdh": r.get("pdh", "-"),
            "pdl": r.get("pdl", "-"),
            "atr": r.get("atr", "-"),
            "why_not_taken": r.get("why_not_taken", ""),
            "min_condition": r.get("min_condition", ""),
        })

    return {
        "focus_bar_time": focus_doc.get("bar_time", "-"),
        "focus_note": focus_note,
        "focus_funnel": focus_doc.get("funnel_counts", {}),
        "top_arm_txt": ", ".join(f"{sym} ({cnt}x)" for sym, cnt in arm_freq.most_common(12)) or "None",
        "top_short_txt": ", ".join(f"{sym} ({cnt}x)" for sym, cnt in short_freq.most_common(12)) or "None",
        "stock_rows": stock_rows,
    }


def _compile_signal_cards(day: str, all_signals: list[tuple]) -> list[dict]:
    """Compile Section 5 chronological signal-by-signal check cards."""
    signal_cards = []
    for s_idx, (bt, sfile, _, sig) in enumerate(all_signals, 1):
        status = (sig.get("status") or "rejected").upper()
        is_pass = sig.get("status") == "would trade"
        checks = sig.get("checks") or []
        p_cnt = sig.get("passed_checks", sum(1 for c in checks if c.get("passed")))
        t_cnt = sig.get("total_checks", len(checks))
        f_cnt = sig.get("failed_checks", t_cnt - p_cnt)
        rr = sig.get("rr_ratio")
        qty_s = sig.get("qty") if sig.get("qty") is not None else "-"
        sl_s = f"Rs.{sig['stop_loss']:.2f}" if sig.get("stop_loss") is not None else "-"
        tgt_s = f"Rs.{sig['target']:.2f}" if sig.get("target") is not None else "-"
        ent_s = f"Rs.{sig['entry_price']:.2f}" if sig.get("entry_price") is not None else "-"
        rr_part = (
            f" | R:R 1:{rr:.2f} | Risk Rs.{sig['risk_rs']:.0f} -> Reward Rs.{sig['reward_rs']:.0f}"
            if (rr is not None and sig.get("risk_rs") is not None and sig.get("reward_rs") is not None)
            else ""
        )
        if is_pass:
            kya_kyun = f"Kya & Kyun Samjha (PASSED): {sig.get('reason')}"
        else:
            freasons = list(sig.get("failed_reasons") or [])
            sig_reason = str(sig.get("reason") or "").strip()
            joined = " | ".join(freasons)
            if sig_reason and sig_reason not in joined:
                freasons.insert(0, sig_reason)
            if not freasons:
                freasons = ["-"]
            kya_kyun = f"Kya & Kyun Samjha (FAILED {f_cnt}/{t_cnt}): " + " | ".join(freasons)

        chk_list = [
            {
                "step": f"#{c.get('step')}",
                "name": c.get("name", "-"),
                "passed": bool(c.get("passed")),
                "result": "PASS" if c.get("passed") else "FAIL",
                "actual": c.get("actual", "-"),
                "required": c.get("required", "-"),
                "why_failed": "-" if c.get("passed") else (c.get("why_failed") or sig.get("reason", "-")),
            }
            for c in checks
        ]

        signal_cards.append({
            "idx": s_idx,
            "bar_time": bt,
            "scan_file": sfile,
            "signal_no": sig.get("signal_no", "-"),
            "signal_id": sig.get("signal_id", "-"),
            "symbol": sig.get("symbol", "-"),
            "sector": sig.get("sector", "-"),
            "side": sig.get("side", "-"),
            "status": status,
            "is_pass": is_pass,
            "p_cnt": p_cnt,
            "t_cnt": t_cnt,
            "f_cnt": f_cnt,
            "id_line": f"Full ID: {sig.get('signal_id')}  |  Micro S3 File: scans/{day}/{sfile}",
            "specs_line": (
                f"Order Specs: Qty {qty_s} | Entry {ent_s} | SL {sl_s} | Target {tgt_s}{rr_part} | "
                f"1-Bar Slot Vol {sig.get('slot_mult', '-')}x | Day RVOL {sig.get('rvol', '-')}x"
            ),
            "kya_kyun_line": kya_kyun,
            "checks": chk_list,
        })
    return signal_cards


def compile_macro_data(
    day: str,
    docs: list[dict],
    activity_items: list[dict] | None = None,
    bucket: str = "",
    region: str = "ap-south-2",
    cross_day_note: str = "",
    index_scans: list[dict] | None = None,
) -> dict[str, Any]:
    """Compile all 6 sections of Macro report data from Micro docs and activity log."""
    bucket = bucket or os.getenv("S3_BUCKET_NAME", "")
    sorted_docs = sorted(docs, key=lambda d: d.get("bar_time", ""))
    if not sorted_docs:
        raise ValueError(f"No scan documents provided for {day}")

    start_hhmm = sorted_docs[0].get("bar_time", "09:15")
    end_hhmm = sorted_docs[-1].get("bar_time", "15:30")
    scan_count = len(sorted_docs)

    all_signals = [
        (d.get("bar_time", "-"), d.get("scan_file", "-"), d.get("market_calculation", {}), s)
        for d in sorted_docs
        for s in d.get("signals_section", [])
    ]
    sig_count = len(all_signals)
    pass_count = sum(1 for _, _, _, s in all_signals if s.get("status") == "would trade")
    base_name, md_file, pdf_file = make_macro_filenames(
        day, start_hhmm, end_hhmm, scan_count, sig_count, pass_count
    )

    last_doc = sorted_docs[-1]
    strat = last_doc.get("strategy", {}) or {}
    kept_per_scan = int(
        last_doc.get("funnel_counts", {}).get("prefilter_kept")
        or len(last_doc.get("all_stocks_table", []))
        or 72
    )
    uni_total = int(last_doc.get("funnel_counts", {}).get("universe_total") or 104)

    pass_docs = [d for d in sorted_docs if any(s.get("status") == "would trade" for s in d.get("signals_section", []))]
    exec_summary = _compile_executive_summary(day, sorted_docs, all_signals, activity_items)
    quirk_lines, reg_rows = _compile_regime_dissection(sorted_docs, scan_count)
    sector_summary_rows, sector_snapshots = _compile_sector_dissection(sorted_docs, pass_docs)
    funnel_data = _compile_scanner_funnel(sorted_docs, pass_docs, kept_per_scan)
    signal_cards = _compile_signal_cards(day, all_signals)
    scans_meta = _derive_scans_meta(sorted_docs, index_scans=index_scans)

    return {
        "day": day,
        "start_hhmm": start_hhmm,
        "end_hhmm": end_hhmm,
        "scan_count": scan_count,
        "sig_count": sig_count,
        "pass_count": pass_count,
        "rej_count": sig_count - pass_count,
        "kept_per_scan": kept_per_scan,
        "universe_total": uni_total,
        "base_name": base_name,
        "md_file": md_file,
        "pdf_file": pdf_file,
        "bucket": bucket,
        "region": region,
        "cross_day_note": cross_day_note or f"Compiled from {scan_count} Micro 5m S3 scans for {day} ({start_hhmm}-{end_hhmm} IST).",
        "strategy": strat,
        "risk": strat.get("risk", {}) or {},
        "params": strat.get("params", {}) or {},
        "regimes_list": strat.get("regimes") or ["TREND_UP", "TREND_DOWN"],
        **exec_summary,
        "quirk_lines": quirk_lines,
        "reg_rows": reg_rows,
        "sector_summary_rows": sector_summary_rows,
        "sector_snapshots": sector_snapshots,
        **funnel_data,
        "signal_cards": signal_cards,
        "scans_meta": scans_meta,
    }
