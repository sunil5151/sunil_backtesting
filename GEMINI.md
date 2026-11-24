# Project Rules — `sunil_backtesting`

## Safety & Gateway Rules
- **Paper / Analyze mode only:** Never disable OpenAlgo Analyze mode or call the analyzer toggle.
- **Single OpenAlgo gateway:** Only `intraday-engine/intraday-engine/engine/oa.py` may call OpenAlgo REST/WebSocket/order APIs.
- **Read-only vendor:** Never modify `intraday-engine/intraday-engine/vendor/`. Reuse `vendor/core/` helpers before writing new ones.
- **Secrets:** Keep API keys in `.env` (gitignored); never log or print secrets in UI or reports.
- **Token guard:** Never read `MACRO_DRYRUN_*.md`, `*.pdf`, or `intraday-engine/intraday-engine/data/scan_archive/` unless explicitly requested.

## Backtest & Strategy Integrity
- **Pure trading logic:** `regime.py`, `sector.py`, `scanner.py`, `portfolio.py`, `exits.py`, and `strategies/*.py` must remain pure (no network or disk I/O).
- **No lookahead bias:** Signal evaluation must use only completed 5m bars (`Bar close` <= evaluation timestamp) and prior-day levels (`PDH`/`PDL`/`PDC`/`ATR` from `levels.py`).
- **Cost & slippage model:** Use `vendor/core/cost_model.py` (`lookup("MIS", "NSE")` + 18% GST + statutory) and `engine/portfolio.py` sizing/risk caps (`₹500` risk, `₹83,333` notional cap, `₹1,500` daily loss limit, max 3 open / 2 per sector / 6 per day).
- **Memory budget:** Keep single-process engine footprint <= 150 MB.

## Exact Run & Verification Commands
- **Start engine (UI at `http://127.0.0.1:8800/`):**
  - `intraday-engine\intraday-engine\start_engine.bat` or `cd intraday-engine\intraday-engine && python -m engine.app`
- **Run unit tests:**
  - `python -m pytest intraday-engine/intraday-engine/tests -q`
- **Run codebase health check & index:**
  - `run_health_check.bat` (or `python scripts/daily_health_check.py`)
