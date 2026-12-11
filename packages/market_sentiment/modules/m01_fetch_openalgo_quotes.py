"""[01] OpenAlgo multiquotes fetcher (Nifty, India VIX, Nifty-100)."""
from __future__ import annotations

import time
from typing import Any

import numpy as np
import pandas as pd

from shared import PipelineContext

TAG = "01"
NAME = "OpenAlgo: multiquotes (Nifty + VIX + Nifty-100)"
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
        symbols_req = [
            {"symbol": "NIFTY", "exchange": "NSE_INDEX"},
            {"symbol": "INDIAVIX", "exchange": "NSE_INDEX"},
            *[{"symbol": s, "exchange": "NSE"} for s in ctx.nifty100_symbols],
        ]
        resp = client.multiquotes(symbols=symbols_req)
        client.close()
        ms = (time.perf_counter() - t0) * 1000.0

        if not isinstance(resp, dict) or resp.get("status") != "success":
            msg = str((resp or {}).get("message") if isinstance(resp, dict) else resp)
            if "session has expired" in msg.lower():
                msg = f"OpenAlgo Groww session expired — re-login at {ctx.settings['OPENALGO_HOST']}"
            return {"status": "ERROR", "summary": msg, "latency_ms": ms}

        rows = []
        for item in resp.get("results") or []:
            d = item.get("data") or {}
            ltp = float(d.get("ltp") or 0.0)
            pc = float(d.get("prev_close") or 0.0)
            chg_pct = ((ltp - pc) / pc * 100.0) if (ltp > 0 and pc > 0) else np.nan
            rows.append({
                "symbol": str(item.get("symbol") or "").upper(),
                "exchange": item.get("exchange"),
                "ltp": ltp,
                "prev_close": pc,
                "chg_pct": round(chg_pct, 2) if pd.notna(chg_pct) else np.nan,
            })
        df = pd.DataFrame(rows)
        ctx.raw[TAG] = df
        return {"status": "OK", "summary": f"Fetched {len(df)} OpenAlgo quotes.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
