"""gsheets CLI orchestrator & JSON-op builder for Market Intelligence 4-tab database."""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

from scripts.market_intel_sheets.core import (
    GLOBAL_HEADERS,
    INDIA_HEADERS,
    SECTOR_HEADERS,
    SECTOR_KEYS,
    WEEKLY_HEADERS,
    build_global_rows,
    build_india_rows,
    build_sector_rows,
    build_weekly_formula_row,
    completed_iso_weeks,
    filter_dedup_rows,
    parse_gf_spill_pairs,
)
from scripts.market_intel_sheets.fetchers import (
    fetch_cnbc_india10y_latest,
    fetch_fred_series,
    fetch_nse_archives_parallel,
    fetch_nse_fiidii_latest,
    fetch_yahoo_series,
    weekday_dates,
)

GF_GLOBAL = ["INDEXSP:.INX", "INDEXNASDAQ:.IXIC", "INDEXCBOE:VIX"]
GF_INDIA = ["INDEXNSE:NIFTY_50", "INDEXNSE:NIFTY_BANK", "CURRENCY:USDINR", "INDEXNSE:INDIA_VIX"]
GF_SECTOR = [sym for _, sym, _ in SECTOR_KEYS]


def _run_gsheets(args: list[str], expect_json: bool = False) -> object:
    cmd = ["gsheets", *args]
    if expect_json and "--json" not in cmd:
        cmd.append("--json")
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError(f"gsheets failed ({' '.join(args)}): {proc.stderr.strip() or proc.stdout.strip()}")
    txt = proc.stdout.strip()
    return (json.loads(txt) if txt else []) if expect_json else txt


def _batch_ops(spreadsheet_id: str, ops: list[dict[str, object]]) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "ops.json"
        p.write_text(json.dumps(ops), encoding="utf-8")
        _run_gsheets(["mutate", "batch", spreadsheet_id, "-f", str(p)])


def _col_letter(idx_zero: int) -> str:
    n, out = idx_zero + 1, ""
    while n > 0:
        n, rem = divmod(n - 1, 26)
        out = chr(65 + rem) + out
    return out


def build_gf_plan(
    tab_tickers: dict[str, list[str]], start_iso: str, end_iso: str, start_col_idx: int = 0, max_rows: int = 320,
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[tuple[str, int, str]], dict[str, str]]:
    """Build ephemeral GOOGLEFINANCE write/clear ops, slot mappings, and read ranges."""
    s_y, s_m, s_d = [int(x) for x in start_iso.split("-")]
    e_y, e_m, e_d = [int(x) for x in end_iso.split("-")]
    write_ops: list[dict[str, object]] = []
    clear_ops: list[dict[str, object]] = []
    slot_map: list[tuple[str, int, str]] = []
    read_ranges: dict[str, str] = {}
    for tab, tickers in tab_tickers.items():
        row_cells: list[str] = []
        for idx, tkr in enumerate(tickers):
            slot_map.append((tab, idx * 2, tkr))
            row_cells.extend([f'=GOOGLEFINANCE("{tkr}","close",DATE({s_y},{s_m},{s_d}),DATE({e_y},{e_m},{e_d}),"DAILY")', ""])
        c1 = _col_letter(start_col_idx)
        c2_read = _col_letter(start_col_idx + len(tickers) * 2 - 1)
        c2_clr = _col_letter(start_col_idx + len(tickers) * 2)
        write_ops.append({"op": "write", "range": f"'{tab}'!{c1}1", "data": [row_cells], "value_input": "USER_ENTERED"})
        clear_ops.append({"op": "clear", "range": f"'{tab}'!{c1}1:{c2_clr}{max_rows}"})
        read_ranges[tab] = f"'{tab}'!{c1}1:{c2_read}{max_rows}"
    return write_ops, clear_ops, slot_map, read_ranges


def _parse_gf_grids(tab_grids: dict[str, list[list[object]]], slot_map: list[tuple[str, int, str]]) -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = {}
    for tab, rel_col, tkr in slot_map:
        out[tkr] = parse_gf_spill_pairs(tab_grids.get(tab, []), rel_col)
        print(f"[GF] {tkr}: {len(out[tkr])} daily closes")
    return out


def _eval_gf_batch(
    spreadsheet_id: str, tab_tickers: dict[str, list[str]],
    start_iso: str, end_iso: str, start_col_idx: int = 0, max_rows: int = 320,
) -> dict[str, dict[str, float]]:
    write_ops, clear_ops, slot_map, read_ranges = build_gf_plan(tab_tickers, start_iso, end_iso, start_col_idx, max_rows)
    _batch_ops(spreadsheet_id, write_ops)
    try:
        tab_grids: dict[str, list[list[object]]] = {}
        for _ in range(7):
            time.sleep(3)
            loading = False
            for tab, rng in read_ranges.items():
                grid = _run_gsheets(["readonly", "read", spreadsheet_id, rng], expect_json=True)
                tab_grids[tab] = grid if isinstance(grid, list) else []
                hdr = tab_grids[tab][0] if tab_grids[tab] else []
                if any(str(cell).strip() == "Loading..." for cell in hdr):
                    loading = True
            if not loading:
                break
        return _parse_gf_grids(tab_grids, slot_map)
    finally:
        _batch_ops(spreadsheet_id, clear_ops)


def compute_backfill_ops(
    start_iso: str, end_iso: str, gf: dict[str, dict[str, float]], now_utc: datetime,
) -> tuple[list[dict[str, object]], dict[str, int]]:
    """Fetch fallback datasets and assemble batch write operations for all 4 sheets."""
    buf_start = (datetime.strptime(start_iso, "%Y-%m-%d").date() - timedelta(days=5)).isoformat()
    yf = {s: fetch_yahoo_series(s, "2y") for s in ("DX-Y.NYB", "BZ=F", "GC=F", "^GSPC", "^IXIC", "^VIX", "^TNX", "INR=X")}
    fred = {s: fetch_fred_series(s, buf_start) for s in ("DGS10", "DFF", "VIXCLS", "DCOILBRENTEU")}
    nse_idx, nse_breadth = fetch_nse_archives_parallel(weekday_dates(buf_start, end_iso))
    fiidii = fetch_nse_fiidii_latest()
    in10y = fetch_cnbc_india10y_latest()

    g_rows = build_global_rows(start_iso, end_iso, now_utc, gf, yf, fred)
    i_rows = build_india_rows(start_iso, end_iso, now_utc, gf, nse_idx, nse_breadth, yf["INR=X"], fiidii, in10y)
    s_rows = build_sector_rows(start_iso, end_iso, now_utc, [str(r[0]) for r in i_rows], gf, nse_idx)
    wks = completed_iso_weeks([str(r[0]) for r in i_rows], now_utc)
    w_rows = [build_weekly_formula_row(idx + 2, wid, ws, we) for idx, (wid, ws, we) in enumerate(wks)]

    ops = [
        {"op": "write", "range": "'Global_Daily'!A1", "data": [GLOBAL_HEADERS, *g_rows], "value_input": "USER_ENTERED"},
        {"op": "write", "range": "'India_Daily'!A1", "data": [INDIA_HEADERS, *i_rows], "value_input": "USER_ENTERED"},
        {"op": "write", "range": "'Sector_Daily'!A1", "data": [SECTOR_HEADERS, *s_rows], "value_input": "USER_ENTERED"},
        {"op": "write", "range": "'Weekly_Summary'!A1", "data": [WEEKLY_HEADERS, *w_rows], "value_input": "USER_ENTERED"},
    ]
    counts = {"Global": len(g_rows), "India": len(i_rows), "Sector": len(s_rows), "Weekly": len(w_rows)}
    return ops, counts


def compute_append_ops(
    start_iso: str, end_iso: str, gf: dict[str, dict[str, float]],
    existing: dict[str, set[str]], now_utc: datetime,
) -> tuple[list[dict[str, object]], dict[str, int]]:
    """Fetch recent fallback data and assemble idempotent append operations."""
    yf = {s: fetch_yahoo_series(s, "1mo") for s in ("DX-Y.NYB", "BZ=F", "GC=F", "^GSPC", "^IXIC", "^VIX", "^TNX", "INR=X")}
    fred = {s: fetch_fred_series(s, start_iso) for s in ("DGS10", "DFF", "VIXCLS", "DCOILBRENTEU")}
    nse_idx, nse_breadth = fetch_nse_archives_parallel(weekday_dates(start_iso, end_iso), max_workers=4)
    fiidii = fetch_nse_fiidii_latest()
    in10y = fetch_cnbc_india10y_latest()

    ex_g, ex_i = existing.get("Global_Daily", set()), existing.get("India_Daily", set())
    ex_s, ex_w = existing.get("Sector_Daily", set()), existing.get("Weekly_Summary", set())

    g_new = filter_dedup_rows(build_global_rows(start_iso, end_iso, now_utc, gf, yf, fred), ex_g)
    i_new = filter_dedup_rows(build_india_rows(start_iso, end_iso, now_utc, gf, nse_idx, nse_breadth, yf["INR=X"], fiidii, in10y), ex_i)
    s_new = filter_dedup_rows(build_sector_rows(start_iso, end_iso, now_utc, sorted(ex_i | {str(r[0]) for r in i_new}), gf, nse_idx), ex_s)

    all_ind = sorted(ex_i | {str(r[0]) for r in i_new})
    wks_new = [(wid, ws, we) for wid, ws, we in completed_iso_weeks(all_ind, now_utc) if wid not in ex_w]
    w_new = [build_weekly_formula_row(len(ex_w) + 2 + i, wid, ws, we) for i, (wid, ws, we) in enumerate(wks_new)]

    ops: list[dict[str, object]] = []
    for tab, rows in (("Global_Daily", g_new), ("India_Daily", i_new), ("Sector_Daily", s_new), ("Weekly_Summary", w_new)):
        if rows:
            ops.append({"op": "append", "range": f"'{tab}'!A1", "data": rows, "value_input": "USER_ENTERED"})
    counts = {"Global": len(g_new), "India": len(i_new), "Sector": len(s_new), "Weekly": len(w_new)}
    return ops, counts


def _setup_spreadsheet(title: str, spreadsheet_id: str | None) -> tuple[str, dict[str, int]]:
    if not spreadsheet_id:
        created = _run_gsheets(["mutate", "create", "--title", title], expect_json=True)
        m = re.search(r"[a-zA-Z0-9_-]{25,}", str(created))
        spreadsheet_id = str(created.get("id") or created.get("spreadsheetId")) if isinstance(created, dict) else (m.group(0) if m else "")
        if not spreadsheet_id:
            raise RuntimeError(f"Could not parse spreadsheet ID from: {created}")
        _run_gsheets(["mutate", "change-settings", spreadsheet_id, "--locale", "en_US", "--timezone", "Asia/Kolkata"])
        _run_gsheets(["mutate", "rename-sheet", spreadsheet_id, "--sheet-id", "0", "--title", "Global_Daily"])
        for tab in ("India_Daily", "Sector_Daily", "Weekly_Summary"):
            _run_gsheets(["mutate", "add-sheet", spreadsheet_id, "--title", tab])
    sheets = _run_gsheets(["readonly", "list-sheets", spreadsheet_id], expect_json=True)
    return spreadsheet_id, {str(item["title"]): int(item["id"]) for item in sheets}


def _format_tabs(spreadsheet_id: str, id_map: dict[str, int]) -> None:
    cols_map = {
        "Global_Daily": len(GLOBAL_HEADERS), "India_Daily": len(INDIA_HEADERS),
        "Sector_Daily": len(SECTOR_HEADERS), "Weekly_Summary": len(WEEKLY_HEADERS),
    }
    for tab, ncols in cols_map.items():
        sid = str(id_map[tab])
        _run_gsheets(["mutate", "freeze", spreadsheet_id, "--sheet-id", sid, "--rows", "1", "--cols", "1"])
        _run_gsheets([
            "mutate", "format", spreadsheet_id, "--sheet-id", sid,
            "--start-row", "0", "--end-row", "1", "--start-col", "0", "--end-col", str(ncols),
            "--bold", "--align", "CENTER", "--bg-color", "#1E293B", "--fg-color", "#FFFFFF",
        ])
        _run_gsheets(["mutate", "autosize", spreadsheet_id, "--sheet-id", sid, "--start-col", "0", "--end-col", str(ncols)])


def init_and_backfill(title: str, start_iso: str, end_iso: str, spreadsheet_id: str | None) -> str:
    now_utc = datetime.now(timezone.utc)
    buf_start = (datetime.strptime(start_iso, "%Y-%m-%d").date() - timedelta(days=5)).isoformat()
    sid, id_map = _setup_spreadsheet(title, spreadsheet_id)
    gf = _eval_gf_batch(sid, {"Global_Daily": GF_GLOBAL, "India_Daily": GF_INDIA, "Sector_Daily": GF_SECTOR}, buf_start, end_iso)
    ops, cnt = compute_backfill_ops(start_iso, end_iso, gf, now_utc)
    _batch_ops(sid, ops)
    _format_tabs(sid, id_map)
    print(f"SPREADSHEET_ID={sid}\nURL=https://docs.google.com/spreadsheets/d/{sid}/edit\nROWS {cnt}")
    return sid


def append_daily(spreadsheet_id: str) -> None:
    now_utc = datetime.now(timezone.utc)
    end_iso, start_iso = now_utc.date().isoformat(), (now_utc.date() - timedelta(days=10)).isoformat()
    gf = _eval_gf_batch(spreadsheet_id, {"Global_Daily": GF_GLOBAL, "India_Daily": GF_INDIA, "Sector_Daily": GF_SECTOR}, start_iso, end_iso, 25, 20)
    existing = {}
    for tab in ("Global_Daily", "India_Daily", "Sector_Daily", "Weekly_Summary"):
        grid = _run_gsheets(["readonly", "read", spreadsheet_id, f"'{tab}'!A2:A"], expect_json=True)
        existing[tab] = {str(r[0]).strip() for r in grid if r and str(r[0]).strip()} if isinstance(grid, list) else set()
    ops, cnt = compute_append_ops(start_iso, end_iso, gf, existing, now_utc)
    if ops:
        _batch_ops(spreadsheet_id, ops)
    print(f"APPENDED {cnt}")


def _handle_json_stage(args: argparse.Namespace) -> None:
    out_dir = Path(args.work_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    tab_tkrs = {"Global_Daily": GF_GLOBAL, "India_Daily": GF_INDIA, "Sector_Daily": GF_SECTOR}
    if args.cmd == "prepare-gf-ops":
        buf_start = (datetime.strptime(args.start, "%Y-%m-%d").date() - timedelta(days=5)).isoformat()
        w_ops, c_ops, slot_map, read_rngs = build_gf_plan(tab_tkrs, buf_start, args.end, args.start_col, args.max_rows)
        (out_dir / "gf_write.json").write_text(json.dumps(w_ops), encoding="utf-8")
        (out_dir / "gf_clear.json").write_text(json.dumps(c_ops), encoding="utf-8")
        (out_dir / "gf_meta.json").write_text(json.dumps({"slot_map": slot_map, "read_ranges": read_rngs}), encoding="utf-8")
        print(f"Wrote GF ops to {out_dir}")
        return

    meta = json.loads((out_dir / "gf_meta.json").read_text(encoding="utf-8-sig"))
    tab_grids = {t: json.loads((out_dir / f"gf_read_{t}.json").read_text(encoding="utf-8-sig")) for t in tab_tkrs}
    gf = _parse_gf_grids(tab_grids, [tuple(x) for x in meta["slot_map"]])
    now_utc = datetime.now(timezone.utc)
    if args.cmd == "build-backfill-ops":
        ops, cnt = compute_backfill_ops(args.start, args.end, gf, now_utc)
        (out_dir / "backfill_write.json").write_text(json.dumps(ops), encoding="utf-8")
        print(f"BACKFILL_READY {cnt}")
    elif args.cmd == "build-append-ops":
        existing = {}
        for tab in ("Global_Daily", "India_Daily", "Sector_Daily", "Weekly_Summary"):
            grid = json.loads((out_dir / f"ex_{tab}.json").read_text(encoding="utf-8-sig"))
            existing[tab] = {str(r[0]).strip() for r in grid if r and str(r[0]).strip()} if isinstance(grid, list) else set()
        ops, cnt = compute_append_ops(args.start, args.end, gf, existing, now_utc)
        (out_dir / "append_ops.json").write_text(json.dumps(ops), encoding="utf-8")
        print(f"APPEND_READY {cnt}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Market Intelligence 4-Tab Google Sheets Sync")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("init-and-backfill", "prepare-gf-ops", "build-backfill-ops", "build-append-ops"):
        p = sub.add_parser(name)
        p.add_argument("--title", default="Market Intelligence Database")
        p.add_argument("--start", default="2025-12-09")
        p.add_argument("--end", default="2026-12-09")
        p.add_argument("--spreadsheet-id", default=None)
        p.add_argument("--work-dir", default=".")
        p.add_argument("--start-col", type=int, default=0)
        p.add_argument("--max-rows", type=int, default=320)
    p_app = sub.add_parser("append-daily")
    p_app.add_argument("--spreadsheet-id", required=True)

    args = parser.parse_args()
    if args.cmd == "init-and-backfill":
        init_and_backfill(args.title, args.start, args.end, args.spreadsheet_id)
    elif args.cmd == "append-daily":
        append_daily(args.spreadsheet_id)
    else:
        _handle_json_stage(args)


if __name__ == "__main__":
    main()
