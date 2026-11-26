"""Offline deterministic tests for tagged modular pipeline 01-22."""
from __future__ import annotations

import importlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import run_pipeline as rp  # noqa: E402
from shared import (  # noqa: E402
    PipelineContext,
    load_universe,
    rebuild_headlines_pool,
)


def _make_ctx(tmp_path: Path, overrides: dict[str, bool] | None = None) -> PipelineContext:
    reg = rp.load_registry()
    if overrides:
        for mod in reg["modules"]:
            if mod["tag"] in overrides:
                mod["enabled"] = overrides[mod["tag"]]
    udf, syms, sym2sec = load_universe(BASE_DIR)
    settings = dict(reg["settings"])
    settings["SAVE_DASHBOARD_PNG"] = False
    return PipelineContext(
        base_dir=BASE_DIR,
        output_dir=tmp_path,
        registry=reg,
        settings=settings,
        api_keys={},
        universe_df=udf,
        nifty100_symbols=syms,
        symbol_to_sector=sym2sec,
    )


def test_registry_and_module_imports():
    reg = rp.load_registry()
    mods = reg["modules"]
    tags = [m["tag"] for m in mods]
    assert tags == [f"{i:02d}" for i in range(1, 23)]
    for m in mods:
        mod = importlib.import_module(m["module"])
        assert mod.TAG == m["tag"]
        assert isinstance(mod.NAME, str) and mod.NAME
        assert mod.LAYER == m["layer"]
        assert callable(mod.run)


def test_math_modules_m14_m15_m16_m17_m21(tmp_path: Path):
    ctx = _make_ctx(tmp_path)

    # m14: Live quotes math
    qrows = [
        {"symbol": "NIFTY", "exchange": "NSE_INDEX", "ltp": 25000.0, "prev_close": 24750.0, "chg_pct": 1.01},
        {"symbol": "INDIAVIX", "exchange": "NSE_INDEX", "ltp": 13.5, "prev_close": 14.0, "chg_pct": -3.57},
    ]
    for s in ctx.nifty100_symbols[:10]:
        qrows.append({"symbol": s, "exchange": "NSE", "ltp": 102.0, "prev_close": 100.0, "chg_pct": 2.0})
    ctx.raw["04"] = {"df": pd.DataFrame(qrows), "auth_mode": "test"}
    m14 = importlib.import_module("modules.m14_math_live_quotes")
    r14 = m14.run(ctx, ctx.module_cfg("14"))
    assert r14["status"] == "OK"
    assert -1.0 <= r14["score"] <= 1.0
    assert "NIFTY" in ctx.live_quotes

    # m15: Derivatives math
    ctx.raw["02"] = {
        "exp_code": "27NOV26",
        "atm_strike": 25000.0,
        "chain_df": pd.DataFrame([
            {"strike": 24800.0, "ce_symbol": "C1", "ce_oi": 1000, "pe_symbol": "P1", "pe_oi": 5000},
            {"strike": 25200.0, "ce_symbol": "C2", "ce_oi": 4000, "pe_symbol": "P2", "pe_oi": 1200},
        ]),
    }
    ctx.raw["03"] = {"spot": 25000.0, "syn_fut": 25040.0, "ce_iv": 13.0, "pe_iv": 14.0, "buy_q": 600, "sell_q": 400, "depth_ok": 5}
    m15 = importlib.import_module("modules.m15_math_derivatives")
    r15 = m15.run(ctx, ctx.module_cfg("15"))
    assert r15["status"] == "OK"
    assert -1.0 <= r15["score"] <= 1.0

    # m16: NSE EOD factors math
    dates = ["2026-11-24", "2026-11-25"]
    ind_rows = []
    for d_idx, d in enumerate(dates):
        ind_rows.append({"date": d, "Index Name": "Nifty 50", "close": 24800.0 + d_idx * 200.0, "chg_pct": 0.8})
        for idx_name in ctx.sector_index_map.values():
            ind_rows.append({"date": d, "Index Name": idx_name, "close": 10000.0 + d_idx * 150.0, "chg_pct": 1.2})
    bhav_rows = []
    for d_idx, d in enumerate(dates):
        for s in ctx.nifty100_symbols[:10]:
            bhav_rows.append({"date": d, "SYMBOL": s, "close": 100.0 + d_idx * 2.0, "prev_close": 100.0, "volume": 10000 + d_idx * 5000, "deliv_pct": 60.0})
    ctx.raw["05"] = {
        "valid_days_sorted": dates,
        "eod_as_of_date": dates[-1],
        "ind_all": pd.DataFrame(ind_rows),
        "bhav_all": pd.DataFrame(bhav_rows),
        "fao_txt_latest": "Client Type,Future Index Long,Future Index Short\nFII,100000,80000\n",
    }
    m16 = importlib.import_module("modules.m16_math_nse_eod_factors")
    r16 = m16.run(ctx, ctx.module_cfg("16"))
    assert r16["status"] == "OK"
    assert len(ctx.eod_sector_base) == 10
    assert len(ctx.eod_stock_base) == 100

    # m17: Global macro math
    ctx.raw["06"] = [{"asset": "S&P 500", "ticker": "^GSPC", "india_sign": 1.0, "scale_pct": 1.0, "chg_1d_pct": 1.0}]
    ctx.raw["07"] = [{"series": "US 10Y", "series_id": "DGS10", "latest": 4.2, "diff": -0.04, "chg_scale": 0.08}]
    m17 = importlib.import_module("modules.m17_math_global_macro")
    r17 = m17.run(ctx, ctx.module_cfg("17"))
    assert r17["status"] == "OK"
    assert -1.0 <= r17["score"] <= 1.0

    # m21: Aggregator
    m21 = importlib.import_module("modules.m21_aggregator_matrix")
    r21 = m21.run(ctx, ctx.module_cfg("21"))
    assert r21["status"] == "OK"
    assert ctx.matrix["allowed_mode"] in ("TREND_LONG", "TREND_SHORT", "SELECTIVE / CONFLICT", "RANGE / SELECTIVE")
    assert len(ctx.matrix["sec_out_df"]) == 10
    assert len(ctx.matrix["stk_out_df"]) == 100


def test_sonar_csv_and_toggle_independence(tmp_path: Path):
    ctx = _make_ctx(tmp_path, overrides={"13": True, "18": False})
    m13 = importlib.import_module("modules.m13_fetch_sonar_csv")
    r13 = m13.run(ctx, ctx.module_cfg("13"))
    assert r13["status"] == "OK"
    assert len(ctx.raw["13"]["items"]) == 92

    # Even with m18 OFF, rebuild_headlines_pool populates headlines_pool cleanly
    count = rebuild_headlines_pool(ctx)
    assert count > 50

    # When m18 is ON, it scores m13 without error
    m18 = importlib.import_module("modules.m18_nlp_text_lexicon")
    r18 = m18.run(ctx, ctx.module_cfg("18"))
    assert r18["status"] == "OK"
    assert -1.0 <= r18["score"] <= 1.0


def test_dashboard_output_and_json_nan_cleanliness(tmp_path: Path):
    ctx = _make_ctx(tmp_path)
    ctx.raw["06"] = [{"asset": "S&P 500", "ticker": "^GSPC", "india_sign": 1.0, "scale_pct": 1.0, "chg_1d_pct": 0.5}]
    importlib.import_module("modules.m17_math_global_macro").run(ctx, ctx.module_cfg("17"))
    importlib.import_module("modules.m21_aggregator_matrix").run(ctx, ctx.module_cfg("21"))

    m22 = importlib.import_module("modules.m22_output_dashboard")
    r22 = m22.run(ctx, ctx.module_cfg("22"))
    assert r22["status"] == "OK"
    assert (tmp_path / "dashboard_latest.html").exists()
    assert (tmp_path / "sentiment_matrix_latest.csv").exists()
    assert (tmp_path / "sectors10_sentiment_latest.csv").exists()
    assert (tmp_path / "nifty100_sentiment_latest.csv").exists()

    json_txt = (tmp_path / "sentiment_matrix_latest.json").read_text(encoding="utf-8")
    assert "NaN" not in json_txt
    parsed = json.loads(json_txt)
    assert parsed["allowed_mode"]
    assert len(parsed["sectors"]) == 10


def test_news_only_does_not_inflate_weights_or_trigger_trend_long(tmp_path: Path):
    ctx = _make_ctx(tmp_path)
    ctx.sector_news_map["FMCG"] = 0.70
    ctx.stock_news_map[ctx.nifty100_symbols[0]] = 0.80
    ctx.scored_entries.append({
        "tag": "20",
        "name": "LLM Engine: OpenRouter Morning Brief + Sector/Stock News",
        "pillar": "D. Filings, News & AI NLP",
        "layer": "nlp",
        "status": "OK",
        "score": 0.50,
        "signal": "BULLISH",
        "weight": 1.2,
        "latency_ms": 100.0,
        "summary": "News only",
    })

    m21 = importlib.import_module("modules.m21_aggregator_matrix")
    m21.run(ctx, ctx.module_cfg("21"))

    fmcg_row = ctx.matrix["sec_out_df"].loc[ctx.matrix["sec_out_df"]["sector"] == "FMCG"].iloc[0]
    stk_row = ctx.matrix["stk_out_df"].loc[ctx.matrix["stk_out_df"]["symbol"] == ctx.nifty100_symbols[0]].iloc[0]
    assert pd.isna(fmcg_row["composite"])
    assert pd.isna(stk_row["composite"])
    assert ctx.matrix["final_score"] == 0.05
    assert ctx.matrix["allowed_mode"] == "RANGE / SELECTIVE"
    assert float(ctx.matrix["pillar_df"].iloc[0]["pillar_weight_pct"]) == 10.0
