# BACKLOG — `sunil_backtesting`

## P0
- [DONE] Integrate 3-Tier NSE Quant Context (`context_engine/`), 2-Button `:8800` UI (`1. Initialize Day` + `2. Save Snapshot Photo`), `strategies/vwap_fade.py`, OpenRouter `.env` alignment, and NSE common-date fix.
- [DONE] Live Groww Market Research connection (`scripts/groww_research.py` + `groww-research` MCP): verified live auth (`expiry: 2026-11-27T06:00:00`) and 5-day candle fetch.
- [DONE] `2026-11-26` Forecast vs. Actual Market Reality Audit & PNG Dashboard (`testing_market_sentiment/output/actual_market_audit_2026-11-26.png`).
- [DONE] Deploy AWS CodeBuild `market-sentiment-0845` + EventBridge Scheduler `market-sentiment-0845-ist` (`08:45 IST` Mon–Fri) + SSM `SecureString` keys -> S3 `sunil-trading-signals/market_sentiment/`.
- [DONE] Upgrade Module 05 to 60-day S3 RAM-only `.csv.gz` cache (`market_sentiment/cache/`) & Module 16 to `EMA-20/50`, `MACD`, `RSI(14)` overbought guard, `ATR%`, `ADX`, 20d `RVOL`/Delivery, and FII 1D/5D OI change.
- [DONE] Build 4-tab `Market Intelligence Database` Google Sheet (`1tWQWKNEG6-KvFE7Qv3X4WEHWsXsj5n9nwHzHKcrJTyg`) with 1-year static backfill (`2025-12-09`..`2026-12-08`), `Weekly_Summary` dynamic formulas, `Code.gs` Apps Script, and `scripts/market_intel_sheets/` CLI.
- [DONE] DB Expansion Phase 1: Extend `Global_Daily` (`501`), `India_Daily` (`496` incl. 3 weekend sessions), `Sector_Daily` (`496`) backward to `2024-12-09` sorted ascending, rebuild `Weekly_Summary` (`104` weeks, `0` errors), and create `Sector_OHLC` (`5,952` rows).
- [DONE] DB Expansion Phase 2: Build `Sector_Composition` (`183` rows, `178` unique stocks across `11` sectors, legacy/continuity mappings, explicit `UNAVAILABLE_FREE_SOURCE` weight status).
- [DONE] DB Expansion Phase 3: Acquire `496`-day NSE Bhavcopy `Stock_Daily` (`87,565` rows, `178` symbols, 2-layer Yahoo-plateau + NSE-SPOS CA adjustment for `23` corporate actions, `36` chunks uploaded).
- [DONE] DB Expansion Phase 4: Full cross-tab Data Quality Validation Gate & Coverage Report (`phase4_validate_db.py` -> `PASS`, `0` errors across all `7` live tabs).
- [DONE] DB Expansion Phase 5: Built upgraded 2Y `sector_study_dashboard.html` (`432,220` bytes) with Volatility, Max Drawdown, ATR(14), Turnover, Weighted/Median RVOL, and `178`-stock scanner (`13/13` tests + `node --check` pass).
- [DONE] GitHub Public-Release Audit & Packaging: Mined repo + chat mistakes into `LESSONS_LEARNED.md`, authored `README.md` & `BUILD_JOURNAL.md`, added `.env.example`, parameterized S3/Sheet/path literals, and untracked `scan_archive/` bloat.
- [DONE] Modular Restructure (Phases 1–3): Reorganized repo into `packages/{groww_research,market_intel_db,market_sentiment,intraday_engine}`, `shared_data/`, `docs/`, `tools/`, added `pyproject.toml`, per-package `README.md`/`requirements.txt`, `docs/REPO_MAP.md`, and `tools/export_package.py`.
- [TODO] Phase 4 Restructure: Add unit tests + dry-export smoke test for `tools/export_package.py`, update AWS CodeBuild buildspec path + local `mcp_config.json`, then commit & push `main`.
- [TODO] Re-authenticate Groww session in OpenAlgo Desktop (`http://127.0.0.1:5000`) so Steps 1–3 work alongside `intraday-engine/`.
- [TODO] Decide & plan next phase: run 5-year NSE EOD backfill (`python -m context_engine.step4_validate_5yr --backfill-years 5`) to evaluate Gates 1–5 across `>= 1,000` trading days, and evaluate optional Groq news discovery design.
- [IN_PROGRESS] Restart `start_engine.bat`, run 7-day Dry Run date range (from `09:15`), and commit new `context_engine/` + UI changes once reviewed.
- [TODO] Review `pdh_breakout_v1.002.py` `HG2` (`max_chase_atr`) scale with `atr_5m` after fresh dry-run output.

## P1
- [TODO] Add deterministic backtest regression test on a fixed historical slice (verifying Sharpe, max drawdown, win rate, trade log).
- [TODO] Implement Phase 5: EOD LLM day report and shadow comparison (`BUILD.md`).

## P2
- [TODO] Split pre-existing oversized modules (`engine/page.html`, `engine/session.py`, `engine/s3_archive.py`, `engine/dryrun.py`).
