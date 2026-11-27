"""[21] Aggregator: Pillar Summary, Allowed Mode & 3-Tier Sector/Stock Matrix."""
from __future__ import annotations

import time
from typing import Any

import numpy as np
import pandas as pd

from shared import PipelineContext, nan_weighted_mean, score_to_label

TAG = "21"
NAME = "Aggregator: Pillar Scores, Allowed Mode & 3-Tier Matrix"
LAYER = "aggregator"


def build_matrix(ctx: PipelineContext) -> dict[str, Any]:
    # 1. Tier 2: 10 NSE Sectors
    sec_records = []
    if not ctx.eod_sector_base.empty:
        for _, r in ctx.eod_sector_base.iterrows():
            sec = str(r["sector"])
            n_sc = ctx.sector_news_map.get(sec, np.nan)
            comp = nan_weighted_mean([(r["sector_trend"], 0.45), (r["sector_rs"], 0.45), (n_sc, 0.10)], min_weight=0.25)
            sec_records.append({
                "sector": sec,
                "composite": comp,
                "trend": r["sector_trend"],
                "rs": r["sector_rs"],
                "news": n_sc,
                "ret_1d_pct": r["ret_1d_pct"],
                "rsi_14": r.get("rsi_14", np.nan),
                "atr_pct": r.get("atr_pct", np.nan),
                "adx_14": r.get("adx_14", np.nan),
            })
    else:
        for sec in ctx.sector_index_map:
            syms_in_sec = [s for s in ctx.nifty100_symbols if ctx.symbol_to_sector.get(s) == sec and s in ctx.live_quotes]
            chgs = [ctx.live_quotes[s]["chg_pct"] for s in syms_in_sec if pd.notna(ctx.live_quotes[s].get("chg_pct"))]
            avg_chg = float(np.mean(chgs)) if chgs else np.nan
            tr = float(np.tanh(avg_chg / 1.5)) if pd.notna(avg_chg) else np.nan
            n_sc = ctx.sector_news_map.get(sec, np.nan)
            comp = nan_weighted_mean([(tr, 0.85), (n_sc, 0.15)], min_weight=0.25)
            sec_records.append({
                "sector": sec,
                "composite": comp,
                "trend": tr,
                "rs": np.nan,
                "news": n_sc,
                "ret_1d_pct": avg_chg,
                "rsi_14": np.nan,
                "atr_pct": np.nan,
                "adx_14": np.nan,
            })

    sec_out_df = pd.DataFrame(sec_records).sort_values("composite", ascending=False, na_position="last").reset_index(drop=True)
    sec_out_df["rank"] = range(1, len(sec_out_df) + 1)

    # 2. Tier 3: 100 Nifty-100 Stocks
    eod_stk_map = ctx.eod_stock_base.set_index("symbol").to_dict(orient="index") if not ctx.eod_stock_base.empty else {}
    stk_records = []
    for sym in ctx.nifty100_symbols:
        sec = ctx.symbol_to_sector.get(sym, "Infra")
        eb = eod_stk_map.get(sym, {})
        lq = ctx.live_quotes.get(sym, {})

        ret_1d = lq.get("chg_pct") if (lq and pd.notna(lq.get("chg_pct"))) else eb.get("ret_1d_pct", np.nan)
        tr = eb.get("stock_trend", np.nan)
        if pd.isna(tr) and pd.notna(ret_1d):
            tr = round(float(np.tanh(float(ret_1d) / 2.5)), 4)
        rs = eb.get("stock_rs", np.nan)
        rv = eb.get("rvol_dlv", np.nan)
        n_sc = ctx.stock_news_map.get(sym, np.nan)
        comp = nan_weighted_mean([(tr, 0.35), (rs, 0.35), (rv, 0.20), (n_sc, 0.10)], min_weight=0.25)
        stk_records.append({
            "symbol": sym,
            "sector": sec,
            "composite": comp,
            "trend": tr,
            "rs": rs,
            "rvol_dlv": rv,
            "news": n_sc,
            "ret_1d_pct": ret_1d,
            "rsi_14": eb.get("rsi_14", np.nan),
            "atr_pct": eb.get("atr_pct", np.nan),
            "adx_14": eb.get("adx_14", np.nan),
        })

    stk_out_df = pd.DataFrame(stk_records).sort_values("composite", ascending=False, na_position="last").reset_index(drop=True)
    stk_out_df["rank"] = range(1, len(stk_out_df) + 1)

    # 3. Active Source Weights & Pillar Summary
    active_df = pd.DataFrame(ctx.scored_entries)
    pillar_df = pd.DataFrame()
    final_score = 0.0
    has_quant_pillar = False
    if not active_df.empty:
        active_df = active_df[active_df["score"].notna()].copy()
        if not active_df.empty:
            has_quant_pillar = bool((~active_df["pillar"].astype(str).str.startswith("D.")).any())
            total_w = float(active_df["weight"].sum())
            # Cap Pillar D (News/NLP) at 10% decision weight when all quant pillars (A/B/C) are disabled.
            denom_w = total_w if has_quant_pillar else max(total_w, total_w / 0.10)
            active_df["norm_weight_pct"] = (active_df["weight"] / denom_w * 100.0).round(1)
            active_df["weighted_contrib"] = (active_df["score"] * active_df["weight"] / denom_w).round(4)
            final_score = round(float(active_df["weighted_contrib"].sum()), 4)

            p_rows = []
            for pname, grp in active_df.groupby("pillar", sort=True):
                pw = float(grp["weight"].sum())
                pscore = round(float((grp["score"] * grp["weight"]).sum() / pw), 4)
                p_rows.append({
                    "pillar": pname,
                    "apis_active": int(len(grp)),
                    "pillar_score": pscore,
                    "pillar_signal": score_to_label(pscore),
                    "pillar_weight_pct": round(pw / denom_w * 100.0, 1),
                })
            pillar_df = pd.DataFrame(p_rows)

    p_vals = pillar_df["pillar_score"].to_numpy() if not pillar_df.empty else np.array([])
    has_conflict = (len(p_vals) >= 2) and (p_vals.max() >= 0.22) and (p_vals.min() <= -0.22)
    if has_quant_pillar and final_score >= 0.20 and not has_conflict:
        allowed_mode, mode_cls = "TREND_LONG", "good"
    elif has_quant_pillar and final_score <= -0.20 and not has_conflict:
        allowed_mode, mode_cls = "TREND_SHORT", "bad"
    elif has_conflict:
        allowed_mode, mode_cls = "SELECTIVE / CONFLICT", "bad" if final_score < 0 else "good"
    else:
        allowed_mode, mode_cls = "RANGE / SELECTIVE", "neutral"

    return {
        "sec_out_df": sec_out_df,
        "stk_out_df": stk_out_df,
        "active_df": active_df,
        "pillar_df": pillar_df,
        "final_score": final_score,
        "final_signal": score_to_label(final_score),
        "allowed_mode": allowed_mode,
        "mode_cls": mode_cls,
    }


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    ctx.matrix = build_matrix(ctx)
    ms = (time.perf_counter() - t0) * 1000.0
    m = ctx.matrix
    return {
        "status": "OK",
        "score": m["final_score"],
        "summary": f"Mode={m['allowed_mode']} | Score={m['final_score']:+.3f} | {len(m['active_df'])} scored sources.",
        "latency_ms": ms,
    }
