"""[14] Pure Math Engine: Live Quotes & Nifty-100 Breadth (from [01] or [04])."""
from __future__ import annotations

import time
from typing import Any

import numpy as np
import pandas as pd

from shared import PipelineContext, add_scored_entry, clamp

TAG = "14"
NAME = "Math Engine: Live Quotes & Nifty-100 Breadth"
LAYER = "math"


def compute_quotes_score(ctx: PipelineContext, qdf: pd.DataFrame) -> tuple[float, str, dict[str, Any]]:
    """Update ctx.live_quotes and compute standardized live market + breadth score."""
    for _, r in qdf.iterrows():
        sym = str(r.get("symbol") or "").strip().upper()
        if sym and pd.notna(r.get("ltp")) and float(r["ltp"]) > 0:
            ctx.live_quotes[sym] = {
                "ltp": float(r["ltp"]),
                "prev_close": float(r.get("prev_close") or 0.0),
                "chg_pct": float(r["chg_pct"]) if pd.notna(r.get("chg_pct")) else np.nan,
            }

    nifty_df = qdf[qdf["symbol"] == "NIFTY"]
    vix_df = qdf[qdf["symbol"] == "INDIAVIX"]
    if nifty_df.empty or vix_df.empty:
        raise ValueError(f"Missing NIFTY or INDIAVIX in quote payload (got {len(qdf)} rows).")

    nifty_row = nifty_df.iloc[0]
    vix_row = vix_df.iloc[0]
    stocks_q = qdf[qdf["symbol"].isin(ctx.nifty100_symbols)].dropna(subset=["chg_pct"])

    adv = int((stocks_q["chg_pct"] > 0).sum())
    dec = int((stocks_q["chg_pct"] < 0).sum())
    total_st = max(len(stocks_q), 1)
    breadth_score = (adv - dec) / total_st

    nifty_ltp = float(nifty_row["ltp"] or 0.0)
    nifty_chg = 0.0 if pd.isna(nifty_row["chg_pct"]) else float(nifty_row["chg_pct"])
    nifty_score = float(np.tanh(nifty_chg / 1.0))

    vix_val = float(vix_row["ltp"] or 15.0)
    vix_chg = 0.0 if pd.isna(vix_row["chg_pct"]) else float(vix_row["chg_pct"])
    vix_score = clamp(-0.5 * (vix_chg / 5.0) - (0.3 if vix_val > 20 else (-0.15 if vix_val < 14 else 0.0)))

    comp_score = 0.45 * nifty_score + 0.35 * breadth_score + 0.20 * vix_score
    summary = (
        f"NIFTY {nifty_ltp:,.2f} ({nifty_chg:+.2f}%), "
        f"VIX {vix_val:.2f} ({vix_chg:+.2f}%), Nifty-100 Breadth {adv} Adv / {dec} Dec."
    )
    metrics = {
        "nifty_ltp": nifty_ltp,
        "nifty_chg_pct": round(nifty_chg, 2),
        "india_vix": round(vix_val, 2),
        "adv_100": adv,
        "dec_100": dec,
        "stocks_quoted": int(len(stocks_q)),
    }
    return comp_score, summary, metrics


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    scores: list[float] = []
    summaries: list[str] = []

    sources = [("01", "1_openalgo_quotes_breadth", "OpenAlgo: multiquotes"), ("04", "4_groww_direct_api", "Groww Direct Cloud API")]
    for src_tag, step_id, api_label in sources:
        payload = ctx.raw.get(src_tag)
        if payload is None:
            continue
        qdf = payload["df"] if isinstance(payload, dict) else payload
        if not isinstance(qdf, pd.DataFrame) or qdf.empty:
            continue
        comp_score, summary, metrics = compute_quotes_score(ctx, qdf)
        if isinstance(payload, dict) and payload.get("auth_mode"):
            metrics["auth_mode"] = payload["auth_mode"]
        src_cfg = ctx.module_cfg(src_tag)
        weight = float(src_cfg.get("weight", 1.2))
        add_scored_entry(
            ctx,
            tag=TAG,
            source_tag=src_tag,
            step_id=f"[14←{src_tag}] {step_id}",
            api_name=api_label,
            pillar=str(cfg.get("pillar", "A. Live Market & Derivatives")),
            score=comp_score,
            weight=weight,
            summary=summary,
            metrics=metrics,
            latency_ms=float((ctx.module_audit.get(src_tag) or {}).get("latency_ms", 0.0)),
        )
        scores.append(comp_score)
        summaries.append(f"[{src_tag}] {summary}")

    ms = (time.perf_counter() - t0) * 1000.0
    if not scores:
        return {"status": "SKIPPED_NO_DATA", "summary": "No live quote payloads ([01]/[04]) available.", "latency_ms": ms}
    avg_sc = float(np.mean(scores))
    return {"status": "OK", "score": avg_sc, "summary": " | ".join(summaries), "latency_ms": ms}
