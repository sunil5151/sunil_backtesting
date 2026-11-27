"""Capture and store timestamped dashboard PNG photos + JSON state for daily review."""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import re

from PIL import Image, ImageDraw, ImageFont

from context_engine.settings import IST, load_settings


def _sanitize_label(label: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_-]+", "_", (label or "manual").strip()).strip("_")
    return cleaned[:40] or "manual"


def _capture_playwright_png(ui_url: str, png_path: Path) -> bool:
    if not ui_url:
        return False
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        return False

    sep = "&" if "?" in ui_url else "?"
    target_url = f"{ui_url}{sep}snapshot_mode=1"
    try:
        with sync_playwright() as p:
            browser = None
            for opts in ({"channel": "msedge", "headless": True}, {"headless": True}):
                try:
                    browser = p.chromium.launch(**opts)
                    break
                except Exception:
                    continue
            if browser is None:
                return False
            try:
                page = browser.new_page(viewport={"width": 1440, "height": 1200})
                page.goto(target_url, wait_until="networkidle", timeout=10000)
                page.wait_for_timeout(450)
                page.screenshot(path=str(png_path), full_page=True)
                return png_path.exists() and png_path.stat().st_size > 1000
            finally:
                browser.close()
    except Exception:
        return False


def _render_pil_scorecard(png_path: Path, snap_payload: dict) -> None:
    img = Image.new("RGB", (1400, 1600), color=(18, 21, 26))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()

    y = 32
    def line(text: str, color=(230, 233, 238), dy: int = 24):
        nonlocal y
        draw.text((40, y), text[:150], fill=color, font=font)
        y += dy

    ctx = snap_payload.get("quant_context") or {}
    t1 = ctx.get("tier1_market") or {}
    eng = snap_payload.get("engine_summary") or {}

    line(f"NSE 3-TIER QUANT CONTEXT & INTRADAY ENGINE SNAPSHOT | {snap_payload.get('captured_at_ist', '')}", (125, 176, 255), 32)
    line(f"Label: {snap_payload.get('label', '')} | Note: {snap_payload.get('note', '-')}", (240, 184, 73), 34)
    line("-" * 125, (70, 80, 95), 26)
    line(
        f"TIER 1 MARKET WEATHER | Mode: {t1.get('allowed_mode', 'N/A')} | Trend: {t1.get('trend_state', 'N/A')} "
        f"({t1.get('market_trend', 'NaN')}) | Vol: {t1.get('volatility_regime', 'N/A')} (VIX: {t1.get('india_vix', 'NaN')})",
        (86, 211, 122), 26,
    )
    line(
        f"Flow/FX: {t1.get('flow_fx_sentiment', 'NaN')} | News (Unverified): {t1.get('market_news_score', 'NaN')} | "
        f"Composite: {t1.get('composite_score', 'NaN')} | EOD As-Of: {t1.get('eod_as_of_date', 'N/A')}",
        (230, 233, 238), 28,
    )
    for idx, bullet in enumerate(t1.get("market_summary") or ["No OpenRouter brief available."], 1):
        line(f"  Brief {idx}: {bullet}", (175, 185, 200), 22)

    y += 14
    line("-" * 125, (70, 80, 95), 24)
    line("TIER 2: 10 NSE SECTORS (RANKED COMPOSITE [-1.0 .. +1.0])", (125, 176, 255), 28)
    for sec in (ctx.get("tier2_sectors") or [])[:10]:
        line(
            f"  #{sec.get('rank', '-'):>2} {sec.get('sector', ''):<10} | Comp={sec.get('composite_score', 'NaN')} "
            f"| Trend={sec.get('sector_trend', 'NaN')} | RS={sec.get('sector_rs', 'NaN')} | 1D={sec.get('ret_1d_pct', 'NaN')}%",
            (230, 233, 238), 22,
        )

    y += 14
    line("-" * 125, (70, 80, 95), 24)
    stocks = ctx.get("tier3_stocks") or []
    line("TIER 3: TOP 10 LEADERS & BOTTOM 5 LAGGARDS", (125, 176, 255), 28)
    for st in stocks[:10]:
        line(
            f"  #{st.get('rank', '-'):>3} {st.get('symbol', ''):<12} ({st.get('sector', ''):<7}) "
            f"Comp={st.get('composite_score', 'NaN')} | Tr={st.get('stock_trend', 'NaN')} | RS={st.get('stock_rs_vs_sector', 'NaN')} "
            f"| RVOL+Deliv={st.get('rvol_delivery', 'NaN')} | Close={st.get('close', 'NaN')}",
            (86, 211, 122), 22,
        )
    if len(stocks) > 10:
        line("  ...", (130, 140, 155), 20)
        for st in stocks[-5:]:
            line(
                f"  #{st.get('rank', '-'):>3} {st.get('symbol', ''):<12} ({st.get('sector', ''):<7}) "
                f"Comp={st.get('composite_score', 'NaN')} | Tr={st.get('stock_trend', 'NaN')} | RS={st.get('stock_rs_vs_sector', 'NaN')}",
                (255, 123, 114), 22,
            )

    y += 14
    line("-" * 125, (70, 80, 95), 24)
    line(
        f"LIVE ENGINE STATUS | State: {eng.get('state', 'idle')} | Strategy: {eng.get('strategy', '-')} "
        f"| Signals: {eng.get('signals_total', 0)} ({eng.get('would_trade', 0)} pass) | Today Net P&L: Rs {eng.get('net_pnl', 0)}",
        (240, 184, 73), 26,
    )
    img.save(png_path, format="PNG")


def _update_index(snapshots_dir: Path, entry: dict) -> list[dict]:
    index_path = snapshots_dir / "INDEX.json"
    items: list[dict] = []
    if index_path.exists():
        try:
            items = json.loads(index_path.read_text(encoding="utf-8"))
        except Exception:
            items = []
    items = [entry] + [x for x in items if x.get("png_file") != entry["png_file"]]
    items = items[:200]
    index_path.write_text(json.dumps(items, indent=2), encoding="utf-8")
    return items


def capture_dashboard_snapshot(
    ui_url: str,
    engine_state: dict,
    quant_ctx: dict,
    label: str = "manual",
    note: str = "",
    quant_root: Path | None = None,
) -> dict:
    """Capture a full-page dashboard PNG photo + JSON snapshot and update snapshots/INDEX.json."""
    settings = load_settings(quant_root=quant_root)
    now_ist = datetime.now(IST)
    day_iso = now_ist.date().isoformat()
    snap_day_dir = settings.snapshots_dir / day_iso
    snap_day_dir.mkdir(parents=True, exist_ok=True)

    safe_lbl = _sanitize_label(label)
    stem = f"SNAP_{day_iso}_{now_ist:%H-%M-%S}_{safe_lbl}"
    png_path = snap_day_dir / f"{stem}.png"
    json_path = snap_day_dir / f"{stem}.json"

    mv = (engine_state or {}).get("market_view") or {}
    td = (engine_state or {}).get("today") or {}
    ss = (engine_state or {}).get("signals_summary") or {}
    t1 = (quant_ctx or {}).get("tier1_market") or {}

    snap_payload = {
        "captured_at_ist": now_ist.strftime("%Y-%m-%d %H:%M:%S IST"),
        "day": day_iso,
        "label": safe_lbl,
        "note": (note or "").strip(),
        "quant_context": quant_ctx or {},
        "engine_summary": {
            "state": (engine_state or {}).get("state", "idle"),
            "strategy": (engine_state or {}).get("strategy", ""),
            "live_regime": (mv.get("regime") or {}).get("active"),
            "signals_total": ss.get("total", 0),
            "would_trade": ss.get("would_trade", 0),
            "net_pnl": td.get("net_pnl", 0.0),
            "net_r": td.get("net_r", 0.0),
            "trades_taken": td.get("trades_taken", 0),
        },
    }

    used_browser = _capture_playwright_png(ui_url, png_path)
    if not used_browser:
        _render_pil_scorecard(png_path, snap_payload)

    snap_payload["capture_method"] = "playwright_full_page" if used_browser else "pil_scorecard"
    json_path.write_text(json.dumps(snap_payload, indent=2), encoding="utf-8")

    entry = {
        "day": day_iso,
        "captured_at_ist": snap_payload["captured_at_ist"],
        "label": safe_lbl,
        "note": snap_payload["note"],
        "png_file": png_path.name,
        "json_file": json_path.name,
        "capture_method": snap_payload["capture_method"],
        "allowed_mode": t1.get("allowed_mode", "N/A"),
        "composite_score": t1.get("composite_score"),
        "engine_state": snap_payload["engine_summary"]["state"],
        "net_pnl": snap_payload["engine_summary"]["net_pnl"],
    }
    _update_index(settings.snapshots_dir, entry)
    return {
        "ok": True,
        "message": f"Saved snapshot photo {day_iso}/{png_path.name} ({snap_payload['capture_method']}).",
        "snapshot": entry,
        "png_path": str(png_path),
        "json_path": str(json_path),
    }
