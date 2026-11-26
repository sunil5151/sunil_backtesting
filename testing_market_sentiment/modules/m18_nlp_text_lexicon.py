"""[18] NLP Engine: Headline Lexicon & Entity Scorer (from [08], [10], [11], [12], [13])."""
from __future__ import annotations

import time
from typing import Any

import numpy as np

from shared import TEXT_FETCHER_TAGS, PipelineContext, add_scored_entry, lexicon_headline_score

TAG = "18"
NAME = "NLP Engine: Headline Lexicon & Entity Scorer"
LAYER = "nlp"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    scores: list[float] = []
    summaries: list[str] = []

    for src_tag in TEXT_FETCHER_TAGS:
        payload = ctx.raw.get(src_tag)
        if not isinstance(payload, dict):
            continue
        items = payload.get("items") or []
        if src_tag == "08":
            texts = payload.get("raw_texts") or [f"{x.get('title', '')} {x.get('summary', '')}" for x in items]
            sc = lexicon_headline_score(texts)
            summ = f"Scored {len(items)} NSE filings via lexicon -> {sc:+.3f}."
        elif src_tag == "12":
            ents = payload.get("entity_scores") or []
            sc = float(np.mean(ents)) if ents else lexicon_headline_score([x.get("title", "") for x in items])
            summ = f"Scored {len(items)} Marketaux articles ({len(ents)} entities) -> {sc:+.3f}."
        elif src_tag == "13":
            sents = payload.get("sentiments") or []
            sc = float(np.mean(sents)) if sents else lexicon_headline_score([f"{x.get('title', '')} {x.get('summary', '')}" for x in items])
            summ = f"Scored {len(items)} Sonar CSV rows -> {sc:+.3f}."
        else:
            texts = [f"{x.get('title', '')} {x.get('summary', '')}" for x in items]
            sc = lexicon_headline_score(texts)
            summ = f"Scored {len(items)} headlines via lexicon -> {sc:+.3f}."

        src_cfg = ctx.module_cfg(src_tag)
        weight = float(src_cfg.get("weight", 0.6))
        step_id = f"[18←{src_tag}] {payload.get('step_id', src_tag)}"
        add_scored_entry(
            ctx,
            tag=TAG,
            source_tag=src_tag,
            step_id=step_id,
            api_name=str(payload.get("api_name", src_cfg.get("name", src_tag))),
            pillar=str(src_cfg.get("pillar", cfg.get("pillar", "D. Filings, News & AI NLP"))),
            score=sc,
            weight=weight,
            summary=summ,
            latency_ms=float((ctx.module_audit.get(src_tag) or {}).get("latency_ms", 0.0)),
        )
        scores.append(sc)
        summaries.append(f"[{src_tag}] {sc:+.3f}")

    ms = (time.perf_counter() - t0) * 1000.0
    if not scores:
        return {"status": "SKIPPED_NO_DATA", "summary": "No text payloads ([08],[10],[11],[12],[13]) available.", "latency_ms": ms}
    return {"status": "OK", "score": float(np.mean(scores)), "summary": " | ".join(summaries), "latency_ms": ms}
