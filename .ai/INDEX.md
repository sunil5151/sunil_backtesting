# INDEX — `sunil_backtesting`

## Directory Tree (Key Paths)
- `README.md` / `LESSONS_LEARNED.md` / `BUILD_JOURNAL.md` — Public GitHub overview, categorized mistake register, and chronological build story
- `.env.example` — Sanitized root environment variable template (OpenAlgo, Groww, OpenRouter, FRED, AWS S3, Market Intel Sheets)
- `GEMINI.md` — Project-specific trading, safety, and command rules
- `BUILD.md` — Build phases and architecture constraints
- `plan.md` — Portable Master Plan + integration notes (`OpenAlgo`, `:8800` UI, `14:55` square-off, SciPy validation)
- `CODEBASE_INDEX.md` / `CODE_HEALTH_REPORT.md` — Optional on-demand module stats (`scripts/daily_health_check.py`)
- `scripts/daily_health_check.py` — Health check & index generator (`run_health_check.bat`)
- `scripts/groww_research.py` — Read-only Groww Trading API v1 research client, CLI, and Stdio MCP server (`auth-check`, `candles`, `quote`, `ltp`, `ohlc`, `option-chain`, `mcp`)
- `scripts/test_groww_research.py` — Offline unit tests for `scripts/groww_research.py`
- `scripts/market_intel_sheets/` — 7-tab Market Intelligence Google Sheets builder, 2Y ETL & dashboard (`core.py`, `fetchers.py`, `sync_sheets.py`, `phase1_sector_ohlc.py`, `phase2_sector_composition.py`, `phase3_stock_daily.py`, `phase4_validate_db.py`, `phase5_build_dashboard.py`, `dashboard_template.py`, `sector_study_dashboard.html`, `Code.gs`, `README.md`)
- `scripts/test_market_intel_sheets.py` — Unit tests for `scripts/market_intel_sheets/` (`13` tests)
- `testing_market_sentiment/market_sentiment_v1.ipynb` — Isolated step-by-step Market Sentiment API Lab & Matrix v1 notebook (plus `run_pipeline.py`, `buildspec.yml`, `requirements_aws.txt` for AWS CodeBuild)
- `intraday-engine/intraday-engine/` — Main Python application root
  - `config/nifty100_isin_map.csv` — 100 Nifty 100 symbols mapped to ISIN, 10 NSE sectors, and engine symbols
  - `context_engine/` — 3-Tier Quant Context & Snapshot package (`settings.py`, `universe_builder.py`, `step1a_nse_archives.py`, `step1a_global_macro.py`, `step1b_fetch_text.py`, `step2a_quant_matrix.py`, `step2b_openrouter_scorer.py`, `step3_context_builder.py`, `step4_validate_5yr.py`, `runner.py`, `snapshotter.py`)
  - `engine/` — Core runtime (`app.py`, `config.py`, `oa.py`, `feed.py`, `bars.py`, `levels.py`, `regime.py`, `sector.py`, `scanner.py`, `portfolio.py`, `exits.py`, `orders.py`, `dryrun.py`, `dryrun_range.py`, `session.py`, `store.py`, `ui.py`, `page.html`, `context_bridge.py`, `macro_report.py`, `macro_compiler.py`, `macro_markdown.py`, `macro_pdf.py`, `s3_archive.py`, `socket_manager.py`)
  - `strategies/` — Strategy plugs (`pdh_breakout.py`, `pdh_breakout_v1.002.py`, `orb_breakout.py`, `vwap_fade.py`)
  - `vendor/core/` — Read-only shared execution/cost/risk/loader helpers
  - `data/` — `sector_map.json`, `universe_clean.json`, `engine.db`, `scan_archive/`, `quant_context/` (gitignored)
  - `tests/` — Pytest suite (`test_pdh_breakout_overhaul.py`, `test_socket_manager.py`, `test_engine_bugfixes.py`, `test_dryrun_multiday.py`, `test_quant_context.py`)
  - `docs/` — `ARCHITECTURE_v2.md`, `STRATEGY_SPEC_v2.md`, `STRATEGY_SOCKET.md`
  - `PROGRESS.md` — Detailed Phase 1–4 verification notes

## Entry Points & Commands
- **App:** `cd intraday-engine\intraday-engine && python -m engine.app` (or `start_engine.bat`) -> `http://127.0.0.1:8800/`
- **Daily Context CLI:** `cd intraday-engine\intraday-engine && python -m context_engine.runner`
- **5-Yr Validation:** `cd intraday-engine\intraday-engine && python -m context_engine.step4_validate_5yr --backfill-years 5` (or `--quick`)
- **Tests:** `python -m pytest intraday-engine/intraday-engine/tests -q`
- **Health Check:** `python scripts/daily_health_check.py` (or `run_health_check.bat`)
