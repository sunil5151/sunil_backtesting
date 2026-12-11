"""Phase 3 ETL: Fetch 2Y NSE Bhavcopy, NSE PREV_CLOSE CA-adjust, validate, and stage Stock_Daily."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from datetime import datetime
import io
import json
from pathlib import Path
import statistics

import requests

from scripts.market_intel_sheets.core import clean_num
from scripts.market_intel_sheets.fetchers import NSE_HEADERS, fetch_yahoo_series
from scripts.market_intel_sheets.phase1_sector_ohlc import DEFAULT_CACHE_DIR, _http_get_with_retry

STOCK_DAILY_HEADERS = [
    "Date", "Symbol", "Sectors", "Series",
    "Raw_Open", "Raw_High", "Raw_Low", "Raw_Close",
    "Adj_Open", "Adj_High", "Adj_Low", "Adj_Close",
    "Raw_Volume", "Adj_Volume", "Turnover_Lacs",
    "Corp_Action_Factor", "Data_Source",
]


def _load_trading_dates(cache_dir: Path) -> list[str]:
    v_path = cache_dir / "verify" / "i_colA.json"
    src_path = v_path if v_path.exists() else cache_dir / "ex_India_Daily.json"
    raw = json.loads(src_path.read_text(encoding="utf-8-sig"))
    rows = raw.get("values", []) if isinstance(raw, dict) else (raw if isinstance(raw, list) else [])
    return sorted({str(r[0]).strip() for r in rows[1:] if r and str(r[0]).strip()})


def _fetch_missing_bhavcopy(dates_iso: list[str], cache_dir: Path) -> list[str]:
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
                if done % 50 == 0 or done == len(to_fetch):
                    print(f"[Bhavcopy] fetched {done}/{len(to_fetch)} missing dates", flush=True)

    missing = [d for d in dates_iso if not (bhav_dir / f"{d}.csv").exists()]
    if len(missing) > 2:
        raise RuntimeError(f"Too many missing Bhavcopy dates ({len(missing)}): {missing[:10]}")
    if missing:
        print(f"[Bhavcopy] warning missing dates: {missing}", flush=True)
    return missing


def _parse_bhav_day(
    d_iso: str, csv_text: str, lookup_map: dict[str, tuple[str, bool]],
) -> dict[str, dict[str, object]]:
    day_bars: dict[str, dict[str, object]] = {}
    for row in csv.DictReader(io.StringIO(csv_text)):
        norm = {str(k).strip(): str(v).strip() for k, v in row.items() if k}
        raw_sym = norm.get("SYMBOL", "")
        series = norm.get("SERIES", "").upper()
        if raw_sym not in lookup_map or series not in ("EQ", "BE"):
            continue
        canon_sym, is_legacy = lookup_map[raw_sym]
        if canon_sym in day_bars and day_bars[canon_sym]["series"] == "EQ" and series != "EQ":
            continue
        bar = {
            "date": d_iso,
            "symbol": canon_sym,
            "series": series,
            "prev_close": clean_num(norm.get("PREV_CLOSE"), 0.01, 1e6, decimals=2),
            "raw_open": clean_num(norm.get("OPEN_PRICE"), 0.01, 1e6, decimals=2),
            "raw_high": clean_num(norm.get("HIGH_PRICE"), 0.01, 1e6, decimals=2),
            "raw_low": clean_num(norm.get("LOW_PRICE"), 0.01, 1e6, decimals=2),
            "raw_close": clean_num(norm.get("CLOSE_PRICE"), 0.01, 1e6, decimals=2),
            "raw_volume": clean_num(norm.get("TTL_TRD_QNTY"), 0, 1e13, decimals=0),
            "turnover_lacs": clean_num(norm.get("TURNOVER_LACS"), 0, 1e11, decimals=2),
            "source": f"NSE_BHAVCOPY ({raw_sym})" if is_legacy else "NSE_BHAVCOPY",
        }
        day_bars[canon_sym] = bar
    return day_bars


def _fetch_and_cache_yahoo_stocks(unique_syms: list[str], cache_dir: Path) -> dict[str, dict[str, float]]:
    yf_path = cache_dir / "yf_stocks_5y.json"
    cached: dict[str, dict[str, float]] = json.loads(yf_path.read_text(encoding="utf-8")) if yf_path.exists() else {}
    missing = [s for s in unique_syms if s not in cached]
    if missing:
        done = 0
        with ThreadPoolExecutor(max_workers=8) as pool:
            futs = {pool.submit(fetch_yahoo_series, f"{sym}.NS", "5y"): sym for sym in missing}
            for fut in as_completed(futs):
                sym = futs[fut]
                done += 1
                try:
                    cached[sym] = fut.result()
                except Exception:
                    cached[sym] = {}
                if done % 50 == 0 or done == len(missing):
                    print(f"[Yahoo 5y] fetched {done}/{len(missing)} symbols", flush=True)
        yf_path.write_text(json.dumps(cached), encoding="utf-8")
    return cached


def _absorb_short_glitches(
    plateaus: list[tuple[int, int, float]], min_bars: int, max_diff: float, step_tol: float,
) -> list[tuple[int, int, float]]:
    merged = list(plateaus)
    while len(merged) > 1:
        changed = False
        for k, (s, e, med) in enumerate(merged):
            if (e - s) >= min_bars:
                continue
            cands = []
            for nb_i in (k - 1, k + 1):
                if 0 <= nb_i < len(merged):
                    ns, ne, nmed = merged[nb_i]
                    if abs(med - nmed) / max(nmed, 1e-9) < max_diff:
                        cands.append((ne - ns, nmed))
            if not cands:
                continue
            _, best_med = max(cands, key=lambda x: x[0])
            merged[k] = (s, e, best_med)
            coalesced: list[tuple[int, int, float]] = [merged[0]]
            for cs, ce, cm in merged[1:]:
                ps, pe, pm = coalesced[-1]
                if abs(cm - pm) / max(pm, 1e-9) <= step_tol:
                    coalesced[-1] = (ps, ce, pm if (pe - ps) >= (ce - cs) else cm)
                else:
                    coalesced.append((cs, ce, cm))
            merged = coalesced
            changed = True
            break
        if not changed:
            break
    return merged


def _plateau_factors_from_yahoo(
    ordered: list[dict[str, object]], yf_close_map: dict[str, float],
    ratio_snap: float = 0.005, step_tol: float = 0.015,
    min_plateau_bars: int = 10, max_glitch_diff: float = 0.10,
) -> list[float]:
    n = len(ordered)
    raw_ratios: list[float | None] = []
    for b in ordered:
        yc, rc = yf_close_map.get(str(b["date"])), b["raw_close"]
        if isinstance(yc, (int, float)) and isinstance(rc, (int, float)) and float(rc) > 0 and float(yc) > 0:
            r = float(yc) / float(rc)
            raw_ratios.append(1.0 if abs(r - 1.0) <= ratio_snap else r)
        else:
            raw_ratios.append(None)

    if not any(r is not None for r in raw_ratios):
        return [1.0] * n
    filled: list[float] = []
    last = next(r for r in raw_ratios if r is not None)
    for r in raw_ratios:
        if r is not None:
            last = r
        filled.append(last)

    plateaus: list[tuple[int, int, float]] = []
    seg_start = 0
    for i in range(1, n + 1):
        if i == n or abs(filled[i] - filled[i - 1]) / max(filled[i], 1e-9) > step_tol:
            med = float(statistics.median(filled[seg_start:i]))
            plateaus.append((seg_start, i, 1.0 if abs(med - 1.0) <= ratio_snap else med))
            seg_start = i

    plateaus = _absorb_short_glitches(plateaus, min_plateau_bars, max_glitch_diff, step_tol)
    latest = plateaus[-1][2] if plateaus[-1][2] > 0 else 1.0
    factors = [1.0] * n
    for s_idx, e_idx, val in plateaus:
        nv = val / latest
        nv = 1.0 if abs(nv - 1.0) <= ratio_snap else nv
        for j in range(s_idx, e_idx):
            factors[j] = nv
    return factors


def compute_corp_action_adjustments(
    bars: list[dict[str, object]], yf_close_map: dict[str, float],
    ratio_snap: float = 0.005, step_tol: float = 0.015, spos_gap_thresh: float = 0.25,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    """2-layer adjustment: (1) Yahoo split/bonus close ratio plateaus, (2) NSE SPOS demerger gap."""
    if not bars:
        return [], []
    out = [dict(b) for b in sorted(bars, key=lambda b: str(b["date"]))]
    n = len(out)
    sym = str(out[0]["symbol"])
    factors = _plateau_factors_from_yahoo(out, yf_close_map, ratio_snap, step_tol)
    ca_events: list[dict[str, object]] = []

    for i in range(1, n):
        if abs(factors[i] - factors[i - 1]) / max(factors[i], 1e-9) > 1e-4:
            ca_events.append({
                "source": "YAHOO_CLOSE_RATIO", "symbol": sym,
                "ex_date": str(out[i]["date"]), "prior_date": str(out[i - 1]["date"]),
                "step_factor": round(factors[i - 1] / factors[i], 6),
            })

    for i in range(n - 1, 0, -1):
        ro, rc_prev = out[i]["raw_open"], out[i - 1]["raw_close"]
        if not (isinstance(ro, (int, float)) and isinstance(rc_prev, (int, float))):
            continue
        adj_open_i = float(ro) * factors[i]
        adj_close_prev = float(rc_prev) * factors[i - 1]
        if adj_close_prev > 0 and abs(adj_open_i / adj_close_prev - 1.0) > spos_gap_thresh:
            spos_step = adj_open_i / adj_close_prev
            for j in range(i):
                factors[j] *= spos_step
            ca_events.append({
                "source": "NSE_SPOS_DEMERGER", "symbol": sym,
                "ex_date": str(out[i]["date"]), "prior_date": str(out[i - 1]["date"]),
                "prior_close": round(adj_close_prev, 2), "spos_open": round(adj_open_i, 2),
                "step_factor": round(spos_step, 6),
            })

    for i, b in enumerate(out):
        f = factors[i]
        ro, rh, rl, rc, rv = b["raw_open"], b["raw_high"], b["raw_low"], b["raw_close"], b["raw_volume"]
        if any(not isinstance(x, (int, float)) for x in (ro, rh, rl, rc, rv)):
            b["adj_open"], b["adj_high"], b["adj_low"], b["adj_close"] = "NA", "NA", "NA", "NA"
            b["adj_volume"], b["corp_action_factor"] = "NA", round(f, 6)
        else:
            b["adj_open"], b["adj_high"] = round(float(ro) * f, 2), round(float(rh) * f, 2)
            b["adj_low"], b["adj_close"] = round(float(rl) * f, 2), round(float(rc) * f, 2)
            b["adj_volume"] = int(round(float(rv) / f)) if f > 0 else "NA"
            b["corp_action_factor"] = round(f, 6)
    return out, ca_events


def _top_overnight_gaps(adj_by_sym: dict[str, list[dict[str, object]]], top_n: int = 10) -> list[dict[str, object]]:
    gaps: list[dict[str, object]] = []
    for sym, bars in adj_by_sym.items():
        for i in range(1, len(bars)):
            ao, ac_prev = bars[i]["adj_open"], bars[i - 1]["adj_close"]
            if isinstance(ao, (int, float)) and isinstance(ac_prev, (int, float)) and float(ac_prev) > 0:
                pct = (float(ao) / float(ac_prev) - 1.0) * 100.0
                gaps.append({"symbol": sym, "date": bars[i]["date"], "gap_pct": round(pct, 2)})
    gaps.sort(key=lambda g: abs(float(g["gap_pct"])), reverse=True)
    return gaps[:top_n]


def validate_stock_rows(rows: list[list[object]]) -> dict[str, int]:
    """Validate OHLCV integrity across all staged Stock_Daily rows before upload."""
    stats = {"missing_ohlc": 0, "non_pos_price": 0, "h_lt_l": 0, "outside_lh": 0, "neg_vol_turn": 0, "dups": 0}
    seen: set[tuple[str, str]] = set()
    outside_samples: list[str] = []
    for r in rows:
        d, sym = str(r[0]), str(r[1])
        if (d, sym) in seen:
            stats["dups"] += 1
        seen.add((d, sym))
        raw_ohlc, adj_ohlc = r[4:8], r[8:12]
        if any(not isinstance(x, (int, float)) for x in (*raw_ohlc, *adj_ohlc)):
            stats["missing_ohlc"] += 1
            continue
        ro, rh, rl, rc = [float(x) for x in raw_ohlc]
        ao, ah, al, ac = [float(x) for x in adj_ohlc]
        if min(ro, rh, rl, rc, ao, ah, al, ac) <= 0:
            stats["non_pos_price"] += 1
        if rh < rl or ah < al:
            stats["h_lt_l"] += 1
        if not (rl <= ro <= rh and rl <= rc <= rh and al <= ao <= ah and al <= ac <= ah):
            stats["outside_lh"] += 1
            if len(outside_samples) < 5:
                outside_samples.append(f"{d}:{sym}(R={ro},{rh},{rl},{rc})")
        rv, av, turn = r[12], r[13], r[14]
        if any(not isinstance(x, (int, float)) or float(x) < 0 for x in (rv, av, turn)):
            stats["neg_vol_turn"] += 1
    if outside_samples:
        print(f"[Stock_Daily] outside [L,H] samples: {outside_samples}", flush=True)
    if any(stats[k] > 0 for k in ("missing_ohlc", "non_pos_price", "h_lt_l", "neg_vol_turn", "dups")):
        raise RuntimeError(f"Stock_Daily validation failed: {stats}")
    return stats


def _write_csv_and_ops(
    cache_dir: Path, rows: list[list[object]], sheets_list: list[dict[str, object]],
) -> int:
    csv_path = cache_dir / "stock_daily_validated.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(STOCK_DAILY_HEADERS)
        w.writerows(rows)

    ops_dir = cache_dir / "ops_phase3"
    ops_dir.mkdir(parents=True, exist_ok=True)
    row_cap = len(rows) + 500
    id_map = {str(s["title"]): int(s["id"]) for s in sheets_list}
    if "Stock_Daily" not in id_map:
        raw_req = [{"addSheet": {"properties": {"title": "Stock_Daily", "gridProperties": {"rowCount": row_cap, "columnCount": len(STOCK_DAILY_HEADERS)}}}}]
    else:
        raw_req = [{"updateSheetProperties": {
            "properties": {"sheetId": id_map["Stock_Daily"], "gridProperties": {"rowCount": row_cap, "columnCount": len(STOCK_DAILY_HEADERS)}},
            "fields": "gridProperties(rowCount,columnCount)",
        }}]
    (ops_dir / "ops_sheet_stock.json").write_text(json.dumps({"requests": raw_req}), encoding="utf-8")
    (ops_dir / "ops_stock_hdr.json").write_text(json.dumps([
        {"op": "clear", "range": f"'Stock_Daily'!A1:Q{row_cap}"},
        {"op": "write", "range": "'Stock_Daily'!A1", "data": [STOCK_DAILY_HEADERS], "value_input": "RAW"},
    ]), encoding="utf-8")

    manifest: list[dict[str, object]] = []
    chunk_size = 2500
    for idx in range(0, len(rows), chunk_size):
        chunk = rows[idx : idx + chunk_size]
        fname = f"ops_stock_chunk_{idx // chunk_size + 1:02d}.json"
        start_row = 2 + idx
        (ops_dir / fname).write_text(json.dumps([{
            "op": "write", "range": f"'Stock_Daily'!A{start_row}", "data": chunk, "value_input": "RAW",
        }]), encoding="utf-8")
        manifest.append({"file": fname, "start_row": start_row, "count": len(chunk)})
    (ops_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return len(manifest)


def run_phase3(cache_dir: Path = DEFAULT_CACHE_DIR) -> None:
    comp = json.loads((cache_dir / "sector_composition.json").read_text(encoding="utf-8"))
    unique_syms: list[str] = comp["unique_symbols"]
    legacy_map: dict[str, str] = comp["legacy_symbol_map"]
    sym_to_sectors: dict[str, list[str]] = comp["symbol_to_sectors"]
    dates_iso = _load_trading_dates(cache_dir)
    missing_dates = _fetch_missing_bhavcopy(dates_iso, cache_dir)

    lookup_map: dict[str, tuple[str, bool]] = {s: (s, False) for s in unique_syms}
    for canon, leg in legacy_map.items():
        lookup_map[leg] = (canon, True)

    bars_by_sym: dict[str, list[dict[str, object]]] = {s: [] for s in unique_syms}
    bhav_dir = cache_dir / "bhav_cache"
    for d_iso in dates_iso:
        p = bhav_dir / f"{d_iso}.csv"
        if not p.exists():
            continue
        day_bars = _parse_bhav_day(d_iso, p.read_text(encoding="utf-8"), lookup_map)
        for sym, bar in day_bars.items():
            bars_by_sym[sym].append(bar)

    yf_stocks = _fetch_and_cache_yahoo_stocks(unique_syms, cache_dir)
    adj_by_sym: dict[str, list[dict[str, object]]] = {}
    all_ca_events: list[dict[str, object]] = []
    flat_rows: list[list[object]] = []
    for sym in unique_syms:
        adj_bars, ca = compute_corp_action_adjustments(bars_by_sym[sym], yf_stocks.get(sym, {}))
        adj_by_sym[sym] = adj_bars
        all_ca_events.extend(ca)
        sec_str = "|".join(sym_to_sectors[sym])
        for b in adj_bars:
            flat_rows.append([
                b["date"], sym, sec_str, b["series"],
                b["raw_open"], b["raw_high"], b["raw_low"], b["raw_close"],
                b["adj_open"], b["adj_high"], b["adj_low"], b["adj_close"],
                b["raw_volume"], b["adj_volume"], b["turnover_lacs"],
                b["corp_action_factor"], b["source"],
            ])

    flat_rows.sort(key=lambda r: (str(r[0]), str(r[1])))
    val_stats = validate_stock_rows(flat_rows)
    ca_syms = {str(e["symbol"]) for e in all_ca_events}
    top_gaps = _top_overnight_gaps(adj_by_sym)
    (cache_dir / "phase3_ca_report.json").write_text(
        json.dumps({"ca_events": all_ca_events, "top_overnight_gaps": top_gaps}, indent=2), encoding="utf-8"
    )
    print(f"[CA_EVENTS] ({len(all_ca_events)}): {all_ca_events}", flush=True)

    low_bar_syms = {s: len(adj_by_sym[s]) for s in unique_syms if len(adj_by_sym[s]) < 490}
    sheets_list = json.loads((cache_dir / "sheets_list.json").read_text(encoding="utf-8-sig"))
    num_chunks = _write_csv_and_ops(cache_dir, flat_rows, sheets_list)
    summary = {
        "total_rows": len(flat_rows), "unique_symbols": len(unique_syms),
        "trading_dates": len(dates_iso), "missing_bhav_dates": missing_dates,
        "date_range": [str(flat_rows[0][0]), str(flat_rows[-1][0])],
        "ca_events_count": len(all_ca_events), "ca_symbols": sorted(ca_syms),
        "low_bar_symbols": low_bar_syms, "validation_stats": val_stats,
        "max_remaining_gap_pct": top_gaps[0] if top_gaps else None, "chunks": num_chunks,
    }
    (cache_dir / "phase3_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[PHASE3_READY] {json.dumps(summary)}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 3: Stock_Daily 2Y Fetch, CA-Adjust & Stage Ops")
    parser.add_argument("--cache-dir", default=str(DEFAULT_CACHE_DIR))
    args = parser.parse_args()
    run_phase3(Path(args.cache_dir))


if __name__ == "__main__":
    main()
