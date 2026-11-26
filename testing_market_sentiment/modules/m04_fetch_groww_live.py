"""[04] Groww Direct Cloud API live quotes fetcher."""
from __future__ import annotations

import time
from typing import Any

import numpy as np
import pandas as pd
import requests

from shared import PipelineContext, get_groww_access_token, has_groww_auth

TAG = "04"
NAME = "Groww Direct Cloud API (Nifty + VIX + 100 Nifty-100 Stocks)"
LAYER = "fetcher"


def _fetch_batches(req_items: list[tuple[str, str]], tok: str, batch_size: int, timeout: int) -> tuple[dict, dict]:
    hdrs = {"Authorization": f"Bearer {tok}", "X-API-VERSION": "1.0", "Accept": "application/json"}
    ltp_all, ohlc_all = {}, {}
    for idx in range(0, len(req_items), batch_size):
        chunk = req_items[idx : idx + batch_size]
        ex_csv = ",".join(f"NSE_{sym}" for sym, _ in chunk)
        r_l = requests.get(
            "https://api.groww.in/v1/live-data/ltp",
            params={"segment": "CASH", "exchange_symbols": ex_csv},
            headers=hdrs,
            timeout=timeout,
        )
        r_o = requests.get(
            "https://api.groww.in/v1/live-data/ohlc",
            params={"segment": "CASH", "exchange_symbols": ex_csv},
            headers=hdrs,
            timeout=timeout,
        )
        if r_l.status_code in (401, 403):
            raise PermissionError(f"HTTP {r_l.status_code}")
        r_l.raise_for_status()
        r_o.raise_for_status()
        ltp_all.update((r_l.json() or {}).get("payload") or {})
        ohlc_all.update((r_o.json() or {}).get("payload") or {})
    return ltp_all, ohlc_all


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    if not has_groww_auth(ctx):
        return {"status": "SKIPPED_NO_KEY", "summary": "Add GROWW_API_KEY + GROWW_ACCESS_SECRET in .env."}

    t0 = time.perf_counter()
    try:
        token, auth_mode = get_groww_access_token(ctx)
        req_items = [("NIFTY", "NSE_INDEX"), ("INDIAVIX", "NSE_INDEX")] + [(s, "NSE") for s in ctx.nifty100_symbols]
        batch_size = int((cfg.get("params") or {}).get("batch_size", 45))
        timeout = int(ctx.settings.get("REQUEST_TIMEOUT_SEC", 12))

        try:
            ltp_map, ohlc_map = _fetch_batches(req_items, token, batch_size, timeout)
        except PermissionError:
            if not ctx.api_keys.get("GROWW_ACCESS_TOKEN", "").strip():
                token, auth_mode = get_groww_access_token(ctx, force_refresh=True)
                ltp_map, ohlc_map = _fetch_batches(req_items, token, batch_size, timeout)
            else:
                raise

        ms = (time.perf_counter() - t0) * 1000.0
        rows = []
        for sym, ex_tag in req_items:
            k = f"NSE_{sym}"
            ltp = float(ltp_map.get(k) or 0.0)
            pc = float((ohlc_map.get(k) or {}).get("close") or 0.0)
            chg_pct = ((ltp - pc) / pc * 100.0) if (ltp > 0 and pc > 0) else np.nan
            rows.append({
                "symbol": sym,
                "exchange": ex_tag,
                "ltp": ltp,
                "prev_close": pc,
                "chg_pct": round(chg_pct, 2) if pd.notna(chg_pct) else np.nan,
            })

        df = pd.DataFrame(rows)
        ctx.raw[TAG] = {"df": df, "auth_mode": auth_mode}
        return {"status": "OK", "summary": f"Fetched {len(df)} Groww quotes ({auth_mode}).", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
