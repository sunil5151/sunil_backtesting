"""Unit tests for Market Intelligence Google Sheets core logic."""
from __future__ import annotations

from datetime import datetime, timezone

from scripts.market_intel_sheets.core import (
    WEEKLY_HEADERS,
    build_india_rows,
    build_sector_rows,
    build_weekly_formula_row,
    clean_num,
    completed_iso_weeks,
    filter_dedup_rows,
    is_completed_session,
    parse_gf_spill_pairs,
)
from scripts.market_intel_sheets.phase1_sector_ohlc import (
    merge_and_sort_rows,
    parse_ind_close_csv,
)
from scripts.market_intel_sheets.phase2_sector_composition import (
    CONSTITUENT_SLUGS,
    build_composition_rows,
)
from scripts.market_intel_sheets.phase3_stock_daily import (
    compute_corp_action_adjustments,
)
from scripts.market_intel_sheets.phase4_validate_db import (
    validate_ohlcv_and_mapping,
)
from scripts.market_intel_sheets.phase5_build_dashboard import (
    compute_atr14,
    compute_sector_activity_and_stocks,
    compute_sector_risk_metrics,
)


def test_clean_num_rejects_errors_and_out_of_range() -> None:
    assert clean_num("#N/A", 0, 100) == "NA"
    assert clean_num("Loading...", 0, 100) == "NA"
    assert clean_num(None, 0, 100) == "NA"
    assert clean_num(True, 0, 100) == "NA"
    assert clean_num(float("nan"), 0, 100) == "NA"
    assert clean_num(0, 10, 100) == "NA"
    assert clean_num("24,610.056", 5000, 100000) == 24610.06
    assert clean_num(1410.4, 1, 5000, decimals=0) == 1410


def test_is_completed_session_blocks_midday_intraday() -> None:
    # 2026-12-09 12:30 IST == 2026-12-09 07:00 UTC (midday India, pre-open US)
    midday_utc = datetime(2026, 12, 9, 7, 0, tzinfo=timezone.utc)
    assert is_completed_session("2026-12-08", "INDIA", midday_utc) is True
    assert is_completed_session("2026-12-09", "INDIA", midday_utc) is False
    assert is_completed_session("2026-12-08", "GLOBAL", midday_utc) is True
    assert is_completed_session("2026-12-09", "GLOBAL", midday_utc) is False

    # 2026-12-09 16:00 IST == 10:30 UTC (after NSE 15:30 close)
    after_nse_utc = datetime(2026, 12, 9, 10, 30, tzinfo=timezone.utc)
    assert is_completed_session("2026-12-09", "INDIA", after_nse_utc) is True


def test_filter_dedup_rows_prevents_duplicates_and_sorts() -> None:
    rows = [
        ["2026-12-08", 100],
        ["2026-12-07", 99],
        ["2026-12-08", 101],
        ["2026-12-06", 98],
    ]
    out = filter_dedup_rows(rows, {"2026-12-07"})
    assert [r[0] for r in out] == ["2026-12-06", "2026-12-08"]
    assert out[1][1] == 100


def test_parse_gf_spill_and_calendar_alignment() -> None:
    grid = [
        ["Date", "Close", "Date", "Close"],
        ["12/8/2025 15:30:00", 25000.0, "12/8/2025 23:59:59", 84.50],
        ["12/9/2025 15:30:00", 25250.0, "12/9/2025 23:59:59", 84.70],
    ]
    n50 = parse_gf_spill_pairs(grid, 0)
    fx = parse_gf_spill_pairs(grid, 2)
    fx["2025-12-06"] = 84.40  # Saturday FX quote must not enter NSE anchor dates

    now_utc = datetime(2026, 12, 9, 7, 0, tzinfo=timezone.utc)
    gf = {
        "INDEXNSE:NIFTY_50": n50,
        "INDEXNSE:NIFTY_BANK": {"2025-12-08": 53000.0, "2025-12-09": 53530.0},
        "CURRENCY:USDINR": fx,
        "INDEXNSE:INDIA_VIX": {},
        "INDEXNSE:NIFTY_IT": {"2025-12-09": 44000.0},
        "INDEXNSE:NIFTY_MEDIA": {},  # Simulate GF failure -> fallback to NSE Archive
    }
    nse_idx = {"2025-12-09": {"India VIX": 14.1, "Nifty Media": 1950.25}}
    ind_rows = build_india_rows(
        "2025-12-09", "2025-12-09", now_utc, gf, nse_idx,
        {"2025-12-09": (1400, 1000, 1.40)}, {}, {}, {},
    )
    assert len(ind_rows) == 1
    r = ind_rows[0]
    assert r[0] == "2025-12-09"
    assert r[1] == 25250.0
    assert r[2] == 1.0
    assert r[6] == "NA"  # India10Y missing explicitly
    assert r[7] == "NA"  # FII missing explicitly
    assert r[9] == 14.1  # India VIX fallback from NSE
    assert r[14] == "PARTIAL_NA"

    sec_rows = build_sector_rows("2025-12-09", "2025-12-09", now_utc, ["2025-12-09"], gf, nse_idx)
    assert len(sec_rows) == 1
    assert sec_rows[0][1] == 44000.0   # IT from GF
    assert sec_rows[0][10] == 1950.25  # Media fallback from NSE
    assert sec_rows[0][11] == "NA"     # ConsDur missing explicitly


def test_weekly_formula_row_and_completed_weeks() -> None:
    now_utc = datetime(2026, 12, 9, 7, 0, tzinfo=timezone.utc)
    wks = completed_iso_weeks(["2026-12-04", "2026-12-08", "2026-12-09"], now_utc)
    assert wks == [("2026-W49", "2026-11-30", "2026-12-06")]
    row = build_weekly_formula_row(2, "2026-W49", "2026-11-30", "2026-12-06")
    assert len(row) == len(WEEKLY_HEADERS) == 31
    assert row[3].startswith("=COUNTIFS(")
    assert "XMATCH" in row[29] and "MAX(S2:AC2)" in row[29]
    assert "XMATCH" in row[30] and "MIN(S2:AC2)" in row[30]


def test_parse_ind_close_csv_ohlc_and_dash_volume() -> None:
    sample_csv = (
        "Index Name,Index Date,Open Index Value,High Index Value,Low Index Value,"
        "Closing Index Value,Points Change,Change(%),Volume,Turnover (Rs. Cr.),P/E,P/B,Div Yield\n"
        "Nifty 50,09-12-2024,24633.90,24705.00,24580.00,24619.00,-58.80,-0.24,248139308,25099.79,22.5,3.7,1.2\n"
        "Nifty IT,09-12-2024,44648.30,44900.10,44400.00,44600.50,120.00,0.27,-,-,34.1,8.2,2.1\n"
        "Nifty 500,09-12-2024,22000.00,22100.00,21900.00,22050.00,50.00,0.23,100,200,20,3,1\n"
    )
    parsed = parse_ind_close_csv(sample_csv)
    assert set(parsed.keys()) == {"Nifty 50", "Nifty IT"}
    assert parsed["Nifty 50"] == {
        "open": 24633.9, "high": 24705.0, "low": 24580.0, "close": 24619.0,
        "volume": 248139308, "turnover": 25099.79,
    }
    assert parsed["Nifty IT"]["volume"] == "NA"
    assert parsed["Nifty IT"]["turnover"] == "NA"


def test_merge_and_sort_rows_preserves_existing_and_orders_chronologically() -> None:
    existing = [
        ["2025-12-09", 100.0, "GF"],
        ["2025-12-10", 101.0, "GF"],
    ]
    older = [
        ["2025-12-09", 999.0, "ALT"],  # Duplicate date must be ignored; keep existing verbatim
        ["2024-12-10", 90.0, "ALT"],
        ["2024-12-09", 89.5, "ALT"],
    ]
    merged = merge_and_sort_rows(existing, older, expected_cols=3)
    assert merged == [
        ["2024-12-09", 89.5, "ALT"],
        ["2024-12-10", 90.0, "ALT"],
        ["2025-12-09", 100.0, "GF"],
        ["2025-12-10", 101.0, "GF"],
    ]


def _make_sector_csv(symbols: list[tuple[str, str]]) -> str:
    lines = ["Company Name,Industry,Symbol,Series,ISIN Code"]
    for sym, isin in symbols:
        lines.append(f"{sym} Ltd,Financials,{sym},EQ,{isin}")
    return "\n".join(lines)


def _valid_11_sector_csvs() -> dict[str, str]:
    base = {}
    for idx, (sec_key, _, _) in enumerate(CONSTITUENT_SLUGS):
        syms = [(f"{sec_key.upper()}S{i}", f"INE{idx:03d}A{i:05d}") for i in range(10)]
        base[sec_key] = _make_sector_csv(syms)
    return base


def test_build_composition_rows_overlaps_and_continuity() -> None:
    raw = _valid_11_sector_csvs()
    raw["Banking"] += "\nHDFC Bank Ltd,Financial Services,HDFCBANK,EQ,INE040A01034"
    raw["FinServ"] += "\nHDFC Bank Ltd,Financial Services,HDFCBANK,EQ,INE040A01034"
    raw["IT"] += "\nLTM Ltd,IT,LTM,EQ,INE214T01019"
    raw["Auto"] += "\nTata Motors PV,Auto,TMPV,EQ,INE155A01022"
    raw["Energy"] += "\nReliance Power,Power,RPOWER,EQ,INE614G01033"

    rows, sym_map = build_composition_rows(raw, "2026-12-09")
    assert sym_map["HDFCBANK"] == ["Banking", "FinServ"]
    by_pair = {(r[0], r[2]): r for r in rows}
    assert by_pair[("Banking", "HDFCBANK")][7] == "Banking|FinServ"
    assert by_pair[("IT", "LTM")][3] == "LTIM"
    assert by_pair[("IT", "LTM")][8] == "RENAME_FROM_LTIM"
    assert by_pair[("Auto", "TMPV")][3] == "TATAMOTORS"
    assert by_pair[("Energy", "RPOWER")][3] == ""
    assert by_pair[("Energy", "RPOWER")][8] == "EQ_AND_BE_SERIES"


def test_build_composition_rows_rejects_bad_isin_and_duplicates() -> None:
    import pytest

    bad_isin = _valid_11_sector_csvs()
    bad_isin["IT"] += "\nBad Corp,IT,BADCORP,EQ,XX123"
    with pytest.raises(ValueError, match="Invalid ISIN"):
        build_composition_rows(bad_isin)

    dup = _valid_11_sector_csvs()
    dup["IT"] += "\nDup Corp,IT,ITS0,EQ,INE000A00000"
    with pytest.raises(ValueError, match="Duplicate constituent"):
        build_composition_rows(dup)


def _bar(d: str, raw_o: float, raw_c: float, vol: int = 1000) -> dict[str, object]:
    return {
        "date": d, "symbol": "TEST", "series": "EQ", "prev_close": raw_o,
        "raw_open": raw_o, "raw_high": max(raw_o, raw_c), "raw_low": min(raw_o, raw_c),
        "raw_close": raw_c, "raw_volume": vol, "turnover_lacs": 50.0, "source": "NSE_BHAVCOPY",
    }


def test_compute_corp_action_adjustments_two_layers_and_normal() -> None:
    # Layer 1: Yahoo 0.1 split+bonus plateau with missing Yahoo date inside plateau
    bars_l1 = [
        _bar("2025-06-12", 9200.0, 9300.0, vol=100),
        _bar("2025-06-13", 9300.0, 9331.0, vol=200),
        _bar("2025-06-16", 956.0, 938.0, vol=2000),
    ]
    yf_l1 = {"2025-06-12": 930.0, "2025-06-16": 938.0}  # 2025-06-13 missing in Yahoo
    adj1, ev1 = compute_corp_action_adjustments(bars_l1, yf_l1)
    assert len(ev1) == 1 and ev1[0]["source"] == "YAHOO_CLOSE_RATIO"
    assert ev1[0]["step_factor"] == 0.1
    assert adj1[1]["adj_close"] == 933.1 and adj1[1]["adj_volume"] == 2000
    assert adj1[1]["turnover_lacs"] == 50.0
    assert adj1[2]["corp_action_factor"] == 1.0 and adj1[2]["adj_close"] == 938.0

    # Layer 2: NSE SPOS demerger catch when Yahoo has ratio=1.0
    bars_l2 = [
        _bar("2025-10-10", 650.0, 660.75, vol=500),
        _bar("2025-10-14", 400.0, 395.45, vol=1000),
    ]
    yf_l2 = {"2025-10-10": 660.75, "2025-10-14": 395.45}
    adj2, ev2 = compute_corp_action_adjustments(bars_l2, yf_l2)
    assert len(ev2) == 1 and ev2[0]["source"] == "NSE_SPOS_DEMERGER"
    assert abs(float(ev2[0]["step_factor"]) - (400.0 / 660.75)) < 1e-5
    assert adj2[0]["adj_close"] == 400.0
    assert adj2[1]["corp_action_factor"] == 1.0

    # Normal session: <=0.5% Yahoo noise and <25% overnight move -> 0 CA events
    normal = [_bar("2025-04-01", 100.0, 100.0), _bar("2025-04-02", 102.0, 103.0)]
    adj3, ev3 = compute_corp_action_adjustments(normal, {"2025-04-01": 100.2, "2025-04-02": 103.0})
    assert ev3 == [] and adj3[0]["corp_action_factor"] == 1.0

    # Transient 1-bar +4.3% Yahoo glitch absorbed -> 0 CA events
    glitch_bars = [_bar(f"2025-03-{16 + k:02d}", 100.0, 100.0) for k in range(5)]
    yf_glitch = {
        "2025-03-16": 100.0, "2025-03-17": 100.0, "2025-03-18": 104.3,
        "2025-03-19": 100.0, "2025-03-20": 100.0,
    }
    adj4, ev4 = compute_corp_action_adjustments(glitch_bars, yf_glitch)
    assert ev4 == [] and all(b["corp_action_factor"] == 1.0 for b in adj4)


def test_validate_ohlcv_and_mapping_passes_clean_and_flags_bad() -> None:
    comp_map = {"INFY": "IT"}
    clean_ohlc = [["2026-12-08", "IT", "Nifty IT", 100.0, 105.0, 99.0, 104.0, 1000, 500.0, "NSE", "ts"]]
    clean_stk = [[
        "2026-12-08", "INFY", "IT", "EQ", 100.0, 105.0, 99.0, 104.0,
        100.0, 105.0, 99.0, 104.0, 1000, 1000, 10.4, 1.0, "NSE_BHAVCOPY",
    ]]
    res_ok = validate_ohlcv_and_mapping(clean_ohlc, clean_stk, comp_map)
    assert res_ok["sector_ohlc"]["h_lt_l"] == 0
    assert res_ok["stock_daily"]["h_lt_l"] == 0
    assert res_ok["stock_daily"]["sec_mismatch"] == 0
    assert res_ok["symbol_set_diff"] == []

    bad_stk = [[
        "2026-12-08", "INFY", "Pharma", "EQ", 100.0, 95.0, 99.0, 98.0,
        100.0, 95.0, 99.0, 98.0, 1000, 1000, 10.4, 1.0, "NSE_BHAVCOPY",
    ]]
    res_bad = validate_ohlcv_and_mapping(clean_ohlc, bad_stk, comp_map)
    assert res_bad["stock_daily"]["h_lt_l"] == 1
    assert res_bad["stock_daily"]["sec_mismatch"] == 1


def test_phase5_atr14_and_sector_risk_metrics() -> None:
    # 15 sessions; bars 0..13 have TR=4.0, bar 14 gaps up (prev C=100 -> H=112, L=108, C=110 -> TR=12)
    dates = [f"2026-01-{i + 1:02d}" for i in range(15)]
    highs = [102.0] * 14 + [112.0]
    lows = [98.0] * 14 + [108.0]
    closes = [100.0] * 14 + [110.0]
    atr = compute_atr14(highs, lows, closes)
    assert atr[12] is None
    assert atr[13] == 4.0
    assert abs(float(atr[14]) - ((4.0 * 13.0 + 12.0) / 14.0)) < 1e-3

    # Also verify drawdown on a peak -> trough series
    dd_dates = ["2026-01-01", "2026-01-02", "2026-01-03"]
    win_m, ser_m = compute_sector_risk_metrics(dd_dates, [102.0, 112.0, 102.0], [98.0, 108.0, 98.0], [100.0, 110.0, 100.0])
    assert win_m["2y"]["max_dd_pct"] == round((100.0 / 110.0 - 1.0) * 100.0, 2)
    assert win_m["2y"]["max_dd_date"] == "2026-01-03"
    assert win_m["2y"]["cur_dd_pct"] == win_m["2y"]["max_dd_pct"]
    assert win_m["2y"]["ann_vol"] > 0 and len(ser_m["dd_series"]) == 3


def test_phase5_sector_activity_uses_turnover_and_weighted_rvol(tmp_path) -> None:
    import csv

    dates = [f"2026-01-{i + 1:02d}" for i in range(25)]
    csv_p = tmp_path / "stock_daily.csv"
    hdr = [
        "Date", "Symbol", "Sectors", "Series",
        "Raw_Open", "Raw_High", "Raw_Low", "Raw_Close",
        "Adj_Open", "Adj_High", "Adj_Low", "Adj_Close",
        "Raw_Volume", "Adj_Volume", "Turnover_Lacs", "Corp_Action_Factor", "Data_Source",
    ]
    rows = []
    for i, d in enumerate(dates):
        # Stock A: steady 100 shares, latest 200 shares (RVOL=2.0), Turnover 9000 Lacs (90 Cr) on last day
        v_a = 200 if i == 24 else 100
        t_a = 9000.0 if i == 24 else 1000.0
        rows.append([d, "STKA", "IT", "EQ", 100, 102, 99, 101, 100, 102, 99, 101, v_a, v_a, t_a, 1.0, "NSE"])
        # Stock B: steady 1000 shares, latest 1000 shares (RVOL=1.0), Turnover 1000 Lacs (10 Cr) on last day
        rows.append([d, "STKB", "IT", "EQ", 10, 11, 9, 10, 10, 11, 9, 10, 1000, 1000, 1000.0, 1.0, "NSE"])
    with csv_p.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(hdr)
        w.writerows(rows)

    comp_rows = [
        ["Sector_Key", "Index_Name", "Symbol"],
        ["IT", "Nifty IT", "STKA"],
        ["IT", "Nifty IT", "STKB"],
    ]
    act_sum, _, snaps = compute_sector_activity_and_stocks(dates, csv_p, comp_rows, {"IT": [100.0] * 25})
    assert act_sum["IT"]["latest_turn_cr"] == 100.0  # 90 + 10 Cr
    # Turnover-wtd RVOL = (90*2.0 + 10*1.0) / 100 = 1.90x (NOT raw share sum 1200/1100=1.09x)
    assert act_sum["IT"]["turn_wtd_rvol"] == 1.9
    assert act_sum["IT"]["median_rvol"] == 1.5
    assert act_sum["IT"]["pct_gt_1_5x"] == 50.0
    assert len(snaps) == 2
