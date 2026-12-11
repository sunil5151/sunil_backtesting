"""[11] NewsData.io India business headlines fetcher."""
from __future__ import annotations

import time
from typing import Any

import requests

from shared import PipelineContext

TAG = "11"
NAME = "NewsData.io API: India Business News"
LAYER = "fetcher"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    api_key = ctx.api_keys.get("NEWSDATA_API_KEY", "").strip()
    if not api_key:
        return {"status": "SKIPPED_NO_KEY", "summary": "Add NEWSDATA_API_KEY in .env."}

    t0 = time.perf_counter()
    try:
        timeout = int(ctx.settings.get("REQUEST_TIMEOUT_SEC", 12))
        limit = int((cfg.get("params") or {}).get("limit", 15))
        r = requests.get(
            "https://newsdata.io/api/1/latest",
            params={"apikey": api_key, "country": "in", "category": "business", "language": "en"},
            timeout=timeout,
        )
        ms = (time.perf_counter() - t0) * 1000.0
        r.raise_for_status()
        payload = r.json() or {}
        if payload.get("status") == "error" or not isinstance(payload.get("results"), list):
            raise RuntimeError(f"NewsData error: {payload}")
        items = [
            {
                "source": "NEWSDATA",
                "title": str(a.get("title") or ""),
                "summary": str(a.get("description") or ""),
                "published": str(a.get("pubDate") or ""),
            }
            for a in payload["results"][:limit]
            if a.get("title")
        ]
        ctx.raw[TAG] = {
            "source_tag": "NEWSDATA",
            "step_id": "11_newsdata_api",
            "api_name": NAME,
            "items": items,
        }
        return {"status": "OK", "summary": f"Fetched {len(items)} NewsData articles.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
