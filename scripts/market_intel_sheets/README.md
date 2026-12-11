# Market Intelligence Google Sheets Database

Strict 4-tab lightweight database (`Global_Daily`, `India_Daily`, `Sector_Daily`, `Weekly_Summary`) covering completed trading sessions from `2025-12-09` onward.

## Live Spreadsheet
- **Title:** `Market Intelligence Database`
- **Spreadsheet ID:** `<MARKET_INTEL_SPREADSHEET_ID>` (read from `MARKET_INTEL_SPREADSHEET_ID` in `.env`)
- **URL:** `https://docs.google.com/spreadsheets/d/<MARKET_INTEL_SPREADSHEET_ID>/edit`

## Source Provenance
- **Primary (`GOOGLEFINANCE`):** `INDEXSP:.INX`, `INDEXNASDAQ:.IXIC`, `INDEXCBOE:VIX`, `INDEXNSE:NIFTY_50`, `INDEXNSE:NIFTY_BANK`, `CURRENCY:USDINR`, `INDEXNSE:INDIA_VIX` (live), and NSE sector indices (`IT`, `Pharma`, `Banking`, `FinServ`, `Metals`, `Auto`, `FMCG`, `Realty`, `Energy`).
- **Free Official Fallbacks (where `GOOGLEFINANCE` lacks spot/historical support):**
  - **Yahoo Finance:** `DX-Y.NYB` (DXY), `BZ=F` (Brent), `GC=F` (Gold), `^TNX` / `INR=X` backups.
  - **FRED CSV (`stlouisfed.org`):** `DGS10` (US 10Y), `DFF` (Fed Funds Effective), `VIXCLS`, `DCOILBRENTEU`.
  - **NSE Official Archives (`nsearchives.nseindia.com`):** `ind_close_all` (`Media`, `Consumer Durables`, `India VIX`, sector backups) + `sec_bhavdata_full` (`SERIES=="EQ"` Advances/Declines/Ratio).
  - **NSE Provisional Cash Flows (`/api/fiidiiTradeReact`):** Daily `FII_Net_Cr` and `DII_Net_Cr` (prior dates without free archive remain `"NA"`).
  - **CNBC REST (`IN10Y`):** Daily `India10Y_Yield_Pct` (prior dates without free archive remain `"NA"`).

## Commands
```powershell
# Initial 1-year backfill (static values in daily tabs, live formulas in Weekly_Summary)
python -m scripts.market_intel_sheets.sync_sheets init-and-backfill --start 2025-12-09 --end 2026-12-09

# Idempotent daily append (skips existing dates and incomplete intraday sessions)
python -m scripts.market_intel_sheets.sync_sheets append-daily --spreadsheet-id <SPREADSHEET_ID>
```

## Google Apps Script Setup (`Code.gs`)
1. Open the spreadsheet -> **Extensions -> Apps Script**.
2. Paste `scripts/market_intel_sheets/Code.gs` and save.
3. Run `installDailyTriggers()` once to schedule:
   - `runGlobalDailyAppend` (Tue–Sat `07:00 IST`)
   - `runIndiaAndSectorDailyAppend` (Mon–Fri `19:15 IST`, also updates `Weekly_Summary` on Fridays).
