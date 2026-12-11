"""Pure validation, alignment, deduplication, and formula builders for Market Intelligence Sheets."""
from __future__ import annotations

from datetime import date, datetime, timedelta
import math
import re
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")
ET = ZoneInfo("America/New_York")

GLOBAL_HEADERS = [
    "Date", "DXY_Close", "US10Y_Yield_Pct", "SP500_Close", "SP500_Chg_Pct",
    "Nasdaq_Close", "Nasdaq_Chg_Pct", "Brent_USD", "Gold_USD",
    "US_VIX_Close", "Fed_Funds_Rate_Pct", "Data_Sources", "Validation_Status",
    "Ingested_At_UTC",
]

INDIA_HEADERS = [
    "Date", "NIFTY50_Close", "NIFTY50_Chg_Pct", "BANKNIFTY_Close", "BANKNIFTY_Chg_Pct",
    "USDINR_Close", "India10Y_Yield_Pct", "FII_Net_Cr", "DII_Net_Cr",
    "India_VIX_Close", "NSE_Advances", "NSE_Declines", "NSE_AD_Ratio",
    "Data_Sources", "Validation_Status", "Ingested_At_IST",
]

SECTOR_HEADERS = [
    "Date", "IT_Close", "Pharma_Close", "Banking_Close", "FinServ_Close",
    "Metals_Close", "Auto_Close", "FMCG_Close", "Realty_Close",
    "Energy_Close", "Media_Close", "ConsDur_Close",
    "Data_Sources", "Validation_Status", "Ingested_At_IST",
]

SECTOR_KEYS: list[tuple[str, str, str]] = [
    ("IT", "INDEXNSE:NIFTY_IT", "Nifty IT"),
    ("Pharma", "INDEXNSE:NIFTY_PHARMA", "Nifty Pharma"),
    ("Banking", "INDEXNSE:NIFTY_BANK", "Nifty Bank"),
    ("FinServ", "INDEXNSE:NIFTY_FIN_SERVICE", "Nifty Financial Services"),
    ("Metals", "INDEXNSE:NIFTY_METAL", "Nifty Metal"),
    ("Auto", "INDEXNSE:NIFTY_AUTO", "Nifty Auto"),
    ("FMCG", "INDEXNSE:NIFTY_FMCG", "Nifty FMCG"),
    ("Realty", "INDEXNSE:NIFTY_REALTY", "Nifty Realty"),
    ("Energy", "INDEXNSE:NIFTY_ENERGY", "Nifty Energy"),
    ("Media", "INDEXNSE:NIFTY_MEDIA", "Nifty Media"),
    ("ConsDur", "INDEXNSE:NIFTY_CONSR_DURBL", "Nifty Consumer Durables"),
]

WEEKLY_HEADERS = [
    "Week_ID", "Week_Start", "Week_End", "NSE_Sessions",
    "DXY_Wk_Pct", "US10Y_Wk_Bps", "SP500_Wk_Pct", "Nasdaq_Wk_Pct",
    "Brent_Wk_Pct", "Gold_Wk_Pct", "US_VIX_Wk_Pct", "FedFunds_Wk_Bps",
    "NIFTY50_Wk_Pct", "BANKNIFTY_Wk_Pct", "USDINR_Wk_Pct", "India10Y_Wk_Bps",
    "FII_Wk_Net_Cr", "DII_Wk_Net_Cr",
    "IT_Wk_Pct", "Pharma_Wk_Pct", "Banking_Wk_Pct", "FinServ_Wk_Pct",
    "Metals_Wk_Pct", "Auto_Wk_Pct", "FMCG_Wk_Pct", "Realty_Wk_Pct",
    "Energy_Wk_Pct", "Media_Wk_Pct", "ConsDur_Wk_Pct",
    "Strongest_Sector", "Weakest_Sector",
]


def clean_num(val: object, min_val: float, max_val: float, decimals: int = 2) -> float | int | str:
    """Validate numeric bounds; reject errors/booleans/NaNs and return rounded value or 'NA'."""
    if isinstance(val, bool) or val is None:
        return "NA"
    if isinstance(val, str):
        s = val.strip().replace(",", "")
        if not s or s.upper() in {"NA", "N/A", "NULL", "NONE", "LOADING..."} or s.startswith("#"):
            return "NA"
        try:
            num = float(s)
        except ValueError:
            return "NA"
    elif isinstance(val, (int, float)):
        num = float(val)
    else:
        return "NA"
    if not math.isfinite(num) or num < min_val or num > max_val:
        return "NA"
    return int(round(num)) if decimals == 0 else round(num, decimals)


def normalize_sheet_date(raw: object) -> str | None:
    """Normalize ISO, US MM/DD/YYYY timestamps, or Sheets serial numbers to YYYY-MM-DD."""
    if isinstance(raw, (int, float)) and not isinstance(raw, bool) and 40000 <= float(raw) <= 60000:
        return (date(1899, 12, 30) + timedelta(days=int(float(raw)))).isoformat()
    s = str(raw or "").strip()
    if not s or s.startswith("#") or s.upper() in {"DATE", "LOADING..."}:
        return None
    head = s.split()[0]
    if re.match(r"^\d{4}-\d{2}-\d{2}$", head):
        return head
    for fmt in ("%m/%d/%Y", "%d-%m-%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(head, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def parse_gf_spill_pairs(grid: list[list[object]], start_col: int) -> dict[str, float]:
    """Extract {YYYY-MM-DD: close} from a 2-column GOOGLEFINANCE spill inside a 2D grid."""
    out: dict[str, float] = {}
    if not grid or len(grid) < 2:
        return out
    for row in grid[1:]:
        if len(row) <= start_col + 1:
            continue
        d_iso = normalize_sheet_date(row[start_col])
        val = clean_num(row[start_col + 1], -1e9, 1e9, decimals=4)
        if d_iso and isinstance(val, (int, float)):
            out[d_iso] = float(val)
    return out


def is_completed_session(date_iso: str, market: str, now_utc: datetime) -> bool:
    """Block incomplete same-day sessions before exchange close."""
    tz = IST if market.upper() == "INDIA" else ET
    now_local = now_utc.astimezone(tz)
    today_local = now_local.date().isoformat()
    if date_iso < today_local:
        return True
    if date_iso > today_local:
        return False
    cutoff = (15, 45) if market.upper() == "INDIA" else (16, 20)
    return (now_local.hour, now_local.minute) >= cutoff


def filter_dedup_rows(rows: list[list[object]], existing_dates: set[str]) -> list[list[object]]:
    """Filter out rows whose YYYY-MM-DD key already exists, deduplicate, and sort ascending."""
    seen = set(existing_dates)
    kept: list[list[object]] = []
    for r in sorted(rows, key=lambda x: str(x[0])):
        d_iso = str(r[0]).strip()
        if not d_iso or d_iso in seen:
            continue
        seen.add(d_iso)
        kept.append(r)
    return kept


def _prev_chg_pct(series: dict[str, float], ordered_dates: list[str], idx: int, min_v: float, max_v: float) -> float | str:
    d_curr = ordered_dates[idx]
    curr = clean_num(series.get(d_curr), min_v, max_v, decimals=4)
    if not isinstance(curr, (int, float)):
        return "NA"
    for prev_i in range(idx - 1, -1, -1):
        prev = clean_num(series.get(ordered_dates[prev_i]), min_v, max_v, decimals=4)
        if isinstance(prev, (int, float)) and prev > 0:
            return round((float(curr) - float(prev)) / float(prev) * 100.0, 2)
    return "NA"


def _pick_val(primary: dict[str, float], fallback: dict[str, float], d_iso: str, min_v: float, max_v: float, dec: int = 2) -> tuple[float | int | str, str]:
    v1 = clean_num(primary.get(d_iso), min_v, max_v, decimals=dec)
    if v1 != "NA":
        return v1, "GF"
    v2 = clean_num(fallback.get(d_iso), min_v, max_v, decimals=dec)
    if v2 != "NA":
        return v2, "ALT"
    return "NA", "NA"


def _merge_series(primary: dict[str, float], fallback: dict[str, float]) -> dict[str, float]:
    merged = dict(fallback)
    for k, v in primary.items():
        if clean_num(v, -1e9, 1e9, decimals=4) != "NA":
            merged[k] = v
    return merged


def build_global_rows(
    start_iso: str, end_iso: str, now_utc: datetime,
    gf: dict[str, dict[str, float]], yf: dict[str, dict[str, float]], fred: dict[str, dict[str, float]],
) -> list[list[object]]:
    """Build validated Global_Daily rows anchored to completed US equity sessions."""
    spx_all = _merge_series(gf.get("INDEXSP:.INX", {}), yf.get("^GSPC", {}))
    ixic_all = _merge_series(gf.get("INDEXNASDAQ:.IXIC", {}), yf.get("^IXIC", {}))
    vix_all = _merge_series(gf.get("INDEXCBOE:VIX", {}), fred.get("VIXCLS", {}) or yf.get("^VIX", {}))
    us10y_all = _merge_series(fred.get("DGS10", {}), yf.get("^TNX", {}))
    all_dates = sorted(d for d in spx_all if is_completed_session(d, "GLOBAL", now_utc) and d <= end_iso)
    ts_utc = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    rows: list[list[object]] = []
    for idx, d in enumerate(all_dates):
        if d < start_iso:
            continue
        dxy = clean_num(yf.get("DX-Y.NYB", {}).get(d), 50, 200)
        us10y = clean_num(us10y_all.get(d), 0, 20)
        spx, spx_s = _pick_val(gf.get("INDEXSP:.INX", {}), yf.get("^GSPC", {}), d, 1000, 25000)
        spx_chg = _prev_chg_pct(spx_all, all_dates, idx, 1000, 25000)
        ixic, ixic_s = _pick_val(gf.get("INDEXNASDAQ:.IXIC", {}), yf.get("^IXIC", {}), d, 2000, 60000)
        ixic_chg = _prev_chg_pct(ixic_all, all_dates, idx, 2000, 60000)
        brent = clean_num(yf.get("BZ=F", {}).get(d) or fred.get("DCOILBRENTEU", {}).get(d), 10, 300)
        gold = clean_num(yf.get("GC=F", {}).get(d), 500, 10000)
        vix, vix_s = _pick_val(gf.get("INDEXCBOE:VIX", {}), fred.get("VIXCLS", {}), d, 5, 150)
        if vix == "NA":
            vix = clean_num(yf.get("^VIX", {}).get(d), 5, 150)
            vix_s = "ALT" if vix != "NA" else "NA"
        dff = clean_num(fred.get("DFF", {}).get(d), 0, 25)
        data_cols = [dxy, us10y, spx, spx_chg, ixic, ixic_chg, brent, gold, vix, dff]
        src = f"GF:SPX({spx_s}),IXIC({ixic_s}),VIX({vix_s})|YF:DXY,BZ,GC|FRED:DGS10,DFF"
        rows.append([d, *data_cols, src, "PARTIAL_NA" if "NA" in data_cols else "OK", ts_utc])
    return rows


def build_india_rows(
    start_iso: str, end_iso: str, now_utc: datetime,
    gf: dict[str, dict[str, float]], nse_idx: dict[str, dict[str, float]],
    nse_breadth: dict[str, tuple[int, int, float]], yf_usdinr: dict[str, float],
    fiidii: dict[str, dict[str, float]], in10y: dict[str, float],
) -> list[list[object]]:
    """Build validated India_Daily rows anchored to completed NSE trading sessions."""
    nse_n50 = {d: v["Nifty 50"] for d, v in nse_idx.items() if "Nifty 50" in v}
    nse_bnf = {d: v["Nifty Bank"] for d, v in nse_idx.items() if "Nifty Bank" in v}
    nse_vix = {d: v["India VIX"] for d, v in nse_idx.items() if "India VIX" in v}
    n50_all = _merge_series(gf.get("INDEXNSE:NIFTY_50", {}), nse_n50)
    bnf_all = _merge_series(gf.get("INDEXNSE:NIFTY_BANK", {}), nse_bnf)
    all_dates = sorted(d for d in n50_all if is_completed_session(d, "INDIA", now_utc) and d <= end_iso)
    ts_ist = now_utc.astimezone(IST).strftime("%Y-%m-%dT%H:%M:%S+05:30")
    rows: list[list[object]] = []
    for idx, d in enumerate(all_dates):
        if d < start_iso:
            continue
        n50, n50_s = _pick_val(gf.get("INDEXNSE:NIFTY_50", {}), nse_n50, d, 5000, 100000)
        n50_chg = _prev_chg_pct(n50_all, all_dates, idx, 5000, 100000)
        bnf, bnf_s = _pick_val(gf.get("INDEXNSE:NIFTY_BANK", {}), nse_bnf, d, 10000, 200000)
        bnf_chg = _prev_chg_pct(bnf_all, all_dates, idx, 10000, 200000)
        fx, fx_s = _pick_val(gf.get("CURRENCY:USDINR", {}), yf_usdinr, d, 40, 150)
        y10 = clean_num(in10y.get(d), 3, 15)
        fii = clean_num((fiidii.get(d) or {}).get("fii"), -100000, 100000)
        dii = clean_num((fiidii.get(d) or {}).get("dii"), -100000, 100000)
        ivix, ivix_s = _pick_val(gf.get("INDEXNSE:INDIA_VIX", {}), nse_vix, d, 5, 120)
        b_tup = nse_breadth.get(d)
        adv = clean_num(b_tup[0], 1, 5000, decimals=0) if b_tup else "NA"
        dec = clean_num(b_tup[1], 1, 5000, decimals=0) if b_tup else "NA"
        ratio = clean_num(b_tup[2], 0.01, 100) if b_tup else "NA"
        data_cols = [n50, n50_chg, bnf, bnf_chg, fx, y10, fii, dii, ivix, adv, dec, ratio]
        src = f"GF:N50({n50_s}),BNF({bnf_s}),FX({fx_s}),VIX({ivix_s})|NSE_ARCH+FIIDII+CNBC"
        rows.append([d, *data_cols, src, "PARTIAL_NA" if "NA" in data_cols else "OK", ts_ist])
    return rows


def build_sector_rows(
    start_iso: str, end_iso: str, now_utc: datetime,
    anchor_dates: list[str], gf: dict[str, dict[str, float]], nse_idx: dict[str, dict[str, float]],
) -> list[list[object]]:
    """Build validated Sector_Daily rows preferring GOOGLEFINANCE and falling back to NSE Archives."""
    ts_ist = now_utc.astimezone(IST).strftime("%Y-%m-%dT%H:%M:%S+05:30")
    rows: list[list[object]] = []
    for d in sorted(anchor_dates):
        if d < start_iso or d > end_iso or not is_completed_session(d, "INDIA", now_utc):
            continue
        vals: list[float | int | str] = []
        gf_cnt, alt_cnt = 0, 0
        for _, gf_sym, nse_name in SECTOR_KEYS:
            v, src = _pick_val(gf.get(gf_sym, {}), {d: (nse_idx.get(d) or {}).get(nse_name)}, d, 100, 500000)
            vals.append(v)
            if src == "GF":
                gf_cnt += 1
            elif src == "ALT":
                alt_cnt += 1
        rows.append([d, *vals, f"GF:{gf_cnt}|NSE:{alt_cnt}", "PARTIAL_NA" if "NA" in vals else "OK", ts_ist])
    return rows


def completed_iso_weeks(india_dates: list[str], now_utc: datetime) -> list[tuple[str, str, str]]:
    """Return sorted (Week_ID, Week_Start_Mon, Week_End_Sun) tuples for completed ISO weeks."""
    now_ist = now_utc.astimezone(IST)
    today_ist = now_ist.date()
    weeks: dict[tuple[int, int], tuple[date, date]] = {}
    for d_iso in india_dates:
        dt = date.fromisoformat(d_iso)
        iso_y, iso_w, _ = dt.isocalendar()
        mon = dt - timedelta(days=dt.weekday())
        sun = mon + timedelta(days=6)
        weeks[(iso_y, iso_w)] = (mon, sun)
    out: list[tuple[str, str, str]] = []
    for (iy, iw), (mon, sun) in sorted(weeks.items()):
        fri = mon + timedelta(days=4)
        ended = (sun < today_ist) or (today_ist > fri) or (today_ist == fri and (now_ist.hour, now_ist.minute) >= (15, 45))
        if ended:
            out.append((f"{iy}-W{iw:02d}", mon.isoformat(), sun.isoformat()))
    return out


def _pct_f(sheet: str, col: str, r: int) -> str:
    return (
        f'=IFERROR(LET(dts,{sheet}!$A$2:$A,vals,{sheet}!${col}$2:${col},'
        f'wk,FILTER(vals,dts>=$B{r},dts<=$C{r},ISNUMBER(vals)),'
        f'prev,FILTER(vals,dts<$B{r},ISNUMBER(vals)),'
        f'currClose,INDEX(wk,ROWS(wk)),baseClose,IFERROR(INDEX(prev,ROWS(prev)),INDEX(wk,1)),'
        f'ROUND((currClose-baseClose)/baseClose*100,2)),"NA")'
    )


def _bps_f(sheet: str, col: str, r: int) -> str:
    return (
        f'=IFERROR(LET(dts,{sheet}!$A$2:$A,vals,{sheet}!${col}$2:${col},'
        f'wk,FILTER(vals,dts>=$B{r},dts<=$C{r},ISNUMBER(vals)),'
        f'prev,FILTER(vals,dts<$B{r},ISNUMBER(vals)),'
        f'currVal,INDEX(wk,ROWS(wk)),baseVal,IFERROR(INDEX(prev,ROWS(prev)),INDEX(wk,1)),'
        f'ROUND((currVal-baseVal)*100,1)),"NA")'
    )


def _flow_f(col: str, r: int) -> str:
    return (
        f'=IF(COUNTIFS(India_Daily!$A$2:$A,">="&$B{r},India_Daily!$A$2:$A,"<="&$C{r},'
        f'India_Daily!${col}$2:${col},"<>NA",India_Daily!${col}$2:${col},"<>")=0,"NA",'
        f'ROUND(SUMIFS(India_Daily!${col}$2:${col},India_Daily!$A$2:$A,">="&$B{r},India_Daily!$A$2:$A,"<="&$C{r}),2))'
    )


def build_weekly_formula_row(row_num: int, week_id: str, wk_start: str, wk_end: str) -> list[str]:
    """Return 31-column Weekly_Summary row (A:AE) with dynamic formulas."""
    r = row_num
    sessions = f'=COUNTIFS(India_Daily!$A$2:$A,">="&$B{r},India_Daily!$A$2:$A,"<="&$C{r})'
    sec_cols = ["B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L"]
    sec_formulas = [_pct_f("Sector_Daily", c, r) for c in sec_cols]
    strongest = f'=IF(COUNT(S{r}:AC{r})=0,"NA",LET(mx,MAX(S{r}:AC{r}),idx,XMATCH(mx,S{r}:AC{r}),SUBSTITUTE(INDEX($S$1:$AC$1,1,idx),"_Wk_Pct","")&" ("&TEXT(mx,"+0.00;-0.00;0.00")&"%)"))'
    weakest = f'=IF(COUNT(S{r}:AC{r})=0,"NA",LET(mn,MIN(S{r}:AC{r}),idx,XMATCH(mn,S{r}:AC{r}),SUBSTITUTE(INDEX($S$1:$AC$1,1,idx),"_Wk_Pct","")&" ("&TEXT(mn,"+0.00;-0.00;0.00")&"%)"))'
    return [
        week_id, wk_start, wk_end, sessions,
        _pct_f("Global_Daily", "B", r), _bps_f("Global_Daily", "C", r),
        _pct_f("Global_Daily", "D", r), _pct_f("Global_Daily", "F", r),
        _pct_f("Global_Daily", "H", r), _pct_f("Global_Daily", "I", r),
        _pct_f("Global_Daily", "J", r), _bps_f("Global_Daily", "K", r),
        _pct_f("India_Daily", "B", r), _pct_f("India_Daily", "D", r),
        _pct_f("India_Daily", "F", r), _bps_f("India_Daily", "G", r),
        _flow_f("H", r), _flow_f("I", r),
        *sec_formulas, strongest, weakest,
    ]
