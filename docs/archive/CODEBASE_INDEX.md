# Codebase Index — `sunil_backtesting`

> Auto-generated on **2026-12-11 17:22 IST** by `tools/daily_health_check.py`. Do not hand-edit.

## 1. Project Entry Points & Layout

- **Workspace Root**: `sunil_backtesting/` (`pyproject.toml`, `packages/`, `shared_data/`, `docs/`, `tools/`)
- **Intraday Engine Root**: `packages/intraday_engine/`
- **Start Engine**: `packages/intraday_engine/start_engine.bat` or `python -m engine.app` (Web UI at `http://127.0.0.1:8800/`)
- **Safety Mode**: Paper / Analyze-mode only via OpenAlgo Desktop (Groww). Secrets stay in `.env` (gitignored).

## 2. Build Phases (`PROGRESS.md`)

| Phase | Scope | Status | Date |
|---|---|---|---|
| 1 | Shell, UI and the OpenAlgo link | `done` | 2026-11-13 |
| 2 | Market view | `done` | 2026-11-13 |
| 3 | Signals and dry run | `done` | 2026-11-13 |
| 4 | Paper trading | `done` | 2026-11-13 |
| 5 | Report, LLM and shadow comparison | `not started` | - |

## 3. Engine Modules (`engine/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `engine/__init__.py` | 0 | - | 0 | - |
| `engine/app.py` | 108 | - | 4 | Process entry and control layer. Run from the project folder:  python -m engine.app |
| `engine/bars.py` | 515 | Signal, Exit, Context, StrategyChecklistEvaluator | 15 | 5m bar fetch for armed symbols, session VWAP, slot-volume baseline, RVOL and strategy socket. |
| `engine/config.py` | 331 | ConfigError, Config | 10 | Load and validate config.yaml and .env. Nothing else reads these files. |
| `engine/context_bridge.py` | 190 | - | 9 | Stdlib-only bridge between live engine (:8800) and context_engine subprocess/snapshots. |
| `engine/dryrun.py` | 1401 | - | 24 | On-demand dry run of any selected (or last completed) session with full trade simulation. |
| `engine/dryrun_range.py` | 310 | - | 8 | Pure helpers for multi-day dry-run date resolution, per-day levels, and aggregation. |
| `engine/exits.py` | 97 | - | 1 | Pure tick-level exit and +1R breakeven evaluation for open paper positions (Phase 4). |
| `engine/feed.py` | 201 | Feed | 12 | Live price feed, NIFTY 5m price bars, stale-tick watchdog and multiquotes fallback. |
| `engine/levels.py` | 191 | - | 5 | Universe clean-up, daily levels (PDH/PDL/PDC/ATR/20d avg), pre-filter and sector eligibility. |
| `engine/macro_compiler.py` | 530 | - | 13 | Macro Dry-Run report data compilation (Micro 5m scans + activity log -> structured report dict). |
| `engine/macro_markdown.py` | 267 | - | 10 | GitHub-Flavored Markdown renderer for compiled Macro Dry-Run report data. |
| `engine/macro_pdf.py` | 507 | MacroReportPDF | 17 | Visual A4 Giant PDF renderer for compiled Macro Dry-Run report data. |
| `engine/macro_report.py` | 290 | - | 5 | Dual-format Giant Macro Dry-Run Report compiler & renderer (.md + .pdf). |
| `engine/oa.py` | 582 | OALink | 32 | OpenAlgo link. The ONLY module that talks to OpenAlgo (BUILD.md rule 5). |
| `engine/orders.py` | 339 | OrderManager | 13 | Order queue, fill-price polling, broker reconcile and restart recovery (Phase 4). |
| `engine/page.html` | 2434 | - | 0 | HTML file |
| `engine/portfolio.py` | 151 | - | 6 | Pure sizing, portfolio caps, cost calculation, MTM and daily loss limits (Phase 4). |
| `engine/regime.py` | 152 | - | 4 | Pure market regime calculation on NIFTY 5m bars + universe breadth (spec section 4). |
| `engine/s3_archive.py` | 909 | - | 29 | Consolidated per-candle scan & signal analysis archive for AWS S3 (with local fallback). |
| `engine/scanner.py` | 79 | - | 2 | Pure scanner: candidates, proximity gate, z-score ranking, shortlist and armed set (spec section 6). |
| `engine/sector.py` | 47 | - | 1 | Pure sector relative strength ranking (spec section 5). |
| `engine/session.py` | 1452 | Controller | 58 | Control layer and session clock (architecture section 5). |
| `engine/socket_manager.py` | 766 | - | 12 | Strategy Socket Manager: upfront rules/parameters, qualification suite, OpenRouter AI check, plug/unplug/uploa |
| `engine/store.py` | 417 | Store | 23 | SQLite store: one file. |
| `engine/sysmem.py` | 65 | - | 0 | Free RAM on the machine and memory used by this process, standard library only. |
| `engine/ui.py` | 212 | ExclusiveThreadingHTTPServer | 2 | UI server: one page, one state endpoint, four actions. Standard library only. |

## 3B. Quant Context Engine (`context_engine/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `context_engine/__init__.py` | 1 | - | 0 | NSE 3-Tier Quant Context & Snapshot Engine package. |
| `context_engine/runner.py` | 135 | - | 5 | Daily subprocess orchestrator for Steps 1A -> 1B -> 2A -> 2B -> 3. |
| `context_engine/settings.py` | 164 | ContextSettings | 12 | Settings, paths, NSE sector maps, and .env configuration for context_engine. |
| `context_engine/snapshotter.py` | 207 | - | 5 | Capture and store timestamped dashboard PNG photos + JSON state for daily review. |
| `context_engine/step1a_global_macro.py` | 175 | - | 4 | Step 1A Global Macro & FX collector with strict stale & phantom-bar NaN guards. |
| `context_engine/step1a_nse_archives.py` | 350 | - | 15 | Step 1A: Official NSE EOD archives (sec_bhavdata_full, UDiFF, indices, FII/DII OI). |
| `context_engine/step1b_fetch_text.py` | 203 | - | 9 | Step 1B: Fresh text ingestion (<16h RSS, deduplication, and <15KB transcript slicing). |
| `context_engine/step2a_quant_matrix.py` | 306 | - | 15 | Step 2A: Pure-math 5 numeric quantitative factors in [-1.0, +1.0] or NaN. |
| `context_engine/step2b_openrouter_scorer.py` | 212 | StockScoreItem, OpenRouterContextResponse | 6 | Step 2B: OpenRouter JSON-mode text scorer with Pydantic validation and confidence weighting. |
| `context_engine/step3_context_builder.py` | 179 | - | 8 | Step 3: Join Step 2A numeric matrix + Step 2B text scores into 3-Tier Context Parquet & JSON. |
| `context_engine/step4_validate_5yr.py` | 218 | - | 6 | Step 4: Pure vectorized pandas + SciPy 5-year historical validation suite (5 gates). |
| `context_engine/universe_builder.py` | 139 | - | 4 | Build and load config/nifty100_isin_map.csv with exact 10-sector NSE mapping. |

## 4. Strategy Plug-ins (`strategies/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `strategies/orb_breakout.py` | 190 | Strategy | 5 | Strategy plug: Opening Range Breakout (adapted from vendor/reference_strategies/opening_range.py). |
| `strategies/pdh_breakout.py` | 765 | Strategy | 12 | Strategy plug: PDH/PDL Breakout v2 (Overhauled 4-Hard-Gate + Weighted Confidence Architecture). |
| `strategies/pdh_breakout_v1.002.py` | 1650 | StrategyChecklistEvaluator, PDHBreakoutStrategy, Strategy | 30 | PDH/PDL Intraday Momentum Breakout Strategy (v2.0 — Production Overhaul). |
| `strategies/vwap_fade.py` | 159 | Strategy | 7 | Strategy plug: Failed ORH/ORL Mean-Reversion to VWAP (Strategy B for Choppy / Range sessions). |

## 5. Vendor Core (`vendor/core/` — read-only)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `vendor/core/__init__.py` | 0 | - | 0 | - |
| `vendor/core/cost_model.py` | 192 | CostBlock, SlippageTracker | 7 | cost_model.py - Real-world transaction cost and slippage model for Indian markets. |
| `vendor/core/data_router.py` | 393 | BarCloseWatcher | 13 | data_router.py - Unified data access for backtest and live modes. |
| `vendor/core/indicator_adapter.py` | 172 | _OpenAlgoBackend, _TaLibBackend | 38 | indicator_adapter.py - Routes indicator calls to either openalgo.ta or talib. |
| `vendor/core/portfolio_runner.py` | 282 | StrategyProcess, PortfolioRunner | 15 | portfolio_runner.py - Multi-strategy supervisor with portfolio-level risk caps. |
| `vendor/core/preflight.py` | 175 | PreflightError | 4 | preflight.py - Startup checks for live strategies. |
| `vendor/core/risk_manager.py` | 307 | RiskConfig, Position, RiskManager | 10 | risk_manager.py - Per-position risk: stop loss, take profit, trailing stop, time exit. |
| `vendor/core/sizing.py` | 113 | - | 3 | sizing.py - Position sizing helpers. |
| `vendor/core/state.py` | 248 | StoredPosition, StrategyState | 13 | state.py - SQLite-backed strategy state. |
| `vendor/core/strategy_loader.py` | 218 | - | 9 | strategy_loader.py - Dynamic strategy import + parameter patching. |

## 6. Documentation & Reference (`docs/`, `vendor/reference_strategies/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `docs/ARCHITECTURE_v2.md` | 283 | - | 0 | MD file |
| `docs/STRATEGY_SOCKET.md` | 86 | - | 0 | MD file |
| `docs/STRATEGY_SPEC_v2.md` | 278 | - | 0 | MD file |

## 7. Market Sentiment (`packages/market_sentiment/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `packages/market_sentiment/__init__.py` | 1 | - | 0 | 22-module market sentiment pipeline with 60-day S3 cache and AWS CodeBuild support. |
| `packages/market_sentiment/run_pipeline.py` | 173 | - | 6 | Tagged 01-22 modular pipeline orchestrator and CLI for testing_market_sentiment. |
| `packages/market_sentiment/shared.py` | 402 | PipelineContext | 16 | Shared constants, context state, env/universe loaders, and pure math helpers. |

## 7B. Market Intel DB (`packages/market_intel_db/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `packages/market_intel_db/__init__.py` | 34 | - | 0 | Market Intelligence Google Sheets database builder, 2Y ETL, validator & dashboard. |
| `packages/market_intel_db/core.py` | 330 | - | 16 | Pure validation, alignment, deduplication, and formula builders for Market Intelligence Sheets. |
| `packages/market_intel_db/dashboard_template.py` | 515 | - | 0 | HTML/CSS/JS template for the 2Y Sector Cycle, Risk, Turnover & RVOL Dashboard. |
| `packages/market_intel_db/fetchers.py` | 255 | - | 7 | Free external market data fetchers for Market Intelligence Google Sheets. |
| `packages/market_intel_db/phase1_sector_ohlc.py` | 366 | - | 12 | Phase 1 ETL: Extend 4 core tabs to 2Y, rebuild Weekly_Summary, and populate Sector_OHLC. |
| `packages/market_intel_db/phase2_sector_composition.py` | 177 | - | 5 | Phase 2 ETL: Fetch, validate, and stage Sector_Composition from niftyindices.com. |
| `packages/market_intel_db/phase3_stock_daily.py` | 408 | - | 12 | Phase 3 ETL: Fetch 2Y NSE Bhavcopy, NSE PREV_CLOSE CA-adjust, validate, and stage Stock_Daily. |
| `packages/market_intel_db/phase4_validate_db.py` | 275 | - | 9 | Phase 4 Validation Gate: Full 7-tab audit, OHLCV integrity, live parity, and coverage report. |
| `packages/market_intel_db/phase5_build_dashboard.py` | 330 | - | 10 | Phase 5 Dashboard Builder: 2Y Sector Risk, ATR, Drawdown, Turnover & RVOL Analytics. |
| `packages/market_intel_db/sync_sheets.py` | 293 | - | 14 | gsheets CLI orchestrator & JSON-op builder for Market Intelligence 4-tab database. |

## 7C. Groww Research (`packages/groww_research/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `packages/groww_research/__init__.py` | 14 | - | 0 | Read-only Groww Trading API v1 research client, CLI, and Stdio MCP server. |
| `packages/groww_research/__main__.py` | 5 | - | 0 | Module entrypoint for `python -m groww_research`. |
| `packages/groww_research/client.py` | 430 | GrowwAuthError, GrowwAPIError, GrowwResearchClient | 19 | Read-only Groww Trading API v1 research client, CLI, and Stdio MCP server. |

## 7D. Maintenance Tools (`tools/`)

| File | Lines | Classes | Functions | Purpose |
|---|---:|---|---|---|
| `tools/daily_health_check.py` | 603 | FuncInfo, FileStats | 14 | Daily Codebase Health Check & Index Generator for sunil_backtesting. |
| `tools/export_package.py` | 202 | PackageSpec | 4 | Export any standalone package from sunil_backtesting into an isolated folder. |

## 8. Key Data & Config Files

- `shared_data/nifty100_isin_map.csv` — Shared Nifty-100 ISIN & 10-sector map
- `packages/intraday_engine/config.example.yaml` — Template trading/risk/UI settings
- `packages/intraday_engine/requirements.txt` — Intraday engine Python dependencies
- `packages/intraday_engine/data/sector_map.json` — Read-only NSE universe & sectors
- `packages/intraday_engine/data/universe_clean.json` — Cleaned 104-stock universe output
- `packages/intraday_engine/data/scan_archive/` — Archived dry-run scans and macro reports (gitignored)
