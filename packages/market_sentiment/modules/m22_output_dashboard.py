"""[22] Output Renderer: Light Red/Green HTML Dashboard + CSV/JSON/PNG Exporter."""
from __future__ import annotations

from datetime import datetime
import html as _html
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from typing import Any

import pandas as pd

from shared import IST, PipelineContext, clamp, s3_put_bytes, score_to_label

TAG = "22"
NAME = "Output: HTML Dashboard + CSV/JSON/PNG Exporter"
LAYER = "output"


def _num_html(val, is_pct: bool = False) -> str:
    if val is None or pd.isna(val):
        return '<span class="muted">NaN</span>'
    v = float(val)
    cls = "pos" if v > 0.005 else ("neg" if v < -0.005 else "muted")
    txt = f"{v:+.2f}%" if is_pct else f"{v:+.2f}"
    return f'<span class="{cls}">{txt}</span>'


def _rsi_html(val) -> str:
    if val is None or pd.isna(val):
        return '<span class="muted">NaN</span>'
    v = float(val)
    cls = "neg" if v >= 72.0 else ("pos" if v <= 28.0 else "muted")
    return f'<span class="{cls}">{v:.1f}</span>'


def _atr_html(val) -> str:
    if val is None or pd.isna(val):
        return '<span class="muted">NaN</span>'
    return f'<span class="muted">{float(val):.2f}%</span>'


def _bar_html(val) -> str:
    if val is None or pd.isna(val):
        return '<span class="muted">NaN</span>'
    v = clamp(float(val))
    cls = "pos" if v >= 0 else "neg"
    fill_cls = "fill-pos" if v >= 0 else "fill-neg"
    w_pct = int(round(abs(v) * 100))
    return (
        f'<div class="barcell"><span class="{cls} bval">{v:+.2f}</span>'
        f'<span class="sbar"><span class="sfill {fill_cls}" style="width:{w_pct}%"></span></span></div>'
    )


def _sig_badge(score_val) -> str:
    lbl = score_to_label(score_val)
    if score_val is None or pd.isna(score_val):
        return f'<span class="badge neutral">{lbl}</span>'
    cls = "good" if float(score_val) >= 0.10 else ("bad" if float(score_val) <= -0.10 else "neutral")
    return f'<span class="badge {cls}">{lbl}</span>'


def _clean_records(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Convert DataFrame rows into RFC-8259 compliant JSON dicts (NaN -> None)."""
    out = []
    for row in df.to_dict(orient="records"):
        cleaned = {}
        for k, v in row.items():
            if isinstance(v, float) and math.isnan(v):
                cleaned[k] = None
            elif pd.isna(v):
                cleaned[k] = None
            else:
                cleaned[k] = v
        out.append(cleaned)
    return out


def render_dashboard_html(ctx: PipelineContext) -> str:
    m = ctx.matrix
    sec_out_df: pd.DataFrame = m["sec_out_df"]
    stk_out_df: pd.DataFrame = m["stk_out_df"]
    active_df: pd.DataFrame = m["active_df"]
    pillar_df: pd.DataFrame = m["pillar_df"]
    final_score: float = m["final_score"]
    allowed_mode: str = m["allowed_mode"]
    mode_cls: str = m["mode_cls"]

    audit_list = sorted(ctx.module_audit.values(), key=lambda x: str(x["tag"]))
    err_cnt = sum(1 for a in audit_list if a.get("enabled") and a.get("status") == "ERROR")
    show_audit = bool(ctx.settings.get("SHOW_API_AUDIT_TABLE", False))
    show_all_100 = bool(ctx.settings.get("SHOW_ALL_100_STOCKS", False))

    nifty_q = ctx.live_quotes.get("NIFTY", {})
    vix_q = ctx.live_quotes.get("INDIAVIX", {})
    adv_100 = int((stk_out_df["ret_1d_pct"] > 0).sum()) if not stk_out_df.empty else 0
    dec_100 = int((stk_out_df["ret_1d_pct"] < 0).sum()) if not stk_out_df.empty else 0

    sec_tr_html = [
        (
            f"<tr><td>{int(r['rank'])}</td><td><b>{_html.escape(str(r['sector']))}</b></td>"
            f"<td>{_bar_html(r['composite'])}</td><td class='num'>{_num_html(r['trend'])}</td>"
            f"<td class='num'>{_num_html(r['rs'])}</td><td class='num'>{_rsi_html(r.get('rsi_14'))}</td>"
            f"<td class='num'>{_num_html(r['news'])}</td><td class='num'>{_num_html(r['ret_1d_pct'], is_pct=True)}</td></tr>"
        )
        for _, r in sec_out_df.iterrows()
    ]

    stk_tr_html = []
    for i_idx, r in stk_out_df.iterrows():
        hide_style = "" if (show_all_100 or i_idx < 15) else ' style="display:none;"'
        extra_cls = "" if i_idx < 15 else " extra-row"
        sym_esc = _html.escape(str(r["symbol"]))
        sec_esc = _html.escape(str(r["sector"]))
        stk_tr_html.append(
            f'<tr class="stk-row{extra_cls}" data-sym="{sym_esc}" data-sec="{sec_esc.upper()}"{hide_style}>'
            f"<td>{int(r['rank'])}</td><td><b>{sym_esc}</b></td><td class='muted'>{sec_esc}</td>"
            f"<td>{_bar_html(r['composite'])}</td><td class='num'>{_num_html(r['trend'])}</td>"
            f"<td class='num'>{_num_html(r['rs'])}</td><td class='num'>{_num_html(r['rvol_dlv'])}</td>"
            f"<td class='num'>{_rsi_html(r.get('rsi_14'))}</td><td class='num'>{_atr_html(r.get('atr_pct'))}</td>"
            f"<td class='num'>{_num_html(r['news'])}</td><td class='num'>{_num_html(r['ret_1d_pct'], is_pct=True)}</td></tr>"
        )

    src_tr_html = []
    if not active_df.empty:
        for _, r in active_df.sort_values("weighted_contrib", key=lambda s: s.abs(), ascending=False).iterrows():
            src_tr_html.append(
                f"<tr><td><b>{_html.escape(str(r['step_id']))}</b></td>"
                f"<td class='muted'>{_html.escape(str(r['pillar']))}</td><td>{_bar_html(r['score'])}</td>"
                f"<td>{_sig_badge(r['score'])}</td><td class='num'>{r['norm_weight_pct']:.1f}%</td>"
                f"<td class='num'>{_num_html(r['weighted_contrib'])}</td>"
                f"<td class='sumcell'>{_html.escape(str(r['summary'])[:140])}</td></tr>"
            )

    pil_tr_html = [
        (
            f"<tr><td><b>{_html.escape(str(r['pillar']))}</b></td><td class='num'>{int(r['apis_active'])}</td>"
            f"<td>{_bar_html(r['pillar_score'])}</td><td>{_sig_badge(r['pillar_score'])}</td>"
            f"<td class='num'>{r['pillar_weight_pct']:.1f}%</td></tr>"
        )
        for _, r in pillar_df.iterrows()
    ]

    audit_section_html = ""
    if show_audit:
        aud_rows = []
        for a in audit_list:
            st = str(a["status"])
            st_cls = "good" if st == "OK" else ("bad" if st == "ERROR" else "neutral")
            aud_rows.append(
                f"<tr><td><b>[{_html.escape(str(a['tag']))}]</b></td>"
                f"<td>{_html.escape(str(a['layer']))}</td>"
                f"<td>{_html.escape(str(a['name']))}</td>"
                f"<td><span class='badge {st_cls}'>{_html.escape(st)}</span></td>"
                f"<td>{_bar_html(a['score']) if a['score'] is not None else '<span class=\"muted\">–</span>'}</td>"
                f"<td class='num'>{a['latency_ms']/1000:.2f}s</td>"
                f"<td class='sumcell'>{_html.escape(str(a['summary'])[:150])}</td></tr>"
            )
        audit_section_html = f"""
        <div class="ms-card" style="margin-top:14px;">
          <div class="sec-hdr">SECTION 1 — TAGGED MODULE EXECUTION AUDIT (01–22)</div>
          <table class="ms-tbl">
            <thead><tr><th>Tag</th><th>Layer</th><th>Module</th><th>Status</th><th>Score</th><th class="num">Time</th><th>Detail / Error</th></tr></thead>
            <tbody>{"".join(aud_rows)}</tbody>
          </table>
        </div>"""

    nifty_pill_txt = f"{nifty_q['ltp']:,.2f} ({nifty_q['chg_pct']:+.2f}%)" if nifty_q.get("ltp") else "N/A"
    nifty_pill_cls = "pos" if (nifty_q.get("chg_pct") or 0) >= 0 else "neg"
    vix_pill_txt = f"{vix_q['ltp']:.2f} ({vix_q['chg_pct']:+.2f}%)" if vix_q.get("ltp") else "N/A"
    final_cls = "good" if final_score >= 0.10 else ("bad" if final_score <= -0.10 else "neutral")

    brief_txt = " • ".join(_html.escape(x) for x in ctx.morning_brief) if ctx.morning_brief else (
        f"EOD Window up to {ctx.eod_as_of_date or 'today'} across 100 Nifty-100 stocks and {len(active_df)} active data sources."
    )
    err_hint = (
        f'<span class="badge bad" title="Set SHOW_API_AUDIT_TABLE = True to inspect">{err_cnt} Module Error</span>'
        if (err_cnt > 0 and not show_audit) else ""
    )
    shown_init = len(stk_out_df) if show_all_100 else min(15, len(stk_out_df))
    btn_init_txt = "Top 15" if show_all_100 else f"Show All {len(stk_out_df)}"

    return f"""
    <div id="ms-dashboard" class="ms-wrap">
      <style>
        .ms-wrap {{ background:#f4f5f7; color:#1c2330; font:13.5px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; padding:14px; border-radius:12px; border:1px solid #dfe3e8; }}
        .ms-card {{ background:#ffffff; border:1px solid #dfe3e8; border-radius:10px; padding:12px 14px; }}
        .ms-pills {{ display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin-bottom:10px; }}
        .ms-pill {{ background:#eceff3; border-radius:8px; padding:6px 10px; font-size:13px; color:#1c2330; }}
        .badge {{ display:inline-block; font-size:11.5px; font-weight:700; padding:2px 8px; border-radius:999px; }}
        .badge.good {{ background:#e3f4e8; color:#1a7f37; border:1px solid #b7e1c4; }}
        .badge.bad {{ background:#fde7e6; color:#c5221f; border:1px solid #f5b7b4; }}
        .badge.neutral {{ background:#eceff3; color:#5f6b7a; border:1px solid #d5dbe3; }}
        .pos {{ color:#1a7f37; font-weight:600; }}
        .neg {{ color:#c5221f; font-weight:600; }}
        .muted {{ color:#5f6b7a; }}
        .ms-brief {{ background:#f8fafc; border-left:3.5px solid #1f5fbf; border-radius:6px; padding:8px 12px; font-size:13px; margin-bottom:12px; color:#1c2330; }}
        .ms-grid2 {{ display:grid; grid-template-columns: 42% 58%; gap:14px; align-items:start; }}
        @media (max-width: 960px) {{ .ms-grid2 {{ grid-template-columns: 1fr; }} }}
        .sec-hdr {{ font-size:12.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.5px; color:#334155; margin:0 0 8px; display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:wrap; }}
        .ms-tbl {{ width:100%; border-collapse:collapse; font-size:12.5px; font-variant-numeric:tabular-nums; }}
        .ms-tbl th, .ms-tbl td {{ padding:5px 6px; border-top:1px solid #e5e9f0; text-align:left; vertical-align:middle; }}
        .ms-tbl thead th {{ border-top:0; border-bottom:1.5px solid #d5dbe3; color:#5f6b7a; font-weight:600; font-size:11.5px; background:#ffffff; position:sticky; top:0; z-index:1; }}
        .ms-tbl th.num, .ms-tbl td.num {{ text-align:right; }}
        .barcell {{ display:inline-flex; align-items:center; gap:6px; white-space:nowrap; }}
        .bval {{ display:inline-block; width:40px; text-align:right; }}
        .sbar {{ display:inline-block; width:64px; height:7px; border-radius:999px; background:#eceff3; overflow:hidden; }}
        .sfill {{ display:block; height:100%; border-radius:999px; }}
        .fill-pos {{ background:#1a7f37; }}
        .fill-neg {{ background:#c5221f; }}
        .stk-scroll {{ max-height:430px; overflow-y:auto; border:1px solid #e5e9f0; border-radius:8px; }}
        .fbar {{ display:flex; gap:6px; align-items:center; }}
        .fbar input {{ font-size:12px; padding:4px 8px; border:1px solid #cfd6e0; border-radius:6px; background:#fff; color:#1c2330; width:165px; }}
        .fbar button {{ font-size:12px; font-weight:600; padding:4px 10px; border:1px solid #cfd6e0; border-radius:6px; background:#fff; color:#1c2330; cursor:pointer; }}
        .sumcell {{ color:#334155; font-size:12px; }}
      </style>
      <div class="ms-card">
        <div class="ms-pills">
          <div class="ms-pill">Allowed Mode: <span class="badge {mode_cls}">{allowed_mode}</span></div>
          <div class="ms-pill">Composite: <span class="badge {final_cls}">{final_score:+.2f} ({score_to_label(final_score)})</span></div>
          <div class="ms-pill">NIFTY: <span class="{nifty_pill_cls}">{nifty_pill_txt}</span></div>
          <div class="ms-pill">VIX: <b>{vix_pill_txt}</b></div>
          <div class="ms-pill">Nifty-100 Breadth: <span class="pos">{adv_100} Adv</span> / <span class="neg">{dec_100} Dec</span></div>
          <div class="ms-pill">Active Sources: <span class="badge good">{len(active_df)} OK</span> {err_hint}</div>
        </div>
        <div class="ms-brief"><b>Morning Brief (Opinion / Unverified):</b> {brief_txt}</div>
        <div class="ms-grid2">
          <div>
            <div class="sec-hdr"><span>TIER 2 — 10 NSE SECTORS ({len(sec_out_df)})</span></div>
            <table class="ms-tbl">
              <thead><tr><th>#</th><th>Sector</th><th>Composite</th><th class="num">Trend</th><th class="num">RS</th><th class="num">RSI</th><th class="num">News</th><th class="num">1D%</th></tr></thead>
              <tbody>{"".join(sec_tr_html)}</tbody>
            </table>
          </div>
          <div>
            <div class="sec-hdr">
              <span id="ms-t3-title">Tier 3 — Nifty 100 ({shown_init}/{len(stk_out_df)})</span>
              <div class="fbar">
                <input id="ms-stk-filter" type="text" placeholder="Filter symbol or sector..." oninput="
                  var q = this.value.trim().toUpperCase();
                  var rows = document.querySelectorAll('#ms-dashboard .stk-row');
                  var allOn = document.getElementById('ms-stk-btn').dataset.all === '1';
                  var shown = 0;
                  rows.forEach(function(r, idx) {{
                    var ok = !q ? (allOn || idx < 15) : (r.dataset.sym.indexOf(q) !== -1 || r.dataset.sec.indexOf(q) !== -1);
                    r.style.display = ok ? '' : 'none';
                    if (ok) shown++;
                  }});
                  document.getElementById('ms-t3-title').textContent = 'Tier 3 — Nifty 100 (' + shown + '/' + rows.length + ')';
                ">
                <button id="ms-stk-btn" data-all="{'1' if show_all_100 else '0'}" onclick="
                  var next = this.dataset.all === '1' ? '0' : '1';
                  this.dataset.all = next;
                  this.textContent = next === '1' ? 'Top 15' : 'Show All {len(stk_out_df)}';
                  document.getElementById('ms-stk-filter').dispatchEvent(new Event('input'));
                ">{btn_init_txt}</button>
              </div>
            </div>
            <div class="stk-scroll">
              <table class="ms-tbl">
                <thead><tr><th>#</th><th>Symbol</th><th>Sector</th><th>Composite</th><th class="num">Trend</th><th class="num">RS</th><th class="num">RVOL+Dlv</th><th class="num">RSI</th><th class="num">ATR%</th><th class="num">News</th><th class="num">1D%</th></tr></thead>
                <tbody>{"".join(stk_tr_html)}</tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
      <div class="ms-card" style="margin-top:14px;">
        <div class="sec-hdr"><span>SECTION 3 — DETAILED ACTIVE SOURCE SENTIMENT ({len(active_df)} SOURCES)</span></div>
        <table class="ms-tbl">
          <thead><tr><th>Source [Tag]</th><th>Pillar</th><th>Score</th><th>Signal</th><th class="num">Weight</th><th class="num">Contrib</th><th>Key Takeaway</th></tr></thead>
          <tbody>{"".join(src_tr_html)}</tbody>
        </table>
      </div>
      <div class="ms-card" style="margin-top:14px;">
        <div class="sec-hdr"><span>SECTION 2 — PILLAR SENTIMENT SUMMARY</span></div>
        <table class="ms-tbl">
          <thead><tr><th>Pillar</th><th class="num">Active APIs</th><th>Pillar Score</th><th>Signal</th><th class="num">Weight %</th></tr></thead>
          <tbody>{"".join(pil_tr_html)}</tbody>
        </table>
      </div>
      {audit_section_html}
    </div>
    """


def _render_png_via_playwright(html_path: Path, png_path: Path) -> None:
    pw_cmd = (
        "from pathlib import Path; from playwright.sync_api import sync_playwright; "
        f"u=Path({str(html_path.resolve())!r}).as_uri(); p={str(png_path.resolve())!r}; "
        "pw=sync_playwright().start(); br=pw.chromium.launch(args=['--no-sandbox', '--disable-dev-shm-usage']); "
        "pg=br.new_page(viewport={'width':1480,'height':960}, device_scale_factor=1.5); "
        "pg.goto(u, wait_until='load'); pg.locator('#ms-dashboard').screenshot(path=p); "
        "br.close(); pw.stop()"
    )
    subprocess.run([sys.executable, "-c", pw_cmd], check=True, capture_output=True, text=True, timeout=45)


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    dashboard_html = render_dashboard_html(ctx)
    ctx.artifacts["dashboard_html"] = dashboard_html

    save_local = bool(ctx.settings.get("SAVE_OUTPUT_FILES", False))
    upload_s3 = bool(ctx.settings.get("UPLOAD_OUTPUTS_TO_S3", True))
    want_png = bool(ctx.settings.get("SAVE_DASHBOARD_PNG", True))
    saved: dict[str, str] = {}
    s3_uploaded: list[str] = []

    if save_local or upload_s3:
        now_ist = datetime.now(IST)
        day_tag = now_ist.strftime("%Y-%m-%d")
        ts_tag = now_ist.strftime("%Y-%m-%d_%H-%M-%S")
        m = ctx.matrix
        sec_out_df: pd.DataFrame = m["sec_out_df"]
        stk_out_df: pd.DataFrame = m["stk_out_df"]
        active_df: pd.DataFrame = m["active_df"]
        pillar_df: pd.DataFrame = m["pillar_df"]

        stk_csv_bytes = stk_out_df.to_csv(index=False).encode("utf-8")
        sec_csv_bytes = sec_out_df.to_csv(index=False).encode("utf-8")
        mat_csv_bytes = active_df.to_csv(index=False).encode("utf-8")
        payload = {
            "generated_at_ist": now_ist.strftime("%Y-%m-%d %H:%M:%S IST"),
            "eod_as_of_date": ctx.eod_as_of_date,
            "allowed_mode": m["allowed_mode"],
            "final_score": m["final_score"],
            "final_signal": m["final_signal"],
            "morning_brief": ctx.morning_brief,
            "sectors": _clean_records(sec_out_df),
            "stocks_top15": _clean_records(stk_out_df.head(15)),
            "pillars": _clean_records(pillar_df),
        }
        json_bytes = json.dumps(payload, indent=2).encode("utf-8")
        full_html_bytes = (
            "<!doctype html><html><head><meta charset='utf-8'></head>"
            f"<body style='margin:0;padding:16px;background:#ffffff;'>{dashboard_html}</body></html>"
        ).encode("utf-8")
        png_bytes: bytes | None = None

        if save_local:
            out_dir = ctx.output_dir
            out_dir.mkdir(parents=True, exist_ok=True)
            for key_name, fname, data in (
                ("stocks_csv", "nifty100_sentiment_latest.csv", stk_csv_bytes),
                ("sectors_csv", "sectors10_sentiment_latest.csv", sec_csv_bytes),
                ("matrix_csv", "sentiment_matrix_latest.csv", mat_csv_bytes),
                ("matrix_json", "sentiment_matrix_latest.json", json_bytes),
                ("html", "dashboard_latest.html", full_html_bytes),
            ):
                p = out_dir / fname
                p.write_bytes(data)
                saved[key_name] = str(p)
            if want_png:
                try:
                    png_p = out_dir / f"sentiment_dashboard_{ts_tag}.png"
                    _render_png_via_playwright(out_dir / "dashboard_latest.html", png_p)
                    png_bytes = png_p.read_bytes()
                    saved["png"] = str(png_p)
                    print(f"[PNG Saved] {png_p.resolve()}")
                except Exception as exc:
                    err_detail = getattr(exc, "stderr", "") or str(exc)
                    print(f"[PNG Warning] Could not auto-save dashboard PNG: {type(exc).__name__}: {err_detail[:220]}")
        elif want_png and upload_s3:
            try:
                with tempfile.TemporaryDirectory() as tmpd:
                    tmp_dir = Path(tmpd)
                    tmp_html = tmp_dir / "dashboard.html"
                    tmp_png = tmp_dir / f"sentiment_dashboard_{ts_tag}.png"
                    tmp_html.write_bytes(full_html_bytes)
                    _render_png_via_playwright(tmp_html, tmp_png)
                    png_bytes = tmp_png.read_bytes()
            except Exception as exc:
                err_detail = getattr(exc, "stderr", "") or str(exc)
                print(f"[PNG Warning] Could not render temp PNG for S3: {type(exc).__name__}: {err_detail[:220]}")

        if upload_s3:
            prefix = str(ctx.settings.get("S3_RUNS_PREFIX", "market_sentiment/test_runs")).strip("/")
            base_key = f"{prefix}/{day_tag}/{ts_tag}"
            uploads = [
                (f"{base_key}/nifty100_sentiment_{ts_tag}.csv", stk_csv_bytes, "text/csv; charset=utf-8"),
                (f"{base_key}/sectors10_sentiment_{ts_tag}.csv", sec_csv_bytes, "text/csv; charset=utf-8"),
                (f"{base_key}/sentiment_matrix_{ts_tag}.csv", mat_csv_bytes, "text/csv; charset=utf-8"),
                (f"{base_key}/sentiment_matrix_{ts_tag}.json", json_bytes, "application/json"),
                (f"{base_key}/dashboard_{ts_tag}.html", full_html_bytes, "text/html; charset=utf-8"),
            ]
            if png_bytes is not None:
                uploads.append((f"{base_key}/sentiment_dashboard_{ts_tag}.png", png_bytes, "image/png"))
            try:
                for s3_key, body, ctype in uploads:
                    if s3_put_bytes(ctx, s3_key, body, content_type=ctype):
                        s3_uploaded.append(s3_key)
                if s3_uploaded:
                    print(f"[S3 Uploaded] {len(s3_uploaded)} files -> {base_key}/")
            except Exception as exc:
                print(f"[S3 Warning] Upload skipped/failed: {type(exc).__name__}: {exc}")

    ctx.artifacts["saved"] = saved
    ctx.artifacts["s3_uploaded"] = s3_uploaded
    ms = (time.perf_counter() - t0) * 1000.0
    return {"status": "OK", "summary": f"Rendered dashboard (local={len(saved)}, s3={len(s3_uploaded)}).", "latency_ms": ms}
