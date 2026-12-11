"""[17] Pure Math Engine: Global Macro, FRED Rates & GDELT Tone (from [06], [07], [09])."""
from __future__ import annotations

import time
from typing import Any

import numpy as np

from shared import PipelineContext, add_scored_entry

TAG = "17"
NAME = "Math Engine: Global Macro, FRED Rates & GDELT Tone"
LAYER = "math"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    scores: list[float] = []
    summaries: list[str] = []

    yahoo_rows = ctx.raw.get("06")
    if isinstance(yahoo_rows, list) and yahoo_rows:
        scored = [
            {**r, "score": float(np.tanh(float(r["india_sign"]) * (float(r["chg_1d_pct"]) / float(r["scale_pct"]))))}
            for r in yahoo_rows
        ]
        macro_score = float(np.mean([r["score"] for r in scored]))
        parts_txt = ", ".join(f"{r['asset']} {r['chg_1d_pct']:+.2f}%" for r in scored)
        w06 = float(ctx.module_cfg("06").get("weight", 1.0))
        add_scored_entry(
            ctx, tag=TAG, source_tag="06", step_id="[17←06] 6_yahoo_global_macro",
            api_name="Yahoo Finance Global Macro", pillar="C. Global Macro & Rates",
            score=macro_score, weight=w06, summary=parts_txt,
            metrics={r["ticker"]: r["chg_1d_pct"] for r in scored},
            latency_ms=float((ctx.module_audit.get("06") or {}).get("latency_ms", 0.0)),
        )
        scores.append(macro_score)
        summaries.append(parts_txt)

    fred_rows = ctx.raw.get("07")
    if isinstance(fred_rows, list) and fred_rows:
        fscored = [
            {**r, "score": float(np.tanh(-float(r["diff"]) / float(r["chg_scale"])))}
            for r in fred_rows
        ]
        fred_score = float(np.mean([r["score"] for r in fscored]))
        ftxt = " | ".join(f"{r['series']}={r['latest']:.2f}% ({r['diff']:+.2f})" for r in fscored)
        w07 = float(ctx.module_cfg("07").get("weight", 0.8))
        add_scored_entry(
            ctx, tag=TAG, source_tag="07", step_id="[17←07] 7_fred_us_macro",
            api_name="FRED US Yields & Credit Spread", pillar="C. Global Macro & Rates",
            score=fred_score, weight=w07, summary=ftxt,
            latency_ms=float((ctx.module_audit.get("07") or {}).get("latency_ms", 0.0)),
        )
        scores.append(fred_score)
        summaries.append(ftxt)

    gdelt_raw = ctx.raw.get("09")
    if isinstance(gdelt_raw, dict) and gdelt_raw.get("tones"):
        avg_tone = float(np.mean(gdelt_raw["tones"]))
        g_score = float(np.tanh(avg_tone / 2.5))
        gtxt = f"24h Avg Media Tone={avg_tone:+.2f}."
        w09 = float(ctx.module_cfg("09").get("weight", 0.5))
        add_scored_entry(
            ctx, tag=TAG, source_tag="09", step_id="[17←09] 9_gdelt_macro_tone",
            api_name="GDELT 2.0 DOC API", pillar="D. Filings, News & AI NLP",
            score=g_score, weight=w09, summary=gtxt,
            latency_ms=float((ctx.module_audit.get("09") or {}).get("latency_ms", 0.0)),
        )
        scores.append(g_score)
        summaries.append(gtxt)

    ms = (time.perf_counter() - t0) * 1000.0
    if not scores:
        return {"status": "SKIPPED_NO_DATA", "summary": "No global macro payloads ([06]/[07]/[09]) available.", "latency_ms": ms}
    return {"status": "OK", "score": float(np.mean(scores)), "summary": " | ".join(summaries), "latency_ms": ms}
