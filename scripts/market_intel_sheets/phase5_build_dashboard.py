"""Phase 5 Dashboard Builder: 2Y Sector Risk, ATR, Drawdown, Turnover & RVOL Analytics."""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
import statistics

from scripts.market_intel_sheets.core import SECTOR_KEYS
from scripts.market_intel_sheets.dashboard_template import DASHBOARD_HTML
from scripts.market_intel_sheets.phase1_sector_ohlc import DEFAULT_CACHE_DIR

OUT_HTML_DEFAULT = Path(__file__).resolve().parent / "sector_study_dashboard.html"
SECTORS = [k for k, _, _ in SECTOR_KEYS]


def compute_atr14(highs: list[float], lows: list[float], closes: list[float]) -> list[float | None]:
    """Compute Wilder ATR(14) from aligned High, Low, Close series."""
    n = len(closes)
    if n == 0:
        return []
    tr = [highs[0] - lows[0]]
    for i in range(1, n):
        tr.append(max(highs[i] - lows[i], abs(highs[i] - closes[i - 1]), abs(lows[i] - closes[i - 1])))
    atr: list[float | None] = [None] * n
    if n < 14:
        return atr
    cur = sum(tr[:14]) / 14.0
    atr[13] = round(cur, 4)
    for i in range(14, n):
        cur = (cur * 13.0 + tr[i]) / 14.0
        atr[i] = round(cur, 4)
    return atr


def _ann_vol(rets: list[float]) -> float:
    return round(statistics.stdev(rets) * math.sqrt(252.0) * 100.0, 2) if len(rets) >= 2 else 0.0


def _drawdown_stats(dates: list[str], closes: list[float]) -> tuple[list[float], float, str, float]:
    peak = closes[0]
    dd_series: list[float] = []
    max_dd, max_dd_date = 0.0, dates[0]
    for d, c in zip(dates, closes):
        if c > peak:
            peak = c
        dd = (c / peak - 1.0) * 100.0 if peak > 0 else 0.0
        dd_series.append(round(dd, 2))
        if dd < max_dd:
            max_dd, max_dd_date = dd, d
    return dd_series, round(max_dd, 2), max_dd_date, round(dd_series[-1], 2)


def compute_sector_risk_metrics(
    dates: list[str], highs: list[float], lows: list[float], closes: list[float],
) -> tuple[dict[str, dict[str, object]], dict[str, list[float | None]]]:
    """Compute 2Y/1Y Volatility, Max Drawdown, and Wilder ATR(14) metrics + full series."""
    n = len(closes)
    rets = [closes[i] / closes[i - 1] - 1.0 for i in range(1, n)]
    hv20_series: list[float | None] = [None] * n
    for i in range(20, n):
        hv20_series[i] = _ann_vol(rets[i - 20 : i])

    atr_raw = compute_atr14(highs, lows, closes)
    atr_pct_series = [
        round(a / c * 100.0, 2) if (a is not None and c > 0) else None
        for a, c in zip(atr_raw, closes)
    ]
    valid_atrp = [x for x in atr_pct_series if x is not None]
    med_atrp_2y = statistics.median(valid_atrp) if valid_atrp else 1.0
    cur_atr14 = round(float(atr_raw[-1]), 2) if atr_raw[-1] is not None else 0.0
    cur_atrp = float(atr_pct_series[-1]) if atr_pct_series[-1] is not None else 0.0
    atr_ratio = round(cur_atrp / med_atrp_2y, 2) if med_atrp_2y > 0 else 1.0

    dd_2y, mdd_2y, mdd_dt_2y, cdd_2y = _drawdown_stats(dates, closes)
    win_summaries: dict[str, dict[str, object]] = {}
    for w_key, start_idx in (("2y", 0), ("1y", max(0, n - 252))):
        w_dates, w_closes = dates[start_idx:], closes[start_idx:]
        w_rets = [w_closes[i] / w_closes[i - 1] - 1.0 for i in range(1, len(w_closes))]
        ret_pct = round((w_closes[-1] / w_closes[0] - 1.0) * 100.0, 2)
        ann_v = _ann_vol(w_rets)
        _, mdd, mdd_dt, cdd = _drawdown_stats(w_dates, w_closes)
        win_summaries[w_key] = {
            "ret_pct": ret_pct,
            "ann_vol": ann_v,
            "vol_20d": hv20_series[-1] or 0.0,
            "max_dd_pct": mdd,
            "max_dd_date": mdd_dt,
            "cur_dd_pct": cdd,
            "atr14": cur_atr14,
            "atr_pct": round(cur_atrp, 2),
            "atr_ratio": atr_ratio,
            "ret_vol": round(ret_pct / ann_v, 2) if ann_v > 0 else 0.0,
        }
    series = {"dd_series": dd_2y, "hv20_series": hv20_series, "atr_pct_series": atr_pct_series}
    return win_summaries, series


def _cycle_stats(dates: list[str], series: list[float], rets: list[float], window: int = 20) -> dict[str, object]:
    n = len(series)
    above_d, below_d, prev_state, cur_streak = 0, 0, None, 0
    up_streaks, down_streaks = [], []
    for i in range(window - 1, n):
        sma_v = sum(series[i - window + 1 : i + 1]) / window
        state = series[i] >= sma_v
        above_d += int(state)
        below_d += int(not state)
        if prev_state is None:
            cur_streak = 1
        elif state == prev_state:
            cur_streak += 1
        else:
            (up_streaks if prev_state else down_streaks).append(cur_streak)
            cur_streak = 1
        prev_state = state
    if prev_state is not None:
        (up_streaks if prev_state else down_streaks).append(cur_streak)

    hi, lo = max(series), min(series)
    pct_pos = (series[-1] - lo) / (hi - lo) * 100.0 if hi > lo else 50.0
    return {
        "total_ret_pct": round(series[-1] - 100.0, 2),
        "high_date": dates[series.index(hi)],
        "low_date": dates[series.index(lo)],
        "pct_in_range": round(pct_pos, 1),
        "sma20_above_days": above_d,
        "sma20_below_days": below_d,
        "avg_up_streak": round(sum(up_streaks) / len(up_streaks), 1) if up_streaks else 0.0,
        "avg_down_streak": round(sum(down_streaks) / len(down_streaks), 1) if down_streaks else 0.0,
        "max_up_streak": max(up_streaks) if up_streaks else 0,
        "max_down_streak": max(down_streaks) if down_streaks else 0,
        "cur_regime": "UP" if prev_state else "DOWN",
    }


def _pearson(x: list[float], y: list[float]) -> float:
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return round(sum((a - mx) * (b - my) for a, b in zip(x, y)) / den, 3) if den > 0 else 0.0


def compute_cycle_and_corr(
    dates: list[str], sector_closes: dict[str, list[float]], nifty_closes: list[float],
) -> dict[str, object]:
    """Compute Base-100 RS/Abs curves, 20D-SMA cycle durations, and correlation matrices for 2Y & 1Y."""
    n = len(dates)
    windows: dict[str, object] = {}
    for w_key, start_idx in (("2y", 0), ("1y", max(0, n - 252))):
        wd = dates[start_idx:]
        wn = nifty_closes[start_idx:]
        n_b100 = [round(v / wn[0] * 100.0, 2) for v in wn]
        n_ret = [wn[i] / wn[i - 1] - 1.0 for i in range(1, len(wn))]
        abs_b100, rs_b100, abs_stats, rs_stats = {}, {}, {}, {}
        sec_ret, exc_ret = {}, {}
        for s in SECTORS:
            ws = sector_closes[s][start_idx:]
            ab = [round(v / ws[0] * 100.0, 2) for v in ws]
            r0 = ws[0] / wn[0]
            rb = [round((ws[i] / wn[i]) / r0 * 100.0, 2) for i in range(len(wd))]
            sr = [ws[i] / ws[i - 1] - 1.0 for i in range(1, len(ws))]
            er = [sr[i] - n_ret[i] for i in range(len(n_ret))]
            abs_b100[s], rs_b100[s] = ab, rb
            abs_stats[s] = _cycle_stats(wd, ab, sr)
            rs_stats[s] = _cycle_stats(wd, rb, er)
            sec_ret[s], exc_ret[s] = sr, er
        all_names = ["Nifty50", *SECTORS]
        raw_map = {"Nifty50": n_ret, **sec_ret}
        windows[w_key] = {
            "nifty_b100": n_b100, "abs_b100": abs_b100, "rs_b100": rs_b100,
            "abs_stats": abs_stats, "rs_stats": rs_stats,
            "exc_corr": {a: {b: _pearson(exc_ret[a], exc_ret[b]) for b in SECTORS} for a in SECTORS},
            "raw_corr": {a: {b: _pearson(raw_map[a], raw_map[b]) for b in all_names} for a in all_names},
        }
    return windows


def compute_sector_activity_and_stocks(
    dates: list[str],
    stock_csv_path: Path,
    comp_rows: list[list[object]],
    idx_turn_by_sec: dict[str, list[float | None]],
) -> tuple[dict[str, dict[str, object]], dict[str, dict[str, list[float]]], list[dict[str, object]]]:
    """Aggregate Traded Value (Turnover Cr) and Turnover-Wtd/Median RVOL across 178 CA-adjusted stocks."""
    by_sym: dict[str, list[tuple[str, float, float, float, float, float, float, float]]] = {}
    sym_sectors: dict[str, str] = {}
    with stock_csv_path.open("r", encoding="utf-8") as f:
        for row in csv.reader(f):
            if not row or row[0] == "Date":
                continue
            sym = row[1]
            sym_sectors[sym] = row[2]
            by_sym.setdefault(sym, []).append((
                row[0], float(row[9]), float(row[10]), float(row[11]),
                float(row[13]), float(row[14]) / 100.0, float(row[15]), float(row[8]),
            ))

    date_idx = {d: i for i, d in enumerate(dates)}
    sec_members: dict[str, list[str]] = {k: [] for k in SECTORS}
    for r in comp_rows[1:]:
        sec_members[str(r[0])].append(str(r[2]))

    latest_date = dates[-1]
    stock_snapshots: list[dict[str, object]] = []
    stock_latest_by_sym: dict[str, dict[str, object]] = {}
    sec_daily_turn: dict[str, list[float]] = {k: [0.0] * len(dates) for k in SECTORS}

    for sym, bars in sorted(by_sym.items()):
        bars.sort(key=lambda x: x[0])
        b_dates = [b[0] for b in bars]
        highs, lows, closes = [b[1] for b in bars], [b[2] for b in bars], [b[3] for b in bars]
        vols, turns_cr, factors = [b[4] for b in bars], [b[5] for b in bars], [b[6] for b in bars]
        secs = sym_sectors[sym].split("|")
        for dt, t_cr in zip(b_dates, turns_cr):
            di = date_idx.get(dt)
            if di is not None:
                for sk in secs:
                    sec_daily_turn[sk][di] += t_cr

        nb = len(bars)
        avg_v20 = statistics.mean(vols[-21:-1]) if nb >= 21 else (statistics.mean(vols[:-1]) if nb >= 2 else vols[-1])
        rvol_20d = round(vols[-1] / avg_v20, 2) if avg_v20 > 0 else None
        avg_t20 = round(statistics.mean(turns_cr[-21:-1]), 2) if nb >= 21 else round(statistics.mean(turns_cr), 2)
        atr_s = compute_atr14(highs, lows, closes)
        atrp = round(float(atr_s[-1]) / closes[-1] * 100.0, 2) if atr_s[-1] is not None and closes[-1] > 0 else 0.0
        w_start = max(0, nb - 252)
        w_rets = [closes[i] / closes[i - 1] - 1.0 for i in range(w_start + 1, nb)]
        _, mdd_1y, _, _ = _drawdown_stats(b_dates[w_start:], closes[w_start:])

        snap = {
            "symbol": sym, "sectors": sym_sectors[sym], "bars": nb,
            "adj_close": round(closes[-1], 2),
            "ret_1d_pct": round((closes[-1] / closes[-2] - 1.0) * 100.0, 2) if nb >= 2 else 0.0,
            "ret_20d_pct": round((closes[-1] / closes[-21] - 1.0) * 100.0, 2) if nb >= 21 else None,
            "ret_1y_pct": round((closes[-1] / closes[-252] - 1.0) * 100.0, 2) if nb >= 252 else None,
            "ret_2y_pct": round((closes[-1] / closes[0] - 1.0) * 100.0, 2) if nb >= len(dates) else None,
            "ann_vol_1y": _ann_vol(w_rets), "max_dd_1y": mdd_1y, "atr14_pct": atrp,
            "adj_vol_latest": int(vols[-1]), "avg_vol_20d": int(round(avg_v20)),
            "rvol_20d": rvol_20d, "turnover_cr_latest": round(turns_cr[-1], 2),
            "avg_turnover_cr_20d": avg_t20, "ca_adjusted": min(factors) < 0.9999,
            "on_latest": b_dates[-1] == latest_date,
        }
        stock_snapshots.append(snap)
        stock_latest_by_sym[sym] = snap

    total_latest_turn = sum(sec_daily_turn[k][-1] for k in SECTORS) or 1.0
    activity_summary: dict[str, dict[str, object]] = {}
    activity_series: dict[str, dict[str, list[float]]] = {}
    for sk in SECTORS:
        daily_t = sec_daily_turn[sk]
        turn20_s = [round(sum(daily_t[max(0, i - 19) : i + 1]) / min(20, i + 1), 2) for i in range(len(daily_t))]
        activity_series[sk] = {"turn20_cr": turn20_s}
        lat_t = round(daily_t[-1], 2)
        avg20_t = round(statistics.mean(daily_t[-21:-1]), 2) if len(daily_t) >= 21 else round(statistics.mean(daily_t), 2)
        mem_snaps = [stock_latest_by_sym[s] for s in sec_members[sk] if s in stock_latest_by_sym and stock_latest_by_sym[s]["on_latest"]]
        rvols = [float(s["rvol_20d"]) for s in mem_snaps if s["rvol_20d"] is not None]
        w_num = sum(float(s["turnover_cr_latest"]) * float(s["rvol_20d"]) for s in mem_snaps if s["rvol_20d"] is not None)
        w_den = sum(float(s["turnover_cr_latest"]) for s in mem_snaps if s["rvol_20d"] is not None)
        top_stk = max(mem_snaps, key=lambda x: float(x["turnover_cr_latest"])) if mem_snaps else None
        idx_t_vals = [v for v in idx_turn_by_sec.get(sk, []) if isinstance(v, (int, float))]
        activity_summary[sk] = {
            "constituents": len(sec_members[sk]),
            "latest_turn_cr": lat_t, "avg20_turn_cr": avg20_t,
            "turn_ratio": round(lat_t / avg20_t, 2) if avg20_t > 0 else 1.0,
            "turn_share_pct": round(lat_t / total_latest_turn * 100.0, 2),
            "turn_wtd_rvol": round(w_num / w_den, 2) if w_den > 0 else 1.0,
            "median_rvol": round(statistics.median(rvols), 2) if rvols else 1.0,
            "pct_gt_1_5x": round(sum(1 for r in rvols if r > 1.5) / len(rvols) * 100.0, 1) if rvols else 0.0,
            "index_turn_cr_latest": round(float(idx_t_vals[-1]), 2) if idx_t_vals else 0.0,
            "top_stock_label": f"{top_stk['symbol']} ({round(float(top_stk['turnover_cr_latest']), 0):.0f})" if top_stk else "NA",
        }
    return activity_summary, activity_series, stock_snapshots


def build_dashboard(cache_dir: Path = DEFAULT_CACHE_DIR, out_html: Path = OUT_HTML_DEFAULT) -> Path:
    v_dir = cache_dir / "verify_p4"
    ohlc_raw = json.loads((v_dir / "sector_ohlc.json").read_text(encoding="utf-8-sig"))
    comp_raw = json.loads((v_dir / "sector_comp.json").read_text(encoding="utf-8-sig"))
    ohlc_rows = ohlc_raw["values"][1:] if isinstance(ohlc_raw, dict) else ohlc_raw[1:]
    comp_rows = comp_raw["values"] if isinstance(comp_raw, dict) else comp_raw

    by_idx: dict[str, dict[str, tuple[float, float, float, float, float | None]]] = {}
    dates_set: set[str] = set()
    for r in ohlc_rows:
        d, sk = str(r[0]), str(r[1])
        dates_set.add(d)
        t_cr = float(r[8]) if str(r[8]) not in ("NA", "") else None
        by_idx.setdefault(sk, {})[d] = (float(r[3]), float(r[4]), float(r[5]), float(r[6]), t_cr)
    dates = sorted(dates_set)

    risk_out: dict[str, dict[str, object]] = {"2y": {}, "1y": {}}
    risk_series: dict[str, dict[str, list[float | None]]] = {}
    closes_map: dict[str, list[float]] = {}
    idx_turn_map: dict[str, list[float | None]] = {}
    for sk in ["NIFTY50", *SECTORS]:
        bars = [by_idx[sk][d] for d in dates]
        h, l, c = [b[1] for b in bars], [b[2] for b in bars], [b[3] for b in bars]
        closes_map[sk] = c
        idx_turn_map[sk] = [b[4] for b in bars]
        win_m, ser_m = compute_sector_risk_metrics(dates, h, l, c)
        risk_out["2y"][sk], risk_out["1y"][sk] = win_m["2y"], win_m["1y"]
        risk_series[sk] = ser_m

    windows = compute_cycle_and_corr(dates, {s: closes_map[s] for s in SECTORS}, closes_map["NIFTY50"])
    act_sum, act_ser, stocks = compute_sector_activity_and_stocks(
        dates, cache_dir / "stock_daily_validated.csv", comp_rows, idx_turn_map,
    )
    payload = {
        "dates": dates, "sectors": SECTORS, "windows": windows,
        "risk": risk_out, "risk_series": risk_series,
        "activity": act_sum, "activity_series": act_ser, "stocks": stocks,
    }
    payload_str = json.dumps(payload, allow_nan=False).replace("</", "<\\/")
    out_html.write_text(DASHBOARD_HTML.replace("__PAYLOAD_JSON__", payload_str), encoding="utf-8")
    print(f"[PHASE5_BUILT] {out_html} ({out_html.stat().st_size} bytes, payload={len(payload_str)} chars, stocks={len(stocks)})")
    return out_html


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 5: Build 2Y Sector Risk & Activity Dashboard")
    parser.add_argument("--cache-dir", default=str(DEFAULT_CACHE_DIR))
    parser.add_argument("--out-html", default=str(OUT_HTML_DEFAULT))
    args = parser.parse_args()
    build_dashboard(Path(args.cache_dir), Path(args.out_html))


if __name__ == "__main__":
    main()
