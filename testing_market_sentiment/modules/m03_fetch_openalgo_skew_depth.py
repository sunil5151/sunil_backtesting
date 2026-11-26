"""[03] OpenAlgo synthetic future, OTM IV, and heavyweight depth fetcher."""
from __future__ import annotations

import time
from typing import Any

import numpy as np

from shared import PipelineContext

TAG = "03"
NAME = "OpenAlgo: syntheticfuture + optiongreeks + depth"
LAYER = "fetcher"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    api_key = ctx.api_keys.get("OPENALGO_API_KEY", "").strip()
    if not api_key:
        return {"status": "SKIPPED_NO_KEY", "summary": "Add OPENALGO_API_KEY in .env."}

    t0 = time.perf_counter()
    try:
        from openalgo import api as OpenAlgoClient

        client = OpenAlgoClient(
            api_key=api_key,
            host=ctx.settings["OPENALGO_HOST"],
            ws_url=ctx.settings["OPENALGO_WS"],
            timeout=ctx.settings["REQUEST_TIMEOUT_SEC"],
        )
        exp_code = ctx.detected_expiry or str(ctx.settings.get("NIFTY_EXPIRY", "")).strip().replace("-", "").upper()
        if not exp_code:
            exp_resp = client.expiry(symbol="NIFTY", exchange="NFO", instrumenttype="options")
            if isinstance(exp_resp, dict) and exp_resp.get("data"):
                exp_code = str(exp_resp["data"][0]).replace("-", "").upper()

        sf = client.syntheticfuture(underlying="NIFTY", exchange="NSE_INDEX", expiry_date=exp_code)
        if not isinstance(sf, dict) or sf.get("status") != "success":
            client.close()
            return {"status": "ERROR", "summary": f"syntheticfuture failed: {sf}", "latency_ms": (time.perf_counter() - t0) * 1000.0}

        spot = float(sf.get("underlying_ltp") or 0.0)
        syn_fut = float(sf.get("synthetic_future_price") or 0.0)
        atm = int(round(float(sf.get("atm_strike") or spot or 0.0) / 100.0) * 100)

        ce_sym = ctx.detected_option_symbols.get("otm_ce") or f"NIFTY{exp_code}{atm + 200}CE"
        pe_sym = ctx.detected_option_symbols.get("otm_pe") or f"NIFTY{exp_code}{atm - 200}PE"
        g_ce = client.optiongreeks(symbol=ce_sym, exchange="NFO", interest_rate=6.5)
        g_pe = client.optiongreeks(symbol=pe_sym, exchange="NFO", interest_rate=6.5)

        ce_iv = (
            float((g_ce.get("data") or g_ce).get("implied_volatility"))
            if isinstance(g_ce, dict) and g_ce.get("status") == "success" and (g_ce.get("data") or g_ce).get("implied_volatility") is not None
            else np.nan
        )
        pe_iv = (
            float((g_pe.get("data") or g_pe).get("implied_volatility"))
            if isinstance(g_pe, dict) and g_pe.get("status") == "success" and (g_pe.get("data") or g_pe).get("implied_volatility") is not None
            else np.nan
        )

        depth_syms = (cfg.get("params") or {}).get("depth_symbols") or ["HDFCBANK", "RELIANCE", "ICICIBANK", "INFY", "SBIN"]
        buy_q, sell_q, depth_ok = 0, 0, 0
        for hsym in depth_syms:
            dp = client.depth(symbol=hsym, exchange="NSE")
            if isinstance(dp, dict) and dp.get("status") == "success":
                dd = dp.get("data") or {}
                buy_q += int(dd.get("totalbuyqty") or 0)
                sell_q += int(dd.get("totalsellqty") or 0)
                depth_ok += 1

        client.close()
        ms = (time.perf_counter() - t0) * 1000.0
        ctx.raw[TAG] = {
            "exp_code": exp_code,
            "spot": spot,
            "syn_fut": syn_fut,
            "ce_iv": ce_iv,
            "pe_iv": pe_iv,
            "buy_q": buy_q,
            "sell_q": sell_q,
            "depth_ok": depth_ok,
        }
        return {"status": "OK", "summary": f"Fetched basis & depth ({depth_ok} stocks) for {exp_code}.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
