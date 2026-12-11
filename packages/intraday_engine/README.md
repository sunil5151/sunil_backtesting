# `intraday_engine` — Paper-Only NSE Intraday Engine & 3-Tier Quant Context

## What It Does
- Paper-trades intraday breakout/fade strategies on NSE equities through OpenAlgo Desktop (Groww) in **Analyze mode only** (`http://127.0.0.1:8800/`).
- Includes 5m bar builder, 2-bar regime detector, sector relative strength, Strategy Socket (`pdh_breakout`, `pdh_breakout_v1.002`, `orb_breakout`, `vwap_fade`), multi-day no-lookahead dry-run replay (`dryrun_range.py`), `MIS` cost model (`vendor/core/cost_model.py`), Macro MD/PDF/S3 archiving, and 3-tier `context_engine/` (Shadow Mode).

## Status
- **Verified (`36/36` unit tests pass; Phases 1–4 engine complete; `context_engine` in Shadow Mode `2/5` gates on 104-day `--quick`).**
- Safety lock: checks OpenAlgo Analyze mode before `START` and every `30s`; halts if turned off.

## Required Env Vars
- `OPENALGO_API_KEY` (required)
- `OPENALGO_HOST` (default `http://127.0.0.1:5000`)
- `WEBSOCKET_URL` (default `ws://127.0.0.1:8765`)
- `OPENROUTER_API_KEY`, `OPENROUTER_MODEL` (optional for `context_engine/` and Strategy Socket AI builder)
- `S3_BUCKET_NAME`, `S3_REGION`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` (optional for S3 scan archive)

## Import / Run Commands
```bash
# Install from monorepo root
pip install -e ".[engine]"

# Start engine UI (http://127.0.0.1:8800/)
cd packages/intraday_engine && python -m engine.app

# Daily quant context CLI & 5-year validator
cd packages/intraday_engine && python -m context_engine.runner
cd packages/intraday_engine && python -m context_engine.step4_validate_5yr --quick
```

## Standalone Export Command
```bash
python tools/export_package.py intraday_engine --out ../my_engine_project
```

## Licenses
- `vendor/core`, `vendor/reference_strategies`: MIT © Rajandran R / Marketcalls (see `vendor/LICENSE-*`)
- `data/sector_map.json`: MIT © OpenAlgo (see `data/LICENSE-*`)
