# Lessons Learned & Mistake Register

> Permanent engineering, quant, data, and cloud post-mortem register mined from git commits, `.ai/PROGRESS.md`, `.specstory/`, and development sessions (`2026-11-13` to `2026-12-11`).
> Goal: **Never repeat the same mistake twice.**

---

## 1. Quant, Strategy & Signal Bias

### L1.1 — News-Weight Inflation Triggered False `TREND_LONG` Signals
- **Mistake / Symptom:** On `2026-11-26`, the market sentiment pipeline emitted bullish `TREND_LONG` bias while actual market breadth finished `44 Adv / 56 Dec`. Post-mortem audit ([actual_market_audit_2026-11-26.json](testing_market_sentiment/output/actual_market_audit_2026-11-26.json)) showed `2/9` sector hits (`rho = -0.597`) and `5/26` stock hits (`rho = -0.470`; 21 bullish picks averaged `-0.36%`, 5 bearish picks averaged `+1.29%`).
- **Root Cause:** Quant modules `01–12` were disabled (`false`) in `testing_market_sentiment/registry.json`. `nan_weighted_mean()` dropped `NaN` pillars and re-normalized remaining weights, inflating Pillar D (LLM news) to **100% effective weight** without a quant floor.
- **Fix Applied:** Added `min_weight=0.25` guard in `testing_market_sentiment/shared.py`, capped Pillar D at `10%` when quant pillars A/B/C are missing, and required `has_quant_pillar=True` before emitting `TREND_LONG` or `TREND_SHORT` (`m21_aggregator_matrix.py`, commit `a70f410`).
- **Never-Repeat Rule:** Never re-normalize missing signal pillars to 100%; missing quant data must cap conviction and downgrade directional calls to neutral/blocked.

### L1.2 — Daily ATR Injected Into 5-Minute Intraday Strategy (`Bug #1`)
- **Mistake / Symptom:** `strategies/pdh_breakout_v1.002.py` produced distorted `HG2` (`max_chase_atr`) rejections/passes during the `2026-11-19` dry run.
- **Root Cause:** The engine injected prior-day daily `ATR` into the per-bar strategy payload instead of 5-minute `atr_5m` alongside `raw_regime`, `adx_14`, and `sector_rs_pct`.
- **Fix Applied:** Wired true 5-minute `atr_5m` and deterministic `bar_index` across `bars.py`, `dryrun.py`, `session.py`, `socket_manager.py`, and `pdh_breakout_v1.002.py`, backed by regression tests in `tests/test_engine_bugfixes.py`.
- **Never-Repeat Rule:** Always explicitly suffix indicator timeframes (`atr_5m` vs `atr_1d`) and assert unit/scale sanity in strategy boundary tests.

### L1.3 — Broken Vendor Helper Assumptions (`indicator_adapter.adx()` & `sizing`)
- **Mistake / Symptom:** Early integration against `vendor/core/` failed with `ValueError` in `indicator_adapter.adx()` and unsafe `qty=1` position sizing on failed data calls (`F6`).
- **Root Cause:** OpenAlgo SDK `2.1.1` returned three arrays from `adx()`, which `indicator_adapter` tried to wrap as one Series; `vendor/core/sizing.py` silently returned `qty=1` instead of aborting when inputs failed.
- **Fix Applied:** Bypassed the broken adapter by calling `openalgo.ta.adx` directly and implemented strict sizing/risk gates in `intraday-engine/intraday-engine/engine/portfolio.py` that reject orders on missing/invalid inputs.
- **Never-Repeat Rule:** Never trust third-party/vendor fallback defaults (`qty=1`) for capital/risk math; fail closed (`qty=0`, reject) on any missing quote or stop distance.

### L1.4 — Confusing Pipeline Accuracy With Predictive Edge
- **Mistake / Symptom:** Early validation checks confirmed `1D% Diff = 0.00%` against EOD numbers, creating false confidence before forward-return testing.
- **Root Cause:** Verifying yesterday's data ingestion only proves ETL integrity, not predictive alpha.
- **Fix Applied:** Added `context_engine/step4_validate_5yr.py` (5 statistical gates; currently `2/5` gates on 104-day `--quick`, keeping `phase2_unlocked: false` in Shadow Mode) and built `scripts/market_intel_sheets/phase4_validate_db.py` separately as a data-quality gate.
- **Never-Repeat Rule:** Separate **Data Integrity Validation** (did we compute yesterday accurately?) from **Alpha Validation** (does the signal beat benchmark out-of-sample?).

---

## 2. Market Data, Corporate Actions & Calendars

### L2.1 — Unadjusted NSE Bhavcopy Price Cliffs (`23` Corporate Actions)
- **Mistake / Symptom:** Raw 2-year NSE `Stock_Daily` Bhavcopy showed apparent `-50%` to `-90%` overnight crashes across `BAJFINANCE`, `ADANIPOWER`, `ASHOKLEY`, `SIEMENS`, `TMPV`, `VEDL`, and others, breaking volatility, drawdown, and return calculations.
- **Root Cause:** NSE EOD Bhavcopy publishes unadjusted historical prices prior to stock splits, bonuses, and demergers.
- **Fix Applied:** Built a 2-layer corporate-action adjuster in `scripts/market_intel_sheets/phase3_stock_daily.py`: (1) Yahoo Finance split/bonus close-ratio plateaus with short-glitch absorption + (2) NSE `PREV_CLOSE` (`SPOS`) demerger catch (`23` CAs adjusted across `87,565` rows, max remaining overnight gap `-20.0%`).
- **Never-Repeat Rule:** Never run multi-month return, drawdown, or ATR backtests on raw NSE Bhavcopy without a corporate-action adjustment pass and an overnight-gap sanity audit.

### L2.2 — Missing NSE Special Weekend Trading Sessions
- **Mistake / Symptom:** Initial 2-year calendar alignment missed `3` valid NSE sessions (`2025-02-01` Budget Day, `2026-02-01`, `2026-11-08` Muhurat/special session), leaving `493` sessions instead of `496`.
- **Root Cause:** Calendar generator assumed Monday–Friday (`weekday < 5`) only.
- **Fix Applied:** Added `SPECIAL_WEEKEND_DATES` handling in `scripts/market_intel_sheets/phase1_sector_ohlc.py` and re-aligned all `7` tabs to `496` sessions (`Phase 4 Gate PASS`).
- **Never-Repeat Rule:** Never equate "Indian market trading days" strictly with `Mon–Fri`; verify against exchange session archives and explicitly support special weekend sessions.

### L2.3 — Free-Source Survivorship & Index-Weight Blind Spots
- **Mistake / Symptom:** Historical index constituent weights and exact rebalance dates could not be reconstructed for 2Y sector attribution.
- **Root Cause:** Free `niftyindices.com` and NSE endpoints only expose current constituent snapshots, not point-in-time historical weight tables.
- **Fix Applied:** Explicitly marked `Weight_Status = UNAVAILABLE_FREE_SOURCE` in `Sector_Composition` and mapped legacy/demerged tickers (`LTIM -> LTM`, `TATAMOTORS -> TMPV`, `ENRIN`, `VAML`) with `Continuity_Note` rather than inventing weights.
- **Never-Repeat Rule:** Never back-fill current index weights onto historical dates; record missing point-in-time metadata explicitly.

### L2.4 — Single-Source Macro Fetch Timeouts (`fredgraph.csv`)
- **Mistake / Symptom:** Bulk `fredgraph.csv` HTTP downloads timed out intermittently during Google Sheets ETL runs.
- **Root Cause:** Unauthenticated CSV endpoints throttle/hang under concurrent requests.
- **Fix Applied:** Switched `scripts/market_intel_sheets/fetchers.py` to official `api.stlouisfed.org` (`FRED_API_KEY`) plus NY Fed EFFR fallback.
- **Never-Repeat Rule:** Use authenticated official APIs with short timeouts and deterministic fallbacks instead of scraping public CSV endpoints.

---

## 3. Broker, API & Auth

### L3.1 — Dual Conflicting `.env` Files (`root` vs `intraday-engine/`)
- **Mistake / Symptom:** Updating `OPENALGO_API_KEY` or `OPENROUTER_API_KEY` in the root `.env` appeared to work in scripts while the `:8800` engine still failed auth.
- **Root Cause:** `intraday-engine/intraday-engine/.env` existed separately and held stale keys that `load_config()` and `reload_api_key()` prioritized.
- **Fix Applied:** Synced keys, added recursive parent `.env` lookup (`override=True`) in `market_sentiment_v1.ipynb`, and documented a single root `.env.example`.
- **Never-Repeat Rule:** Keep **one** canonical `.env` at repo root; if a sub-package loads its own `.env`, verify precedence or delete the duplicate.

### L3.2 — Groww Dual-Key Auth & Daily Session Expiry (`HTTP 403` / `500`)
- **Mistake / Symptom:** Groww direct API calls failed initially with auth errors, and OpenAlgo Steps 1–3 returned `HTTP 500` after midnight/session rollover.
- **Root Cause:** Groww Trading API v1 requires `GROWW_API_KEY` plus a SHA-256 checksum of `GROWW_ACCESS_SECRET + timestamp` exchanged at `POST /v1/token/api/access`—and daily Web approval (or `GROWW_TOTP_SECRET`), expiring at `06:00 IST`.
- **Fix Applied:** Implemented proper token exchange, token caching, and secret redaction in `scripts/groww_research.py` and documented daily OpenAlgo Desktop re-login.
- **Never-Repeat Rule:** Separate long-lived API secrets from short-lived daily broker tokens, and handle `HTTP 403` expiry explicitly instead of retrying blindly.

### L3.3 — Plaintext Keys Temporarily Prototyped in `.ipynb` Cell 2
- **Mistake / Symptom:** During rapid API testing on `2026-11-25`, credentials were temporarily pasted into Cell 2 of `market_sentiment_v1.ipynb`.
- **Root Cause:** Convenience over hygiene during notebook prototyping.
- **Fix Applied:** Stripped all plaintext keys from the notebook before committing (`98c389d`) and moved them to `.env` via `os.getenv()`.
- **Never-Repeat Rule:** Never paste API keys into `.ipynb` cells—even temporarily—because notebook JSON and cell outputs persist easily across saves and commits.

### L3.4 — Unthrottled GDELT API Rate Limits (`HTTP 429`)
- **Mistake / Symptom:** `m09_fetch_gdelt_tone.py` frequently timed out or failed with `HTTP 429`.
- **Root Cause:** Free GDELT 2.0 DOC API enforces strict rate limits and burst throttling.
- **Fix Applied:** Isolated GDELT behind `registry.json` module toggle (`--off 09` or resilient non-blocking error capture) so one flaky news feed cannot abort the pipeline.
- **Never-Repeat Rule:** Every external feed module must fail isolated with bounded timeouts and never crash the parent pipeline.

---

## 4. AWS, Cloud & Execution Environment

### L4.1 — AWS CodeBuild POSIX Shell `set -o pipefail` Failure
- **Mistake / Symptom:** First AWS CodeBuild run (`market-sentiment-0845`) failed in `POST_BUILD` with `set: Illegal option -o pipefail`.
- **Root Cause:** CodeBuild defaults to `/bin/sh` (dash) unless `shell: bash` is explicitly declared in `buildspec.yml`.
- **Fix Applied:** Added `shell: bash` and used `set -eu` in `testing_market_sentiment/buildspec.yml`.
- **Never-Repeat Rule:** Always declare `shell: bash` explicitly in `buildspec.yml` and test build scripts with `sh` vs `bash` differences in mind.

### L4.2 — Headless Chromium Crashes in Containerized CodeBuild
- **Mistake / Symptom:** Playwright PNG generation failed inside AWS CodeBuild Linux containers.
- **Root Cause:** Containerized Chromium lacks user-namespace sandbox support and has small `/dev/shm`.
- **Fix Applied:** Passed `--no-sandbox` and `--disable-dev-shm-usage` to Chromium launch args in `testing_market_sentiment/modules/m22_output_dashboard.py` and avoided Jupyter asyncio conflicts via subprocess capture in the notebook.
- **Never-Repeat Rule:** Always pass `--no-sandbox` and `--disable-dev-shm-usage` for headless Chromium in CI/CD containers.

### L4.3 — `PIPELINE_ARGS` Override Breaking `post_build` S3 Sync
- **Mistake / Symptom:** If a CodeBuild project-level `PIPELINE_ARGS` env var omitted `--save-local` or uploaded directly to `test_runs/`, `post_build` `aws s3 sync` could find an empty `output/` directory.
- **Root Cause:** `registry.json` switched to zero-disk defaults (`SAVE_OUTPUT_FILES=false`, `UPLOAD_OUTPUTS_TO_S3=true`) while `buildspec.yml` relied on `post_build` syncing local files.
- **Fix Applied:** Hardcoded `--save-local --no-s3-upload` directly in `buildspec.yml`'s `build` command (`commit 3fa2fc8`) so project-level `PIPELINE_ARGS` cannot break `post_build`.
- **Never-Repeat Rule:** Pin critical pipeline mode flags in `buildspec.yml` directly rather than delegating them to mutable env strings.

### L4.4 — Hardcoding Private Bucket Names & Local Windows Paths
- **Mistake / Symptom:** Early scripts hardcoded a personal S3 bucket name (`<your-s3-bucket>`), a private Google Sheet ID, and local Windows staging paths (`C:\Users\<user>\...`).
- **Root Cause:** Local single-user scripts built before public-repo packaging.
- **Fix Applied:** Parameterized via `S3_BUCKET_NAME`, `MARKET_INTEL_SPREADSHEET_ID`, and `MARKET_INTEL_STAGING_DIR` env vars with `.env.example` documentation.
- **Never-Repeat Rule:** Read bucket names, spreadsheet IDs, and cache paths from environment variables from day one.

---

## 5. Engine Architecture, UI & Repo Hygiene

### L5.1 — Multi-Day Dry Run Only Replayed 1 Day of a 5-Day Bracket
- **Mistake / Symptom:** Requesting a 5-day dry-run range replayed only a single session (`2026-11-20` fix).
- **Root Cause:** `dryrun.py` originally resolved a single target session and lacked day-by-day level isolation (`PDH`/`PDL`/`ATR` reset per session).
- **Fix Applied:** Built `engine/dryrun_range.py` (`resolve_date_range`, `resolve_target_days`, no-lookahead `build_day_levels`, `reset_strategy_day_state`, `aggregate_multiday_summary`), added `/api/signals`, UI date-range picker, and `tests/test_dryrun_multiday.py`.
- **Never-Repeat Rule:** In multi-day backtests/dry-runs, build prior-day levels per trading day inside the loop so day `T` never leaks future bars or stale day `T-1` strategy state.

### L5.2 — Engine Bugs #2–#6 & Socket UI Silent Failures
- **Mistake / Symptom:** Strategy uploads silently truncated, UI dropdowns auto-reset, `scanner.py` ignored `exclude_symbols`, `portfolio.py` checked duplicate gates in the wrong order, and `finalize_signal_checks()` misreported `strategy_passed`.
- **Root Cause:** Rapid feature iteration without contract tests between `page.html`, `ui.py`, `socket_manager.py`, and `session.py`.
- **Fix Applied:** Raised `ui.py` `MAX_BODY` to 1 MB, fixed `page.html` dropdown sync, patched Bugs #2–#6, and added `tests/test_socket_manager.py` and `tests/test_engine_bugfixes.py`.
- **Never-Repeat Rule:** Never swallow upload/validation errors in UI handlers; enforce payload size limits and contract tests at every UI-to-backend boundary.

### L5.3 — Tracking Generated Artifacts & Oversized Modules in Git
- **Mistake / Symptom:** `14` large `MACRO_DRYRUN_*` `.md`/`.pdf` files (`228 KB`–`1.87 MB` each) inside `data/scan_archive/` and redundant timestamped `.png` files were committed to git because root `.gitignore` only matched `/MACRO_DRYRUN_*` and `/*.pdf` (top-level only). Also, `page.html`, `session.py`, `s3_archive.py`, and `dryrun.py` grew past `400` lines.
- **Root Cause:** Top-level glob patterns in `.gitignore` instead of recursive directory ignores.
- **Fix Applied:** Added `**/data/scan_archive/` and `scripts/market_intel_sheets/_staging/` to `.gitignore` and untracked archived scan dumps (`git rm --cached`). Module splitting remains tracked in `.ai/BACKLOG.md` (`P2`).
- **Never-Repeat Rule:** Use recursive `.gitignore` rules (`**/archive/`) before committing generated reports, PDFs, or screenshots.

---

## 10-Rule Pre-Ship Revision Checklist

1. **No Secrets:** Run a regex scan across tracked files, `.ipynb` outputs, and git diffs; keep `.env.example` updated.
2. **One `.env` Source:** Never duplicate `.env` files across subdirectories with conflicting keys.
3. **Fail Closed on Risk:** Missing quote, stop, or indicator data must yield `qty=0` / `REJECTED`, never `qty=1`.
4. **No Re-Normalized Conviction:** When quant pillars are `NaN`/disabled, cap non-quant (news/LLM) weight and block directional signals.
5. **Explicit Timeframes:** Always name timeframe on indicators (`atr_5m` vs `atr_1d`) and test boundary scales.
6. **Corporate Actions First:** Adjust raw equity OHLCV for splits, bonuses, and demergers before computing volatility or drawdown.
7. **Calendar Reality:** Support special exchange weekend sessions; never assume `Mon–Fri` is exact.
8. **Data != Alpha:** Passing ETL validation (`0%` diff vs EOD) does not prove forward predictive edge.
9. **Container-Safe Cloud Configs:** Declare `shell: bash`, pin critical CLI flags in `buildspec.yml`, and pass `--no-sandbox` to headless Chromium.
10. **Clean Git Hygiene:** Ignore `**/scan_archive/`, `**/_staging/`, DBs, and temporary outputs before `git add`.
