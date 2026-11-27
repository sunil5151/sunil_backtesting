# PROGRESS — `sunil_backtesting`

> Rolling log (keep last 10–15 entries; archive older entries). Format: `Change`, `Result/Error`, `Next`.

## 2026-11-16 — Boot Protocol & Project Context Init
- **Change:** Added Project Boot Protocol to global `C:\Users\sunil\.gemini\config\GEMINI.md`; created project `GEMINI.md` and `.ai/{INDEX,STATE,BACKLOG,PROGRESS}.md`.
- **Result/Error:** Verified `pytest intraday-engine/intraday-engine/tests -q` passes (`11 passed in 6.58s`).
- **Next:** Review uncommitted `macro_*` / `tests/` changes or start Phase 5 tasks from `BACKLOG.md`.

## 2026-11-16 — Cross-IDE Boot & Token Guard
- **Change:** Added `AGENTS.md`, `.github/copilot-instructions.md`, and the `MACRO_DRYRUN_*.md`/`*.pdf`/`scan_archive/` read-block rule in `GEMINI.md`.
- **Result/Error:** All three files written cleanly.
- **Next:** Review uncommitted `macro_*` / `tests/` changes or pick next item from `.ai/BACKLOG.md`.

## 2026-11-20 — Strategy Socket UI/Backend Fix & v1_1 Adapter
- **Change:** Fixed `page.html` dropdown auto-reset and silent plug/upload errors, raised `ui.py` `MAX_BODY` to 1 MB, updated `socket_manager.py`/`session.py` blocked status & per-case symbols, deleted truncated `pdh_breakout_v1.0002.py`, added `Strategy` socket adapter to `pdh_breakout_v1_1.py`, added `tests/test_socket_manager.py`, and refreshed `CODEBASE_INDEX.md`/`.ai/`.
- **Result/Error:** `pytest` passed (`17 passed in 3.06s`); `node --check` on `page.html` JS exited `0`; `daily_health_check.py` exited `0` (`41/41` valid).
- **Next:** Restart `start_engine.bat` and plug `strategies/pdh_breakout_v1_1.py` in UI, or review/commit pending changes.

## 2026-11-20 — Adapt User's `pdh_breakout_v1.002.py` to Socket Contract
- **Change:** Added socket metadata constants (`MARKET_TYPE`, `REGIMES`, `SIDES`, `CHOPPY_TREATMENT`, `TRENDING_TREATMENT`, `CHECKS_SCHEMA`) and `Strategy` adapter (`evaluate_signal`, `on_bar`, `on_exit_check`) to `strategies/pdh_breakout_v1.002.py`; updated `tests/test_socket_manager.py`, `.ai/INDEX.md`, `.ai/STATE.md`, and `CODEBASE_INDEX.md`.
- **Result/Error:** `pytest` passed (`17 passed in 3.53s`); `daily_health_check.py` exited `0` (`41/41` valid); `qualify_strategy_file` on `pdh_breakout_v1.002.py` passed `6/6` (`R:R=1:2.00`).
- **Next:** Plug `strategies/pdh_breakout_v1.002.py` in the Strategy & Socket UI.

## 2026-11-20 — Patch Engine Bugs #1–#6 & `v1.002` Adapter
- **Change:** Wired 5m `atr_5m`, `raw_regime`, `adx_14`, `sector_rs_pct`, `open_positions_count`, `max_open_positions`, `available_capital`, and deterministic `bar_index` across `bars.py`, `dryrun.py`, `session.py`, `socket_manager.py`, and `pdh_breakout_v1.002.py`; fixed `finalize_signal_checks(strategy_passed=...)`, `scanner.py` `exclude_symbols`, `portfolio.py` duplicate gate order, `dryrun.py` 30d fetch window, and `s3_archive.py`/`macro_*`/`page.html` labels; added `tests/test_engine_bugfixes.py`.
- **Result/Error:** `pytest` passed (`23 passed in 3.26s`); `daily_health_check.py` exited `0` (`51 files scanned | 0 syntax errors`); `page.html` `node --check` OK.
- **Next:** Restart `start_engine.bat` and re-run 2026-11-19 dry run to inspect Phase 2 strategy behavior (`HG2` `max_chase_atr` vs `atr_5m`).

## 2026-11-20 — Multi-Day Dry Run Date Range Support
- **Change:** Added `engine/dryrun_range.py` (`resolve_date_range`, `resolve_target_days`, no-lookahead `build_day_levels`, `reset_strategy_day_state`, `aggregate_multiday_summary`), updated `engine/dryrun.py` to fetch 5m bars once and replay day-by-day with daily isolation, added `GET /api/signals` + range validation in `engine/ui.py` & `engine/session.py`, updated `engine/page.html` (`From Date`/`To Date` picker, Quick Range presets, Day-by-Day breakdown table, signal day filter/pagination), and added `tests/test_dryrun_multiday.py`.
- **Result/Error:** `pytest` passed (`28 passed in 8.77s`); `daily_health_check.py` exited `0` (`52 files scanned | 0 syntax errors`); `page.html` JS `node --check` exited `0`.
- **Next:** Restart `start_engine.bat`, hard-refresh `http://127.0.0.1:8800/`, and run a 7-day Dry Run range from `09:15`.

## 2026-11-25 — 3-Tier Quant Context, 2-Button Snapshot UI & OpenRouter/.env Fixes
- **Change:** Built `context_engine/` (Steps 1A–4, `runner.py`, `snapshotter.py`), `config/nifty100_isin_map.csv`, `strategies/vwap_fade.py`, `engine/context_bridge.py`, and `:8800` UI 2-button workflow (`1. Initialize Day` + `2. Save Snapshot Photo` + 3-Tier Context card); aligned `OPENROUTER_API_KEY` across `.env` files, fixed NSE common-date alignment & `stock_rs_vs_sector`, updated `requirements.txt` & `daily_health_check.py`, and added `tests/test_quant_context.py`.
- **Result/Error:** `pytest` passed (`36 passed in 9.49s`); JS `node --check` OK; `daily_health_check.py` `66 files | 0 syntax/safety/req errors`; live `context_engine.runner` `ok=True` (`2026-11-25`, OpenRouter `OK`, `10` sectors, `100` stocks); live Playwright snapshot `SNAP_2026-11-25_20-00-05_Live_Smoke.png` (`195,403` bytes); `step4_validate_5yr --quick` ran on `104` days (`2/5` gates, Shadow Mode).
- **Next:** Await user decision on 5-year NSE backfill (`--backfill-years 5`), Gate 2/4/5 factor tuning if needed, and optional Groq news discovery planning.

## 2026-11-25 — Align `OPENALGO_API_KEY` Across `.env` Files
- **Change:** Synced `OPENALGO_API_KEY` from root `.env` into `intraday-engine/intraday-engine/.env` so `load_config()` and `reload_api_key()` no longer load a stale key; updated `.ai/STATE.md` and `.ai/PROGRESS.md`.
- **Result/Error:** `OALink.heartbeat()` -> `kind='ok'`, `reachable=True`, `key_ok=True`, `analyze_on=True` (`11.5 ms`); `funds()` -> `availablecash=99972.8`; `quotes()` -> `NIFTY=25819.25`, `RELIANCE=1373.9`.
- **Next:** Start `start_engine.bat` (or `python -m engine.app`) and hard-refresh `http://127.0.0.1:8800/`.

## 2026-11-25 — Isolated Market Sentiment Lab Notebook (`v1`)
- **Change:** Created `testing_market_sentiment/market_sentiment_v1.ipynb` (17 cells: centralized blank `API_KEYS` + `ENABLE_APIS` toggles in Cell 2, 14 individual API cells covering OpenAlgo Quotes/OptionChain/Greeks/Depth, Direct Groww, NSE Archives, Yahoo Macro/Crude, FRED, NSE Filings, GDELT, RSS, NewsData, Marketaux, local FinBERT, OpenRouter, plus Final Master Sentiment Matrix cell); updated `.ai/{INDEX,STATE,PROGRESS}.md`.
- **Result/Error:** Validated `nbformat=4.5` JSON and AST syntax across all 16 Python cells without executing live API calls or touching `intraday-engine/`.
- **Next:** User fills desired keys in Cell 2 of `market_sentiment_v1.ipynb` and runs locally to inspect standalone & combined sentiment matrices.

## 2026-11-25 — Fix Groww Dual-Key Auth & Audit All 14 APIs in `market_sentiment_v1.ipynb`
- **Change:** Implemented `get_groww_access_token()` (`POST /v1/token/api/access` with `GROWW_API_KEY` + SHA-256 checksum of `GROWW_ACCESS_SECRET + timestamp`, plus manual `GROWW_ACCESS_TOKEN` & `.env` fallback), upgraded Step 4 to batch `/v1/live-data/ltp` + `/v1/live-data/ohlc` via shared `compute_equity_market_score()`, and fixed Step 1 NaN/missing-symbol bugs, Step 3 silent failure on `syntheticfuture` errors, Step 6/8/9/11/14 guards.
- **Result/Error:** Full notebook verification passed 7 live APIs (`4_groww_direct_api`, `5_nse_eod_archives`, `6_yahoo_global_macro`, `7_fred_us_macro`, `8_exchange_corp_filings`, `10_indian_news_rss`, `14_openrouter_llm_scorer` -> composite `+0.0999`); Steps 1–3 (`OpenAlgo`) returned `HTTP 500` due to expired Groww session inside OpenAlgo Desktop; Step 9 (`GDELT`) failed (`429`/`ReadTimeout`); Steps 11–13 `SKIPPED_OFF`.
- **Next:** Re-login Groww inside OpenAlgo Desktop (`127.0.0.1:5000`), flip `4_groww_direct_api` back to `False` if avoiding duplicate feed count, and move plaintext keys from `market_sentiment_v1.ipynb` into `.env`.

## 2026-11-25 — Move Notebook Keys to `.env`, Execute Notebook & Capture Screenshot
- **Change:** Synced `GROWW_API_KEY`, `GROWW_ACCESS_SECRET`, and `FRED_API_KEY` (alongside `OPENALGO_API_KEY` & `OPENROUTER_API_KEY`) into root `.env`, cleared all plaintext keys from Cell 2 of `market_sentiment_v1.ipynb`, added recursive parent `.env` loading (`override=True`), and executed all 16 code cells via `jupyter_client` saving outputs in the `.ipynb`.
- **Result/Error:** 7/14 APIs `OK` (composite `+0.1070 NEUTRAL`, `CONFLICTED / SELECTIVE ONLY`); Steps 1–3 `ERROR` (`OpenAlgo` Groww session expired); Step 9 (`GDELT`) `ERROR` (`HTTP 429`); Steps 11–13 `SKIPPED_OFF`; captured Playwright screenshots of final matrix and full output.
- **Next:** Re-login Groww inside OpenAlgo Desktop (`http://127.0.0.1:5000`) when ready to restore Steps 1–3.

## 2026-11-25 — Nifty-100 + 5d EOD + Light Red/Green Dashboard (`4 → 3 → 2`) in `market_sentiment_v1.ipynb`
- **Change:** Upgraded `market_sentiment_v1.ipynb` to track all 100 Nifty-100 stocks (`config/nifty100_isin_map.csv`) via Groww batch LTP/OHLC + last 5 NSE EOD sessions (`Trend`, `RS`, `RVOL+Dlv`, `1D%`) + OpenRouter sector/stock news & Morning Brief, added `SHOW_API_AUDIT_TABLE = False` (default off), and replaced dark printouts with a light Green/Red HTML dashboard ordered `4 (Sectors | Nifty-100) → 3 (Sources) → 2 (Pillars)`.
- **Result/Error:** Executed all 16 code cells via `ipykernel` (`7/7` enabled APIs `OK`, `71 Adv / 29 Dec` across Nifty-100, `5d` EOD `2026-11-18..2026-11-25`, OpenRouter `6` sectors & `4` stocks); saved outputs in `.ipynb`, exported CSV/JSON, and captured `market_sentiment_v2_dashboard.png`.
- **Next:** Flip `SHOW_API_AUDIT_TABLE = True` in Cell 2 anytime API debugging is needed, or re-login Groww in OpenAlgo Desktop to enable Steps 1–3.

## 2026-11-26 — Auto-Save Timestamped Dashboard PNG in `testing_market_sentiment/output/`
- **Change:** Added `SAVE_DASHBOARD_PNG = True` in Cell 2 and subprocess Playwright screenshot capture in Cell 16 of `testing_market_sentiment/market_sentiment_v1.ipynb` (avoiding Jupyter asyncio loop conflicts) saving `dashboard_latest.html` and `sentiment_dashboard_YYYY-MM-DD_HH-MM-SS.png` into `testing_market_sentiment/output/`.
- **Result/Error:** Executed all 16 code cells via `ipykernel`; verified `[PNG Saved] ...\testing_market_sentiment\output\sentiment_dashboard_2026-11-26_01-28-01.png` (`402,123` bytes) alongside CSV/JSON exports.
- **Next:** Run `market_sentiment_v1.ipynb` anytime; each run automatically saves a new timestamped PNG inside `testing_market_sentiment/output/`.


## 2026-11-26 — Option B Read-Only Groww Research Client & Stdio MCP Server
- **Change:** Created `scripts/groww_research.py` (read-only `/v1/token/api/access` approval/TOTP auth with token caching & secret redaction, `candles`, `quote`, `ltp`, `ohlc`, `option-chain`, and Stdio JSON-RPC MCP server) + `scripts/test_groww_research.py`; registered `groww-research` in `C:\Users\sunil\.gemini\config\mcp_config.json`; updated `.ai/{INDEX,STATE,BACKLOG,PROGRESS}.md`.
- **Result/Error:** `pytest scripts/test_groww_research.py -q` (`3 passed in 0.54s`), `daily_health_check.py` (`68 files | 0 syntax errors`); live `auth-check` returned `HTTP 403: Session approval required before generating token`.
- **Next:** User approves today's Groww API session in Groww Web (or sets `GROWW_TOTP_SECRET` in `.env`), then re-run `python scripts/groww_research.py auth-check` and sample 5-day candle fetch.


## 2026-11-26 — Live Groww Research Connection Verified
- **Change:** Re-ran `scripts/groww_research.py auth-check` and `candles RELIANCE --days 5 --interval 1440` after user approved the Groww Web API session; updated `.ai/{STATE,BACKLOG,PROGRESS}.md`.
- **Result/Error:** `auth-check` returned `connected: true` (`source: approval`, `expiry: 2026-11-27T06:00:00`); `candles` returned `status: SUCCESS` with 3 daily candles (`2026-11-23`..`2026-11-26`, latest close `1396.2`).
- **Next:** Ready for user's market research questions via `scripts/groww_research.py` / `groww-research` MCP.


## 2026-11-26 — Actual Market Reality Fetch & Forecast Post-Mortem Dashboard (`2026-11-26`)
- **Change:** Pulled `2026-11-26` `1d` candles for `100/100` Nifty-100 stocks + `9` official NSE sector indices + `75` `NIFTY` `5m` bars + `INDIAVIX` via `scripts/groww_research.py`; audited `9` scored sectors & `26` scored stocks (excluding `NaN` fields) and rendered `testing_market_sentiment/output/actual_market_audit_2026-11-26.{html,png,json}`.
- **Result/Error:** `0` API errors (`596,230`-byte PNG); `NIFTY` `+0.25%` (`O->C +0.04%`), `Breadth 44 Adv / 56 Dec`, Sector hits `2/9` (`rho=-0.597`), Stock hits `5/26` (`21` bullish `5/21` avg `-0.36%`; `5` bearish `0/5` avg `+1.29%`, `rho=-0.470`).
- **Next:** Decide whether to prevent news-only `TREND_LONG` firing when price/EOD/breadth modules (`04`/`05`) are offline or add opening-gap exhaustion guard.


## 2026-11-26 — Option 2 AWS CodeBuild + EventBridge Automation Files
- **Change:** Created `testing_market_sentiment/requirements_aws.txt` and `testing_market_sentiment/buildspec.yml` (`run_pipeline.py --on 05 06 07 08 10 20 --off 01 02 03 04 13 18 19` + `aws s3 sync` to `s3://${S3_BUCKET_NAME}/market_sentiment/YYYY-MM-DD/`); updated `.ai/{INDEX,STATE,PROGRESS}.md`.
- **Result/Error:** `daily_health_check.py` and `test_pipeline.py` verified locally; ready for AWS CodeBuild + EventBridge Scheduler (`cron(45 8 ? * MON-FRI *)` `Asia/Kolkata`) setup.
- **Next:** User creates S3 source zip/GitHub link, AWS CodeBuild project, and EventBridge Scheduler target, then triggers one test build.


## 2026-11-26 — Deployed & Verified AWS CodeBuild + EventBridge (`ap-south-2`)
- **Change:** Hardened `testing_market_sentiment/modules/m22_output_dashboard.py` Chromium flags (`--no-sandbox`, `--disable-dev-shm-usage`) and `testing_market_sentiment/buildspec.yml` (`shell: bash`, `set -eu`, SSM parameter-store, S3 `YYYY-MM-DD/` + `latest/`); stored `/market-sentiment/{OPENROUTER_API_KEY,FRED_API_KEY}` in SSM `SecureString`, created IAM roles (`MarketSentimentCodeBuildRole`, `MarketSentimentSchedulerRole`), CodeBuild `market-sentiment-0845`, and EventBridge `market-sentiment-0845-ist` (`cron(45 8 ? * MON-FRI *)`, `Asia/Kolkata`).
- **Result/Error:** Initial build hit `set: Illegal option -o pipefail` in `POST_BUILD`; fixed to `set -eu` + `shell: bash`; retry build `market-sentiment-0845:5231ba4f-3d28-4d6e-8967-fc042d8131f2` `SUCCEEDED` and uploaded `sentiment_dashboard_2026-11-26_22-57-04.png` (`499,145` bytes) + HTML/JSON/CSVs to `s3://sunil-trading-signals/market_sentiment/{2026-11-26,latest}/`.
- **Next:** Monitor tomorrow's automated `08:45 IST` run in S3, or apply Priority 2 forward-catalyst filter fixes in `m20`/`m21`.

## 2026-11-27 — Fix News Weight Inflation in `m21_aggregator_matrix.py`
- **Change:** Added `min_weight` guard to `nan_weighted_mean()` in `testing_market_sentiment/shared.py` (called with `min_weight=0.25` in `m21_aggregator_matrix.py`), capped Pillar D at 10% weight when quant pillars A/B/C are absent, and required `has_quant_pillar` for `TREND_LONG`/`TREND_SHORT`.
- **Result/Error:** `python -m pytest testing_market_sentiment/test_pipeline.py -q` passed (`5 passed in 2.13s`).
- **Next:** Enable desired quant modules in `testing_market_sentiment/registry.json` or deploy updated pipeline.

## 2026-11-27 — Enable Modules 05–12 in `registry.json`
- **Change:** Flipped `"enabled"` from `false` to `true` for modules `05` through `12` in `testing_market_sentiment/registry.json`.
- **Result/Error:** Verified `05`–`12` all `True`; `pytest testing_market_sentiment/test_pipeline.py -q` passed (`5 passed`).
- **Next:** Run `run_pipeline.py` or trigger AWS CodeBuild if deploying live.

## 2026-11-27 — S3 RAM-Only 60d Cache (Module 05) & Quant Indicators (Module 16)
- **Change:** Added `boto3` RAM-only `.csv.gz` S3 cache helpers (`shared.py`, `requirements_aws.txt`, `buildspec.yml`, `registry.json`), upgraded `m05_fetch_nse_eod.py` (60d OHLCV+FII cache, 0 local disk), upgraded `m16_math_nse_eod_factors.py` (`EMA-20/50`, `MACD`, `RSI-14` guard, `ATR%`, `ADX-14`, 20d `RVOL`/Deliv, FII 1D/5D), exposed `RSI`/`ATR%` in `m21`/`m22` + `--no-save` in `run_pipeline.py`, and added tests in `test_pipeline.py`.
- **Result/Error:** `pytest testing_market_sentiment/test_pipeline.py -q` (`7 passed in 2.61s`); live seed uploaded `154.5 KiB` (`60d`: `2026-08-28..2026-11-26`) to S3 (`35.9s`), repeat run hit cache (`+new=0`, `4.05s`) with `0` local files; `daily_health_check.py` (`68 files | 0 syntax errors`).
- **Next:** Commit & push/sync updated `testing_market_sentiment/` source to AWS CodeBuild S3 source when ready so the `08:45 IST` cloud job uses the new 60-day indicators.

## 2026-11-27 — Zero-Disk Timestamped S3 Output Upload (`test_runs/`)
- **Change:** Added `s3_put_bytes` (`shared.py`), updated `m22_output_dashboard.py` to render PNG via temporary memory-only lifecycle and upload all 6 timestamped files (`PNG/HTML/JSON/3 CSVs`) directly to `market_sentiment/test_runs/YYYY-MM-DD/YYYY-MM-DD_HH-MM-SS/`, set `SAVE_OUTPUT_FILES=false` + `UPLOAD_OUTPUTS_TO_S3=true` in `registry.json`, added `--save-local`/`--no-s3-upload` in `run_pipeline.py` & `buildspec.yml`, and added `test_m22_direct_s3_upload_zero_local_files` in `test_pipeline.py`.
- **Result/Error:** `pytest testing_market_sentiment/test_pipeline.py -q` (`8 passed in 3.80s`); live run uploaded 6 files to `s3://sunil-trading-signals/market_sentiment/test_runs/2026-11-27/2026-11-27_10-33-09/` (`local=0, s3=6`); `git status` clean in `output/`; `daily_health_check.py` OK (`68 files | 0 syntax errors`).
- **Next:** Delete test runs anytime from `s3://sunil-trading-signals/market_sentiment/test_runs/` and sync updated code to AWS CodeBuild (`market-sentiment-0845`) when ready.
