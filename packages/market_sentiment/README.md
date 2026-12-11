# `market_sentiment` — 22-Module Market Sentiment Pipeline & AWS CodeBuild Job

## What It Does
- Executes a registry-driven (`registry.json`) 22-module pipeline (`modules/m01_*`..`m22_*`) across 4 pillars: Live Market/Derivatives (`01–04`, `14–15`), Institutional NSE EOD (`05`, `16`), Global Macro/FRED (`06–07`, `17`), and Filings/News/OpenRouter LLM (`08–13`, `18–20`).
- Uses a 60-day RAM-only `.csv.gz` S3 cache (`m05`), quant factors (`EMA-20/50`, `MACD`, `RSI-14`, `ATR%`, `ADX-14`, `RVOL`/Delivery, `FII 1D/5D OI`), capped LLM weight (`m21`), and Playwright HTML/PNG/JSON/CSV dashboard generation (`m22`).

## Status
- **Verified (`8/8` unit tests pass; deployed on AWS CodeBuild `market-sentiment-0845` + EventBridge `08:45 IST` Mon–Fri).**
- Includes `output/actual_market_audit_2026-11-26.png` documenting the pre-fix news-weight inflation post-mortem.

## Required Env Vars
- `OPENROUTER_API_KEY` (required when `m20` is enabled)
- `FRED_API_KEY` (required when `m07` is enabled)
- `S3_BUCKET_NAME`, `S3_REGION`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` (required for S3 cache/uploads)
- `GROWW_API_KEY`, `GROWW_ACCESS_SECRET` (optional when `m04` is enabled)

## Import / Run Commands
```bash
# Install from monorepo root
pip install -e ".[sentiment]"

# Run locally without S3 upload
python packages/market_sentiment/run_pipeline.py --on 05 06 07 08 10 20 --off 01 02 03 04 13 18 19 --save-local --no-s3-upload

# Show module registry table
python packages/market_sentiment/run_pipeline.py --list
```

## Standalone Export Command
```bash
python tools/export_package.py market_sentiment --out ../my_sentiment_project
```
