# INDEX — `sunil_backtesting`

## Directory Tree (Key Paths)
- `GEMINI.md` — Project-specific trading, safety, and command rules
- `BUILD.md` — Build phases and architecture constraints
- `CODEBASE_INDEX.md` / `CODE_HEALTH_REPORT.md` — Optional on-demand module stats (`scripts/daily_health_check.py`; skip at boot unless auditing modules)
- `scripts/daily_health_check.py` — Health check & index generator (`run_health_check.bat`)
- `intraday-engine/intraday-engine/` — Main Python application root
  - `engine/` — Core runtime (`app.py`, `config.py`, `oa.py`, `feed.py`, `bars.py`, `levels.py`, `regime.py`, `sector.py`, `scanner.py`, `portfolio.py`, `exits.py`, `orders.py`, `dryrun.py`, `dryrun_range.py`, `session.py`, `store.py`, `ui.py`, `page.html`, `macro_report.py`, `macro_compiler.py`, `macro_markdown.py`, `macro_pdf.py`, `s3_archive.py`, `socket_manager.py`)
  - `strategies/` — Strategy plugs (`pdh_breakout.py`, `pdh_breakout_v1.002.py`, `orb_breakout.py`)
  - `vendor/core/` — Read-only shared execution/cost/risk/loader helpers
  - `data/` — `sector_map.json`, `universe_clean.json`, `engine.db`, `scan_archive/`
  - `tests/` — Pytest suite (`test_pdh_breakout_overhaul.py`, `test_socket_manager.py`, `test_engine_bugfixes.py`, `test_dryrun_multiday.py`)
  - `docs/` — `ARCHITECTURE_v2.md`, `STRATEGY_SPEC_v2.md`, `STRATEGY_SOCKET.md`
  - `PROGRESS.md` — Detailed Phase 1–4 verification notes

## Entry Points & Commands
- **App:** `cd intraday-engine\intraday-engine && python -m engine.app` (or `start_engine.bat`) -> `http://127.0.0.1:8800/`
- **Tests:** `python -m pytest intraday-engine/intraday-engine/tests -q`
- **Health Check:** `run_health_check.bat`
