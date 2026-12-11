"""[08] NSE corporate announcements (official exchange filings) fetcher."""
from __future__ import annotations

import time
from typing import Any

import requests

from shared import PipelineContext

TAG = "08"
NAME = "NSE Corporate Announcements (Exchange Filings)"
LAYER = "fetcher"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        sess = requests.Session()
        sess.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/128.0.0.0 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Referer": "https://www.nseindia.com/companies-listing/corporate-filings-announcements",
        })
        sess.get("https://www.nseindia.com", timeout=8)
        r = sess.get("https://www.nseindia.com/api/corporate-announcements?index=equities", timeout=10)
        ms = (time.perf_counter() - t0) * 1000.0
        r.raise_for_status()
        payload = r.json()
        limit = int((cfg.get("params") or {}).get("limit", 25))
        raw_list = payload[:limit] if isinstance(payload, list) else []

        items, raw_texts = [], []
        for row in raw_list:
            sym = str(row.get("symbol") or "").strip()
            desc = str(row.get("desc") or "").strip()
            att_txt = str(row.get("attchmntText") or "").strip()
            raw_texts.append(f"{sym}: {desc} - {att_txt[:160]}")
            items.append({
                "source": "NSE_FILING",
                "title": f"[NSE Filing] {sym} - {desc}",
                "summary": att_txt[:200],
                "published": str(row.get("an_dt") or ""),
            })

        ctx.raw[TAG] = {
            "source_tag": "NSE_FILING",
            "step_id": "8_exchange_corp_filings",
            "api_name": NAME,
            "items": items,
            "raw_texts": raw_texts,
        }
        return {"status": "OK", "summary": f"Fetched {len(raw_list)} NSE filings.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
