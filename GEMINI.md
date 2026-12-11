# Project Rules — `sunil_backtesting`

## Safety & Gateway Rules
- **Paper / Analyze mode only:** Never disable OpenAlgo Analyze mode or call the analyzer toggle.
- **Single OpenAlgo gateway:** Only `packages/intraday_engine/engine/oa.py` may call OpenAlgo REST/WebSocket/order APIs.
- **Read-only vendor:** Never modify `packages/intraday_engine/vendor/`. Reuse `vendor/core/` helpers before writing new ones.
- **Secrets:** Keep API keys in `.env` (gitignored); never log or print secrets in UI or reports.
- **Token guard:** Never read `MACRO_DRYRUN_*.md`, `*.pdf`, or `packages/intraday_engine/data/scan_archive/` unless explicitly requested.

## Backtest & Strategy Integrity
- **Pure trading logic:** `regime.py`, `sector.py`, `scanner.py`, `portfolio.py`, `exits.py`, and `strategies/*.py` must remain pure (no network or disk I/O).
- **No lookahead bias:** Signal evaluation must use only completed 5m bars (`Bar close` <= evaluation timestamp) and prior-day levels (`PDH`/`PDL`/`PDC`/`ATR` from `levels.py`).
- **Cost & slippage model:** Use `vendor/core/cost_model.py` (`lookup("MIS", "NSE")` + 18% GST + statutory) and `engine/portfolio.py` sizing/risk caps (`₹500` risk, `₹83,333` notional cap, `₹1,500` daily loss limit, max 3 open / 2 per sector / 6 per day).
- **Memory budget:** Keep single-process engine footprint <= 150 MB.

## Exact Run & Verification Commands
- **Start engine (UI at `http://127.0.0.1:8800/`):**
  - `packages\intraday_engine\start_engine.bat` or `cd packages\intraday_engine && python -m engine.app`
- **Run all unit tests:**
  - `python -m pytest -q`
- **Run codebase health check & index:**
  - `tools\run_health_check.bat` (or `python tools/daily_health_check.py`)
- **Export a standalone package:**
  - `python tools/export_package.py <package> --out <dest_dir>`
