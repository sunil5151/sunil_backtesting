# Repository Map (`sunil_backtesting`)

Complete file-by-file map, package boundaries, and import/export guide.

## Top-Level Layout

| Path | Purpose |
|---|---|
| [README.md](../README.md) | 1-page navigation hub ("Pick What You Need") |
| [pyproject.toml](../pyproject.toml) | Pip-installable workspace with extras (`groww`, `intel`, `sentiment`, `engine`, `all`) & `pytest` config |
| [.env.example](../.env.example) | Master environment variable template across all 4 packages |
| `packages/` | 4 self-contained, exportable packages (`intraday_engine`, `market_sentiment`, `market_intel_db`, `groww_research`) |
| `shared_data/` | Shared static datasets (`nifty100_isin_map.csv`) decoupled from any single package |
| `tools/` | `export_package.py` (standalone exporter) & `daily_health_check.py` (AST/safety/index check) |
| `docs/` | `REPO_MAP.md`, [LESSONS_LEARNED.md](LESSONS_LEARNED.md), [BUILD_JOURNAL.md](BUILD_JOURNAL.md), and `archive/` |
| `.ai/` + `GEMINI.md` + `AGENTS.md` | AI session boot protocol and safety rules |

## Package Boundaries & Data Flow

1. **`packages/groww_research/`**
   - `client.py`: Read-only Groww Trading API v1 HTTP client, CLI, and Stdio MCP server (`__main__.py`).
   - Zero internal dependencies on any other package.
2. **`packages/market_intel_db/`**
   - `core.py`, `fetchers.py`, `sync_sheets.py`: 4-tab base Google Sheet builder (`Code.gs` Apps Script).
   - `phase1_sector_ohlc.py` .. `phase5_build_dashboard.py`: 2-year backfill, constituent mapping, 2-layer CA adjustment, cross-tab QA, and `sector_study_dashboard.html`.
   - Zero internal dependencies on any other package.
3. **`packages/market_sentiment/`**
   - `run_pipeline.py`, `shared.py`, `registry.json`, `modules/m01..m22`, `buildspec.yml`, `market_sentiment_v1.ipynb`.
   - Reads `shared_data/nifty100_isin_map.csv` via parent/local lookup in `shared.py` (`load_universe()`).
4. **`packages/intraday_engine/`**
   - `engine/`: Paper-only intraday server (`:8800`), OpenAlgo gateway (`oa.py`), bars, regime, sector, scanner, portfolio, exits, orders, multi-day dry-run (`dryrun.py`, `dryrun_range.py`), macro reports, S3 archive, Strategy Socket (`socket_manager.py`).
   - `context_engine/`: 3-Tier NSE Quant Context (`step1a`–`step4`, `runner.py`, `snapshotter.py`). Reads `shared_data/nifty100_isin_map.csv`.
   - `strategies/`: Pluggable strategy files (`pdh_breakout.py`, `pdh_breakout_v1.002.py`, `orb_breakout.py`, `vwap_fade.py`).
   - `vendor/core/`: Read-only shared execution/cost/risk helpers.

## How Import & Export Work

- **Monorepo import:** `pip install -e ".[<extra>]"` puts `packages/` on Python's path so `import groww_research`, `import market_intel_db`, `import market_sentiment`, and `import intraday_engine` work anywhere.
- **Standalone export:** `python tools/export_package.py <package> --out <dest_dir>` creates a self-contained copy of `<package>`, strips local DBs/caches/secrets, includes `requirements.txt` and `README.md`, copies `shared_data/nifty100_isin_map.csv` if needed, and generates a minimal `.env.example` containing only that package's variables.
