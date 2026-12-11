"""Step 3: Join Step 2A numeric matrix + Step 2B text scores into 3-Tier Context Parquet & JSON."""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path

import numpy as np
import pandas as pd

from context_engine.settings import IST, load_settings
from context_engine.universe_builder import build_or_load_universe_map


def nan_weighted_scalar(pairs: list[tuple[float | None, float]]) -> float:
    """NaN-aware weighted average across scalar inputs; never turns NaN into 0.0."""
    num, den = 0.0, 0.0
    for val, weight in pairs:
        if val is not None and not pd.isna(val):
            num += float(val) * weight
            den += weight
    return round(num / den, 4) if den > 0.0 else float("nan")


def _clean_val(val):
    if val is None or pd.isna(val):
        return None
    if isinstance(val, (float, np.floating)):
        return round(float(val), 4)
    return val


def determine_allowed_mode(trend_state: str, volatility_regime: str, mkt_comp: float) -> str:
    """Derive Phase 2 allowed trading mode cleanly from numeric market weather."""
    if volatility_regime == "HIGH_VOL" and trend_state == "CHOPPY":
        return "NO_TRADE_CHAOS"
    if trend_state == "UPTREND" and (pd.isna(mkt_comp) or mkt_comp >= 0.15):
        return "TREND_LONG"
    if trend_state == "DOWNTREND" and (pd.isna(mkt_comp) or mkt_comp <= -0.15):
        return "TREND_SHORT"
    return "MEAN_REVERSION_ONLY"


def _load_step_inputs(settings, day_iso: str, step2a_res: dict | None, step2b_res: dict | None) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict]:
    if step2a_res is None:
        fac = pd.read_parquet(settings.factors_dir / f"{day_iso}_numeric.parquet")
        mkt_df, sec_df, stk_df = fac[fac["tier"] == "MARKET"].copy(), fac[fac["tier"] == "SECTOR"].copy(), fac[fac["tier"] == "STOCK"].copy()
    else:
        mkt_df, sec_df, stk_df = step2a_res["market"].copy(), step2a_res["sector"].copy(), step2a_res["stock"].copy()

    if step2b_res is None:
        meta_p = settings.text_scores_dir / day_iso / "summary.json"
        stk_p = settings.text_scores_dir / day_iso / "news_scores.parquet"
        meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.exists() else {}
        news_info = {
            "mkt_news": meta.get("market_news_score"),
            "sec_news": meta.get("sector_scores") or {},
            "summary": meta.get("market_summary") or [],
            "status": meta.get("status", "SKIPPED"),
            "stk_df": pd.read_parquet(stk_p) if stk_p.exists() else pd.DataFrame(columns=["symbol", "news_score", "event"]),
        }
    else:
        news_info = {
            "mkt_news": step2b_res.get("market_news_score"),
            "sec_news": step2b_res.get("sector_scores") or {},
            "summary": step2b_res.get("market_summary") or [],
            "status": step2b_res.get("status", "OK"),
            "stk_df": step2b_res.get("stock_scores_df"),
        }
    return mkt_df, sec_df, stk_df, news_info


def _build_tier1(mrow: dict, news_info: dict, day_iso: str, eod_date: str) -> dict:
    mkt_comp = nan_weighted_scalar([
        (mrow.get("market_trend"), 0.50),
        (mrow.get("flow_fx_sentiment"), 0.40),
        (news_info["mkt_news"], 0.10),
    ])
    t_state = str(mrow.get("trend_state") or "CHOPPY")
    v_reg = str(mrow.get("volatility_regime") or "NORMAL_VOL")
    return {
        "context_date": day_iso,
        "eod_as_of_date": eod_date,
        "generated_at_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST"),
        "allowed_mode": determine_allowed_mode(t_state, v_reg, mkt_comp),
        "trend_state": t_state,
        "volatility_regime": v_reg,
        "market_trend": _clean_val(mrow.get("market_trend")),
        "volatility_score": _clean_val(mrow.get("volatility_score")),
        "flow_fx_sentiment": _clean_val(mrow.get("flow_fx_sentiment")),
        "market_news_score": _clean_val(news_info["mkt_news"]),
        "news_verified": False,
        "news_status": news_info["status"],
        "composite_score": _clean_val(mkt_comp),
        "adx14": _clean_val(mrow.get("adx14")),
        "india_vix": _clean_val(mrow.get("india_vix")),
        "nifty_close": _clean_val(mrow.get("nifty_close")),
        "market_summary": [str(x) for x in news_info["summary"][:3]],
    }


def _build_tier2(sec_df: pd.DataFrame, sec_news_map: dict, eod_date: str) -> list[dict]:
    rows = []
    for _, r in sec_df.iterrows():
        sec_name = str(r["sector"])
        n_sc = sec_news_map.get(sec_name)
        comp = nan_weighted_scalar([(r.get("sector_trend"), 0.45), (r.get("sector_rs"), 0.45), (n_sc, 0.10)])
        rows.append({
            "tier": "SECTOR", "date": eod_date, "sector": sec_name,
            "sector_trend": _clean_val(r.get("sector_trend")), "sector_rs": _clean_val(r.get("sector_rs")),
            "news_score": _clean_val(n_sc), "ret_1d_pct": _clean_val(r.get("ret_1d_pct")),
            "composite_score": _clean_val(comp),
        })
    rows.sort(key=lambda x: (x["composite_score"] is None, -(x["composite_score"] or -9.0)))
    for idx, row in enumerate(rows, 1):
        row["rank"] = idx
    return rows


def _build_tier3(stk_df: pd.DataFrame, news_stk_df: pd.DataFrame | None, universe_df: pd.DataFrame, eod_date: str) -> list[dict]:
    news_lookup = {}
    if news_stk_df is not None and not news_stk_df.empty:
        for _, nr in news_stk_df.iterrows():
            news_lookup[str(nr["symbol"]).upper()] = (nr.get("news_score"), str(nr.get("event") or ""))
    eng_lookup = dict(zip(universe_df["symbol"], universe_df["engine_symbol"]))

    rows = []
    for _, r in stk_df.iterrows():
        sym = str(r["symbol"]).upper()
        n_sc, ev = news_lookup.get(sym, (None, ""))
        comp = nan_weighted_scalar([
            (r.get("stock_trend"), 0.35), (r.get("stock_rs_vs_sector"), 0.35),
            (r.get("rvol_delivery"), 0.20), (n_sc, 0.10),
        ])
        rows.append({
            "tier": "STOCK", "date": eod_date, "symbol": sym, "engine_symbol": eng_lookup.get(sym, sym),
            "sector": str(r.get("sector", "")), "close": _clean_val(r.get("close")),
            "ret_1d_pct": _clean_val(r.get("ret_1d_pct")), "deliv_pct": _clean_val(r.get("deliv_pct")),
            "stock_trend": _clean_val(r.get("stock_trend")), "stock_rs_vs_sector": _clean_val(r.get("stock_rs_vs_sector")),
            "rvol_delivery": _clean_val(r.get("rvol_delivery")), "news_score": _clean_val(n_sc),
            "news_event": ev, "composite_score": _clean_val(comp),
        })
    rows.sort(key=lambda x: (x["composite_score"] is None, -(x["composite_score"] or -9.0)))
    for idx, row in enumerate(rows, 1):
        row["rank"] = idx
    return rows


def build_three_tier_context(
    target_day_iso: str,
    step2a_res: dict | None = None,
    step2b_res: dict | None = None,
    quant_root: Path | None = None,
) -> dict:
    """Build unified 3-Tier context_YYYY-MM-DD.parquet + context_YYYY-MM-DD.json + latest_context.json."""
    settings = load_settings(quant_root=quant_root)
    universe_df = build_or_load_universe_map()
    mkt_df, sec_df, stk_df, news_info = _load_step_inputs(settings, target_day_iso, step2a_res, step2b_res)

    mrow = mkt_df.iloc[-1].to_dict() if not mkt_df.empty else {}
    eod_date = str(mrow.get("date") or target_day_iso)
    tier1 = _build_tier1(mrow, news_info, target_day_iso, eod_date)
    sec_rows = _build_tier2(sec_df, news_info["sec_news"], eod_date)
    stk_rows = _build_tier3(stk_df, news_info["stk_df"], universe_df, eod_date)

    all_rows = [{**tier1, "tier": "MARKET", "market_summary": " | ".join(tier1["market_summary"])}]
    all_rows.extend(sec_rows)
    all_rows.extend(stk_rows)
    pq_df = pd.DataFrame(all_rows)
    pq_df.to_parquet(settings.context_dir / f"context_{target_day_iso}.parquet", index=False)

    bundle = {
        "context_date": target_day_iso, "eod_as_of_date": eod_date,
        "tier1_market": tier1, "tier2_sectors": sec_rows, "tier3_stocks": stk_rows,
    }
    json_text = json.dumps(bundle, indent=2)
    (settings.context_dir / f"context_{target_day_iso}.json").write_text(json_text, encoding="utf-8")
    (settings.context_dir / "latest_context.json").write_text(json_text, encoding="utf-8")
    return bundle
