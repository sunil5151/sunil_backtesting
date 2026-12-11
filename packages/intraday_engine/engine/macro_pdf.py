"""Visual A4 Giant PDF renderer for compiled Macro Dry-Run report data."""
from typing import Any

from fpdf import FPDF

from engine.macro_compiler import format_strategy_params_summary


def safe(text: Any) -> str:
    """Convert text to clean Latin-1 ASCII-safe string for standard PDF Helvetica font."""
    if text is None:
        return "-"
    s = str(text)
    repl = {
        "₹": "Rs.", "→": "->", "←": "<-", "↔": "<->", "±": "+/-",
        "–": "-", "—": "-", "−": "-", "≥": ">=", "≤": "<=",
        "×": "x", "•": "*", "·": "|", "“": '"', "”": '"',
        "‘": "'", "’": "'", "…": "...", "\u00a0": " ",
    }
    for k, v in repl.items():
        s = s.replace(k, v)
    return s.encode("latin-1", "replace").decode("latin-1")


class MacroReportPDF(FPDF):
    """A4 PDF layout helper with repeating table headers, safe wrapping, and color-coded boxes."""

    def __init__(self, day: str, start_hhmm: str, end_hhmm: str, scan_count: int, sig_count: int, pass_count: int, bucket: str, region: str):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.day = day
        self.start_hhmm = start_hhmm
        self.end_hhmm = end_hhmm
        self.scan_count = scan_count
        self.sig_count = sig_count
        self.pass_count = pass_count
        self.bucket = bucket
        self.region = region
        self.set_margins(12, 14, 12)
        self.set_auto_page_break(auto=True, margin=14)
        self.alias_nb_pages()

    def header(self):
        if self.page_no() == 1:
            return
        self.set_y(6)
        self.set_font("helvetica", "B", 7.5)
        self.set_text_color(70, 82, 100)
        self.cell(
            0, 4,
            safe(
                f"AWS S3 MACRO COMPILED DRY-TEST REPORT | Date: {self.day} | "
                f"Window: {self.start_hhmm} - {self.end_hhmm} IST | "
                f"{self.scan_count} Scans, {self.sig_count} Signals, {self.pass_count} Passed"
            ),
            border=0, ln=1, align="L",
        )
        self.set_draw_color(205, 214, 226)
        self.line(12, 11, 198, 11)
        self.set_y(13.5)

    def footer(self):
        self.set_y(-10.5)
        self.set_draw_color(210, 218, 228)
        self.line(12, self.get_y(), 198, self.get_y())
        self.set_font("helvetica", "", 7.5)
        self.set_text_color(100, 110, 125)
        self.cell(
            130, 5,
            safe(f"S3 Bucket: {self.bucket} ({self.region}) | Mode: DRYRUN Macro Compiled | Micro JSONs kept separate"),
            border=0, align="L",
        )
        self.cell(0, 5, safe(f"Page {self.page_no()} / {{nb}}"), border=0, align="R")

    def section_banner(self, num: str, title: str, subtitle: str = ""):
        if self.get_y() > 235:
            self.add_page()
        self.ln(2)
        self.set_fill_color(22, 44, 80)
        self.set_text_color(255, 255, 255)
        self.set_font("helvetica", "B", 10.5)
        self.cell(0, 7.5, safe(f"  {num}. {title}"), border=0, ln=1, fill=True)
        if subtitle:
            self.set_fill_color(238, 243, 250)
            self.set_text_color(45, 58, 78)
            self.set_font("helvetica", "I", 8)
            self.multi_cell(0, 4.5, safe(f"  {subtitle}"), border="LRB", fill=True)
        self.ln(2)

    def info_box(self, title: str, lines: list[str], fill=(244, 247, 252), border_col=(185, 198, 218), title_col=(22, 44, 80)):
        w = 186
        self.set_font("helvetica", "B", 8.5)
        est_h = 7.0
        self.set_font("helvetica", "", 8)
        for ln in lines:
            wrapped = self.multi_cell(w - 6, 4.2, safe(ln), dry_run=True, output="LINES")
            est_h += max(1, len(wrapped)) * 4.2 + 0.6
        if self.get_y() + est_h > 280:
            self.add_page()
        y0 = self.get_y()
        self.set_fill_color(*fill)
        self.set_draw_color(*border_col)
        self.rect(12, y0, w, est_h + 2, style="DF")
        self.set_xy(15, y0 + 1.8)
        self.set_font("helvetica", "B", 8.5)
        self.set_text_color(*title_col)
        self.cell(w - 6, 4.8, safe(title), ln=1)
        self.set_font("helvetica", "", 8)
        self.set_text_color(35, 42, 54)
        for ln in lines:
            self.set_x(15)
            self.multi_cell(w - 6, 4.2, safe(ln))
            self.set_y(self.get_y() + 0.5)
        self.set_y(y0 + est_h + 4)

    def _draw_table_header(self, headers: list[str], widths: list[float], line_h: float, font_size: float):
        self.set_fill_color(32, 58, 98)
        self.set_text_color(255, 255, 255)
        self.set_draw_color(190, 200, 215)
        self.set_font("helvetica", "B", font_size)
        y_h = self.get_y()
        max_lines = 1
        hdr_lines = []
        for h_txt, cw in zip(headers, widths):
            ls = self.multi_cell(cw - 2, line_h, safe(h_txt), dry_run=True, output="LINES")
            hdr_lines.append(ls)
            max_lines = max(max_lines, len(ls))
        rh = max_lines * line_h + 2.2
        x = 12.0
        for ls, cw in zip(hdr_lines, widths):
            self.rect(x, y_h, cw, rh, style="DF")
            self.set_xy(x + 1, y_h + 1.1)
            self.multi_cell(cw - 2, line_h, "\n".join(ls), align="L")
            x += cw
        self.set_y(y_h + rh)

    def draw_table(self, headers: list[str], widths: list[float], rows: list[list], aligns: list[str] | None = None, font_size: float = 7.2, row_colors: list | None = None):
        """Draw a multi-line wrapping table with consistent row heights and page-break header repeat."""
        assert abs(sum(widths) - 186.0) < 0.2, f"Widths sum {sum(widths)} != 186"
        line_h = 3.8 if font_size <= 7.2 else 4.2

        if self.get_y() + 14 > 280:
            self.add_page()
        self._draw_table_header(headers, widths, line_h, font_size)

        for idx, row in enumerate(rows):
            self.set_font("helvetica", "", font_size)
            cell_lines = []
            max_lines = 1
            for val, cw in zip(row, widths):
                ls = self.multi_cell(cw - 2, line_h, safe(val), dry_run=True, output="LINES") or [""]
                cell_lines.append(ls)
                max_lines = max(max_lines, len(ls))
            rh = max_lines * line_h + 2.0
            if self.get_y() + rh > 281:
                self.add_page()
                self._draw_table_header(headers, widths, line_h, font_size)
                self.set_font("helvetica", "", font_size)

            y_r = self.get_y()
            bg = row_colors[idx] if (row_colors and row_colors[idx] is not None) else ((248, 250, 253) if idx % 2 == 1 else (255, 255, 255))
            x = 12.0
            self.set_draw_color(214, 221, 232)
            for c_idx, (ls, cw) in enumerate(zip(cell_lines, widths)):
                self.set_fill_color(*bg)
                self.rect(x, y_r, cw, rh, style="DF")
                self.set_text_color(30, 36, 46)
                al = aligns[c_idx] if aligns and c_idx < len(aligns) else "L"
                self.set_xy(x + 1, y_r + 1.0)
                self.multi_cell(cw - 2, line_h, "\n".join(ls), align=al)
                x += cw
            self.set_y(y_r + rh)
        self.ln(2.5)


def _render_pdf_cover_and_config(pdf: MacroReportPDF, data: dict[str, Any]) -> None:
    day = data["day"]
    start_hhmm, end_hhmm = data["start_hhmm"], data["end_hhmm"]
    kept_n, scan_count = data["kept_per_scan"], data["scan_count"]
    strat, risk, params = data["strategy"], data["risk"], data["params"]

    pdf.set_fill_color(18, 36, 66)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("helvetica", "B", 14)
    pdf.cell(0, 10, safe("  AWS S3 MACRO COMPILED DRY-TESTING REPORT (GIANT PDF)"), ln=1, fill=True)

    pdf.set_fill_color(34, 62, 106)
    pdf.set_font("helvetica", "B", 9.5)
    pdf.cell(
        0, 6.5,
        safe(f"  Testing Date: {day}  |  Testing Time Period: {start_hhmm} IST to {end_hhmm} IST  |  Mode: DRYRUN"),
        ln=1, fill=True,
    )
    pdf.ln(3)

    pdf.info_box(
        "Macro vs Micro Architecture & File Naming Convention (Sirf Dry Testing me Macro PDF + MD)",
        [
            f"Macro PDF File Name (Compiled): {data['pdf_file']}",
            f"Macro S3 Keys (PDF & MD): scans/{day}/{data['pdf_file']}  |  scans/{day}/{data['md_file']}",
            f"Micro S3 Files (Alag-Alag Har 5m Candle): scans/{day}/<HH-MM>_Scan_{kept_n}Stocks_<S>Signals_<P>Passed.json (Total {scan_count} Micro files in S3)",
            "Live vs Dry Testing Rule: Live trading candle-by-candle real time chalta hai, isliye live me sirf Micro files banti hain (Macro nahi). Dry Testing me poora date + time period replay hota hai, isliye Micro files ke saath ye Macro .md + .pdf files banti hain.",
            f"Data Source: AWS S3 Bucket '{data['bucket']}' ({data['region']}) | Context: {data['cross_day_note']}",
        ],
        fill=(238, 244, 252), border_col=(140, 165, 205),
    )

    pdf.info_box(
        f"Loaded Strategy & Risk Configuration: {strat.get('name', 'pdh_breakout')} ({strat.get('file', 'strategies/pdh_breakout.py')})",
        [
            f"Timeframe: {strat.get('timeframe', '5m')} | Lookback: {strat.get('lookback_bars', 50)} bars | Sides: {', '.join(strat.get('sides', ['LONG', 'SHORT']))} | Active Regimes: {', '.join(data['regimes_list'])} (CHOPPY blocked)",
            f"Strategy Params: {format_strategy_params_summary(params, sep=' | ')}",
            f"Risk Rules: Capital Rs.{risk.get('capital_rs', 50000):,.0f} | Product {risk.get('product', 'MIS')} ({risk.get('leverage', 5)}x) | Risk/Trade Rs.{risk.get('risk_per_trade_rs', 500):,.0f} (Min Rs.{risk.get('min_achievable_risk_rs', 300):,.0f}) | Notional Cap Rs.{risk.get('notional_cap_rs', 83333):,.0f} | Max Open {risk.get('max_open_positions', 3)} | Max/Sector {risk.get('max_positions_per_sector', 2)} | Max/Day {risk.get('max_trades_per_day', 6)} | Daily Loss Limit Rs.{risk.get('daily_loss_limit_rs', 1500):,.0f}",
        ],
        fill=(248, 250, 253), border_col=(200, 210, 224),
    )


def _render_pdf_section1_summary(pdf: MacroReportPDF, data: dict[str, Any]) -> None:
    sig_count, pass_count, rej_count = data["sig_count"], data["pass_count"], data["rej_count"]
    pdf.section_banner(
        "1",
        "Macro Executive Summary & 8-Check Bottleneck Analysis",
        f"Poore testing period ({data['start_hhmm']} to {data['end_hhmm']}) me total signals, time-of-day stats, simulated P&L aur har filter ka pass/fail breakdown",
    )
    kpi_rows = [
        ["Testing Date & Window", f"{data['day']} ({data['start_hhmm']} - {data['end_hhmm']} IST)", "Micro S3 Scans Compiled", f"{data['scan_count']} JSON files ({data['kept_per_scan']} kept stocks/scan)"],
        ["Total Signals Evaluated", f"{sig_count} signals", "Passed (WOULD TRADE)", f"{pass_count} signal(s) ({(pass_count / sig_count * 100 if sig_count else 0):.1f}%)"],
        ["Rejected Signals", f"{rej_count} signals ({(rej_count / sig_count * 100 if sig_count else 0):.1f}%)", "Regimes Observed", data["regimes_observed_str"]],
    ]
    pdf.draw_table(["Metric", "Value", "Metric", "Value"], [42.0, 51.0, 42.0, 51.0], kpi_rows, font_size=7.6)

    pdf.info_box(
        "Simulated Trade Execution & Outcome (From AWS S3 ACTIVITY.json)" if data["has_trade_outcome"] else "Simulated Trade Execution & Outcome",
        data["sim_lines"],
        fill=(255, 248, 232) if pass_count > 0 else (246, 248, 252),
        border_col=(215, 175, 95) if pass_count > 0 else (195, 205, 220),
    )

    if data["tod_rows"]:
        pdf.draw_table(
            ["Time Period (IST)", "S3 Scans", "Signals Eval", "Passed", "Rejected", "Pass %"],
            [56.0, 22.0, 28.0, 24.0, 28.0, 28.0],
            data["tod_rows"],
            aligns=["L", "R", "R", "R", "R", "R"],
            font_size=7.6,
        )

    if data["bottleneck_rows"]:
        sev_map = {"pass": (236, 248, 239), "fail": (253, 238, 238), "warn": (255, 248, 230)}
        bn_rows = [[f"#{r['step']}", r["name"], str(r["pass"]), str(r["fail"]), f"{r['pct']:.1f}%", r["insight"]] for r in data["bottleneck_rows"]]
        bn_colors = [sev_map[r["severity"]] for r in data["bottleneck_rows"]]
        pdf.draw_table(
            ["Step", "Check Name", "Passed", "Failed", "Pass %", "Kya Samjha (Bottleneck Insight)"],
            [12.0, 40.0, 16.0, 16.0, 16.0, 86.0],
            bn_rows,
            aligns=["C", "L", "R", "R", "R", "L"],
            font_size=7.4,
            row_colors=bn_colors,
        )


def _render_pdf_section2_regime(pdf: MacroReportPDF, data: dict[str, Any]) -> None:
    pdf.section_banner(
        "2",
        "Market Regime Dissection - Engine Ne Market Ko 'Kya Samjha' Aur 'Kyun Samjha'",
        "NIFTY 5m ADX(14), Session Mean, Crosses(12), Universe Breadth aur 2-Bar Confirmation ka poora hisab",
    )
    pdf.info_box(
        "Box A: Engine Ka Current Formula / Approach (engine/regime.py + config.yaml)",
        [
            "Input 1 - ADX(14) on 5m NIFTY: Agar ADX < 20 ho -> Weak Trend / Choppy Vote #1.",
            "Input 2 - Session Mean & Crosses(12): Typical Price (H+L+C)/3 ka expanding mean from 09:15. Last 12 bars me close >= 4 baar Session Mean cross kare -> Choppy Vote #2.",
            "Input 3 - Universe Breadth (Adv/Dec vs PDC): Agar 0.80 <= Breadth <= 1.25 ho -> Choppy Vote #3. (>1.0 Bullish, <1.0 Bearish).",
            "Decision Rule: Agar >= 2 Choppy Votes lage -> Raw = CHOPPY. Warna agar NIFTY Close > Session Mean & Breadth > 1.0 -> Raw = TREND_UP; agar NIFTY Close < Session Mean & Breadth < 1.0 -> Raw = TREND_DOWN; warna (dono disagree karein) -> Raw = CHOPPY.",
            "2-Bar Confirmation: Active Regime tabhi badalta hai jab naya Raw Regime lagatar 2 consecutive 5m bars (confirm_bars=2) par aaye.",
        ],
        fill=(242, 246, 252), border_col=(165, 185, 215),
    )
    pdf.info_box(
        "Box B: Real AWS Data Se Nikle Key Approach Insights (Baad Me Tune Karne Ke Liye)",
        data["quirk_lines"],
        fill=(255, 248, 232), border_col=(215, 175, 95), title_col=(135, 80, 10),
    )

    reg_table_rows, reg_colors = [], []
    for r in data["reg_rows"]:
        reg_table_rows.append([
            r["bar_time"], r["nifty_str"], r["adx_str"], r["sm_str"], r["cross_str"], r["breadth_str"], r["kya"], r["why"],
        ])
        if r["act"] != r["raw"]:
            reg_colors.append((255, 246, 224))
        elif r["act"] == "CHOPPY":
            reg_colors.append((244, 244, 248))
        elif r["act"] == "TREND_UP":
            reg_colors.append((238, 249, 241))
        else:
            reg_colors.append((253, 242, 242))

    pdf.draw_table(
        ["Time", "NIFTY%", "ADX14", "SessMean", "Cross", "Breadth (A/D)", "Kya Samjha", "Kyun Samjha (Exact Inputs & Rule)"],
        [12.0, 14.0, 13.0, 17.0, 11.0, 24.0, 26.0, 69.0],
        reg_table_rows,
        aligns=["C", "R", "R", "R", "C", "C", "L", "L"],
        font_size=6.8,
        row_colors=reg_colors,
    )


def _render_pdf_section3_sectors(pdf: MacroReportPDF, data: dict[str, Any]) -> None:
    pdf.section_banner(
        "3",
        "Sector Rotation Dissection - Engine Ne 9 Sectors Ko 'Kya Samjha' Aur 'Kyun Samjha'",
        "Sector Return % = median(member return vs PDC) | RS % = Sector Return % - NIFTY % | RS >= +0.25% = STRONG, RS <= -0.25% = WEAK",
    )
    pdf.draw_table(
        ["Sector (Eligible)", "STRONG Scans", "WEAK Scans", "NEUTRAL Scans", "RS % Range (Period)", "Avg RS %"],
        [44.0, 26.0, 26.0, 28.0, 38.0, 24.0],
        data["sector_summary_rows"],
        aligns=["L", "R", "R", "R", "C", "R"],
        font_size=7.4,
    )
    mark_cols = {"STRONG": (236, 248, 239), "WEAK": (253, 238, 238)}
    for snap in data["sector_snapshots"]:
        pdf.set_font("helvetica", "B", 8.5)
        pdf.set_text_color(22, 44, 80)
        pdf.cell(0, 5.5, safe(f"Sector Snapshot @ {snap['bar_time']} IST | Regime: {snap['regime']} | NIFTY: {snap['nifty_pct']:+.2f}%"), ln=1)
        s_rows = [[r["rank"], r["sector"], r["members"], r["ret_str"], r["rs_str"], r["mark"], r["why"]] for r in snap["rows"]]
        s_cols = [mark_cols.get(r["mark"], (247, 248, 250)) for r in snap["rows"]]
        pdf.draw_table(
            ["Rank", "Sector", "Stocks", "Med Ret%", "RS %", "Kya Samjha", "Kyun Samjha (RS Formula & Cut)"],
            [11.0, 24.0, 14.0, 17.0, 15.0, 20.0, 85.0],
            s_rows,
            aligns=["C", "L", "R", "R", "R", "C", "L"],
            font_size=7.0,
            row_colors=s_cols,
        )


def _render_pdf_section4_funnel(pdf: MacroReportPDF, data: dict[str, Any]) -> None:
    kept_n, fc = data["kept_per_scan"], data["focus_funnel"]
    sl_n = int(fc.get("shortlist_size") or 15)
    extra_parts = []
    if fc.get("already_open"):
        extra_parts.append(f"Already Open {fc['already_open']}")
    if fc.get("traded_today"):
        extra_parts.append(f"Traded Today {fc['traded_today']}")
    if fc.get("outside_window"):
        extra_parts.append(f"Outside Window {fc['outside_window']}")
    extra_txt = (" -> " + " -> ".join(extra_parts)) if extra_parts else ""
    pdf.section_banner(
        "4",
        f"Scanner Funnel & Complete {kept_n}-Stock Dissection ('Kya Samjha' & 'Kyun Samjha')",
        f"{data['universe_total']} Universe -> {kept_n} Kept -> Allowed Sector -> Proximity <= 0.5 ATR -> Top-{sl_n} Z-Score -> Armed. {data['focus_note']}",
    )
    pdf.info_box(
        f"{kept_n}-Stock Funnel Summary @ {data['focus_bar_time']} & Whole-Period Armed Leaderboard",
        [
            f"Funnel @ {data['focus_bar_time']}: Universe {fc.get('universe_total', data['universe_total'])} -> Kept {fc.get('prefilter_kept', kept_n)} (Dropped {fc.get('prefilter_dropped', 0)}){extra_txt} -> Sector Filtered {fc.get('sector_filtered', 0)} -> Far (>0.5 ATR) {fc.get('far_from_level', 0)} -> Outside Top-{sl_n} {fc.get('near_level', 0)} -> Shortlisted {fc.get('shortlisted', 0)} -> Armed {fc.get('armed', 0)} -> Evaluated {fc.get('signals_evaluated', 0)} ({fc.get('signals_passed', 0)} Passed)",
            f"Most Frequently ARMED Stocks (Across {data['scan_count']} Scans): {data['top_arm_txt']}",
            f"Most Frequently SHORTLISTED (Near Arm) Stocks: {data['top_short_txt']}",
        ],
        fill=(242, 246, 252), border_col=(165, 185, 215),
    )

    stage_cols = {
        "ARMED": (255, 244, 224),
        "SHORTLIST": (238, 246, 255),
        "OUTSIDE_SHORTLIST": (245, 249, 245),
        "OUTSIDE_TOP5": (245, 249, 245),
        "ALREADY_OPEN": (240, 244, 252),
        "TRADED_TODAY": (245, 245, 248),
        "OUTSIDE_ENTRY_WINDOW": (244, 244, 248),
    }
    all_rows, all_cols = [], []
    for r in data["stock_rows"]:
        all_rows.append([
            r["try_order"],
            f"{r['symbol']}\n({r['sector']}: {r['sector_mark']})",
            r["stage"],
            f"LTP: {r['ltp_s']}\nPDH: {r['pdh']}\nPDL: {r['pdl']}\nATR: {r['atr']}",
            f"{r['why_not_taken']}\n[Min Cond: {r['min_condition']}]",
        ])
        all_cols.append(stage_cols.get(r["stage"]))

    pdf.draw_table(
        ["Try#", "Symbol (Sector)", "Stage (Kya)", "Levels (Rs.)", "Kyun Samjha (Why Taken / Why Not Taken) + Min Condition"],
        [10.0, 31.0, 29.0, 26.0, 90.0],
        all_rows,
        aligns=["C", "L", "C", "L", "L"],
        font_size=6.5,
        row_colors=all_cols,
    )


def _render_pdf_signal_card(pdf: MacroReportPDF, sc: dict, sig_count: int, col_ws: list[float]) -> None:
    summary_lines = [sc["id_line"], sc["specs_line"], sc["kya_kyun_line"]]
    chk_rows = [[c["step"], c["name"], c["result"], c["actual"], c["required"], c["why_failed"]] for c in sc["checks"]]
    chk_cols = [(240, 250, 242) if c["passed"] else (254, 236, 236) for c in sc["checks"]]

    est_h = 14.0
    pdf.set_font("helvetica", "", 7.2)
    for line_txt in summary_lines:
        est_h += max(1, len(pdf.multi_cell(184, 4.0, safe(line_txt), dry_run=True, output="LINES"))) * 4.0
    pdf.set_font("helvetica", "", 6.5)
    for cr_row in chk_rows:
        ml = 1
        for val, cw in zip(cr_row, col_ws):
            ml = max(ml, len(pdf.multi_cell(cw - 2, 3.8, safe(val), dry_run=True, output="LINES")))
        est_h += ml * 3.8 + 2.0
    if pdf.get_y() + est_h > 280 and pdf.get_y() > 25:
        pdf.add_page()

    pdf.set_fill_color(*(20, 120, 55) if sc["is_pass"] else (155, 36, 36))
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("helvetica", "B", 8.2)
    pdf.cell(
        0, 6.0,
        safe(
            f"  [{sc['idx']}/{sig_count}] {sc['signal_no']} ({sc['symbol']} | {sc['sector']} | {sc['side']}) "
            f"- {sc['status']} ({sc['p_cnt']}/{sc['t_cnt']} Pass, {sc['f_cnt']} Fail)"
        ),
        ln=1, fill=True,
    )

    pdf.set_fill_color(*(236, 248, 239) if sc["is_pass"] else (253, 242, 242))
    pdf.set_text_color(30, 36, 46)
    pdf.set_draw_color(200, 210, 222)
    pdf.set_font("helvetica", "", 7.2)
    for line_txt in summary_lines:
        pdf.set_x(12)
        pdf.multi_cell(186, 4.0, safe(line_txt), border="LR", fill=True)

    pdf.draw_table(
        ["#", "Check", "Result", "Actual", "Minimum Required", "Why Failed"],
        col_ws,
        chk_rows,
        aligns=["C", "L", "C", "L", "L", "L"],
        font_size=6.5,
        row_colors=chk_cols,
    )


def _render_pdf_section5_signals(pdf: MacroReportPDF, data: dict[str, Any]) -> None:
    sig_count = data["sig_count"]
    pdf.add_page()
    pdf.section_banner(
        "5",
        f"Complete Chronological Signal-by-Signal Dissection (All {sig_count} Signals)",
        f"Testing period ({data['start_hhmm']} - {data['end_hhmm']}) me evaluate hua har signal: Order Specs, Exact Failure/Pass Reasons, aur 8/8 Checks",
    )
    if not data["signal_cards"]:
        pdf.info_box(
            "Signal Evaluations",
            ["Is testing window me 0 signals evaluate hue."],
            fill=(246, 248, 252), border_col=(195, 205, 220),
        )
        return
    col_ws = [8.0, 29.0, 12.0, 42.0, 43.0, 52.0]
    for sc in data["signal_cards"]:
        _render_pdf_signal_card(pdf, sc, sig_count, col_ws)


def _render_pdf_section6_inventory(pdf: MacroReportPDF, data: dict[str, Any]) -> None:
    pdf.add_page()
    pdf.section_banner(
        "6",
        f"Complete AWS S3 Micro Scan File Inventory ({data['scan_count']} Compiled Micro Files)",
        f"Ye saari alag-alag Micro JSON files AWS S3 folder scans/{data['day']}/ me safe hain, aur upar unhi ka Macro compilation hai",
    )
    inv_rows, inv_cols = [], []
    for m in data["scans_meta"]:
        ps, ev = int(m.get("signals_passed") or 0), int(m.get("signals_evaluated") or 0)
        syms = ", ".join(m.get("symbols") or []) or "-"
        inv_rows.append([
            m.get("bar_time", "-"), m.get("scan_file", "-"), m.get("checked_at", "-"),
            f"{m.get('duration_ms', 0)} ms", m.get("regime", "-"), str(m.get("armed", 0)),
            f"{ev} ({ps}P / {m.get('signals_rejected', 0)}R)", syms,
        ])
        inv_cols.append((232, 248, 236) if ps > 0 else ((255, 250, 245) if ev > 0 else (245, 246, 250)))

    pdf.draw_table(
        ["Bar", "Micro S3 File Name", "Checked", "Speed", "Regime", "Arm", "Eval (P/R)", "Evaluated Signals"],
        [11.0, 52.0, 14.0, 12.0, 21.0, 9.0, 18.0, 49.0],
        inv_rows,
        aligns=["C", "L", "C", "R", "L", "R", "C", "L"],
        font_size=6.4,
        row_colors=inv_cols,
    )


def render_macro_pdf(data: dict[str, Any]) -> bytes:
    """Render compiled Macro dry-run data into a visual A4 PDF and return raw PDF bytes."""
    pdf = MacroReportPDF(
        data["day"], data["start_hhmm"], data["end_hhmm"],
        data["scan_count"], data["sig_count"], data["pass_count"],
        data["bucket"], data["region"],
    )
    pdf.add_page()
    _render_pdf_cover_and_config(pdf, data)
    _render_pdf_section1_summary(pdf, data)
    _render_pdf_section2_regime(pdf, data)
    _render_pdf_section3_sectors(pdf, data)
    _render_pdf_section4_funnel(pdf, data)
    _render_pdf_section5_signals(pdf, data)
    _render_pdf_section6_inventory(pdf, data)
    data["pdf_pages"] = pdf.page_no()
    return bytes(pdf.output())
