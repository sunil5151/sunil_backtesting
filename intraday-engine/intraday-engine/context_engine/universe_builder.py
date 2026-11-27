"""Build and load config/nifty100_isin_map.csv with exact 10-sector NSE mapping."""
from __future__ import annotations

import io
import json
from pathlib import Path

import pandas as pd
import requests

from context_engine.settings import (
    APP_ROOT,
    NSE_HEADERS,
    SECTOR_INDEX_MAP,
    SYMBOL_ALIASES,
    load_settings,
)

NIFTY100_URL = "https://nsearchives.nseindia.com/content/indices/ind_nifty100list.csv"

BANK_SYMBOLS = {
    "AXISBANK", "BANKBARODA", "CANBK", "HDFCBANK", "ICICIBANK",
    "INDUSINDBK", "KOTAKBANK", "PNB", "SBIN", "UNIONBANK",
    "FEDERALBNK", "IDFCFIRSTB", "BANDHANBNK", "AUBANK", "RBLBANK",
}

INDUSTRY_SECTOR_MAP = {
    "information technology": "IT",
    "automobile": "Auto",
    "healthcare": "Pharma",
    "metals": "Metal",
    "fast moving consumer goods": "FMCG",
    "consumer services": "FMCG",
    "consumer durables": "FMCG",
    "textiles": "FMCG",
    "oil gas": "Energy",
    "oil, gas": "Energy",
    "power": "Energy",
    "realty": "Realty",
    "financial services": "FinServ",
    "construction": "Infra",
    "capital goods": "Infra",
    "telecommunication": "Infra",
    "services": "Infra",
    "chemicals": "Infra",
}


def map_to_sector(symbol: str, industry: str) -> str:
    """Deterministically map an NSE symbol + industry into one of the 10 NSE sectors."""
    sym = symbol.strip().upper()
    if sym in BANK_SYMBOLS:
        return "Bank"
    ind = (industry or "").strip().lower()
    for key, sec in INDUSTRY_SECTOR_MAP.items():
        if key in ind:
            return sec
    return "Infra"


def _download_nifty100_df() -> pd.DataFrame:
    resp = requests.get(NIFTY100_URL, headers=NSE_HEADERS, timeout=15)
    resp.raise_for_status()
    raw = pd.read_csv(io.StringIO(resp.text))
    raw.columns = [c.strip() for c in raw.columns]
    rows = []
    for _, rec in raw.iterrows():
        sym = str(rec.get("Symbol", "")).strip().upper()
        if not sym or sym == "NAN":
            continue
        sec = map_to_sector(sym, str(rec.get("Industry", "")))
        rows.append({
            "symbol": sym,
            "isin": str(rec.get("ISIN Code", "")).strip(),
            "bse_code": "",
            "sector": sec,
            "sector_index": SECTOR_INDEX_MAP[sec],
            "engine_symbol": SYMBOL_ALIASES.get(sym, sym),
            "company_name": str(rec.get("Company Name", sym)).strip(),
        })
    return pd.DataFrame(rows)


def _fallback_from_sector_map() -> pd.DataFrame:
    """Offline fallback using existing read-only data/sector_map.json without editing it."""
    src = APP_ROOT / "data" / "sector_map.json"
    data = json.loads(src.read_text(encoding="utf-8"))
    sec_remap = {"Pvt Bank": "Bank", "PSU Bank": "Bank", "Media": "Infra"}
    seen: dict[str, dict] = {}
    for skey, sinfo in data.items():
        if skey == "NIFTYCOMMODITIES":
            continue
        raw_sec = sinfo.get("name", "Infra")
        sec = sec_remap.get(raw_sec, raw_sec)
        if sec not in SECTOR_INDEX_MAP:
            sec = "Infra"
        for h in sinfo.get("holdings", []):
            orig = str(h["symbol"]).strip().upper()
            sym = SYMBOL_ALIASES.get(orig, orig)
            w = float(h.get("weight", 0.0))
            if sym not in seen or w > seen[sym]["_w"]:
                seen[sym] = {
                    "symbol": sym,
                    "isin": "",
                    "bse_code": "",
                    "sector": sec,
                    "sector_index": SECTOR_INDEX_MAP[sec],
                    "engine_symbol": sym,
                    "company_name": str(h.get("name", sym)).strip(),
                    "_w": w,
                }
    rows = [{k: v for k, v in item.items() if k != "_w"} for item in seen.values()]
    return pd.DataFrame(rows[:100])


def build_or_load_universe_map(
    force_refresh: bool = False,
    config_csv: Path | None = None,
) -> pd.DataFrame:
    """Return the Nifty 100 + 10-sector DataFrame, creating config/nifty100_isin_map.csv if missing."""
    settings = load_settings(config_csv=config_csv)
    target = settings.config_csv
    if target.exists() and not force_refresh:
        df = pd.read_csv(target, dtype=str).fillna("")
        if not df.empty:
            return df

    try:
        df = _download_nifty100_df()
    except Exception:
        df = _fallback_from_sector_map()

    if df.empty:
        raise RuntimeError("Could not build Nifty 100 universe map from NSE or local fallback.")

    df = df.drop_duplicates(subset=["symbol"]).sort_values(["sector", "symbol"]).reset_index(drop=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(target, index=False)
    return df
