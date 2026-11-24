"""GitHub-Flavored Markdown renderer for compiled Macro Dry-Run report data."""
from typing import Any

from engine.macro_compiler import format_strategy_params_summary


def _md_cell(val: Any) -> str:
    """Escape pipes and collapse newlines cleanly for Markdown table cells."""
    if val is None:
        return "-"
    s = str(val).strip()
    if not s:
        return "-"
    return s.replace("|", "\\|").replace("\r\n", "\n").replace("\n", "<br>")


def _md_table(headers: list[str], rows: list[list[Any]], aligns: list[str] | None = None) -> list[str]:
    """Render a GitHub-Flavored Markdown table from headers and row values."""
    lines = ["| " + " | ".join(_md_cell(h) for h in headers) + " |"]
    seps = []
    for i in range(len(headers)):
        al = aligns[i] if aligns and i < len(aligns) else "L"
        seps.append("---:" if al == "R" else (":---:" if al == "C" else ":---"))
    lines.append("| " + " | ".join(seps) + " |")
    for row in rows:
        lines.append("| " + " | ".join(_md_cell(v) for v in row) + " |")
    lines.append("")
    return lines


def _render_md_header_and_config(data: dict[str, Any]) -> list[str]:
    day = data["day"]
    start_hhmm, end_hhmm = data["start_hhmm"], data["end_hhmm"]
    strat, risk, params = data["strategy"], data["risk"], data["params"]
    lines = [
        f"# AWS S3 MACRO COMPILED DRY-TESTING REPORT — {day} ({start_hhmm} to {end_hhmm} IST)",
        "",
        (
            f"> **Mode:** `DRYRUN` | **Testing Date:** `{day}` | **Window:** `{start_hhmm} IST` to `{end_hhmm} IST` | "
            f"**S3 Bucket:** `{data['bucket']}` (`{data['region']}`)"
        ),
        "",
        "## Architecture, File Naming & Strategy Configuration",
        "",
        f"- **Macro PDF File (Compiled):** `scans/{day}/{data['pdf_file']}`",
        f"- **Macro Markdown File (Compiled):** `scans/{day}/{data['md_file']}`",
        (
            f"- **Micro S3 Files (Alag-Alag Har 5m Candle):** `scans/{day}/<HH-MM>_Scan_{data['kept_per_scan']}Stocks_<S>Signals_<P>Passed.json` "
            f"(Total `{data['scan_count']}` Micro JSON files)"
        ),
        (
            "- **Live vs Dry Testing Rule:** Live trading candle-by-candle real time chalta hai, isliye live me sirf Micro files banti hain (Macro nahi). "
            "Dry Testing me poora date + time period replay hota hai, isliye Micro files ke saath ye Macro `.md` + `.pdf` files banti hain."
        ),
        f"- **Context Note:** {data['cross_day_note']}",
        "",
        f"### Strategy: `{strat.get('name', 'pdh_breakout')}` (`{strat.get('file', 'strategies/pdh_breakout.py')}`)",
        "",
        (
            f"- **Timeframe / Lookback:** `{strat.get('timeframe', '5m')}` | Lookback `{strat.get('lookback_bars', 50)}` bars | "
            f"Sides `{', '.join(strat.get('sides', ['LONG', 'SHORT']))}` | Active Regimes `{', '.join(data['regimes_list'])}` (`CHOPPY` blocked)"
        ),
        f"- **Strategy Params:** `{format_strategy_params_summary(params, sep='`, `')}`",
        (
            f"- **Risk Rules:** Capital `Rs.{risk.get('capital_rs', 50000):,.0f}` | Product `{risk.get('product', 'MIS')}` (`{risk.get('leverage', 5)}x`) | "
            f"Risk/Trade `Rs.{risk.get('risk_per_trade_rs', 500):,.0f}` (Min `Rs.{risk.get('min_achievable_risk_rs', 300):,.0f}`) | "
            f"Notional Cap `Rs.{risk.get('notional_cap_rs', 83333):,.0f}` | Max Open `{risk.get('max_open_positions', 3)}` | "
            f"Max/Sector `{risk.get('max_positions_per_sector', 2)}` | Max/Day `{risk.get('max_trades_per_day', 6)}` | "
            f"Daily Loss Limit `Rs.{risk.get('daily_loss_limit_rs', 1500):,.0f}`"
        ),
        "",
    ]
    return lines


def _render_md_section1_summary(data: dict[str, Any]) -> list[str]:
    sig_count, pass_count, rej_count = data["sig_count"], data["pass_count"], data["rej_count"]
    lines = ["## 1. Macro Executive Summary & 8-Check Bottleneck Analysis", ""]
    kpi_rows = [
        ["Testing Date & Window", f"{data['day']} ({data['start_hhmm']} - {data['end_hhmm']} IST)", "Micro S3 Scans Compiled", f"{data['scan_count']} JSON files ({data['kept_per_scan']} kept stocks/scan)"],
        ["Total Signals Evaluated", f"{sig_count} signals", "Passed (WOULD TRADE)", f"{pass_count} signal(s) ({(pass_count / sig_count * 100 if sig_count else 0):.1f}%)"],
        ["Rejected Signals", f"{rej_count} signals ({(rej_count / sig_count * 100 if sig_count else 0):.1f}%)", "Regimes Observed", data["regimes_observed_str"]],
    ]
    lines.extend(_md_table(["Metric", "Value", "Metric", "Value"], kpi_rows))
    lines.extend(["### Simulated Trade Execution & Outcome", ""])
    lines.extend(f"- {sl}" for sl in data["sim_lines"])
    lines.append("")

    if data["tod_rows"]:
        lines.extend(["### Time-of-Day Breakdown (IST)", ""])
        lines.extend(_md_table(
            ["Time Period (IST)", "S3 Scans", "Signals Eval", "Passed", "Rejected", "Pass %"],
            data["tod_rows"],
            aligns=["L", "R", "R", "R", "R", "R"],
        ))
    if data["bottleneck_rows"]:
        lines.extend(["### 8-Check Bottleneck Analysis (All Signals Combined)", ""])
        bn_md_rows = [
            [f"#{r['step']}", r["name"], str(r["pass"]), str(r["fail"]), f"{r['pct']:.1f}%", r["insight"]]
            for r in data["bottleneck_rows"]
        ]
        lines.extend(_md_table(
            ["Step", "Check Name", "Passed", "Failed", "Pass %", "Kya Samjha (Bottleneck Insight)"],
            bn_md_rows,
            aligns=["C", "L", "R", "R", "R", "L"],
        ))
    return lines


def _render_md_section2_regime(data: dict[str, Any]) -> list[str]:
    lines = [
        "## 2. Market Regime Dissection — Engine Ne Market Ko 'Kya Samjha' Aur 'Kyun Samjha'",
        "",
        "### Box A: Engine Ka Current Formula / Approach (`engine/regime.py` + `config.yaml`)",
        "",
        "1. **ADX(14) on 5m NIFTY:** Agar `ADX < 20` ho → Weak Trend / Choppy Vote #1.",
        "2. **Session Mean & Crosses(12):** Typical Price `(H+L+C)/3` ka expanding mean from `09:15`. Last 12 bars me close `>= 4` baar Session Mean cross kare → Choppy Vote #2.",
        "3. **Universe Breadth (Adv/Dec vs PDC):** Agar `0.80 <= Breadth <= 1.25` ho → Choppy Vote #3 (`>1.0` Bullish, `<1.0` Bearish).",
        "4. **Decision Rule:** Agar `>= 2` Choppy Votes lage → `Raw = CHOPPY`. Warna agar `NIFTY Close > Session Mean & Breadth > 1.0` → `Raw = TREND_UP`; agar `NIFTY Close < Session Mean & Breadth < 1.0` → `Raw = TREND_DOWN`; warna (dono disagree karein) → `Raw = CHOPPY`.",
        "5. **2-Bar Confirmation:** Active Regime tabhi badalta hai jab naya Raw Regime lagatar `2` consecutive 5m bars (`confirm_bars=2`) par aaye.",
        "",
        "### Box B: Real Data Se Nikle Key Approach Insights (Baad Me Tune Karne Ke Liye)",
        "",
    ]
    lines.extend(f"- {ql}" for ql in data["quirk_lines"])
    lines.append("")
    reg_md_rows = [
        [r["bar_time"], r["nifty_str"], r["adx_str"], r["sm_str"], r["cross_str"], r["breadth_str"], r["kya"], r["why"]]
        for r in data["reg_rows"]
    ]
    lines.extend(_md_table(
        ["Time", "NIFTY%", "ADX14", "SessMean", "Cross", "Breadth (A/D)", "Kya Samjha", "Kyun Samjha (Exact Inputs & Rule)"],
        reg_md_rows,
        aligns=["C", "R", "R", "R", "C", "C", "L", "L"],
    ))
    return lines


def _render_md_section3_sectors(data: dict[str, Any]) -> list[str]:
    lines = [
        "## 3. Sector Rotation Dissection — Engine Ne Sectors Ko 'Kya Samjha' Aur 'Kyun Samjha'",
        "",
        "> `Sector Return % = median(member return vs PDC)` | `RS % = Sector Return % - NIFTY %` | `RS >= +0.25% = STRONG`, `RS <= -0.25% = WEAK`.",
        "",
    ]
    lines.extend(_md_table(
        ["Sector (Eligible)", "STRONG Scans", "WEAK Scans", "NEUTRAL Scans", "RS % Range (Period)", "Avg RS %"],
        data["sector_summary_rows"],
        aligns=["L", "R", "R", "R", "C", "R"],
    ))
    for snap in data["sector_snapshots"]:
        lines.append(f"### Sector Snapshot @ {snap['bar_time']} IST | Regime: `{snap['regime']}` | NIFTY: `{snap['nifty_pct']:+.2f}%`")
        lines.append("")
        snap_md_rows = [
            [r["rank"], r["sector"], r["members"], r["ret_str"], r["rs_str"], r["mark"], r["why"]]
            for r in snap["rows"]
        ]
        lines.extend(_md_table(
            ["Rank", "Sector", "Stocks", "Med Ret%", "RS %", "Kya Samjha", "Kyun Samjha (RS Formula & Cut)"],
            snap_md_rows,
            aligns=["C", "L", "R", "R", "R", "C", "L"],
        ))
    return lines


def _render_md_section4_funnel(data: dict[str, Any]) -> list[str]:
    kept_n, fc = data["kept_per_scan"], data["focus_funnel"]
    sl_n = int(fc.get("shortlist_size") or 15)
    extra_parts = []
    if fc.get("already_open"):
        extra_parts.append(f"Already Open `{fc['already_open']}`")
    if fc.get("traded_today"):
        extra_parts.append(f"Traded Today `{fc['traded_today']}`")
    if fc.get("outside_window"):
        extra_parts.append(f"Outside Window `{fc['outside_window']}`")
    extra_txt = (" -> " + " -> ".join(extra_parts)) if extra_parts else ""
    lines = [
        f"## 4. Scanner Funnel & Complete {kept_n}-Stock Dissection ('Kya Samjha' & 'Kyun Samjha')",
        "",
        f"> {data['focus_note']}",
        "",
        (
            f"- **Funnel @ {data['focus_bar_time']}:** Universe `{fc.get('universe_total', data['universe_total'])}` -> "
            f"Kept `{fc.get('prefilter_kept', kept_n)}` (Dropped `{fc.get('prefilter_dropped', 0)}`){extra_txt} -> "
            f"Sector Filtered `{fc.get('sector_filtered', 0)}` -> Far (>0.5 ATR) `{fc.get('far_from_level', 0)}` -> "
            f"Outside Top-{sl_n} `{fc.get('near_level', 0)}` -> Shortlisted `{fc.get('shortlisted', 0)}` -> "
            f"Armed `{fc.get('armed', 0)}` -> Evaluated `{fc.get('signals_evaluated', 0)}` (`{fc.get('signals_passed', 0)}` Passed)"
        ),
        f"- **Most Frequently ARMED Stocks ({data['scan_count']} Scans):** {data['top_arm_txt']}",
        f"- **Most Frequently SHORTLISTED (Near Arm) Stocks:** {data['top_short_txt']}",
        "",
    ]
    stock_md_rows = [
        [
            r["try_order"],
            f"{r['symbol']}\n({r['sector']}: {r['sector_mark']})",
            r["stage"],
            f"LTP: {r['ltp_s']}\nPDH: {r['pdh']}\nPDL: {r['pdl']}\nATR: {r['atr']}",
            f"{r['why_not_taken']}\n[Min Cond: {r['min_condition']}]",
        ]
        for r in data["stock_rows"]
    ]
    lines.extend(_md_table(
        ["Try#", "Symbol (Sector)", "Stage (Kya)", "Levels (Rs.)", "Kyun Samjha (Why Taken / Why Not Taken) + Min Condition"],
        stock_md_rows,
        aligns=["C", "L", "C", "L", "L"],
    ))
    return lines


def _render_md_section5_signals(data: dict[str, Any]) -> list[str]:
    sig_count = data["sig_count"]
    lines = [f"## 5. Complete Chronological Signal-by-Signal Dissection (All {sig_count} Signals)", ""]
    if not data["signal_cards"]:
        return lines + ["_Is testing window me 0 signals evaluate hue._", ""]
    for sc in data["signal_cards"]:
        lines.extend([
            f"### [{sc['idx']}/{sig_count}] {sc['signal_no']} ({sc['symbol']} | {sc['sector']} | {sc['side']}) — **{sc['status']}** ({sc['p_cnt']}/{sc['t_cnt']} Pass, {sc['f_cnt']} Fail)",
            "",
            f"- {sc['id_line']}",
            f"- {sc['specs_line']}",
            f"- **{sc['kya_kyun_line']}**",
            "",
        ])
        chk_md_rows = [
            [c["step"], c["name"], c["result"], c["actual"], c["required"], c["why_failed"]]
            for c in sc["checks"]
        ]
        lines.extend(_md_table(
            ["#", "Check", "Result", "Actual", "Minimum Required", "Why Failed"],
            chk_md_rows,
            aligns=["C", "L", "C", "L", "L", "L"],
        ))
    return lines


def _render_md_section6_inventory(data: dict[str, Any]) -> list[str]:
    lines = [f"## 6. Complete AWS S3 Micro Scan File Inventory ({data['scan_count']} Compiled Micro Files)", ""]
    inv_md_rows = []
    for m in data["scans_meta"]:
        ps = int(m.get("signals_passed") or 0)
        ev = int(m.get("signals_evaluated") or 0)
        syms = ", ".join(m.get("symbols") or []) or "-"
        inv_md_rows.append([
            m.get("bar_time", "-"), m.get("scan_file", "-"), m.get("checked_at", "-"),
            f"{m.get('duration_ms', 0)} ms", m.get("regime", "-"), str(m.get("armed", 0)),
            f"{ev} ({ps}P / {m.get('signals_rejected', 0)}R)", syms,
        ])
    lines.extend(_md_table(
        ["Bar", "Micro S3 File Name", "Checked", "Speed", "Regime", "Arm", "Eval (P/R)", "Evaluated Signals"],
        inv_md_rows,
        aligns=["C", "L", "C", "R", "L", "R", "C", "L"],
    ))
    return lines


def render_macro_markdown(data: dict[str, Any]) -> str:
    """Render all 6 sections of compiled Macro dry-run data into GitHub-Flavored Markdown."""
    lines: list[str] = []
    lines.extend(_render_md_header_and_config(data))
    lines.extend(_render_md_section1_summary(data))
    lines.extend(_render_md_section2_regime(data))
    lines.extend(_render_md_section3_sectors(data))
    lines.extend(_render_md_section4_funnel(data))
    lines.extend(_render_md_section5_signals(data))
    lines.extend(_render_md_section6_inventory(data))
    return "\n".join(lines)
