# Build Journal — From Local Paper Engine to Cloud Quant & Market Intel Lab

A chronological log of what I built in `sunil_backtesting` between **Nov 13 and Dec 11, 2026**, how the architecture evolved, what broke along the way, and what I changed.

---

## Chapter 1 (`2026-11-13` – `2026-11-15`): Paper Intraday Engine & OpenAlgo Gateway
- **What I Built:**
  - Built a local Python intraday engine (`intraday-engine/intraday-engine/`) strictly locked to **OpenAlgo Analyze (paper) mode** (`http://127.0.0.1:5000`, WebSocket `ws://127.0.0.1:8765`).
  - Exposed a single-process local web UI at `http://127.0.0.1:8800/` (`engine/ui.py`, `engine/page.html`) designed to stay under `150 MB` RAM (`100–107 MB` observed).
  - Implemented Phases 1–4: live universe filtering (`104` NSE stocks -> `72` kept across `9` eligible sectors), 2-bar regime detection (`CHOPPY`, `TREND_UP`, `TREND_DOWN`), sector relative strength, 5m bar evaluation, paper sizing (`₹500` risk, `₹83,333` notional cap, `₹1,500` daily loss limit), `MIS` cost model (`₹20 + 18% GST` + statutory), `+1R` breakeven stops, `14:55` square-off, and Giant Macro MD/PDF reports.
  - Added `scripts/daily_health_check.py` to track syntax, module line counts, and repo health.
- **What Broke:**
  - `vendor/core/indicator_adapter.adx()` broke on OpenAlgo SDK `2.1.1` (3 arrays returned instead of 1 Series), and `vendor/core/sizing.*` defaulted to `qty=1` on failed calls (`F6`).
  - `dryrun.py` and `macro_report.py` grew monolithic, requiring modular extraction (`macro_compiler.py`, `macro_markdown.py`, `macro_pdf.py`).

## Chapter 2 (`2026-11-16` – `2026-11-20`): AI Context Protocol, Engine Bug Hunt & Multi-Day Dry Run
- **What I Built:**
  - Introduced `.ai/` (`INDEX.md`, `STATE.md`, `BACKLOG.md`, `PROGRESS.md`) + `GEMINI.md` + `AGENTS.md` to prevent context drift across sessions and block AI tools from reading multi-megabyte scan archives.
  - Adapted user strategy `strategies/pdh_breakout_v1.002.py` to the pluggable Strategy Socket contract (`qualify_strategy_file` `6/6` passed).
  - Built `engine/dryrun_range.py` with `From Date`/`To Date` UI controls and per-day level isolation (`PDH`/`PDL`/`ATR`).
- **What Broke:**
  - Selecting a 5-day dry-run bracket initially replayed only `1` day until `dryrun_range.py` was built.
  - Uploading strategy files in the `:8800` Socket UI hit silent `MAX_BODY` truncation and dropdown auto-reset bugs.
  - A read-only engine audit uncovered **6 confirmed bugs**, most critically **Daily ATR injected into 5m bars** (`Bug #1`), distorting `HG2` (`max_chase_atr`), alongside `finalize_signal_checks(strategy_passed=...)`, `scanner.py` `exclude_symbols`, and `portfolio.py` duplicate gate ordering. All 6 were patched and covered by `tests/test_engine_bugfixes.py` and `tests/test_dryrun_multiday.py`.

## Chapter 3 (`2026-11-24` – `2026-11-26`): 3-Tier Quant Context, 14-API Sentiment Lab & Reality Audit
- **What I Built:**
  - Built `context_engine/` (`step1a`–`step4` + `runner.py` + `snapshotter.py`) integrating NSE EOD archives, global macro, and OpenRouter LLM scoring into the `:8800` UI (2-button workflow + Playwright snapshots), plus `strategies/vwap_fade.py`.
  - Created an isolated Jupyter lab (`testing_market_sentiment/market_sentiment_v1.ipynb`) testing `14` APIs/sources: OpenAlgo Quotes/Options/Depth, Direct Groww API, NSE EOD, Yahoo Macro, FRED, NSE Filings, GDELT, Indian RSS, NewsData, Marketaux, local FinBERT, and OpenRouter.
  - Built `scripts/groww_research.py` — a read-only Groww Trading API v1 CLI and Stdio MCP server (`groww-research`) so live market reality could be queried independently.
- **What Broke:**
  - **Dual `.env` collision:** Root `.env` and `intraday-engine/intraday-engine/.env` held different `OPENALGO_API_KEY` values, causing silent connection failures until aligned.
  - **Groww Auth & OpenAlgo expiry:** Confusion over `GROWW_API_KEY` + SHA-256 checksum of `GROWW_ACCESS_SECRET + timestamp` and daily `06:00 IST` session approval (`HTTP 403` / `HTTP 500` inside OpenAlgo Desktop).
  - **The `2026-11-26` Reality Audit (Crucial Turning Point):** Audited our morning sentiment matrix against actual Groww candles (`100` Nifty-100 stocks + `9` sector indices + `75` NIFTY 5m bars). The market ended `+0.25%` (`44 Adv / 56 Dec`), while our bullish matrix scored only `2/9` sectors (`rho = -0.597`) and `5/26` stocks (`rho = -0.470`). Reason: quant modules were disabled, so Pillar D (LLM news) inflated to 100% weight and emitted false `TREND_LONG` calls.

## Chapter 4 (`2026-11-26` – `2026-11-27`): Fixing Weight Inflation & Deploying to AWS Cloud
- **What I Built:**
  - Fixed `nan_weighted_mean()` (`min_weight=0.25`), capped Pillar D at `10%` when quant pillars are absent, and required `has_quant_pillar` for `TREND_LONG`/`TREND_SHORT` (`commit a70f410`).
  - Modularized the notebook into `testing_market_sentiment/modules/m01`–`m22` orchestrated by `run_pipeline.py` and `registry.json`.
  - Added a **60-day S3 RAM-only `.csv.gz` cache** in `m05_fetch_nse_eod.py` (`154.5 KiB` compressed, `4.05s` warm cache run, `0` local disk writes) and expanded `m16` with `EMA-20/50`, `MACD`, `RSI-14` overbought guard, `ATR%`, `ADX-14`, 20d `RVOL`/Delivery, and FII 1D/5D OI.
  - Deployed to **AWS CodeBuild (`market-sentiment-0845`) + EventBridge Scheduler (`08:45 IST` Mon–Fri)** in `ap-south-2` with AWS SSM `SecureString` keys and direct S3 uploads.
- **What Broke:**
  - Initial CodeBuild failed with `set: Illegal option -o pipefail` (CodeBuild defaults to `/bin/sh`, fixed with `shell: bash` + `set -eu`).
  - Containerized Chromium crashed until `--no-sandbox` and `--disable-dev-shm-usage` were added to `m22_output_dashboard.py`.
  - Project-level `PIPELINE_ARGS` overrides risked breaking `post_build` S3 sync until `--save-local --no-s3-upload` was pinned in `buildspec.yml` (`commit 3fa2fc8`).

## Chapter 5 (`2026-12-09` – `2026-12-11`): 2-Year Market Intelligence DB & Public Release
- **What I Built:**
  - Built `scripts/market_intel_sheets/` — a 5-phase ETL and 7-tab Google Sheet (`Market Intelligence Database`) + Apps Script (`Code.gs`) covering `496` NSE sessions (`2024-12-09`..`2026-12-08`): `Global_Daily` (`501`), `India_Daily` (`496`), `Sector_Daily` (`496`), `Weekly_Summary` (`104` weeks, `0` errors), `Sector_OHLC` (`5,952` rows), `Sector_Composition` (`183` rows / `178` symbols), and `Stock_Daily` (`87,565` rows).
  - Implemented a 2-layer corporate-action adjuster (`phase3_stock_daily.py`) adjusting `23` splits, bonuses, and demergers, plus a cross-tab `Phase 4` validation gate (`PASS`).
  - Rebuilt `sector_study_dashboard.html` (`432,220` bytes) with 2Y/1Y Volatility, Max Drawdown, ATR(14), correlations, turnover/RVOL, and a 178-stock scanner.
  - Completed a full secret/PII audit, parameterized hardcoded identifiers, cleaned git bloat, and published `README.md`, `LESSONS_LEARNED.md`, and this journal.
- **What Broke:**
  - `fredgraph.csv` timed out (switched to official `FRED` API + NY Fed EFFR).
  - `3` special NSE weekend sessions were initially missed (`493 -> 496` days).
  - Raw Bhavcopy had `23` unadjusted split/bonus/demerger price cliffs (`-50%` to `-90%`), fixed before Phase 4 validation passed.

---

## Key Takeaways for Other Builders

1. **Audit against real market outcomes early.** My `2026-11-26` reality check exposed a silent 100% news-weight bug that unit syntax checks never caught.
2. **Data hygiene beats fancy models.** Corporate-action adjustment, special trading-day calendars, and strict `Bar close <= eval time` no-lookahead rules matter more than adding another LLM prompt.
3. **Never confuse "clean ETL" with "profitable edge."** Keep unproven context factors in **Shadow Mode** until out-of-sample gates pass.
4. **Publish the mistakes, not just the screenshots.** Documenting `HTTP 403` expiries, `set -o pipefail`, and negative-correlation post-mortems makes engineering work repeatable and credible.
