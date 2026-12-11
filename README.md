# `sunil_backtesting` — Indian Equities Quant Research, Paper Intraday Engine & Market Intelligence Lab

> **Research & Paper-Trading Only (OpenAlgo Analyze Mode)**
> This repository is an open build-in-public engineering log and research workspace for NSE equities. Nothing here is financial advice, and the intraday engine is strictly locked to **paper / Analyze mode** (`OPENALGO` Analyze toggle must remain ON). Several statistical gates remain in **Shadow Mode** (`phase2_unlocked: false`), and both wins and failures are documented transparently.

For a full register of mistakes made during development and rules to prevent repeating them, see [LESSONS_LEARNED.md](LESSONS_LEARNED.md).
For the chronological build-in-public story from Nov 13 to Dec 11, 2026, see [BUILD_JOURNAL.md](BUILD_JOURNAL.md).

---

## System Architecture

This repository evolved across four interconnected subsystems:

```mermaid
flowchart LR
  OA["OpenAlgo Desktop (Paper / Analyze)"] --> IE["Intraday Paper Engine (:8800 UI)"]
  CE["3-Tier Quant Context Engine"] --> IE
  GR["Groww API Research CLI / MCP"] --> CE
  AWS["AWS CodeBuild + EventBridge (08:45 IST)"] --> MS["22-Module Market Sentiment Pipeline"]
  MS --> S3["AWS S3 (60d Cache + Dashboards)"]
  MS --> IE
  GS["Market Intel ETL (2Y NSE + Global)"] --> SH["7-Tab Google Sheet DB"]
  GS --> HD["Interactive Sector Dashboard (HTML)"]
```

### 1. Intraday Paper Engine (`intraday-engine/intraday-engine/`)
- **Core Runtime (`engine/`):** Local HTTP UI on `http://127.0.0.1:8800/` (`ui.py`, `page.html`), single OpenAlgo REST/WebSocket gateway (`oa.py`), 5-minute bar builder (`bars.py`), prior-day levels (`levels.py`), regime & sector filters (`regime.py`, `sector.py`, `scanner.py`), paper portfolio sizing/risk gates (`portfolio.py`), exit monitor (`exits.py`), and order lifecycle (`orders.py`).
- **Pluggable Strategy Socket (`socket_manager.py`, `strategies/`):** Hot-swappable strategy adapter supporting `pdh_breakout.py`, `pdh_breakout_v1.002.py`, `orb_breakout.py`, and `vwap_fade.py`.
- **Multi-Day Dry Run & Macro Reporting (`dryrun.py`, `dryrun_range.py`, `macro_compiler.py`, `macro_markdown.py`, `macro_pdf.py`, `s3_archive.py`):** Replays historical 5m sessions day-by-day with strict no-lookahead level isolation (`Bar close <= eval timestamp`), compiles Markdown + A4 PDF reports, and archives to S3.
- **Cost & Risk Model (`vendor/core/cost_model.py`, `engine/portfolio.py`):** `MIS` NSE brokerage/statutory + 18% GST, ₹500 risk per trade, ₹83,333 notional cap, ₹1,500 daily loss limit, max 3 open / 2 per sector / 6 per day, and `14:55 IST` square-off.

### 2. 3-Tier Quant Context & 5-Year Validator (`intraday-engine/intraday-engine/context_engine/`)
- Combines NSE EOD archives (`step1a_nse_archives.py`), global macro (`step1a_global_macro.py`), text/news feeds (`step1b_fetch_text.py`), quant factor matrix (`step2a_quant_matrix.py`), and OpenRouter LLM scoring (`step2b_openrouter_scorer.py`).
- Bridges into the `:8800` UI via `engine/context_bridge.py` (`1. Initialize Day` + `2. Save Snapshot Photo` via `snapshotter.py`).
- Includes `step4_validate_5yr.py` to test 5 statistical gates before unlocking live context weighting.

### 3. Automated Market Sentiment Pipeline (`testing_market_sentiment/`)
- Originated as an isolated 14-source API lab (`market_sentiment_v1.ipynb`), then refactored into a 22-module registry-driven pipeline (`run_pipeline.py`, `registry.json`, `modules/m01_*`..`m22_*`).
- **60-Day RAM-Only S3 Cache (`m05_fetch_nse_eod.py`, `shared.py`):** Stores compressed `.csv.gz` NSE EOD + FII OI snapshots in S3 with zero local disk writes during cloud execution.
- **Quant & LLM Scoring (`m16_math_nse_eod_factors.py`, `m20_llm_openrouter_scorer.py`, `m21_aggregator_matrix.py`):** Computes `EMA-20/50`, `MACD`, `RSI-14` overbought guard, `ATR%`, `ADX-14`, 20d `RVOL`/Delivery, and FII 1D/5D OI alongside capped LLM headline sentiment.
- **Cloud Automation (`buildspec.yml`, `requirements_aws.txt`):** Runs Mon–Fri at `08:45 IST` via AWS EventBridge Scheduler -> AWS CodeBuild (`ap-south-2`) -> S3 (`PNG`/`HTML`/`JSON`/`CSV`).

### 4. Market Intelligence Google Sheets DB & Groww Research (`scripts/`)
- **2-Year Market Intelligence DB (`scripts/market_intel_sheets/`):** 7-tab Google Sheet (`Global_Daily`, `India_Daily`, `Sector_Daily`, `Weekly_Summary`, `Sector_OHLC`, `Sector_Composition`, `Stock_Daily`) covering `496` NSE trading sessions (`2024-12-09`..`2026-12-08`) and `87,565` stock rows across `178` symbols in `11` sectors.
- **2-Layer Corporate Action Adjuster (`phase3_stock_daily.py`):** Detects split/bonus close-ratio plateaus via Yahoo Finance and demergers via NSE `PREV_CLOSE` (`23` corporate actions adjusted).
- **Interactive Dashboard (`phase5_build_dashboard.py`, `sector_study_dashboard.html`):** Browser-based 2Y/1Y sector risk (Volatility, Max Drawdown, ATR14), correlations, turnover/RVOL, and 178-stock scanner.
- **Read-Only Groww Research Client & MCP (`scripts/groww_research.py`):** CLI and Stdio JSON-RPC MCP server for `auth-check`, `candles`, `quote`, `ltp`, `ohlc`, and `option-chain`.

---

## Tech Stack & Data Sources

| Layer | Tools / Services |
|---|---|
| **Broker & Execution (Paper)** | OpenAlgo Desktop (`127.0.0.1:5000`), WebSocket (`ws://127.0.0.1:8765`), Groww Trading API v1 (read-only research) |
| **Official Market & Macro Data** | NSE EOD Archives (`ind_close_all`, `sec_bhavdata_full`, `niftyindices.com`), Yahoo Finance, FRED API (`api.stlouisfed.org`), NY Fed EFFR, Google Finance (`Code.gs`), CNBC `IN10Y` |
| **News & LLM Scoring** | Indian Market RSS (Livemint, ET, Google News), NSE Corporate Filings, GDELT 2.0, NewsData.io, Marketaux, OpenRouter |
| **Cloud, Storage & Sheets** | AWS CodeBuild, AWS EventBridge Scheduler, AWS SSM Parameter Store, AWS S3 (`boto3`), SQLite, Google Sheets (`gsheets` / Apps Script) |
| **Frontend, Rendering & QA** | Vanilla HTML/JS (`page.html`, `sector_study_dashboard.html`), Playwright Chromium, `fpdf2`, `pytest`, `node --check`, `scripts/daily_health_check.py` |

---

## Honest Validation & Reality Check

What passed verification:
- **Market Intelligence DB (`phase4_validate_db.py`):** `PASS` across all `7` tabs (`496`-session calendar alignment including `3` weekend NSE sessions, `0` `Weekly_Summary` formula errors, `0` invalid OHLCV rows across `5,952` `Sector_OHLC` and `87,565` `Stock_Daily` rows, `23` corporate actions adjusted).
- **Automated Test Suites:** Unit tests across `intraday-engine/intraday-engine/tests/`, `testing_market_sentiment/test_pipeline.py`, `scripts/test_market_intel_sheets.py`, and `scripts/test_groww_research.py`.
- **Cloud Pipeline (`market-sentiment-0845`):** Automated `08:45 IST` AWS CodeBuild runs with 60-day S3 RAM cache and zero-disk S3 dashboard uploads.

What failed or remains unproven:
- **`2026-11-26` Forecast vs. Reality Audit:** When quant modules were off, news-only scoring inflated Pillar D to 100% weight and fired bullish `TREND_LONG` signals that failed against real Groww candles (`2/9` sectors correct, Spearman rho `-0.597`; `5/26` stocks correct, rho `-0.470`). Fixed with `min_weight=0.25`, `10%` Pillar D cap, and `has_quant_pillar` guard (`commit a70f410`).
- **5-Year Statistical Context Gates (`step4_validate_5yr --quick`):** Tested on `104` days and passed `2/5` gates (`phase2_unlocked: false`, kept in Shadow Mode).
- **Free-Source Limitations:** Point-in-time historical NSE index constituent weights and rebalance dates are unavailable from free `niftyindices.com`/NSE endpoints (explicitly marked `UNAVAILABLE_FREE_SOURCE` in `Sector_Composition`).

---

## Quickstart

1. **Clone & configure environment:**
   ```bash
   git clone https://github.com/sunil5151/sunil_backtesting.git
   cd sunil_backtesting
   cp .env.example .env
   ```
   Fill in only the keys needed for the subsystem you run (never commit `.env`).

2. **Install dependencies:**
   ```bash
   pip install -r intraday-engine/intraday-engine/requirements.txt
   pip install -r testing_market_sentiment/requirements_aws.txt
   ```

3. **Run unit tests & codebase health check:**
   ```bash
   python -m pytest intraday-engine/intraday-engine/tests -q
   python -m pytest testing_market_sentiment/test_pipeline.py -q
   python -m pytest scripts/test_market_intel_sheets.py scripts/test_groww_research.py -q
   python scripts/daily_health_check.py
   ```

4. **Start the Paper Intraday Engine (requires OpenAlgo Desktop running in Analyze mode):**
   ```bash
   cd intraday-engine/intraday-engine
   python -m engine.app
   # Open http://127.0.0.1:8800/
   ```

5. **Run the Market Sentiment Pipeline locally:**
   ```bash
   python testing_market_sentiment/run_pipeline.py --on 05 06 07 08 10 20 --off 01 02 03 04 13 18 19 --save-local --no-s3-upload
   ```

6. **Inspect the 2-Year Sector Study Dashboard:**
   Open [scripts/market_intel_sheets/sector_study_dashboard.html](scripts/market_intel_sheets/sector_study_dashboard.html) directly in a browser.
