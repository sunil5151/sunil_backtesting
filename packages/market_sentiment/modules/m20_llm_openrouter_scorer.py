"""[20] LLM Engine: OpenRouter Morning Brief + Sector/Stock News Scorer (Text-Only)."""
from __future__ import annotations

import json
import re
import time
from typing import Any

import requests

from shared import PipelineContext, add_scored_entry, clamp

TAG = "20"
NAME = "LLM Engine: OpenRouter Morning Brief + Sector/Stock News"
LAYER = "nlp"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    api_key = ctx.api_keys.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        return {"status": "SKIPPED_NO_KEY", "summary": "Add OPENROUTER_API_KEY in .env."}

    t0 = time.perf_counter()
    if not ctx.headlines_pool:
        return {"status": "SKIPPED_NO_DATA", "summary": "headlines_pool is empty.", "latency_ms": (time.perf_counter() - t0) * 1000.0}

    try:
        params = cfg.get("params") or {}
        max_h = int(params.get("max_headlines", 28))
        min_conf = float(params.get("min_confidence", 0.40))
        model = str(ctx.settings.get("OPENROUTER_MODEL", "z-ai/glm-5.3-flash"))

        valid_sectors = list(ctx.sector_index_map.keys())
        bullet_lines = "\n".join(
            f"- [{h['source']}] {h['title']} | {h['summary'][:120]}"
            for h in ctx.headlines_pool[:max_h]
        )
        prompt = (
            "Analyze these fresh Indian NSE/Nifty headlines and corporate filings.\n"
            "Return ONLY valid JSON matching this exact schema:\n"
            "{\n"
            '  "market_sentiment_score": float in [-1.0, +1.0],\n'
            '  "morning_brief": ["concise bullet 1", "concise bullet 2", "concise bullet 3"],\n'
            f'  "sector_scores": {{only mentioned keys from {valid_sectors}: float in [-1.0, +1.0]}},\n'
            '  "stock_scores": [{"symbol": "NSE_SYMBOL", "score": float in [-1.0, +1.0], "confidence": float in [0.0, 1.0]}]\n'
            "}\n"
            "Rules: Only score sectors/stocks clearly impacted in the headlines. Never invent prices.\n\n"
            f"HEADLINES:\n{bullet_lines}"
        )
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": model,
                "temperature": 0.0,
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": "Return strictly valid JSON only. Never output prose outside JSON."},
                    {"role": "user", "content": prompt},
                ],
            },
            timeout=45,
        )
        ms = (time.perf_counter() - t0) * 1000.0
        if r.status_code != 200:
            raise RuntimeError(f"HTTP {r.status_code}: {r.text[:200]}")

        msg_obj = ((r.json().get("choices") or [{}])[0].get("message")) or {}
        raw_content = str(msg_obj.get("content") or "").strip()
        m = re.search(r"\{.*\}", raw_content, flags=re.DOTALL)
        parsed = json.loads(m.group(0) if m else raw_content)

        llm_sc = clamp(float(parsed.get("market_sentiment_score", 0.0)))
        ctx.morning_brief.clear()
        for b in (parsed.get("morning_brief") or [])[:3]:
            if str(b).strip():
                ctx.morning_brief.append(str(b).strip())

        ctx.sector_news_map.clear()
        for sk, sv in (parsed.get("sector_scores") or {}).items():
            if sk in ctx.sector_index_map and sv is not None:
                try:
                    ctx.sector_news_map[sk] = round(clamp(float(sv)), 3)
                except Exception:
                    pass

        ctx.stock_news_map.clear()
        valid_100 = set(ctx.nifty100_symbols)
        buckets: dict[str, list[tuple[float, float]]] = {}
        for item in parsed.get("stock_scores") or []:
            if not isinstance(item, dict):
                continue
            sym = str(item.get("symbol") or "").strip().upper()
            conf = float(item.get("confidence") or 0.0)
            if sym in valid_100 and conf >= min_conf and item.get("score") is not None:
                buckets.setdefault(sym, []).append((clamp(float(item["score"])), conf))
        for sym, pairs in buckets.items():
            w_sum = sum(c for _, c in pairs)
            ctx.stock_news_map[sym] = round(sum(s * c for s, c in pairs) / w_sum, 3)

        brief_preview = ctx.morning_brief[0] if ctx.morning_brief else "Scored headlines."
        summary = f"Scored {len(ctx.sector_news_map)} sectors & {len(ctx.stock_news_map)} Nifty-100 stocks | {brief_preview[:80]}"
        add_scored_entry(
            ctx,
            tag=TAG,
            source_tag="POOL",
            step_id=f"[20] 14_openrouter_llm ({model})",
            api_name=f"OpenRouter LLM ({model})",
            pillar=str(cfg.get("pillar", "D. Filings, News & AI NLP")),
            score=llm_sc,
            weight=float(cfg.get("weight", 1.2)),
            summary=summary,
            metrics={"sectors_scored": len(ctx.sector_news_map), "stocks_scored": len(ctx.stock_news_map)},
            latency_ms=ms,
        )
        return {"status": "OK", "score": llm_sc, "summary": summary, "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
