"""[10] Indian financial RSS feeds fetcher (Livemint, ET Markets, Google News IN)."""
from __future__ import annotations

import re
import time
from typing import Any

import requests

from shared import PipelineContext

TAG = "10"
NAME = "Indian Market RSS (Livemint + ET + Google News)"
LAYER = "fetcher"

RSS_URLS: list[tuple[str, str]] = [
    ("Livemint", "https://www.livemint.com/rss/markets"),
    ("ET Markets", "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms"),
    ("Google News IN", "https://news.google.com/rss/search?q=(Nifty+OR+Sensex+OR+NSE)+when:1d&hl=en-IN&gl=IN&ceid=IN:en"),
]


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        import feedparser

        per_feed = int((cfg.get("params") or {}).get("per_feed_limit", 14))
        collected = []
        headers = {"User-Agent": "Mozilla/5.0"}
        for src_name, url in RSS_URLS:
            try:
                resp = requests.get(url, headers=headers, timeout=8)
                if resp.status_code != 200:
                    continue
                feed = feedparser.parse(resp.text)
                for entry in feed.entries[:per_feed]:
                    title = str(entry.get("title") or "").strip()
                    summary = re.sub(r"<[^>]+>", " ", str(entry.get("summary") or "")).strip()
                    if title:
                        collected.append({
                            "source": src_name,
                            "title": title,
                            "summary": summary,
                            "published": str(entry.get("published") or ""),
                        })
            except Exception:
                continue

        ms = (time.perf_counter() - t0) * 1000.0
        ctx.raw[TAG] = {
            "source_tag": "INDIA_RSS",
            "step_id": "10_indian_news_rss",
            "api_name": NAME,
            "items": collected,
        }
        return {"status": "OK", "summary": f"Fetched {len(collected)} RSS headlines.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
