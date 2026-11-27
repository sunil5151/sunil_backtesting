"""Step 1A: Official NSE EOD archives (sec_bhavdata_full, UDiFF, indices, FII/DII OI)."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime, timedelta
import io
import json
from pathlib import Path
import time
import zipfile

import numpy as np
import pandas as pd
import requests

from context_engine.settings import IST, NSE_HEADERS, SECTOR_INDEX_MAP, load_settings
from context_engine.universe_builder import build_or_load_universe_map

HISTORICAL_ALIASES = {
    "TATAMOTORS": "TMPV",
    "LTIM": "LTM",
    "MINDTREE": "LTM",
    "ZOMATO": "ETERNAL",
    "PVR": "PVRINOX",
    "MCDOWELL-N": "UNITDSPR",
}

SEC_BHAV_URL = "https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{ddmmyyyy}.csv"
UDIFF_URL = "https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_{yyyymmdd}_F_0000.csv.zip"
IND_CLOSE_URL = "https://nsearchives.nseindia.com/content/indices/ind_close_all_{ddmmyyyy}.csv"
FAO_OI_URL = "https://nsearchives.nseindia.com/content/nsccl/fao_participant_oi_{ddmmyyyy}.csv"

WANTED_INDICES = {"Nifty 50", "India VIX", *SECTOR_INDEX_MAP.values()}


def _new_session() -> requests.Session:
    sess = requests.Session()
    sess.headers.update(NSE_HEADERS)
    return sess


def _fetch_text(sess: requests.Session, url: str, timeout: int = 12) -> str | None:
    resp = sess.get(url, timeout=timeout)
    if resp.status_code == 200 and resp.text:
        return resp.text
    return None


def _parse_sec_bhav(
    csv_text: str,
    day_iso: str,
    sym_lookup: dict[str, str],
) -> tuple[pd.DataFrame, dict | None]:
    df = pd.read_csv(io.StringIO(csv_text), dtype=str)
    df.columns = [c.strip() for c in df.columns]
    for col in ("SYMBOL", "SERIES"):
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.upper()

    eq = df[df.get("SERIES", "") == "EQ"].copy()
    if eq.empty:
        return pd.DataFrame(), None

    num_cols = [
        "PREV_CLOSE", "OPEN_PRICE", "HIGH_PRICE", "LOW_PRICE",
        "CLOSE_PRICE", "TTL_TRD_QNTY", "TURNOVER_LACS", "DELIV_QTY", "DELIV_PER",
    ]
    for col in num_cols:
        eq[col] = pd.to_numeric(eq[col].astype(str).str.strip(), errors="coerce") if col in eq.columns else np.nan
    valid_b = eq["CLOSE_PRICE"].notna() & eq["PREV_CLOSE"].notna() & (eq["PREV_CLOSE"] > 0)
    breadth = {
        "date": day_iso,
        "advancers": int((eq.loc[valid_b, "CLOSE_PRICE"] > eq.loc[valid_b, "PREV_CLOSE"]).sum()),
        "decliners": int((eq.loc[valid_b, "CLOSE_PRICE"] < eq.loc[valid_b, "PREV_CLOSE"]).sum()),
    }
    eq["canonical_symbol"] = eq["SYMBOL"].map(lambda s: sym_lookup.get(HISTORICAL_ALIASES.get(s, s), sym_lookup.get(s)))
    sub = eq[eq["canonical_symbol"].notna()].drop_duplicates(subset=["canonical_symbol"], keep="first")
    if sub.empty:
        return pd.DataFrame(), breadth
    out = pd.DataFrame({
        "date": day_iso, "symbol": sub["canonical_symbol"].values,
        "open": sub["OPEN_PRICE"].values, "high": sub["HIGH_PRICE"].values,
        "low": sub["LOW_PRICE"].values, "close": sub["CLOSE_PRICE"].values,
        "prev_close": sub["PREV_CLOSE"].values, "volume": sub["TTL_TRD_QNTY"].values,
        "turnover_lacs": sub["TURNOVER_LACS"].values, "deliv_qty": sub["DELIV_QTY"].values,
        "deliv_pct": sub["DELIV_PER"].values,
    })
    return out, breadth


def _parse_udiff_zip(
    raw_bytes: bytes,
    day_iso: str,
    sym_lookup: dict[str, str],
) -> tuple[pd.DataFrame, dict | None]:
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        df = pd.read_csv(zf.open(zf.namelist()[0]), dtype=str)
    df.columns = [c.strip() for c in df.columns]
    df["SctySrs"] = df["SctySrs"].astype(str).str.strip().str.upper()
    eq = df[df["SctySrs"] == "EQ"].copy()
    if eq.empty:
        return pd.DataFrame(), None

    for col in ("OpnPric", "HghPric", "LwPric", "ClsPric", "PrvsClsgPric", "TtlTradgVol", "TtlTrfVal"):
        eq[col] = pd.to_numeric(eq[col], errors="coerce")

    valid_b = eq["ClsPric"].notna() & eq["PrvsClsgPric"].notna() & (eq["PrvsClsgPric"] > 0)
    adv = int((eq.loc[valid_b, "ClsPric"] > eq.loc[valid_b, "PrvsClsgPric"]).sum())
    dec = int((eq.loc[valid_b, "ClsPric"] < eq.loc[valid_b, "PrvsClsgPric"]).sum())
    breadth = {"date": day_iso, "advancers": adv, "decliners": dec}

    eq["TckrSymb"] = eq["TckrSymb"].astype(str).str.strip().str.upper()
    eq["canonical_symbol"] = eq["TckrSymb"].map(lambda s: sym_lookup.get(HISTORICAL_ALIASES.get(s, s), sym_lookup.get(s)))
    sub = eq[eq["canonical_symbol"].notna()].drop_duplicates(subset=["canonical_symbol"], keep="first")
    if sub.empty:
        return pd.DataFrame(), breadth

    out = pd.DataFrame({
        "date": day_iso,
        "symbol": sub["canonical_symbol"].values,
        "open": sub["OpnPric"].values,
        "high": sub["HghPric"].values,
        "low": sub["LwPric"].values,
        "close": sub["ClsPric"].values,
        "prev_close": sub["PrvsClsgPric"].values,
        "volume": sub["TtlTradgVol"].values,
        "turnover_lacs": (sub["TtlTrfVal"] / 1e5).values,
        "deliv_qty": np.nan,
        "deliv_pct": np.nan,
    })
    return out, breadth


def _parse_indices(csv_text: str, day_iso: str) -> pd.DataFrame:
    df = pd.read_csv(io.StringIO(csv_text), dtype=str)
    df.columns = [c.strip() for c in df.columns]
    if "Index Name" not in df.columns:
        return pd.DataFrame()
    df["Index Name"] = df["Index Name"].astype(str).str.strip()
    sub = df[df["Index Name"].isin(WANTED_INDICES)].copy()
    if sub.empty:
        return pd.DataFrame()

    col_map = {
        "Open Index Value": "open",
        "High Index Value": "high",
        "Low Index Value": "low",
        "Closing Index Value": "close",
        "Change(%)": "pct_change",
    }
    for col in col_map:
        sub[col] = pd.to_numeric(sub[col].astype(str).str.strip(), errors="coerce") if col in sub.columns else np.nan
    return pd.DataFrame({
        "date": day_iso, "index_name": sub["Index Name"].values,
        "open": sub["Open Index Value"].values, "high": sub["High Index Value"].values,
        "low": sub["Low Index Value"].values, "close": sub["Closing Index Value"].values,
        "pct_change": sub["Change(%)"].values,
    })


def _parse_fao_oi(csv_text: str, day_iso: str) -> dict | None:
    lines = csv_text.splitlines()
    hdr_idx = next((i for i, ln in enumerate(lines) if ln.strip().startswith("Client Type")), None)
    if hdr_idx is None:
        return None
    df = pd.read_csv(io.StringIO("\n".join(lines[hdr_idx:])), dtype=str)
    df.columns = [c.strip() for c in df.columns]
    df["Client Type"] = df["Client Type"].astype(str).str.strip().str.upper()

    def _net(client: str, col_l: str, col_s: str) -> float:
        row = df[df["Client Type"] == client]
        if row.empty or col_l not in df.columns or col_s not in df.columns:
            return float("nan")
        v_l = pd.to_numeric(row[col_l].iloc[0], errors="coerce")
        v_s = pd.to_numeric(row[col_s].iloc[0], errors="coerce")
        return float(v_l - v_s) if pd.notna(v_l) and pd.notna(v_s) else float("nan")

    fii_idx = _net("FII", "Future Index Long", "Future Index Short")
    fii_stk = _net("FII", "Future Stock Long", "Future Stock Short")
    dii_idx = _net("DII", "Future Index Long", "Future Index Short")
    dii_stk = _net("DII", "Future Stock Long", "Future Stock Short")
    return {
        "date": day_iso,
        "fii_fut_idx_net": fii_idx, "fii_fut_stk_net": fii_stk,
        "fii_fut_net": fii_idx + fii_stk if not (np.isnan(fii_idx) or np.isnan(fii_stk)) else fii_idx,
        "dii_fut_idx_net": dii_idx, "dii_fut_stk_net": dii_stk,
        "dii_fut_net": dii_idx + dii_stk if not (np.isnan(dii_idx) or np.isnan(dii_stk)) else dii_idx,
    }


def fetch_nse_day(day: date, sym_lookup: dict[str, str], sess: requests.Session | None = None) -> dict | None:
    """Fetch stocks, breadth, indices, and FII/DII OI for a single NSE trading date."""
    client = sess or _new_session()
    day_iso, ddmmyyyy, yyyymmdd = day.isoformat(), day.strftime("%d%m%Y"), day.strftime("%Y%m%d")
    stocks_df, breadth = pd.DataFrame(), None
    txt_sec = _fetch_text(client, SEC_BHAV_URL.format(ddmmyyyy=ddmmyyyy))
    if txt_sec:
        stocks_df, breadth = _parse_sec_bhav(txt_sec, day_iso, sym_lookup)
    else:
        resp_u = client.get(UDIFF_URL.format(yyyymmdd=yyyymmdd), timeout=12)
        if resp_u.status_code == 200 and resp_u.content:
            stocks_df, breadth = _parse_udiff_zip(resp_u.content, day_iso, sym_lookup)

    txt_ind = _fetch_text(client, IND_CLOSE_URL.format(ddmmyyyy=ddmmyyyy))
    indices_df = _parse_indices(txt_ind, day_iso) if txt_ind else pd.DataFrame()
    if stocks_df.empty and indices_df.empty:
        return None
    txt_fao = _fetch_text(client, FAO_OI_URL.format(ddmmyyyy=ddmmyyyy))
    fao_row = _parse_fao_oi(txt_fao, day_iso) if txt_fao else None
    return {"date": day_iso, "stocks": stocks_df, "indices": indices_df, "breadth": breadth, "fao": fao_row}


def _load_parquet_safe(path: Path) -> pd.DataFrame:
    return pd.read_parquet(path) if path.exists() else pd.DataFrame()


def _merge_save_panel(path: Path, new_df: pd.DataFrame, subset_cols: list[str]) -> pd.DataFrame:
    existing = _load_parquet_safe(path)
    if new_df.empty:
        return existing
    merged = pd.concat([existing, new_df], ignore_index=True) if not existing.empty else new_df.copy()
    merged = merged.drop_duplicates(subset=subset_cols, keep="last")
    merged = merged.sort_values(subset_cols).reset_index(drop=True)
    merged.to_parquet(path, index=False)
    return merged


def _build_symbol_lookup(universe_df: pd.DataFrame) -> dict[str, str]:
    lookup: dict[str, str] = {}
    for _, row in universe_df.iterrows():
        sym = str(row["symbol"]).strip().upper()
        eng = str(row.get("engine_symbol", "")).strip().upper()
        lookup[sym] = sym
        if eng:
            lookup[eng] = sym
    return lookup


def _load_empty_dates(cache_path: Path) -> set[str]:
    if not cache_path.exists():
        return set()
    try:
        return set(json.loads(cache_path.read_text(encoding="utf-8")))
    except Exception:
        return set()


def _fetch_batch_days(days: list[date], sym_lookup: dict[str, str], max_workers: int = 4) -> tuple[list[dict], list[date]]:
    results, empty_days = [], []

    def _worker(d: date) -> tuple[date, dict | None]:
        time.sleep(0.1)
        return d, fetch_nse_day(d, sym_lookup)

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = [pool.submit(_worker, d) for d in days]
        for fut in as_completed(futures):
            d, payload = fut.result()
            if payload is None:
                empty_days.append(d)
            else:
                results.append(payload)
    return results, empty_days


def _save_batch_results(
    res_list: list[dict],
    stocks_p: Path,
    indices_p: Path,
    fao_p: Path,
    breadth_p: Path,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    st_parts = [r["stocks"] for r in res_list if not r["stocks"].empty]
    in_parts = [r["indices"] for r in res_list if not r["indices"].empty]
    fa_rows = [r["fao"] for r in res_list if r["fao"] is not None]
    br_rows = [r["breadth"] for r in res_list if r["breadth"] is not None]
    stocks_all = _merge_save_panel(stocks_p, pd.concat(st_parts, ignore_index=True), ["date", "symbol"]) if st_parts else _load_parquet_safe(stocks_p)
    indices_all = _merge_save_panel(indices_p, pd.concat(in_parts, ignore_index=True), ["date", "index_name"]) if in_parts else _load_parquet_safe(indices_p)
    if fa_rows:
        _merge_save_panel(fao_p, pd.DataFrame(fa_rows), ["date"])
    if br_rows:
        _merge_save_panel(breadth_p, pd.DataFrame(br_rows), ["date"])
    return stocks_all, indices_all


def sync_nse_eod_window(
    end_date: date | None = None,
    min_trading_days: int = 85,
    max_calendar_days: int = 180,
    max_workers: int = 4,
    quant_root: Path | None = None,
    on_progress=None,
) -> dict:
    """Incrementally fetch NSE EOD archives until min_trading_days cached, and write latest snapshot."""
    settings = load_settings(quant_root=quant_root)
    sym_lookup = _build_symbol_lookup(build_or_load_universe_map())
    raw_dir = settings.raw_dir
    today_ist = datetime.now(IST).date()
    anchor = end_date or today_ist
    stocks_p, indices_p = raw_dir / "stocks_eod.parquet", raw_dir / "indices_eod.parquet"
    fao_p, breadth_p, empty_cache_p = raw_dir / "fii_dii_eod.parquet", raw_dir / "breadth_eod.parquet", raw_dir / "checked_empty_dates.json"

    stocks_all, indices_all = _load_parquet_safe(stocks_p), _load_parquet_safe(indices_p)
    st_dates = set(stocks_all["date"].astype(str)) if not stocks_all.empty else set()
    idx_dates = set(indices_all["date"].astype(str)) if not indices_all.empty else set()
    cached_dates = st_dates & idx_dates
    known_empty = _load_empty_dates(empty_cache_p)
    recent_cutoff = (today_ist - timedelta(days=2)).isoformat()
    skip_dates = cached_dates | {d for d in known_empty if d < recent_cutoff}
    candidates = [
        anchor - timedelta(days=o) for o in range(max_calendar_days)
        if (anchor - timedelta(days=o)).weekday() < 5 and (anchor - timedelta(days=o)).isoformat() not in skip_dates
    ]

    fetched_count = 0
    for idx in range(0, len(candidates), 15):
        if len(cached_dates) >= min_trading_days and idx > 0:
            break
        if on_progress:
            on_progress(f"Fetching NSE EOD batch ({len(cached_dates)}/{min_trading_days} days cached)…")
        res_list, empty_list = _fetch_batch_days(candidates[idx : idx + 15], sym_lookup, max_workers=max_workers)
        for d in empty_list:
            if d < today_ist - timedelta(days=1):
                known_empty.add(d.isoformat())
        if res_list:
            fetched_count += len(res_list)
            stocks_all, indices_all = _save_batch_results(res_list, stocks_p, indices_p, fao_p, breadth_p)
            st_dates = set(stocks_all["date"].astype(str)) if not stocks_all.empty else set()
            idx_dates = set(indices_all["date"].astype(str)) if not indices_all.empty else set()
            cached_dates = st_dates & idx_dates
        empty_cache_p.write_text(json.dumps(sorted(known_empty)), encoding="utf-8")
        if len(cached_dates) >= min_trading_days:
            break

    latest_day = max(cached_dates) if cached_dates else (max(st_dates) if st_dates else anchor.isoformat())
    if not stocks_all.empty:
        stocks_all[stocks_all["date"].astype(str) == latest_day].to_parquet(raw_dir / f"nse_eod_{latest_day}.parquet", index=False)
    return {"latest_eod_date": latest_day, "trading_days_cached": len(cached_dates), "newly_fetched_days": fetched_count, "indices_rows": len(indices_all)}


def backfill_nse_5yr(years: int = 5, max_workers: int = 4, quant_root: Path | None = None, on_progress=None) -> dict:
    """Backfill up to N years of NSE EOD history incrementally into data/quant_context/raw/."""
    target_days = int(years * 252)
    return sync_nse_eod_window(
        min_trading_days=target_days,
        max_calendar_days=int(years * 366) + 10,
        max_workers=max_workers,
        quant_root=quant_root,
        on_progress=on_progress,
    )
