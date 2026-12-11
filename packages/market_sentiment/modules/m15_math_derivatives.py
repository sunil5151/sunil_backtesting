"""[15] Pure Math Engine: Option Chain PCR, OI Walls, Basis, IV Skew & Orderbook Depth."""
from __future__ import annotations

import time
from typing import Any

import numpy as np
import pandas as pd

from shared import PipelineContext, add_scored_entry

TAG = "15"
NAME = "Math Engine: Option Chain PCR, Skew & Orderbook Depth"
LAYER = "math"


def score_option_chain(oc_raw: dict[str, Any]) -> tuple[float, str, dict[str, Any]]:
    cdf: pd.DataFrame = oc_raw["chain_df"]
    exp_code = str(oc_raw.get("exp_code", ""))
    total_ce_oi = int(cdf["ce_oi"].sum())
    total_pe_oi = int(cdf["pe_oi"].sum())
    pcr_oi = (total_pe_oi / total_ce_oi) if total_ce_oi > 0 else 1.0
    put_wall = float(cdf.loc[cdf["pe_oi"].idxmax(), "strike"])
    call_wall = float(cdf.loc[cdf["ce_oi"].idxmax(), "strike"])
    pcr_score = float(np.tanh((pcr_oi - 1.0) / 0.35))
    summary = f"Expiry {exp_code} | PCR(OI)={pcr_oi:.2f} | Support={put_wall:,.0f}, Resistance={call_wall:,.0f}."
    metrics = {"pcr_oi": round(pcr_oi, 3), "put_wall": put_wall, "call_wall": call_wall}
    return pcr_score, summary, metrics


def score_skew_basis_depth(sk_raw: dict[str, Any]) -> tuple[float, str, dict[str, Any]]:
    spot = float(sk_raw.get("spot") or 0.0)
    syn_fut = float(sk_raw.get("syn_fut") or 0.0)
    basis_pct = ((syn_fut - spot) / spot * 100.0) if spot > 0 else 0.0
    ce_iv = sk_raw.get("ce_iv", np.nan)
    pe_iv = sk_raw.get("pe_iv", np.nan)
    iv_skew = (float(pe_iv) - float(ce_iv)) if (pd.notna(pe_iv) and pd.notna(ce_iv)) else np.nan
    buy_q = int(sk_raw.get("buy_q") or 0)
    sell_q = int(sk_raw.get("sell_q") or 0)
    depth_ok = int(sk_raw.get("depth_ok") or 0)

    parts = [(float(np.tanh(basis_pct / 0.15)), 0.45)]
    if pd.notna(iv_skew):
        parts.append((float(np.tanh(-(iv_skew - 1.5) / 3.0)), 0.35))
    depth_imb = ((buy_q - sell_q) / (buy_q + sell_q)) if (depth_ok > 0 and (buy_q + sell_q) > 0) else 0.0
    if depth_ok > 0:
        parts.append((depth_imb, 0.20))

    comp = sum(v * w for v, w in parts) / sum(w for _, w in parts)
    summary = f"Basis {syn_fut - spot:+.1f} pts ({basis_pct:+.2f}%) | Depth Imb={depth_imb:+.2f}."
    metrics = {"basis_pct": round(basis_pct, 3), "depth_imb": round(depth_imb, 3)}
    return float(comp), summary, metrics


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    scores: list[float] = []
    summaries: list[str] = []
    pillar = str(cfg.get("pillar", "A. Live Market & Derivatives"))

    if isinstance(ctx.raw.get("02"), dict) and not ctx.raw["02"]["chain_df"].empty:
        sc, summ, met = score_option_chain(ctx.raw["02"])
        w = float(ctx.module_cfg("02").get("weight", 1.5))
        add_scored_entry(
            ctx, tag=TAG, source_tag="02", step_id="[15←02] 2_openalgo_option_chain",
            api_name="OpenAlgo: optionchain", pillar=pillar, score=sc, weight=w, summary=summ, metrics=met,
            latency_ms=float((ctx.module_audit.get("02") or {}).get("latency_ms", 0.0)),
        )
        scores.append(sc)
        summaries.append(summ)

    if isinstance(ctx.raw.get("03"), dict):
        sc, summ, met = score_skew_basis_depth(ctx.raw["03"])
        w = float(ctx.module_cfg("03").get("weight", 1.3))
        add_scored_entry(
            ctx, tag=TAG, source_tag="03", step_id="[15←03] 3_openalgo_skew_basis_depth",
            api_name="OpenAlgo: skew + basis + depth", pillar=pillar, score=sc, weight=w, summary=summ, metrics=met,
            latency_ms=float((ctx.module_audit.get("03") or {}).get("latency_ms", 0.0)),
        )
        scores.append(sc)
        summaries.append(summ)

    ms = (time.perf_counter() - t0) * 1000.0
    if not scores:
        return {"status": "SKIPPED_NO_DATA", "summary": "No derivatives payloads ([02]/[03]) available.", "latency_ms": ms}
    return {"status": "OK", "score": float(np.mean(scores)), "summary": " | ".join(summaries), "latency_ms": ms}
