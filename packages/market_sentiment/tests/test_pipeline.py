"""Offline deterministic tests for tagged modular pipeline 01-22."""
from __future__ import annotations

import importlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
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
    settings["SAVE_OUTPUT_FILES"] = True
    settings["UPLOAD_OUTPUTS_TO_S3"] = False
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
    assert len(ctx.raw["13"]["items"]) >= 40

    # Even with m18 OFF, rebuild_headlines_pool populates headlines_pool cleanly
    count = rebuild_headlines_pool(ctx)
    assert count >= 10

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


def test_m16_60d_indicators_and_overbought_rsi_guard(tmp_path: Path):
    ctx = _make_ctx(tmp_path)
    dates = pd.bdate_range(end="2026-11-26", periods=60).strftime("%Y-%m-%d").tolist()

    ind_rows = []
    for i, d in enumerate(dates):
        n_close = 24000.0 + i * 15.0
        ind_rows.append({"date": d, "Index Name": "Nifty 50", "open": n_close - 40, "high": n_close + 60, "low": n_close - 60, "close": n_close, "chg_pct": 0.25})
        for idx_name in ctx.sector_index_map.values():
            s_c = 10000.0 + i * 10.0
            ind_rows.append({"date": d, "Index Name": idx_name, "open": s_c - 20, "high": s_c + 35, "low": s_c - 30, "close": s_c, "chg_pct": 0.2})

    s_healthy, s_overbought, s_down = ctx.nifty100_symbols[0], ctx.nifty100_symbols[1], ctx.nifty100_symbols[2]
    bhav_rows = []
    msum_rows = []
    p_h, p_o, p_d = 100.0, 100.0, 200.0
    for i, d in enumerate(dates):
        p_h_prev = p_h
        p_h = p_h * (0.997 if i % 2 == 0 else 1.0055)
        p_o_prev = p_o
        p_o = p_o * (1.032 if i >= 45 else 1.0005)
        p_d_prev = p_d
        p_d = p_d * (1.005 if i % 3 == 0 else 0.992)
        for sym, px, ppx in ((s_healthy, p_h, p_h_prev), (s_overbought, p_o, p_o_prev), (s_down, p_d, p_d_prev)):
            is_down = sym == s_down
            bhav_rows.append({
                "date": d, "SYMBOL": sym,
                "open": px * (1.006 if is_down else 0.992),
                "high": px * 1.008,
                "low": px * (0.996 if is_down else 0.988),
                "close": px, "prev_close": ppx,
                "volume": 100000 + (50000 if i == 59 else 0),
                "deliv_pct": 62.0 if sym != s_down else 35.0,
            })
        fii_net = -20000.0 + (i * 500.0)
        if i >= 55:
            fii_net = 10000.0 + (i - 55) * 6250.0
        if i == 59:
            fii_net = 50000.0
        msum_rows.append({
            "date": d, "advancers": 1200, "decliners": 800, "avg_deliv_pct": 52.0,
            "fii_idx_long": 150000.0 + fii_net, "fii_idx_short": 150000.0, "fii_idx_net": fii_net,
        })

    ctx.raw["05"] = {
        "valid_days_sorted": dates,
        "eod_as_of_date": dates[-1],
        "ind_all": pd.DataFrame(ind_rows),
        "bhav_all": pd.DataFrame(bhav_rows),
        "market_summary": pd.DataFrame(msum_rows),
        "fao_txt_latest": None,
    }
    m16 = importlib.import_module("modules.m16_math_nse_eod_factors")
    r16 = m16.run(ctx, ctx.module_cfg("16"))
    assert r16["status"] == "OK"

    stk = ctx.eod_stock_base.set_index("symbol")
    row_hl = stk.loc[s_healthy]
    row_ob = stk.loc[s_overbought]
    row_dn = stk.loc[s_down]
    assert row_hl["stock_trend"] > 0.15 and 50.0 < row_hl["rsi_14"] < 72.0
    assert row_ob["rsi_14"] > 75.0
    assert 0.0 < row_ob["stock_trend"] < 0.80  # damped by overbought RSI guard
    assert pd.notna(row_ob["atr_pct"]) and row_ob["atr_pct"] > 0.0
    assert pd.notna(row_ob["adx_14"]) and row_ob["adx_14"] > 20.0
    assert pd.notna(row_ob["macd_hist_pct"]) and row_ob["macd_hist_pct"] > 0.0
    assert row_dn["stock_trend"] < -0.20 and row_dn["rsi_14"] < 45.0
    assert ctx.scored_entries[-1]["metrics"]["fii_chg_1d"] == 21250.0
    assert ctx.scored_entries[-1]["metrics"]["fii_chg_5d"] == 43000.0


def test_m05_s3_ram_cache_zero_disk_and_incremental(tmp_path: Path, monkeypatch):
    ctx = _make_ctx(tmp_path)
    ctx.settings["EOD_LOOKBACK_DAYS"] = 5
    ctx.settings["USE_S3_EOD_CACHE"] = True
    ctx.settings["S3_CACHE_PREFIX"] = "market_sentiment/cache"

    wdays = [d.strftime("%Y-%m-%d") for d in pd.bdate_range(end="2026-11-26", periods=5)]
    newest_d = wdays[-1]
    cached_4 = wdays[:-1]
    sym0 = ctx.nifty100_symbols[0]

    s3_store: dict[str, pd.DataFrame] = {
        "market_sentiment/cache/nifty100_eod_60d.csv.gz": pd.DataFrame([
            {"date": d, "SYMBOL": sym0, "open": 99.0, "high": 102.0, "low": 98.0, "close": 100.0, "prev_close": 99.0, "volume": 10000, "deliv_pct": 55.0}
            for d in cached_4
        ]),
        "market_sentiment/cache/indices_eod_60d.csv.gz": pd.DataFrame([
            {"date": d, "Index Name": idx_n, "open": 10000.0, "high": 10100.0, "low": 9950.0, "close": 10050.0, "chg_pct": 0.4}
            for d in cached_4 for idx_n in ("Nifty 50", *ctx.sector_index_map.values())
        ]),
        "market_sentiment/cache/market_summary_60d.csv.gz": pd.DataFrame([
            {"date": d, "advancers": 1100, "decliners": 900, "avg_deliv_pct": 51.0, "fii_idx_long": 120000.0, "fii_idx_short": 100000.0, "fii_idx_net": 20000.0}
            for d in cached_4
        ]),
    }

    m05 = importlib.import_module("modules.m05_fetch_nse_eod")
    monkeypatch.setattr(m05, "s3_read_csv_gz", lambda _ctx, key: s3_store.get(key).copy() if key in s3_store else None)

    def _fake_write(_ctx, key: str, df: pd.DataFrame) -> bool:
        s3_store[key] = df.copy()
        return True

    monkeypatch.setattr(m05, "s3_write_csv_gz", _fake_write)

    class _FakeResp:
        def __init__(self, status_code: int, text: str):
            self.status_code = status_code
            self.text = text

    class _FixedDatetime(importlib.import_module("datetime").datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 11, 27, 8, 45, 0, tzinfo=tz)

    monkeypatch.setattr(m05, "datetime", _FixedDatetime)
    newest_tag = "26112026"
    ind_rows_csv = [f"{idx_n},10100,10200,10050,10150,1.0" for idx_n in ("Nifty 50", *ctx.sector_index_map.values())]
    ind_rows_csv.extend(f"Nifty Extra {i},10000,10100,9900,10050,0.5" for i in range(10))
    ind_csv = "Index Name,Open Index Value,High Index Value,Low Index Value,Closing Index Value,Change(%)\n" + "\n".join(ind_rows_csv)
    bhav_rows_csv = [f"{sym0},EQ,101,105,100,104,100,20000,64.0"]
    bhav_rows_csv.extend(f"NONNIFTY{i},EQ,100,102,99,101,100,5000,45.0" for i in range(25))
    bhav_csv = "SYMBOL,SERIES,OPEN_PRICE,HIGH_PRICE,LOW_PRICE,CLOSE_PRICE,PREV_CLOSE,TTL_TRD_QNTY,DELIV_PER\n" + "\n".join(bhav_rows_csv) + "\n"
    fao_csv = "Client Type,Future Index Long,Future Index Short\nFII,130000,100000\n"

    requested_urls: list[str] = []

    def _fake_get(_sess, url: str, _timeout: int):
        requested_urls.append(url)
        if newest_tag not in url:
            return _FakeResp(404, "")
        if "ind_close_all_" in url:
            return _FakeResp(200, ind_csv)
        if "sec_bhavdata_full_" in url:
            return _FakeResp(200, bhav_csv)
        if "fao_participant_oi_" in url:
            return _FakeResp(200, fao_csv)
        return _FakeResp(404, "")

    monkeypatch.setattr(m05, "_get_with_retry", _fake_get)
    r05 = m05.run(ctx, {"params": {"max_calendar_back": 10}})
    assert r05["status"] == "OK"
    assert ctx.raw["05"]["valid_days_sorted"] == wdays
    assert ctx.raw["05"]["eod_as_of_date"] == newest_d
    assert ctx.raw["05"]["cache_stats"] == {"cached_days": 4, "fetched_days": 1, "s3_synced": True}
    assert s3_store["market_sentiment/cache/market_summary_60d.csv.gz"]["date"].tolist() == wdays
    assert any(newest_tag in u for u in requested_urls)
    assert list(tmp_path.iterdir()) == []


def test_m22_direct_s3_upload_zero_local_files(tmp_path: Path, monkeypatch):
    ctx = _make_ctx(tmp_path)
    ctx.settings["SAVE_OUTPUT_FILES"] = False
    ctx.settings["UPLOAD_OUTPUTS_TO_S3"] = True
    ctx.settings["SAVE_DASHBOARD_PNG"] = False
    ctx.settings["S3_RUNS_PREFIX"] = "market_sentiment/test_runs"
    ctx.raw["06"] = [{"asset": "S&P 500", "ticker": "^GSPC", "india_sign": 1.0, "scale_pct": 1.0, "chg_1d_pct": 0.5}]
    importlib.import_module("modules.m17_math_global_macro").run(ctx, ctx.module_cfg("17"))
    importlib.import_module("modules.m21_aggregator_matrix").run(ctx, ctx.module_cfg("21"))

    m22 = importlib.import_module("modules.m22_output_dashboard")
    uploaded: dict[str, bytes] = {}

    def _fake_put(_ctx, key: str, data: bytes, content_type: str = "") -> bool:
        uploaded[key] = data
        return True

    monkeypatch.setattr(m22, "s3_put_bytes", _fake_put)
    r22 = m22.run(ctx, ctx.module_cfg("22"))
    assert r22["status"] == "OK"
    assert len(uploaded) == 5
    assert all(k.startswith("market_sentiment/test_runs/") for k in uploaded)
    assert any(k.endswith(".html") for k in uploaded)
    assert any(k.endswith(".json") for k in uploaded)
    assert list(tmp_path.iterdir()) == []
