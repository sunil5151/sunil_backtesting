"""Phase 1 ETL: Extend 4 core tabs to 2Y, rebuild Weekly_Summary, and populate Sector_OHLC."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from datetime import datetime, timezone
import io
import json
import os
from pathlib import Path
import time

import requests

from scripts.market_intel_sheets.core import (
    GLOBAL_HEADERS,
    INDIA_HEADERS,
    IST,
    SECTOR_HEADERS,
    SECTOR_KEYS,
    WEEKLY_HEADERS,
    build_global_rows,
    build_india_rows,
    build_sector_rows,
    build_weekly_formula_row,
    clean_num,
    completed_iso_weeks,
    filter_dedup_rows,
)
from scripts.market_intel_sheets.fetchers import (
    NSE_HEADERS,
    fetch_fred_series,
    fetch_yahoo_series,
    weekday_dates,
)

SPREADSHEET_ID = os.getenv("MARKET_INTEL_SPREADSHEET_ID", "")
START_ISO = "2024-12-09"
BUF_START_ISO = "2024-12-02"
OLD_CUTOFF_ISO = "2025-12-08"
END_ISO = "2026-12-08"
SPECIAL_WEEKEND_DATES = ("2025-02-01", "2026-02-01", "2026-11-08")
DEFAULT_CACHE_DIR = Path(
    os.getenv("MARKET_INTEL_STAGING_DIR", str(Path(__file__).resolve().parent / "_staging"))
)

SECTOR_OHLC_HEADERS = [
    "Date", "Sector_Key", "Index_Name", "Open", "High", "Low", "Close",
    "Index_Volume", "Index_Turnover_Cr", "Data_Source", "Ingested_At_IST",
]
INDEX_SPECS: list[tuple[str, str]] = [("NIFTY50", "Nifty 50"), *[(k, n) for k, _, n in SECTOR_KEYS]]
TARGET_INDEX_NAMES = {name for _, name in INDEX_SPECS} | {"India VIX"}
YF_SYMBOLS = ("DX-Y.NYB", "BZ=F", "GC=F", "^GSPC", "^IXIC", "^VIX", "^TNX", "INR=X")
FRED_SERIES = ("DGS10", "DFF", "VIXCLS", "DCOILBRENTEU")


def _http_get_with_retry(sess: requests.Session, url: str, retries: int = 2) -> requests.Response | None:
    for attempt in range(retries + 1):
        try:
            resp = sess.get(url, timeout=(5, 12))
            if resp.status_code in (200, 404):
                return resp
        except requests.RequestException:
            pass
        if attempt < retries:
            time.sleep(0.4 * (attempt + 1))
    return None


def _fetch_and_cache_nse_ind(dates_iso: list[str], cache_dir: Path) -> dict[str, dict[str, dict[str, float | int | str]]]:
    ind_dir = cache_dir / "ind_close_all"
    ind_dir.mkdir(parents=True, exist_ok=True)
    hol_path = cache_dir / "ind_holidays.json"
    holidays: set[str] = set(json.loads(hol_path.read_text(encoding="utf-8"))) if hol_path.exists() else set()
    to_fetch = [d for d in dates_iso if not (ind_dir / f"{d}.csv").exists() and d not in holidays]

    def _job(d_iso: str) -> tuple[str, str | None]:
        ddmmyyyy = datetime.strptime(d_iso, "%Y-%m-%d").strftime("%d%m%Y")
        sess = requests.Session()
        sess.headers.update(NSE_HEADERS)
        url = f"https://nsearchives.nseindia.com/content/indices/ind_close_all_{ddmmyyyy}.csv"
        resp = _http_get_with_retry(sess, url)
        if resp is not None and resp.status_code == 200 and len(resp.text) > 300:
            return d_iso, resp.text
        return d_iso, None

    if to_fetch:
        done = 0
        with ThreadPoolExecutor(max_workers=8) as pool:
            futs = [pool.submit(_job, d) for d in to_fetch]
            for fut in as_completed(futs):
                d_iso, txt = fut.result()
                done += 1
                if txt is not None:
                    (ind_dir / f"{d_iso}.csv").write_text(txt, encoding="utf-8")
                else:
                    holidays.add(d_iso)
                if done % 100 == 0 or done == len(to_fetch):
                    print(f"[NSE ind_close_all] fetched {done}/{len(to_fetch)} missing dates")
        hol_path.write_text(json.dumps(sorted(holidays)), encoding="utf-8")

    parsed: dict[str, dict[str, dict[str, float | int | str]]] = {}
    for d_iso in sorted(dates_iso):
        p = ind_dir / f"{d_iso}.csv"
        if p.exists():
            rec = parse_ind_close_csv(p.read_text(encoding="utf-8"))
            if rec:
                parsed[d_iso] = rec
    return parsed


def parse_ind_close_csv(csv_text: str) -> dict[str, dict[str, float | int | str]]:
    """Parse NSE ind_close_all CSV text into {Index Name: {open, high, low, close, volume, turnover}}."""
    out: dict[str, dict[str, float | int | str]] = {}
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        norm = {str(k).strip(): str(v).strip() for k, v in row.items() if k}
        name = norm.get("Index Name", "")
        if name not in TARGET_INDEX_NAMES:
            continue
        out[name] = {
            "open": clean_num(norm.get("Open Index Value"), 0.01, 1e7, decimals=2),
            "high": clean_num(norm.get("High Index Value"), 0.01, 1e7, decimals=2),
            "low": clean_num(norm.get("Low Index Value"), 0.01, 1e7, decimals=2),
            "close": clean_num(norm.get("Closing Index Value"), 0.01, 1e7, decimals=2),
            "volume": clean_num(norm.get("Volume"), 0, 1e13, decimals=0),
            "turnover": clean_num(norm.get("Turnover (Rs. Cr.)"), 0, 1e11, decimals=2),
        }
    return out


def _compute_bhav_breadth(csv_text: str) -> tuple[int, int, float] | None:
    adv, dec = 0, 0
    for row in csv.DictReader(io.StringIO(csv_text)):
        norm = {str(k).strip(): str(v).strip() for k, v in row.items() if k}
        if norm.get("SERIES", "").upper() != "EQ":
            continue
        try:
            prev, cls = float(norm.get("PREV_CLOSE", "")), float(norm.get("CLOSE_PRICE", ""))
        except ValueError:
            continue
        if cls > prev:
            adv += 1
        elif cls < prev:
            dec += 1
    return (adv, dec, round(adv / dec, 2) if dec > 0 else 0.0) if (adv + dec) > 0 else None


def _fetch_and_cache_bhav_breadth(dates_iso: list[str], cache_dir: Path) -> dict[str, tuple[int, int, float]]:
    bhav_dir = cache_dir / "bhav_cache"
    bhav_dir.mkdir(parents=True, exist_ok=True)
    to_fetch = [d for d in dates_iso if not (bhav_dir / f"{d}.csv").exists()]

    def _job(d_iso: str) -> tuple[str, str | None]:
        ddmmyyyy = datetime.strptime(d_iso, "%Y-%m-%d").strftime("%d%m%Y")
        sess = requests.Session()
        sess.headers.update(NSE_HEADERS)
        url = f"https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{ddmmyyyy}.csv"
        resp = _http_get_with_retry(sess, url)
        if resp is not None and resp.status_code == 200 and len(resp.text) > 1000:
            return d_iso, resp.text
        return d_iso, None

    if to_fetch:
        done = 0
        with ThreadPoolExecutor(max_workers=8) as pool:
            for fut in as_completed([pool.submit(_job, d) for d in to_fetch]):
                d_iso, txt = fut.result()
                done += 1
                if txt is not None:
                    (bhav_dir / f"{d_iso}.csv").write_text(txt, encoding="utf-8")
                if done % 100 == 0 or done == len(to_fetch):
                    print(f"[NSE bhavcopy] fetched {done}/{len(to_fetch)} missing dates")

    breadth: dict[str, tuple[int, int, float]] = {}
    for d_iso in sorted(dates_iso):
        p = bhav_dir / f"{d_iso}.csv"
        if p.exists():
            br = _compute_bhav_breadth(p.read_text(encoding="utf-8"))
            if br:
                breadth[d_iso] = br
    return breadth


def _load_or_fetch_macro(cache_dir: Path) -> tuple[dict[str, dict[str, float]], dict[str, dict[str, float]]]:
    yf_p, fred_p = cache_dir / "yf_5y.json", cache_dir / "fred_2y.json"
    if yf_p.exists():
        yf = json.loads(yf_p.read_text(encoding="utf-8"))
    else:
        yf = {s: fetch_yahoo_series(s, "5y") for s in YF_SYMBOLS}
        yf_p.write_text(json.dumps(yf), encoding="utf-8")
    if fred_p.exists():
        fred = json.loads(fred_p.read_text(encoding="utf-8"))
    else:
        fred = {s: fetch_fred_series(s, BUF_START_ISO) for s in FRED_SERIES}
        fred_p.write_text(json.dumps(fred), encoding="utf-8")
    return yf, fred


def merge_and_sort_rows(
    existing_rows: list[list[object]], older_rows: list[list[object]], expected_cols: int,
) -> list[list[object]]:
    """Prepend deduped older rows and sort ascending by Date while keeping existing rows verbatim."""
    ex_clean = [list(r) for r in existing_rows if r and str(r[0]).strip()]
    ex_dates = {str(r[0]).strip() for r in ex_clean}
    old_new = filter_dedup_rows(older_rows, ex_dates)
    combined = sorted(old_new + ex_clean, key=lambda r: str(r[0]).strip())
    dates = [str(r[0]).strip() for r in combined]
    if len(dates) != len(set(dates)):
        raise RuntimeError("Duplicate dates detected after backward merge")
    for i in range(len(dates) - 1):
        if dates[i] >= dates[i + 1]:
            raise RuntimeError(f"Dates not strictly ascending at {dates[i]} >= {dates[i + 1]}")
    if not ex_dates.issubset(set(dates)):
        raise RuntimeError("Pre-existing dates missing after backward merge")
    for r in combined:
        if len(r) != expected_cols:
            raise RuntimeError(f"Row width mismatch on {r[0]}: expected {expected_cols}, got {len(r)}")
    return combined


def build_and_validate_sector_ohlc(
    trading_dates: list[str],
    ind_parsed: dict[str, dict[str, dict[str, float | int | str]]],
    ts_ist: str,
) -> tuple[list[list[object]], dict[str, int]]:
    """Build Sector_OHLC rows and run strict integrity checks before any upload."""
    rows: list[list[object]] = []
    stats = {"missing_ohlc": 0, "non_pos": 0, "h_lt_l": 0, "outside_lh": 0, "neg_act": 0, "dups": 0}
    seen: set[tuple[str, str]] = set()
    outside_samples: list[str] = []
    for d in sorted(trading_dates):
        day_map = ind_parsed.get(d, {})
        for sec_key, idx_name in INDEX_SPECS:
            rec = day_map.get(idx_name, {})
            o, h, l, c = rec.get("open", "NA"), rec.get("high", "NA"), rec.get("low", "NA"), rec.get("close", "NA")
            vol, turn = rec.get("volume", "NA"), rec.get("turnover", "NA")
            if (d, sec_key) in seen:
                stats["dups"] += 1
            seen.add((d, sec_key))
            if any(not isinstance(x, (int, float)) for x in (o, h, l, c)):
                stats["missing_ohlc"] += 1
            else:
                fo, fh, fl, fc = float(o), float(h), float(l), float(c)
                if min(fo, fh, fl, fc) <= 0:
                    stats["non_pos"] += 1
                if fh < fl:
                    stats["h_lt_l"] += 1
                if not (fl <= fo <= fh and fl <= fc <= fh):
                    stats["outside_lh"] += 1
                    if len(outside_samples) < 5:
                        outside_samples.append(f"{d}:{sec_key}(O={fo},H={fh},L={fl},C={fc})")
            if (isinstance(vol, (int, float)) and vol < 0) or (isinstance(turn, (int, float)) and turn < 0):
                stats["neg_act"] += 1
            rows.append([d, sec_key, idx_name, o, h, l, c, vol, turn, "NSE_ARCHIVE", ts_ist])
    if outside_samples:
        print(f"[Sector_OHLC] Open/Close outside [L,H] samples: {outside_samples}")
    if any(stats[k] > 0 for k in ("missing_ohlc", "non_pos", "h_lt_l", "neg_act", "dups")):
        raise RuntimeError(f"Sector_OHLC validation failed: {stats}")
    return rows, stats


def _load_staged_rows(path: Path) -> list[list[object]]:
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    rows = raw.get("values", []) if isinstance(raw, dict) else (raw if isinstance(raw, list) else [])
    return rows[1:] if len(rows) > 1 else []


def _write_ops_bundle(
    ops_dir: Path, m_g: list[list[object]], m_i: list[list[object]],
    m_s: list[list[object]], w_rows: list[list[object]],
    ohlc_rows: list[list[object]], sheets_list: list[dict[str, object]],
) -> None:
    ops_dir.mkdir(parents=True, exist_ok=True)
    core_ops = [
        {"op": "write", "range": "'Global_Daily'!A1", "data": [GLOBAL_HEADERS, *m_g], "value_input": "USER_ENTERED"},
        {"op": "write", "range": "'India_Daily'!A1", "data": [INDIA_HEADERS, *m_i], "value_input": "USER_ENTERED"},
        {"op": "write", "range": "'Sector_Daily'!A1", "data": [SECTOR_HEADERS, *m_s], "value_input": "USER_ENTERED"},
        {"op": "clear", "range": "'Weekly_Summary'!A1:AE250"},
        {"op": "write", "range": "'Weekly_Summary'!A1", "data": [WEEKLY_HEADERS, *w_rows], "value_input": "USER_ENTERED"},
    ]
    (ops_dir / "ops_core.json").write_text(json.dumps(core_ops), encoding="utf-8")

    id_map = {str(s["title"]): int(s["id"]) for s in sheets_list}
    min_rows = max(7000, len(ohlc_rows) + 100)
    if "Sector_OHLC" not in id_map:
        raw_req = [{"addSheet": {"properties": {"title": "Sector_OHLC", "gridProperties": {"rowCount": min_rows, "columnCount": 12}}}}]
    else:
        raw_req = [{"updateSheetProperties": {
            "properties": {"sheetId": id_map["Sector_OHLC"], "gridProperties": {"rowCount": min_rows, "columnCount": 12}},
            "fields": "gridProperties(rowCount,columnCount)",
        }}]
    (ops_dir / "ops_sheet_ohlc.json").write_text(json.dumps({"requests": raw_req}), encoding="utf-8")
    (ops_dir / "ops_ohlc_hdr.json").write_text(json.dumps([
        {"op": "clear", "range": "'Sector_OHLC'!A1:K7000"},
        {"op": "write", "range": "'Sector_OHLC'!A1", "data": [SECTOR_OHLC_HEADERS], "value_input": "USER_ENTERED"},
    ]), encoding="utf-8")

    chunk_files: list[str] = []
    for idx in range(0, len(ohlc_rows), 2000):
        chunk = ohlc_rows[idx : idx + 2000]
        fname = f"ops_ohlc_chunk_{idx // 2000 + 1}.json"
        (ops_dir / fname).write_text(json.dumps([{
            "op": "write", "range": f"'Sector_OHLC'!A{2 + idx}", "data": chunk, "value_input": "USER_ENTERED",
        }]), encoding="utf-8")
        chunk_files.append(fname)
    print(f"[OPS_WRITTEN] {ops_dir}: ops_core.json + {len(chunk_files)} OHLC chunks")


def run_phase1(cache_dir: Path = DEFAULT_CACHE_DIR, dry_run: bool = False) -> None:
    cache_dir.mkdir(parents=True, exist_ok=True)
    now_utc = datetime.now(timezone.utc)
    ts_ist = now_utc.astimezone(IST).strftime("%Y-%m-%dT%H:%M:%S+05:30")

    all_dates = sorted(set(weekday_dates(BUF_START_ISO, END_ISO)) | set(SPECIAL_WEEKEND_DATES))
    yf, fred = _load_or_fetch_macro(cache_dir)
    ind_parsed = _fetch_and_cache_nse_ind(all_dates, cache_dir)
    nse_idx_closes = {
        d: {k: float(v["close"]) for k, v in rec.items() if isinstance(v.get("close"), (int, float))}
        for d, rec in ind_parsed.items()
    }
    ex_g = _load_staged_rows(cache_dir / "ex_Global_Daily.json")
    ex_i = _load_staged_rows(cache_dir / "ex_India_Daily.json")
    ex_s = _load_staged_rows(cache_dir / "ex_Sector_Daily.json")
    sheets_list = json.loads((cache_dir / "sheets_list.json").read_text(encoding="utf-8-sig"))

    ex_i_dates = {str(r[0]).strip() for r in ex_i if r and str(r[0]).strip()}
    missing_india_dates = [
        d for d in sorted(nse_idx_closes)
        if START_ISO <= d <= END_ISO and "Nifty 50" in nse_idx_closes[d] and d not in ex_i_dates
    ]
    nse_breadth = _fetch_and_cache_bhav_breadth(missing_india_dates, cache_dir)

    old_g = build_global_rows(START_ISO, OLD_CUTOFF_ISO, now_utc, {}, yf, fred)
    old_i = build_india_rows(START_ISO, END_ISO, now_utc, {}, nse_idx_closes, nse_breadth, yf["INR=X"], {}, {})
    old_s = build_sector_rows(START_ISO, END_ISO, now_utc, [str(r[0]) for r in old_i], {}, nse_idx_closes)

    m_g = merge_and_sort_rows(ex_g, old_g, len(GLOBAL_HEADERS))
    m_i = merge_and_sort_rows(ex_i, old_i, len(INDIA_HEADERS))
    m_s = merge_and_sort_rows(ex_s, old_s, len(SECTOR_HEADERS))

    all_india_dates = [str(r[0]).strip() for r in m_i]
    wks = completed_iso_weeks(all_india_dates, now_utc)
    w_rows = [build_weekly_formula_row(idx + 2, wid, ws, we) for idx, (wid, ws, we) in enumerate(wks)]

    ohlc_rows, ohlc_stats = build_and_validate_sector_ohlc(all_india_dates, ind_parsed, ts_ist)
    print(
        f"[READY] Global:{len(m_g)} ({m_g[0][0]}..{m_g[-1][0]}) | India:{len(m_i)} | "
        f"Sector:{len(m_s)} | Weekly:{len(w_rows)} | Sector_OHLC:{len(ohlc_rows)} | stats={ohlc_stats}"
    )
    if dry_run:
        return
    _write_ops_bundle(cache_dir / "ops", m_g, m_i, m_s, w_rows, ohlc_rows, sheets_list)


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 1: 2Y Core Backfill + Sector_OHLC Ops Builder")
    parser.add_argument("--cache-dir", default=str(DEFAULT_CACHE_DIR))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    run_phase1(Path(args.cache_dir), args.dry_run)


if __name__ == "__main__":
    main()
