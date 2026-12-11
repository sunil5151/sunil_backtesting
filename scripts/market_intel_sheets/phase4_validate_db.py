"""Phase 4 Validation Gate: Full 7-tab audit, OHLCV integrity, live parity, and coverage report."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from scripts.market_intel_sheets.core import SECTOR_KEYS
from scripts.market_intel_sheets.phase1_sector_ohlc import DEFAULT_CACHE_DIR

CA_SPOTLIGHT = {
    "BAJFINANCE": "2025-06-16",
    "ADANIPOWER": "2025-09-22",
    "ASHOKLEY": "2025-07-16",
    "SIEMENS": "2025-04-07",
    "TMPV": "2025-10-14",
    "VEDL": "2026-04-30",
}


def _load_sheet_json(path: Path) -> list[list[object]]:
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    return raw["values"] if isinstance(raw, dict) and "values" in raw else list(raw)


def _check_date_tab(rows: list[list[object]]) -> dict[str, object]:
    dates = [str(r[0]).strip() for r in rows[1:] if r and str(r[0]).strip()]
    dups = len(dates) - len(set(dates))
    asc = all(dates[i] < dates[i + 1] for i in range(len(dates) - 1))
    return {"rows": len(dates), "min": dates[0], "max": dates[-1], "ascending": asc, "dups": dups, "dates": dates}


def validate_ohlcv_and_mapping(
    ohlc_rows: list[list[object]],
    stock_rows: list[list[object]],
    comp_map: dict[str, str],
) -> dict[str, object]:
    """Pure validator for Sector_OHLC (11 cols), Stock_Daily (17 cols), and sector mappings."""
    s_ohlc = {"missing": 0, "non_pos": 0, "h_lt_l": 0, "outside_lh": 0, "neg_act": 0, "dups": 0}
    seen_o: set[tuple[str, str]] = set()
    for r in ohlc_rows:
        key = (str(r[0]), str(r[1]))
        s_ohlc["dups"] += int(key in seen_o)
        seen_o.add(key)
        try:
            vals = [float(x) for x in r[3:7]]
        except (TypeError, ValueError):
            s_ohlc["missing"] += 1
            continue
        if min(vals) <= 0:
            s_ohlc["non_pos"] += 1
        if vals[1] < vals[2]:
            s_ohlc["h_lt_l"] += 1
        if not (vals[2] <= vals[0] <= vals[1] and vals[2] <= vals[3] <= vals[1]):
            s_ohlc["outside_lh"] += 1
        for act in r[7:9]:
            if str(act) not in ("NA", "") and float(act) < 0:
                s_ohlc["neg_act"] += 1

    s_stk = {"missing": 0, "non_pos": 0, "h_lt_l": 0, "outside_lh": 0, "neg_act": 0, "dups": 0, "zero_vol": 0, "sec_mismatch": 0}
    seen_k: set[tuple[str, str]] = set()
    stock_syms: set[str] = set()
    for r in stock_rows:
        d, sym, secs = str(r[0]), str(r[1]), str(r[2])
        stock_syms.add(sym)
        s_stk["dups"] += int((d, sym) in seen_k)
        seen_k.add((d, sym))
        if comp_map.get(sym) != secs:
            s_stk["sec_mismatch"] += 1
        try:
            raw_v = [float(x) for x in r[4:8]]
            adj_v = [float(x) for x in r[8:12]]
            rv, av, turn = float(r[12]), float(r[13]), float(r[14])
        except (TypeError, ValueError):
            s_stk["missing"] += 1
            continue
        if min(*raw_v, *adj_v) <= 0:
            s_stk["non_pos"] += 1
        if raw_v[1] < raw_v[2] or adj_v[1] < adj_v[2]:
            s_stk["h_lt_l"] += 1
        if not (raw_v[2] <= raw_v[0] <= raw_v[1] and raw_v[2] <= raw_v[3] <= raw_v[1]):
            s_stk["outside_lh"] += 1
        if not (adj_v[2] <= adj_v[0] <= adj_v[1] and adj_v[2] <= adj_v[3] <= adj_v[1]):
            s_stk["outside_lh"] += 1
        if min(rv, av, turn) < 0:
            s_stk["neg_act"] += 1
        if rv == 0:
            s_stk["zero_vol"] += 1

    unmapped = sorted(stock_syms ^ set(comp_map.keys()))
    return {"sector_ohlc": s_ohlc, "stock_daily": s_stk, "symbol_set_diff": unmapped}


def _cells_equal(a: object, b: object) -> bool:
    sa, sb = str(a).strip(), str(b).strip()
    if sa == sb:
        return True
    try:
        return abs(float(sa) - float(sb)) <= 1e-6
    except ValueError:
        return False


def _check_slice_parity(v_dir: Path, stock_rows: list[list[str]]) -> dict[str, int]:
    slices = [
        ("slice_1.json", 0, True),
        ("slice_2.json", 22998, False),
        ("slice_3.json", 43998, False),
        ("slice_4.json", 64998, False),
        ("slice_5.json", 87560, False),
    ]
    checked_rows, mismatches = 0, 0
    for fname, start_idx, has_header in slices:
        grid = _load_sheet_json(v_dir / fname)
        data = grid[1:] if has_header else grid
        for offset, live_row in enumerate(data):
            exp_row = stock_rows[start_idx + offset]
            checked_rows += 1
            if len(live_row) != len(exp_row) or not all(_cells_equal(a, b) for a, b in zip(live_row, exp_row)):
                mismatches += 1
    return {"checked_rows": checked_rows, "mismatches": mismatches}


def _check_close_parity(
    india_rows: list[list[object]], sector_rows: list[list[object]], ohlc_rows: list[list[object]],
) -> dict[str, object]:
    n50_map = {str(r[0]): float(r[1]) for r in india_rows[1:]}
    sec_hdrs = [str(h).replace("_Close", "") for h in sector_rows[0][1:12]]
    sec_map: dict[tuple[str, str], float] = {}
    for r in sector_rows[1:]:
        d = str(r[0])
        for i, sk in enumerate(sec_hdrs):
            sec_map[(d, sk)] = float(r[1 + i])

    gt_half_pct, max_diff_pct, compared = 0, 0.0, 0
    max_item = ""
    for r in ohlc_rows:
        d, sk, ohlc_c = str(r[0]), str(r[1]), float(r[6])
        ref = n50_map.get(d) if sk == "NIFTY50" else sec_map.get((d, sk))
        if ref and ref > 0:
            compared += 1
            diff_pct = abs(ohlc_c - ref) / ref * 100.0
            if diff_pct > max_diff_pct:
                max_diff_pct = diff_pct
                max_item = f"{d}:{sk}({ohlc_c} vs {ref})"
            if diff_pct > 0.5:
                gt_half_pct += 1
    return {"compared": compared, "gt_0_5pct": gt_half_pct, "max_diff_pct": round(max_diff_pct, 4), "max_item": max_item}


def _build_coverage_and_ca(
    stock_rows: list[list[str]], comp_rows: list[list[object]], ca_report: dict[str, object],
) -> dict[str, object]:
    by_sym: dict[str, list[list[str]]] = {}
    for r in stock_rows:
        by_sym.setdefault(r[1], []).append(r)

    note_map = {str(r[2]): str(r[8]) for r in comp_rows[1:]}
    sec_members: dict[str, list[str]] = {k: [] for k, _, _ in SECTOR_KEYS}
    for r in comp_rows[1:]:
        sec_members[str(r[0])].append(str(r[2]))

    sector_cov: dict[str, dict[str, object]] = {}
    for sec_key, syms in sec_members.items():
        counts = [len(by_sym.get(s, [])) for s in syms]
        sector_cov[sec_key] = {
            "constituents": len(syms),
            "stock_days": sum(counts),
            "min_bars": min(counts),
            "avg_bars": round(sum(counts) / len(counts), 1),
            "max_bars": max(counts),
        }

    under_496 = {
        s: {"bars": len(bars), "first": bars[0][0], "last": bars[-1][0], "note": note_map.get(s, "")}
        for s, bars in sorted(by_sym.items()) if len(bars) < 496
    }

    max_gap = {"symbol": "", "date": "", "gap_pct": 0.0}
    for sym, bars in by_sym.items():
        for i in range(1, len(bars)):
            ao, ac_p = float(bars[i][8]), float(bars[i - 1][11])
            pct = (ao / ac_p - 1.0) * 100.0
            if abs(pct) > abs(float(max_gap["gap_pct"])):
                max_gap = {"symbol": sym, "date": bars[i][0], "gap_pct": round(pct, 2)}

    spotlight: dict[str, list[dict[str, object]]] = {}
    for sym, ex_d in CA_SPOTLIGHT.items():
        bars = by_sym.get(sym, [])
        idx = next((i for i, b in enumerate(bars) if b[0] == ex_d), None)
        if idx is not None:
            sl = bars[max(0, idx - 1) : min(len(bars), idx + 2)]
            spotlight[sym] = [{"d": b[0], "raw_c": float(b[7]), "adj_c": float(b[11]), "factor": float(b[15])} for b in sl]

    return {
        "sector_coverage": sector_cov,
        "under_496_symbols": under_496,
        "ca_events_count": len(ca_report.get("ca_events", [])),
        "max_adj_overnight_gap": max_gap,
        "ca_spotlight": spotlight,
    }


def run_phase4(cache_dir: Path = DEFAULT_CACHE_DIR) -> dict[str, object]:
    v_dir = cache_dir / "verify_p4"
    g_raw, i_raw = _load_sheet_json(v_dir / "global_daily.json"), _load_sheet_json(v_dir / "india_daily.json")
    s_raw, w_raw = _load_sheet_json(v_dir / "sector_daily.json"), _load_sheet_json(v_dir / "weekly_summary.json")
    comp_raw, ohlc_raw = _load_sheet_json(v_dir / "sector_comp.json"), _load_sheet_json(v_dir / "sector_ohlc.json")
    colA_raw = _load_sheet_json(v_dir / "stock_colA.json")

    with (cache_dir / "stock_daily_validated.csv").open("r", encoding="utf-8") as f:
        stock_rows = list(csv.reader(f))[1:]

    g_chk, i_chk, s_chk = _check_date_tab(g_raw), _check_date_tab(i_raw), _check_date_tab(s_raw)
    w_errs = sum(1 for r in w_raw[1:] for c in r if str(c).startswith("#"))
    comp_map = {str(r[2]): str(r[7]) for r in comp_raw[1:]}
    ohlc_data = ohlc_raw[1:]
    core = validate_ohlcv_and_mapping(ohlc_data, stock_rows, comp_map)
    parity = _check_slice_parity(v_dir, stock_rows)
    close_parity = _check_close_parity(i_raw, s_raw, ohlc_data)

    ohlc_dates = sorted({str(r[0]) for r in ohlc_data})
    stk_dates = sorted({str(r[0]) for r in stock_rows})
    cal_equal = i_chk["dates"] == s_chk["dates"] == ohlc_dates == stk_dates
    live_stk_count = len(colA_raw) - 1

    ca_report = json.loads((cache_dir / "phase3_ca_report.json").read_text(encoding="utf-8"))
    cov_ca = _build_coverage_and_ca(stock_rows, comp_raw, ca_report)
    non_ca_under = {
        s: info for s, info in cov_ca["under_496_symbols"].items()
        if info["note"] not in ("IPO_MID_WINDOW", "DEMERGER_NEW_LISTING")
    }

    hard_ok = (
        g_chk["dups"] == 0 and i_chk["dups"] == 0 and s_chk["dups"] == 0
        and g_chk["ascending"] and i_chk["ascending"] and s_chk["ascending"]
        and w_errs == 0 and cal_equal and live_stk_count == len(stock_rows)
        and parity["mismatches"] == 0 and close_parity["gt_0_5pct"] == 0
        and core["symbol_set_diff"] == [] and len(non_ca_under) == 0
        and all(core["sector_ohlc"][k] == 0 for k in ("missing", "non_pos", "h_lt_l", "outside_lh", "neg_act", "dups"))
        and all(core["stock_daily"][k] == 0 for k in ("missing", "non_pos", "h_lt_l", "outside_lh", "neg_act", "dups", "sec_mismatch"))
    )

    report = {
        "gate_status": "PASS" if hard_ok else "FAIL",
        "tabs": {
            "Global_Daily": {k: v for k, v in g_chk.items() if k != "dates"},
            "India_Daily": {k: v for k, v in i_chk.items() if k != "dates"},
            "Sector_Daily": {k: v for k, v in s_chk.items() if k != "dates"},
            "Weekly_Summary": {"rows": len(w_raw) - 1, "min": w_raw[1][0], "max": w_raw[-1][0], "formula_errors": w_errs},
            "Sector_OHLC": {"rows": len(ohlc_data), "unique_dates": len(ohlc_dates)},
            "Sector_Composition": {"rows": len(comp_raw) - 1, "unique_symbols": len(comp_map)},
            "Stock_Daily": {"live_rows": live_stk_count, "csv_rows": len(stock_rows), "unique_dates": len(stk_dates)},
        },
        "calendar_aligned_496": cal_equal,
        "ohlcv_and_mapping": core,
        "live_slice_parity": parity,
        "sector_ohlc_vs_daily_parity": close_parity,
        "unexpected_short_symbols": non_ca_under,
        **cov_ca,
    }
    (cache_dir / "phase4_validation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[PHASE4_{report['gate_status']}] live_stock={live_stk_count} ohlc={len(ohlc_data)} w_errs={w_errs} slice_mismatches={parity['mismatches']} close_gt0.5={close_parity['gt_0_5pct']} max_gap={cov_ca['max_adj_overnight_gap']}")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 4: Full 7-Tab Validation Gate")
    parser.add_argument("--cache-dir", default=str(DEFAULT_CACHE_DIR))
    run_phase4(Path(parser.parse_args().cache_dir))


if __name__ == "__main__":
    main()
