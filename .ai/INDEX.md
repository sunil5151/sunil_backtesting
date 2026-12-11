# INDEX — `sunil_backtesting`

## Directory Tree (Key Paths)
- `README.md` — Root navigation hub ("Pick What You Need" table, import & export quickstart)
- `pyproject.toml` — Editable package layout (`packages/`) with extras (`groww`, `intel`, `sentiment`, `engine`, `all`) & `pytest` config
- `.env.example` — Master environment variable template
- `GEMINI.md` — Project-specific trading, safety, and command rules
- `shared_data/nifty100_isin_map.csv` — Shared 100-stock Nifty 100 ISIN & 10-sector map
- `docs/REPO_MAP.md` — File-by-file architecture, package boundaries, and import/export guide
- `docs/LESSONS_LEARNED.md` — Permanent categorized mistake register & 10-rule pre-ship checklist
- `docs/BUILD_JOURNAL.md` — Chronological build-in-public story (`2026-11-13`..`2026-12-11`)
- `docs/archive/` — Historical `BUILD.md`, `plan.md`, `CODEBASE_INDEX.md`, `CODE_HEALTH_REPORT.md`
- `tools/export_package.py` — Standalone package exporter (`--list`, `<pkg> --out <dir>`)
- `tools/daily_health_check.py` / `tools/run_health_check.bat` — AST, safety, dependency & index generator
- `packages/groww_research/` — Read-only Groww Trading API v1 client, CLI & Stdio MCP (`client.py`, `__init__.py`, `__main__.py`, `tests/`)
- `packages/market_intel_db/` — 7-tab Market Intelligence Google Sheets DB, 2Y ETL, 2-layer CA adjuster & HTML dashboard (`core.py`, `fetchers.py`, `sync_sheets.py`, `phase1..5*.py`, `sector_study_dashboard.html`, `Code.gs`, `tests/`)
- `packages/market_sentiment/` — 22-module market sentiment pipeline, 60d S3 RAM cache, AWS CodeBuild & notebook (`run_pipeline.py`, `shared.py`, `registry.json`, `buildspec.yml`, `modules/`, `market_sentiment_v1.ipynb`, `tests/`)
- `packages/intraday_engine/` — Paper/Analyze intraday engine (`engine/`, `context_engine/`, `strategies/`, `vendor/` read-only, `data/`, `tests/`, `docs/`, `PROGRESS.md`)

## Entry Points & Commands
- **All Tests:** `python -m pytest -q`
- **Health Check:** `python tools/daily_health_check.py` (or `tools\run_health_check.bat`)
- **Export Package:** `python tools/export_package.py <package> --out <dest_dir>`
- **Intraday Engine App:** `cd packages\intraday_engine && python -m engine.app` (or `start_engine.bat`) -> `http://127.0.0.1:8800/`
- **Daily Context CLI:** `cd packages\intraday_engine && python -m context_engine.runner`
- **5-Yr Validation:** `cd packages\intraday_engine && python -m context_engine.step4_validate_5yr --backfill-years 5` (or `--quick`)
