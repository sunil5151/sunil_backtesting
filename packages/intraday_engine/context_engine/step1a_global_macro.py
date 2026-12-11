"""Step 1A Global Macro & FX collector with strict stale & phantom-bar NaN guards."""
from __future__ import annotations

from datetime import datetime
import io
from pathlib import Path
from urllib.parse import quote

import numpy as np
import pandas as pd
import requests

from context_engine.settings import IST, load_settings

YAHOO_TICKERS: dict[str, str] = {
    "sp500": "^GSPC",
    "nasdaq": "^IXIC",
    "cboe_vix": "^VIX",
    "dxy": "DX-Y.NYB",
    "usdinr": "INR=X",
}

FRED_US10Y_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10"
YAHOO_CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?interval=1d&range=10d"


def _load_prior_snapshot(raw_dir: Path, today_iso: str) -> dict[str, tuple[float, float, str]]:
    files = sorted(raw_dir.glob("global_0845_*.parquet"))
    prior_files = [p for p in files if p.stem != f"global_0845_{today_iso}"]
    if not prior_files:
        return {}
    df = pd.read_parquet(prior_files[-1])
    out: dict[str, tuple[float, float, str]] = {}
    for _, r in df.iterrows():
        c, pc = r.get("close"), r.get("prev_close")
        if pd.notna(c) and pd.notna(pc):
            out[str(r["key"])] = (round(float(c), 6), round(float(pc), 6), str(r.get("market_date", "")))
    return out


def parse_yahoo_chart_payload(
    key: str,
    symbol: str,
    payload: dict,
    as_of_ist: datetime,
    prior_snap: dict[str, tuple[float, float, str]] | None = None,
) -> dict:
    """Parse Yahoo v8 chart JSON and apply strict stale (>24h/weekend) & phantom-bar NaN guards."""
    result = ((payload or {}).get("chart") or {}).get("result") or []
    base = {
        "key": key,
        "symbol": symbol,
        "market_date": "",
        "close": np.nan,
        "prev_close": np.nan,
        "ret_1d": np.nan,
        "age_hours": np.nan,
        "status": "MISSING_NAN",
    }
    if not result:
        return base

    node = result[0]
    meta = node.get("meta") or {}
    quotes = ((node.get("indicators") or {}).get("quote") or [{}])[0]
    timestamps = node.get("timestamp") or []
    closes = quotes.get("close") or []

    pairs = [(ts, c) for ts, c in zip(timestamps, closes) if ts is not None and c is not None and not np.isnan(c)]
    if not pairs:
        return base

    last_ts, last_close = int(pairs[-1][0]), float(pairs[-1][1])
    prev_close = float(pairs[-2][1]) if len(pairs) >= 2 else float(meta.get("chartPreviousClose") or np.nan)
    mkt_dt = datetime.fromtimestamp(last_ts, IST)
    mkt_date = mkt_dt.date().isoformat()
    age_hours = round((as_of_ist - mkt_dt).total_seconds() / 3600.0, 2)

    # Allow weekend carry (Sun/Mon IST morning) up to 76h; on Tue-Sat require <= 28h.
    max_age_h = 76.0 if as_of_ist.weekday() in (0, 6) else 28.0
    if age_hours > max_age_h or age_hours < -2.0:
        return {**base, "market_date": mkt_date, "age_hours": age_hours, "status": "STALE_NAN"}

    if prior_snap and key in prior_snap and pd.notna(prev_close):
        p_close, p_prev, p_date = prior_snap[key]
        if round(last_close, 6) == p_close and round(prev_close, 6) == p_prev and mkt_date == p_date:
            if as_of_ist.weekday() in (1, 2, 3, 4, 5):
                return {**base, "market_date": mkt_date, "age_hours": age_hours, "status": "PHANTOM_NAN"}

    ret_1d = ((last_close - prev_close) / prev_close) if pd.notna(prev_close) and prev_close > 0 else np.nan
    return {
        "key": key,
        "symbol": symbol,
        "market_date": mkt_date,
        "close": round(last_close, 6),
        "prev_close": round(prev_close, 6) if pd.notna(prev_close) else np.nan,
        "ret_1d": round(float(ret_1d), 6) if pd.notna(ret_1d) else np.nan,
        "age_hours": age_hours,
        "status": "OK",
    }


def _fetch_fred_us10y(as_of_ist: datetime) -> dict:
    base = {
        "key": "us10y",
        "symbol": "DGS10",
        "market_date": "",
        "close": np.nan,
        "prev_close": np.nan,
        "ret_1d": np.nan,
        "age_hours": np.nan,
        "status": "MISSING_NAN",
    }
    try:
        resp = requests.get(FRED_US10Y_URL, timeout=10)
        resp.raise_for_status()
        df = pd.read_csv(io.StringIO(resp.text))
        df.columns = ["date", "value"]
        df["value"] = pd.to_numeric(df["value"], errors="coerce")
        valid = df.dropna(subset=["value"]).tail(2)
        if valid.empty:
            return base
        last_dt_str = str(valid["date"].iloc[-1]).strip()
        last_val = float(valid["value"].iloc[-1])
        prev_val = float(valid["value"].iloc[-2]) if len(valid) >= 2 else np.nan
        dt_parsed = datetime.strptime(last_dt_str, "%Y-%m-%d").replace(tzinfo=IST)
        age_days = (as_of_ist.date() - dt_parsed.date()).days
        if age_days > 5:
            return {**base, "market_date": last_dt_str, "age_hours": float(age_days * 24), "status": "STALE_NAN"}
        chg = (last_val - prev_val) if pd.notna(prev_val) else np.nan
        return {
            "key": "us10y",
            "symbol": "DGS10",
            "market_date": last_dt_str,
            "close": round(last_val, 4),
            "prev_close": round(prev_val, 4) if pd.notna(prev_val) else np.nan,
            "ret_1d": round(float(chg), 4) if pd.notna(chg) else np.nan,
            "age_hours": round(age_days * 24.0, 2),
            "status": "OK",
        }
    except Exception:
        return base


def fetch_global_macro(
    as_of_ist: datetime | None = None,
    quant_root: Path | None = None,
) -> pd.DataFrame:
    """Fetch global macro & FX indicators with stale/phantom NaN guards and save Parquet."""
    settings = load_settings(quant_root=quant_root)
    now_ist = as_of_ist or datetime.now(IST)
    today_iso = now_ist.date().isoformat()
    prior_snap = _load_prior_snapshot(settings.raw_dir, today_iso)

    rows = []
    headers = {"User-Agent": "Mozilla/5.0"}
    for key, sym in YAHOO_TICKERS.items():
        url = YAHOO_CHART_URL.format(symbol=quote(sym, safe=""))
        try:
            resp = requests.get(url, headers=headers, timeout=8)
            resp.raise_for_status()
            rows.append(parse_yahoo_chart_payload(key, sym, resp.json(), now_ist, prior_snap=prior_snap))
        except Exception:
            rows.append({
                "key": key, "symbol": sym, "market_date": "",
                "close": np.nan, "prev_close": np.nan, "ret_1d": np.nan,
                "age_hours": np.nan, "status": "ERROR_NAN",
            })

    rows.append(_fetch_fred_us10y(now_ist))
    df = pd.DataFrame(rows)
    df["as_of_ist"] = now_ist.isoformat()
    out_path = settings.raw_dir / f"global_0845_{today_iso}.parquet"
    df.to_parquet(out_path, index=False)
    return df
