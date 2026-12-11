# `market_intel_db` — 2-Year NSE & Global Market Intelligence Database and Sector Dashboard

## Intention & Purpose

Most retail market spreadsheets break because they rely on fragile live `GOOGLEFINANCE()` formulas, miss corporate-action splits/demergers in NSE Bhavcopy, and jump straight to charts before validating the underlying data.

`market_intel_db` was built with one strict rule: **Database first -> Cross-tab QA gate -> Dashboard last**, without passing raw market rows through an LLM. Its goal is to give you a clean, free, reproducible **2-year EOD research database** (`496` NSE sessions from `2024-12-09` to `2026-12-08`) across global macro, Indian indices, `11` NSE sectors, and `178` constituent stocks—synced to Google Sheets and compiled into a zero-backend interactive HTML dashboard.

---

## Architecture & Data Flow

```mermaid
flowchart LR
  subgraph Sources["Free Data Sources"]
    NSE["NSE EOD & Bhavcopy (ind_close_all, sec_bhavdata_full)"]
    IDX["niftyindices.com (11 Sector Constituents)"]
    YF["Yahoo Finance (Global Macro & Split Plateaus)"]
    FRED["FRED API + NY Fed (DGS10, DFF, VIXCLS, Brent)"]
    GF["Google Finance + CNBC IN10Y"]
  end

  subgraph Pipeline["5-Phase ETL & QA Engine"]
    BASE["sync_sheets.py (Core 4 Tabs + Weekly Formulas)"]
    P12["phase1_sector_ohlc + phase2_sector_composition"]
    P3["phase3_stock_daily (2-Layer CA Adjuster)"]
    P4["phase4_validate_db (Cross-Tab QA Gate: PASS)"]
    P5["phase5_build_dashboard"]
  end

  subgraph Outputs["Outputs"]
    GS["7-Tab Google Sheets Database"]
    APP["Code.gs (07:00 & 19:15 IST Daily Triggers)"]
    HTML["sector_study_dashboard.html (Offline Browser Analytics)"]
  end

  NSE --> BASE
  NSE --> P12
  NSE --> P3
  IDX --> P12
  YF --> BASE
  YF --> P3
  FRED --> BASE
  GF --> BASE

  BASE --> P12 --> P3 --> P4 --> P5
  P4 --> GS
  APP --> GS
  P5 --> HTML
```

---

## What To Expect

### 1. The 7-Tab Google Sheets Database
| Tab | What It Contains | Verified Scope |
|---|---|---|
| `Global_Daily` | `DXY`, `US10Y`, `S&P 500`, `Nasdaq`, `Brent`, `Gold`, `US VIX`, `Fed Funds Rate` | `501` rows (`2024-12-09`..`2026-12-08`) |
| `India_Daily` | `NIFTY 50`, `BANKNIFTY`, `USD/INR`, `India 10Y`, `FII/DII Net Cr`, `India VIX`, `NSE Advances/Declines/AD Ratio` | `496` NSE sessions (incl. `3` special weekend sessions) |
| `Sector_Daily` | Daily closes across `11` NSE sectors (`IT`, `Pharma`, `Banking`, `FinServ`, `Metals`, `Auto`, `FMCG`, `Realty`, `Energy`, `Media`, `ConsDur`) | `496` sessions |
| `Weekly_Summary` | Dynamic Google Sheets formulas aggregating weekly highs/lows/returns | `104` ISO weeks (`0` formula errors) |
| `Sector_OHLC` | Full Open/High/Low/Close, Volume & Turnover (Cr) for `NIFTY50` + `11` sectors | `5,952` rows |
| `Sector_Composition` | Constituent mapping across `11` sectors, legacy ticker aliases (`LTIM`->`LTM`, `TATAMOTORS`->`TMPV`), and continuity notes | `183` rows / `178` unique symbols |
| `Stock_Daily` | 2-year OHLCV + Turnover adjusted by 2-layer Corporate Action adjuster (`23` splits/bonuses/demergers fixed) | `87,565` rows (`0` invalid OHLCV) |

### 2. The Interactive HTML Dashboard (`sector_study_dashboard.html`)
- Open directly in any browser (`432,220` bytes, zero server needed, `node --check` verified).
- **2Y / 1Y Sector Risk:** Annualized Volatility, Max Drawdown, and Wilder `ATR(14)`.
- **Sector Cycles & Relative Strength:** Performance rotation vs `Nifty 50` and cross-sector correlations.
- **Volume & Activity:** Sector Turnover (`Cr`), Weighted vs Median `RVOL`, and a filterable `178`-stock scanner.

### 3. What NOT To Expect (Explicit Limitations)
- **EOD Research Only (Not Intraday / Not Trade Signals):** Gives structural context and risk/rotation analytics; it does not generate buy/sell alerts or live 5-minute ticks.
- **No Historical Index Weights:** Free `niftyindices.com`/NSE feeds do not publish point-in-time historical constituent weights or rebalance dates (`Weight_Status` is explicitly marked `UNAVAILABLE_FREE_SOURCE`).
- **Sparse Historical FII/DII & India 10Y Backfill:** Prior historical dates without a free official archive remain `"NA"` rather than guessed.

---

## File-by-File Map

| File | Role |
|---|---|
| `core.py` | Pure validators, date alignment (`IST`/`ET`), deduplication, and `Weekly_Summary` formula builders |
| `fetchers.py` | Official NSE archives, Yahoo Finance, FRED (`api.stlouisfed.org`) + NY Fed EFFR, and CNBC `IN10Y` fetchers |
| `sync_sheets.py` | Core 4-tab initializer, idempotent daily append engine, and CLI |
| `phase1_sector_ohlc.py` | 2-year backfill for core tabs, `SPECIAL_WEEKEND_DATES` patch, and `Sector_OHLC` builder |
| `phase2_sector_composition.py` | `11`-sector constituent mapper with legacy/demerger continuity annotations |
| `phase3_stock_daily.py` | `178`-stock 2Y Bhavcopy ETL with 2-layer CA adjuster (Yahoo split plateaus + NSE `SPOS` demergers) |
| `phase4_validate_db.py` | Cross-tab Data Quality Validation Gate (`PASS` required before building dashboard) |
| `phase5_build_dashboard.py` & `dashboard_template.py` | Computes 2Y/1Y risk/ATR/RVOL analytics and renders `sector_study_dashboard.html` |
| `Code.gs` | Google Apps Script for automated `07:00 IST` (Global) and `19:15 IST` (India/Sector/Weekly) triggers |
| `tests/test_market_intel_sheets.py` | `13` deterministic unit tests covering parsing, CA adjustment, QA validation, and dashboard math |

---

## Required Env Vars & Quickstart

- `FRED_API_KEY` — Required for US macro series (`DGS10`, `DFF`, `VIXCLS`, `DCOILBRENTEU`).
- `MARKET_INTEL_SPREADSHEET_ID` — Target Google Sheet ID (for live Sheets sync).
- `MARKET_INTEL_STAGING_DIR` — Optional local CSV cache path (defaults to `_staging/`).

```bash
# 1. Install inside monorepo
pip install -e ".[intel]"

# 2. Import in Python
python -c "from market_intel_db import build_dashboard, clean_num; print(clean_num('1,234.5', 0, 5000))"

# 3. Run Phases / QA / Dashboard
python -m market_intel_db.sync_sheets init-and-backfill --start 2025-12-09 --end 2026-12-09
python -m market_intel_db.phase4_validate_db
python -m market_intel_db.phase5_build_dashboard
```

## Standalone Export
Use this package independently in another repo without the rest of `sunil_backtesting`:
```bash
python tools/export_package.py market_intel_db --out ../my_intel_project
```
