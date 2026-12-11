"""[06] Yahoo Finance global equities, VIX, DXY, USD/INR, Crude & Gold fetcher."""
from __future__ import annotations

import time
from typing import Any
from urllib.parse import quote

import requests

from shared import PipelineContext

TAG = "06"
NAME = "Yahoo Finance: Global Equities, DXY, USD/INR, Crude & Gold"
LAYER = "fetcher"

GLOBAL_ASSETS: list[tuple[str, str, float, float]] = [
    ("S&P 500", "^GSPC", +1.0, 1.0),
    ("Nasdaq", "^IXIC", +1.0, 1.2),
    ("CBOE VIX", "^VIX", -1.0, 6.0),
    ("DXY", "DX-Y.NYB", -1.0, 0.5),
    ("USD/INR", "INR=X", -1.0, 0.35),
    ("Brent Crude", "BZ=F", -1.0, 1.8),
    ("Gold", "GC=F", -0.3, 1.2),
]


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        rows = []
        headers = {"User-Agent": "Mozilla/5.0"}
        timeout = int(ctx.settings.get("REQUEST_TIMEOUT_SEC", 12))
        for asset_name, ticker, india_sign, scale_pct in GLOBAL_ASSETS:
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{quote(ticker, safe='')}?interval=1d&range=5d"
            r = requests.get(url, headers=headers, timeout=timeout)
            if r.status_code != 200:
                continue
            res = ((r.json() or {}).get("chart") or {}).get("result") or []
            if not res:
                continue
            closes = [c for c in (((res[0].get("indicators") or {}).get("quote") or [{}])[0].get("close") or []) if c is not None]
            if len(closes) < 2:
                continue
            last_c, prev_c = float(closes[-1]), float(closes[-2])
            chg_pct = (last_c - prev_c) / prev_c * 100.0 if prev_c > 0 else 0.0
            rows.append({
                "asset": asset_name,
                "ticker": ticker,
                "india_sign": india_sign,
                "scale_pct": scale_pct,
                "chg_1d_pct": round(chg_pct, 2),
            })

        ms = (time.perf_counter() - t0) * 1000.0
        if not rows:
            return {"status": "ERROR", "summary": "No Yahoo Finance global quotes returned.", "latency_ms": ms}
        ctx.raw[TAG] = rows
        return {"status": "OK", "summary": f"Fetched {len(rows)}/{len(GLOBAL_ASSETS)} global assets.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
