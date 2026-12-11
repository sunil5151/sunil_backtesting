"""[19] NLP Engine: Local FinBERT Financial Sentiment (ProsusAI/finbert)."""
from __future__ import annotations

import time
from typing import Any

import numpy as np

from shared import PipelineContext, add_scored_entry

TAG = "19"
NAME = "NLP Engine: Local FinBERT (ProsusAI/finbert)"
LAYER = "nlp"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    if not ctx.headlines_pool:
        return {"status": "SKIPPED_NO_DATA", "summary": "headlines_pool is empty.", "latency_ms": (time.perf_counter() - t0) * 1000.0}

    try:
        from transformers import pipeline

        max_h = int((cfg.get("params") or {}).get("max_headlines", 30))
        clf = pipeline("text-classification", model="ProsusAI/finbert", top_k=None)
        preds = clf([h["title"][:256] for h in ctx.headlines_pool[:max_h]])
        ms = (time.perf_counter() - t0) * 1000.0
        nets = []
        for pred in preds:
            pmap = {p["label"].lower(): float(p["score"]) for p in pred}
            nets.append(pmap.get("positive", 0.0) - pmap.get("negative", 0.0))

        fb_score = float(np.mean(nets))
        summary = f"Scored {len(nets)} headlines via FinBERT -> {fb_score:+.3f}."
        add_scored_entry(
            ctx,
            tag=TAG,
            source_tag="POOL",
            step_id="[19] 13_finbert_local_nlp",
            api_name=NAME,
            pillar=str(cfg.get("pillar", "D. Filings, News & AI NLP")),
            score=fb_score,
            weight=float(cfg.get("weight", 1.0)),
            summary=summary,
            latency_ms=ms,
        )
        return {"status": "OK", "score": fb_score, "summary": summary, "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
