"""[02] OpenAlgo Nifty Option Chain fetcher."""
from __future__ import annotations

import time
from typing import Any

import pandas as pd

from shared import PipelineContext

TAG = "02"
NAME = "OpenAlgo: optionchain (Nifty PCR & OI Walls)"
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
        exp_code = str(ctx.settings.get("NIFTY_EXPIRY", "")).strip().replace("-", "").upper()
        if not exp_code:
            exp_resp = client.expiry(symbol="NIFTY", exchange="NFO", instrumenttype="options")
            if isinstance(exp_resp, dict) and exp_resp.get("data"):
                exp_code = str(exp_resp["data"][0]).replace("-", "").upper()
        ctx.detected_expiry = exp_code

        strike_count = int((cfg.get("params") or {}).get("strike_count", 10))
        oc = client.optionchain(underlying="NIFTY", exchange="NSE_INDEX", expiry_date=exp_code, strike_count=strike_count)
        client.close()
        ms = (time.perf_counter() - t0) * 1000.0

        if not isinstance(oc, dict) or oc.get("status") != "success" or not oc.get("chain"):
            return {"status": "ERROR", "summary": f"OptionChain failed ({exp_code}): {oc}", "latency_ms": ms}

        cdf = pd.DataFrame([
            {
                "strike": float(r.get("strike") or 0),
                "ce_symbol": (r.get("ce") or {}).get("symbol", ""),
                "ce_oi": int((r.get("ce") or {}).get("oi") or 0),
                "pe_symbol": (r.get("pe") or {}).get("symbol", ""),
                "pe_oi": int((r.get("pe") or {}).get("oi") or 0),
            }
            for r in oc["chain"]
        ]).sort_values("strike").reset_index(drop=True)
        atm_strike = float(oc.get("atm_strike") or 0.0)

        ctx.detected_option_symbols.clear()
        if atm_strike > 0 and not cdf.empty:
            ce_r = cdf.iloc[(cdf["strike"] - (atm_strike + 200)).abs().argsort()[:1]]
            pe_r = cdf.iloc[(cdf["strike"] - (atm_strike - 200)).abs().argsort()[:1]]
            if not ce_r.empty and ce_r["ce_symbol"].iloc[0]:
                ctx.detected_option_symbols["otm_ce"] = str(ce_r["ce_symbol"].iloc[0])
            if not pe_r.empty and pe_r["pe_symbol"].iloc[0]:
                ctx.detected_option_symbols["otm_pe"] = str(pe_r["pe_symbol"].iloc[0])

        ctx.raw[TAG] = {"exp_code": exp_code, "atm_strike": atm_strike, "chain_df": cdf}
        return {"status": "OK", "summary": f"Fetched {len(cdf)} strikes for {exp_code}.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
