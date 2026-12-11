"""[12] Marketaux API entity-scored India financial news fetcher."""
from __future__ import annotations

import time
from typing import Any

import requests

from shared import PipelineContext

TAG = "12"
NAME = "Marketaux API: Entity-Scored News"
LAYER = "fetcher"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    api_key = ctx.api_keys.get("MARKETAUX_API_KEY", "").strip()
    if not api_key:
        return {"status": "SKIPPED_NO_KEY", "summary": "Add MARKETAUX_API_KEY in .env."}

    t0 = time.perf_counter()
    try:
        timeout = int(ctx.settings.get("REQUEST_TIMEOUT_SEC", 12))
        limit = int((cfg.get("params") or {}).get("limit", 10))
        r = requests.get(
            "https://api.marketaux.com/v1/news/all",
            params={"api_token": api_key, "countries": "in", "filter_entities": "true", "language": "en", "limit": limit},
            timeout=timeout,
        )
        ms = (time.perf_counter() - t0) * 1000.0
        r.raise_for_status()
        data = r.json().get("data") or []
        items, entity_scores = [], []
        for art in data:
            items.append({
                "source": "MARKETAUX",
                "title": str(art.get("title") or ""),
                "summary": str(art.get("description") or ""),
                "published": str(art.get("published_at") or ""),
            })
            for ent in art.get("entities") or []:
                if ent.get("sentiment_score") is not None:
                    entity_scores.append(float(ent["sentiment_score"]))

        ctx.raw[TAG] = {
            "source_tag": "MARKETAUX",
            "step_id": "12_marketaux_api",
            "api_name": NAME,
            "items": items,
            "entity_scores": entity_scores,
        }
        return {"status": "OK", "summary": f"Fetched {len(items)} Marketaux articles.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
