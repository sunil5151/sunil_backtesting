# `groww_research` — Read-Only Groww Market Research Client & MCP Server

## What It Does
- Authenticates with Groww Trading API v1 (`POST /v1/token/api/access`) using daily Web session approval or `GROWW_TOTP_SECRET` with token caching (`~/.cache/sunil_backtesting/groww_token.json`) and automatic secret redaction.
- Provides read-only market research tools (`candles`, `quote`, `ltp`, `ohlc`, `option-chain`) as a Python library, CLI, and Stdio JSON-RPC MCP server.

## Status
- **Verified (`3/3` unit tests pass offline).**
- Live calls depend on an active daily Groww API session (tokens expire at `06:00 IST`).

## Required Env Vars
- `GROWW_API_KEY` (required)
- `GROWW_ACCESS_SECRET` (required unless passing `GROWW_ACCESS_TOKEN`)
- `GROWW_TOTP_SECRET` (optional, for headless auth)
- `GROWW_ACCESS_TOKEN` (optional direct daily token)

## Import / Run Commands
```bash
# Install from monorepo root
pip install -e ".[groww]"

# Python import
python -c "from groww_research import GrowwResearchClient; print(GrowwResearchClient)"

# CLI usage
python -m groww_research auth-check
python -m groww_research candles RELIANCE --days 5 --interval 1440
python -m groww_research mcp
```

## Standalone Export Command
```bash
python tools/export_package.py groww_research --out ../my_groww_project
```
