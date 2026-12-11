"""Phase 2 ETL: Fetch, validate, and stage Sector_Composition from niftyindices.com."""
from __future__ import annotations

import argparse
import csv
import io
import json
from pathlib import Path
import re

import requests

from scripts.market_intel_sheets.core import SECTOR_KEYS
from scripts.market_intel_sheets.phase1_sector_ohlc import (
    DEFAULT_CACHE_DIR,
    SPREADSHEET_ID,
    _http_get_with_retry,
)

SECTOR_COMP_HEADERS = [
    "Sector_Key", "Index_Name", "Symbol", "Legacy_Symbol",
    "Company_Name", "Industry", "ISIN", "All_Sectors",
    "Continuity_Note", "Current_Weight_Pct", "Weight_Status", "Effective_As_Of",
]

CONSTITUENT_SLUGS: list[tuple[str, str, str]] = [
    ("IT", "Nifty IT", "ind_niftyitlist.csv"),
    ("Pharma", "Nifty Pharma", "ind_niftypharmalist.csv"),
    ("Banking", "Nifty Bank", "ind_niftybanklist.csv"),
    ("FinServ", "Nifty Financial Services", "ind_niftyfinancelist.csv"),
    ("Metals", "Nifty Metal", "ind_niftymetallist.csv"),
    ("Auto", "Nifty Auto", "ind_niftyautolist.csv"),
    ("FMCG", "Nifty FMCG", "ind_niftyfmcglist.csv"),
    ("Realty", "Nifty Realty", "ind_niftyrealtylist.csv"),
    ("Energy", "Nifty Energy", "ind_niftyenergylist.csv"),
    ("Media", "Nifty Media", "ind_niftymedialist.csv"),
    ("ConsDur", "Nifty Consumer Durables", "ind_niftyconsumerdurableslist.csv"),
]

LEGACY_SYMBOL_MAP: dict[str, str] = {"LTM": "LTIM", "TMPV": "TATAMOTORS"}
CONTINUITY_NOTE_MAP: dict[str, str] = {
    "LTM": "RENAME_FROM_LTIM",
    "TMPV": "RENAME_DEMERGER_FROM_TATAMOTORS",
    "RPOWER": "EQ_AND_BE_SERIES",
    "GVT&D": "EQ_AND_BE_SERIES",
    "ENRIN": "DEMERGER_NEW_LISTING",
    "VAML": "DEMERGER_NEW_LISTING",
    "SAILIFE": "IPO_MID_WINDOW",
    "LGEINDIA": "IPO_MID_WINDOW",
}
_CANONICAL_ORDER = {k: i for i, (k, _, _) in enumerate(SECTOR_KEYS)}
_INDEX_NAME_MAP = {k: n for k, n, _ in CONSTITUENT_SLUGS}
_ISIN_RE = re.compile(r"^IN[A-Z0-9]{10}$")


def _fetch_and_cache_constituents(cache_dir: Path) -> dict[str, str]:
    cdir = cache_dir / "constituents"
    cdir.mkdir(parents=True, exist_ok=True)
    sess = requests.Session()
    sess.headers.update({"User-Agent": "Mozilla/5.0"})
    raw_by_sector: dict[str, str] = {}
    for sec_key, _, slug in CONSTITUENT_SLUGS:
        p = cdir / f"{sec_key}.csv"
        if p.exists() and p.stat().st_size > 100:
            raw_by_sector[sec_key] = p.read_text(encoding="utf-8-sig")
            continue
        url = f"https://www.niftyindices.com/IndexConstituent/{slug}"
        resp = _http_get_with_retry(sess, url)
        if resp is None or resp.status_code != 200 or "Symbol" not in resp.text:
            raise RuntimeError(f"Failed to download {url}: status={resp.status_code if resp else 'NONE'}")
        p.write_text(resp.text, encoding="utf-8")
        raw_by_sector[sec_key] = resp.text
    return raw_by_sector


def build_composition_rows(
    raw_csv_by_sector: dict[str, str], effective_date: str = "2026-12-09",
) -> tuple[list[list[object]], dict[str, list[str]]]:
    """Parse constituent CSVs, validate ISINs/duplicates, and compute All_Sectors."""
    entries: list[tuple[str, str, str, str, str]] = []
    symbol_sectors: dict[str, list[str]] = {}
    seen_pairs: set[tuple[str, str]] = set()
    skipped_dummies = 0

    for sec_key, idx_name, _ in CONSTITUENT_SLUGS:
        csv_text = raw_csv_by_sector.get(sec_key, "")
        sector_count = 0
        for row in csv.DictReader(io.StringIO(csv_text)):
            norm = {str(k).strip(): str(v).strip() for k, v in row.items() if k}
            sym = norm.get("Symbol", "")
            if not sym or "DUMMY" in sym.upper():
                skipped_dummies += 1
                continue
            comp, ind, isin = norm.get("Company Name", ""), norm.get("Industry", ""), norm.get("ISIN Code", "")
            if not comp or not ind:
                raise ValueError(f"Empty Company Name or Industry for {sec_key}:{sym}")
            if not _ISIN_RE.match(isin):
                raise ValueError(f"Invalid ISIN '{isin}' for {sec_key}:{sym}")
            if (sec_key, sym) in seen_pairs:
                raise ValueError(f"Duplicate constituent ({sec_key}, {sym})")
            seen_pairs.add((sec_key, sym))
            entries.append((sec_key, sym, comp, ind, isin))
            symbol_sectors.setdefault(sym, []).append(sec_key)
            sector_count += 1
        if sector_count < 10:
            raise RuntimeError(f"Sector {sec_key} has only {sector_count} constituents (<10)")

    if skipped_dummies:
        print(f"[Sector_Composition] Skipped dummy entries: {skipped_dummies}")

    sorted_map = {
        sym: sorted(secs, key=lambda s: _CANONICAL_ORDER.get(s, 99))
        for sym, secs in symbol_sectors.items()
    }
    entries.sort(key=lambda e: (_CANONICAL_ORDER.get(e[0], 99), e[1]))
    eff_label = f"{effective_date} (CURRENT_SNAPSHOT)"
    rows: list[list[object]] = []
    for sec_key, sym, comp, ind, isin in entries:
        rows.append([
            sec_key, _INDEX_NAME_MAP[sec_key], sym, LEGACY_SYMBOL_MAP.get(sym, ""),
            comp, ind, isin, "|".join(sorted_map[sym]),
            CONTINUITY_NOTE_MAP.get(sym, "FULL_2Y_EQ"),
            "NA", "UNAVAILABLE_FREE_SOURCE", eff_label,
        ])
    return rows, sorted_map


def _write_phase2_ops(
    cache_dir: Path, rows: list[list[object]], symbol_sectors: dict[str, list[str]],
    sheets_list: list[dict[str, object]],
) -> None:
    universe_payload = {
        "headers": SECTOR_COMP_HEADERS,
        "rows": rows,
        "unique_symbols": sorted(symbol_sectors.keys()),
        "legacy_symbol_map": LEGACY_SYMBOL_MAP,
        "symbol_to_sectors": symbol_sectors,
    }
    (cache_dir / "sector_composition.json").write_text(json.dumps(universe_payload, indent=2), encoding="utf-8")

    ops_dir = cache_dir / "ops_phase2"
    ops_dir.mkdir(parents=True, exist_ok=True)
    id_map = {str(s["title"]): int(s["id"]) for s in sheets_list}
    if "Sector_Composition" not in id_map:
        raw_req = [{"addSheet": {"properties": {"title": "Sector_Composition", "gridProperties": {"rowCount": 300, "columnCount": 12}}}}]
    else:
        raw_req = [{"updateSheetProperties": {
            "properties": {"sheetId": id_map["Sector_Composition"], "gridProperties": {"rowCount": 300, "columnCount": 12}},
            "fields": "gridProperties(rowCount,columnCount)",
        }}]
    (ops_dir / "ops_sheet_comp.json").write_text(json.dumps({"requests": raw_req}), encoding="utf-8")
    (ops_dir / "ops_comp_write.json").write_text(json.dumps([
        {"op": "clear", "range": "'Sector_Composition'!A1:L300"},
        {"op": "write", "range": "'Sector_Composition'!A1", "data": [SECTOR_COMP_HEADERS, *rows], "value_input": "RAW"},
    ]), encoding="utf-8")


def run_phase2(cache_dir: Path = DEFAULT_CACHE_DIR, effective_date: str = "2026-12-09") -> None:
    cache_dir.mkdir(parents=True, exist_ok=True)
    raw_by_sec = _fetch_and_cache_constituents(cache_dir)
    rows, sym_map = build_composition_rows(raw_by_sec, effective_date)
    sheets_list = json.loads((cache_dir / "sheets_list.json").read_text(encoding="utf-8-sig"))
    _write_phase2_ops(cache_dir, rows, sym_map, sheets_list)
    overlaps = sum(1 for v in sym_map.values() if len(v) > 1)
    print(f"[PHASE2_READY] rows={len(rows)} unique_symbols={len(sym_map)} overlaps={overlaps}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 2: Sector_Composition Staging & Ops Builder")
    parser.add_argument("--cache-dir", default=str(DEFAULT_CACHE_DIR))
    parser.add_argument("--effective-date", default="2026-12-09")
    args = parser.parse_args()
    run_phase2(Path(args.cache_dir), args.effective_date)


if __name__ == "__main__":
    main()
