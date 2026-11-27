"""Unit & integration tests for 3-Tier NSE Quant Context, vwap_fade, and snapshotter."""
from __future__ import annotations

from datetime import datetime, timedelta
import json
from pathlib import Path
import sys
import threading
import urllib.request

import numpy as np
import pandas as pd

ENGINE_ROOT = Path(__file__).resolve().parent.parent
if str(ENGINE_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT))
if str(ENGINE_ROOT / "vendor") not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT / "vendor"))

from context_engine.settings import IST
from context_engine.snapshotter import capture_dashboard_snapshot
from context_engine.step1a_global_macro import parse_yahoo_chart_payload
from context_engine.step1b_fetch_text import filter_fresh_headlines, slice_manual_transcript
from context_engine.step2a_quant_matrix import compute_factor_panels
from context_engine.step2b_openrouter_scorer import (
    OpenRouterContextResponse,
    StockScoreItem,
    postprocess_openrouter_response,
)
from context_engine.step3_context_builder import build_three_tier_context
from context_engine.step4_validate_5yr import evaluate_5_gates
from engine.config import load_config
from engine.socket_manager import qualify_strategy_file
from engine.ui import make_server


def test_global_macro_stale_and_phantom_guards():
    as_of = datetime(2026, 11, 25, 8, 45, tzinfo=IST)  # Wednesday
    stale_ts = int((as_of - timedelta(hours=36)).timestamp())
    fresh_ts = int((as_of - timedelta(hours=6)).timestamp())

    stale_payload = {"chart": {"result": [{
        "meta": {"chartPreviousClose": 5000.0},
        "timestamp": [stale_ts - 86400, stale_ts],
        "indicators": {"quote": [{"close": [5000.0, 5050.0]}]},
    }]}}
    res_stale = parse_yahoo_chart_payload("sp500", "^GSPC", stale_payload, as_of)
    assert res_stale["status"] == "STALE_NAN"
    assert np.isnan(res_stale["close"]) and np.isnan(res_stale["ret_1d"])

    fresh_payload = {"chart": {"result": [{
        "meta": {"chartPreviousClose": 5000.0},
        "timestamp": [fresh_ts - 86400, fresh_ts],
        "indicators": {"quote": [{"close": [5000.0, 5050.0]}]},
    }]}}
    ok_res = parse_yahoo_chart_payload("sp500", "^GSPC", fresh_payload, as_of)
    assert ok_res["status"] == "OK" and ok_res["close"] == 5050.0

    prior = {"sp500": (5050.0, 5000.0, ok_res["market_date"])}
    phantom_res = parse_yahoo_chart_payload("sp500", "^GSPC", fresh_payload, as_of, prior_snap=prior)
    assert phantom_res["status"] == "PHANTOM_NAN"
    assert np.isnan(phantom_res["close"]) and np.isnan(phantom_res["ret_1d"])


def test_step1b_fresh_text_cutoff_dedup_and_slicer():
    now_ist = datetime(2026, 11, 24, 8, 45, tzinfo=IST)
    items = [
        {"source": "Mint", "title": "Nifty surges led by HDFC Bank", "published_dt": now_ist - timedelta(hours=2)},
        {"source": "ET", "title": "Nifty surges led by HDFC Bank today", "published_dt": now_ist - timedelta(hours=3)},
        {"source": "Old", "title": "Ancient market news", "published_dt": now_ist - timedelta(hours=20)},
    ]
    kept = filter_fresh_headlines(items, now_ist)
    assert len(kept) == 1
    assert "HDFC Bank" in kept[0]["title"]

    big_dump = ("Random TV chatter with zero relevance.\n" * 600) + "RELIANCE guidance strong for Energy outlook.\n"
    assert len(big_dump.encode("utf-8")) > 15360
    sliced = slice_manual_transcript(big_dump, {"RELIANCE", "TCS"})
    assert "RELIANCE guidance" in sliced
    assert len(sliced.encode("utf-8")) <= 15360


def _synthetic_eod_fixture(days: int = 75) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    dates = pd.bdate_range("2026-06-01", periods=days)
    universe = pd.DataFrame([
        {"symbol": "RELIANCE", "sector": "Energy", "engine_symbol": "RELIANCE"},
        {"symbol": "TCS", "sector": "IT", "engine_symbol": "TCS"},
        {"symbol": "HDFCBANK", "sector": "Bank", "engine_symbol": "HDFCBANK"},
    ])
    idx_rows, stk_rows, br_rows, fao_rows = [], [], [], []
    for i, dt in enumerate(dates):
        d_s = dt.strftime("%Y-%m-%d")
        n50 = 24000.0 + i * 25.0
        idx_rows.extend([
            {"date": d_s, "index_name": "Nifty 50", "open": n50 - 30, "high": n50 + 50, "low": n50 - 50, "close": n50, "pct_change": 0.4},
            {"date": d_s, "index_name": "India VIX", "open": 13.0, "high": 14.0, "low": 12.5, "close": 13.0 + (i % 5) * 0.2, "pct_change": 0.0},
            {"date": d_s, "index_name": "Nifty Energy", "open": 30000.0, "high": 30200.0, "low": 29900.0, "close": 30000.0 + i * 45.0, "pct_change": 0.6},
            {"date": d_s, "index_name": "Nifty IT", "open": 35000.0, "high": 35100.0, "low": 34800.0, "close": 35000.0 - i * 10.0, "pct_change": -0.1},
            {"date": d_s, "index_name": "Nifty Bank", "open": 51000.0, "high": 51200.0, "low": 50800.0, "close": 51000.0 + i * 30.0, "pct_change": 0.3},
        ])
        for sym, base, step, dlv in [("RELIANCE", 2800.0, 5.0, 55.0), ("TCS", 3900.0, -2.0, np.nan), ("HDFCBANK", 1600.0, 3.0, 62.0)]:
            c = base + i * step
            vol = np.nan if (sym == "TCS" and i == days - 1) else 1_000_000.0 + i * 10000.0
            stk_rows.append({
                "date": d_s, "symbol": sym, "open": c - 8, "high": c + 12, "low": c - 12,
                "close": c, "prev_close": c - step, "volume": vol, "deliv_pct": dlv,
            })
        br_rows.append({"date": d_s, "advancers": 1400, "decliners": 700})
        fao_rows.append({"date": d_s, "fii_fut_net": 10000.0 + i * 1500.0})
    return pd.DataFrame(stk_rows), pd.DataFrame(idx_rows), pd.DataFrame(br_rows), pd.DataFrame(fao_rows), universe


def test_step2a_quant_matrix_bounds_and_nan_preservation():
    stk, idx, br, fao, uni = _synthetic_eod_fixture(75)
    panels = compute_factor_panels(stk, idx, br, fao, uni)
    mkt_last = panels["market"].iloc[-1]
    assert mkt_last["trend_state"] == "UPTREND"
    assert -1.0 <= mkt_last["market_trend"] <= 1.0
    assert -1.0 <= mkt_last["flow_fx_sentiment"] <= 1.0

    stk_last = panels["stock"][panels["stock"]["date"] == panels["stock"]["date"].max()].set_index("symbol")
    assert np.isnan(stk_last.loc["TCS", "rvol_delivery"])
    assert -1.0 <= stk_last.loc["RELIANCE", "stock_trend"] <= 1.0


def test_step2b_openrouter_postprocessing():
    uni = pd.DataFrame([
        {"symbol": "RELIANCE", "engine_symbol": "RELIANCE", "sector": "Energy"},
        {"symbol": "INFY", "engine_symbol": "INFY", "sector": "IT"},
    ])
    parsed = OpenRouterContextResponse(
        market_news_score=0.45,
        market_summary=["Line 1", "Line 2", "Line 3", "Line 4"],
        sector_scores={"Energy": 0.6, "FakeSector": 0.9},
        stock_scores=[
            StockScoreItem(symbol="RELIANCE", score=0.8, event="beat", confidence=0.8),
            StockScoreItem(symbol="RELIANCE", score=-0.4, event="capex", confidence=0.4),
            StockScoreItem(symbol="RELIANCE", score=0.9, event="noise", confidence=0.20),
            StockScoreItem(symbol="UNKNOWN_XYZ", score=0.9, event="bad", confidence=0.9),
        ],
    )
    out = postprocess_openrouter_response(parsed, uni)
    assert out["verified"] is False and out["data_type"] == "OPINION"
    assert len(out["market_summary"]) == 3
    assert "FakeSector" not in out["sector_scores"]
    df = out["stock_scores_df"].set_index("symbol")
    assert round(float(df.loc["RELIANCE", "news_score"]), 4) == 0.4
    assert np.isnan(df.loc["INFY", "news_score"])
    assert "UNKNOWN_XYZ" not in df.index


def test_step3_context_builder_nan_aware(tmp_path: Path):
    step2a = {
        "market": pd.DataFrame([{"date": "2026-11-23", "market_trend": 0.8, "trend_state": "UPTREND", "volatility_score": -0.2, "volatility_regime": "NORMAL_VOL", "flow_fx_sentiment": 0.8, "adx14": 25.0, "india_vix": 13.5, "nifty_close": 25000.0}]),
        "sector": pd.DataFrame([{"date": "2026-11-23", "sector": "Energy", "sector_trend": 0.8, "sector_rs": 0.8, "ret_1d_pct": 1.2}]),
        "stock": pd.DataFrame([{"date": "2026-11-23", "symbol": "RELIANCE", "sector": "Energy", "close": 2950.0, "ret_1d_pct": 1.5, "deliv_pct": 58.0, "stock_trend": 0.8, "stock_rs_vs_sector": 0.8, "rvol_delivery": 0.8}]),
    }
    step2b = {
        "status": "SKIPPED",
        "market_news_score": float("nan"),
        "market_summary": ["No API key"],
        "sector_scores": {"Energy": float("nan")},
        "stock_scores_df": pd.DataFrame([{"symbol": "RELIANCE", "news_score": float("nan"), "event": ""}]),
    }
    bundle = build_three_tier_context("2026-11-24", step2a_res=step2a, step2b_res=step2b, quant_root=tmp_path)
    assert bundle["tier1_market"]["allowed_mode"] == "TREND_LONG"
    assert bundle["tier1_market"]["composite_score"] == 0.8
    assert bundle["tier3_stocks"][0]["composite_score"] == 0.8
    assert bundle["tier3_stocks"][0]["news_score"] is None
    assert (tmp_path / "context" / "context_2026-11-24.parquet").exists()
    assert (tmp_path / "context" / "latest_context.json").exists()


def test_step4_validate_5yr_gates_and_zero_lookahead():
    stk, idx, br, fao, uni = _synthetic_eod_fixture(90)
    panels = compute_factor_panels(stk, idx, br, fao, uni)
    rep = evaluate_5_gates(panels, stk, idx)
    assert len(rep["gates"]) == 5
    assert rep["sample_sufficient"] is False
    assert rep["phase2_unlocked"] is False


def test_vwap_fade_passes_6_of_6_qualification():
    cfg = load_config()
    qual = qualify_strategy_file(cfg, "strategies/vwap_fade.py")
    assert qual["can_use"] is True
    assert qual["passed_count"] == 6
    assert qual["failed_count"] == 0
    assert qual["total_count"] == 6


def test_snapshotter_and_ui_context_routes(tmp_path: Path):
    cfg = load_config()
    cfg.root = tmp_path
    cfg.lan_access = False
    cfg.ui_port = 0
    (tmp_path / "data" / "quant_context" / "snapshots").mkdir(parents=True, exist_ok=True)

    snap_res = capture_dashboard_snapshot(
        ui_url="",
        engine_state={"state": "idle", "strategy": "pdh_breakout_v1.002", "today": {"net_pnl": 0.0}},
        quant_ctx={"tier1_market": {"allowed_mode": "TREND_LONG", "composite_score": 0.55}},
        label="test_unit",
        note="unit check",
        quant_root=tmp_path / "data" / "quant_context",
    )
    png_p = Path(snap_res["png_path"])
    assert png_p.exists() and png_p.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")

    class _StubCtrl:
        def __init__(self):
            self.cfg = cfg
        def snapshot_bytes(self):
            return json.dumps({"state": "idle", "quant_context": {}}).encode("utf-8")
        def get_snapshots(self):
            return {"ok": True, "count": 1, "items": [snap_res["snapshot"]]}
        def get_snapshot_file(self, day, fname):
            p = tmp_path / "data" / "quant_context" / "snapshots" / day / fname
            return (p.read_bytes(), "image/png") if p.exists() else (None, "text/plain")
        def request_snapshot(self, label="manual", note="", ui_url=None):
            return snap_res

    srv = make_server(cfg, _StubCtrl(), None)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        port = srv.server_port
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/context/snapshot",
            data=b'{"label":"unit","note":"ok"}',
            headers={"Content-Type": "application/json", "X-Engine-UI": "1"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=5) as r:
            body = json.loads(r.read().decode("utf-8"))
        assert body["ok"] is True

        snap = snap_res["snapshot"]
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/context/file?day={snap['day']}&file={snap['png_file']}", timeout=5) as r2:
            assert r2.headers["Content-Type"] == "image/png"
            assert r2.read(8) == b"\x89PNG\r\n\x1a\n"
    finally:
        srv.shutdown()
        srv.server_close()
