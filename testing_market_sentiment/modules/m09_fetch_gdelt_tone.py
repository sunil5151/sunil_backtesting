"""[09] GDELT 2.0 DOC API 24h India media tone fetcher."""
from __future__ import annotations

import time
from typing import Any

import requests

from shared import PipelineContext

TAG = "09"
NAME = "GDELT 2.0 DOC API: 24h India Media Tone"
LAYER = "fetcher"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        timespan = str((cfg.get("params") or {}).get("timespan", "24h"))
        timeout = int(ctx.settings.get("REQUEST_TIMEOUT_SEC", 12))
        g_params = {
            "query": "(India OR Nifty OR Sensex OR RBI) (market OR economy OR stocks)",
            "mode": "timelinetone",
            "timespan": timespan,
            "format": "json",
        }
        g_headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/128.0.0.0 Safari/537.36"}
        r = requests.get("https://api.gdeltproject.org/api/v2/doc/doc", params=g_params, headers=g_headers, timeout=timeout)
        if r.status_code == 429:
            time.sleep(5.5)
            r = requests.get("https://api.gdeltproject.org/api/v2/doc/doc", params=g_params, headers=g_headers, timeout=timeout)
        ms = (time.perf_counter() - t0) * 1000.0
        if r.status_code == 429:
            return {"status": "ERROR", "summary": "GDELT HTTP 429 rate-limited (1 req / 5s limit).", "latency_ms": ms}
        r.raise_for_status()
        tl = ((r.json() or {}).get("timeline") or [{}])[0].get("data") or []
        tones = [float(pt.get("value")) for pt in tl if pt.get("value") is not None]
        if not tones:
            return {"status": "ERROR", "summary": "GDELT returned empty timeline.", "latency_ms": ms}
        ctx.raw[TAG] = {"tones": tones}
        return {"status": "OK", "summary": f"Fetched {len(tones)} GDELT tone points.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
