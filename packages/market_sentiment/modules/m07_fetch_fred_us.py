"""[07] FRED official US yields & high-yield credit spread fetcher."""
from __future__ import annotations

import time
from typing import Any

import requests

from shared import PipelineContext

TAG = "07"
NAME = "FRED Official API: US 10Y/2Y Yields & Credit Spread"
LAYER = "fetcher"

FRED_SERIES: list[tuple[str, str, float]] = [
    ("US 10Y", "DGS10", 0.08),
    ("US 2Y", "DGS2", 0.08),
    ("HY Spread", "BAMLH0A0HYM2", 0.10),
]


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    fkey = ctx.api_keys.get("FRED_API_KEY", "").strip()
    if not fkey:
        return {"status": "SKIPPED_NO_KEY", "summary": "Add FRED_API_KEY in .env."}

    t0 = time.perf_counter()
    try:
        timeout = int(ctx.settings.get("REQUEST_TIMEOUT_SEC", 12))
        frows = []
        for label, sid, chg_scale in FRED_SERIES:
            r = requests.get(
                "https://api.stlouisfed.org/fred/series/observations",
                params={"series_id": sid, "api_key": fkey, "file_type": "json", "sort_order": "desc", "limit": 10},
                timeout=timeout,
            )
            r.raise_for_status()
            obs = [o for o in (r.json().get("observations") or []) if o.get("value") not in (None, ".", "")]
            if len(obs) >= 2:
                latest_v, prev_v = float(obs[0]["value"]), float(obs[1]["value"])
                frows.append({
                    "series": label,
                    "series_id": sid,
                    "latest": latest_v,
                    "diff": latest_v - prev_v,
                    "chg_scale": chg_scale,
                })

        ms = (time.perf_counter() - t0) * 1000.0
        if not frows:
            return {"status": "ERROR", "summary": "FRED returned no valid observations.", "latency_ms": ms}
        ctx.raw[TAG] = frows
        return {"status": "OK", "summary": f"Fetched {len(frows)}/{len(FRED_SERIES)} FRED series.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
