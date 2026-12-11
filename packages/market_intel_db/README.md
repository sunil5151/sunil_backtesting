# `market_intel_db` — 2-Year Market Intelligence DB, ETL & Sector Dashboard

## What It Does
- Builds and maintains a 7-tab Google Sheets Market Intelligence Database (`Global_Daily`, `India_Daily`, `Sector_Daily`, `Weekly_Summary`, `Sector_OHLC`, `Sector_Composition`, `Stock_Daily`) covering `496` NSE sessions (`2024-12-09`..`2026-12-08`) and `87,565` stock rows across `178` symbols.
- Applies a 2-layer corporate-action adjuster (`phase3_stock_daily.py`, `23` CAs adjusted), cross-tab validation gate (`phase4_validate_db.py`), Apps Script daily triggers (`Code.gs`), and builds `sector_study_dashboard.html` (`phase5_build_dashboard.py`).

## Status
- **Verified (`13/13` unit tests pass; Phase 4 DB Validation Gate `PASS`; `sector_study_dashboard.html` JS `node --check` exit `0`).**
- Note: Historical point-in-time NSE index weights are marked `UNAVAILABLE_FREE_SOURCE`.

## Required Env Vars
- `FRED_API_KEY` (required for `DGS10`, `DFF`, `VIXCLS`, `DCOILBRENTEU`)
- `MARKET_INTEL_SPREADSHEET_ID` (target Google Sheet ID for live Sheets upload)
- `MARKET_INTEL_STAGING_DIR` (optional local CSV cache dir; defaults to `_staging/`)

## Import / Run Commands
```bash
# Install from monorepo root
pip install -e ".[intel]"

# Python import
python -c "from market_intel_db import build_dashboard, clean_num; print(clean_num('1,234.5', 0, 5000))"

# CLI phases
python -m market_intel_db.sync_sheets init-and-backfill --start 2025-12-09 --end 2026-12-09
python -m market_intel_db.phase4_validate_db
python -m market_intel_db.phase5_build_dashboard
```

## Standalone Export Command
```bash
python tools/export_package.py market_intel_db --out ../my_intel_project
```
