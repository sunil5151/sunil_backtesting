"""Read-only Groww Trading API v1 research client, CLI, and Stdio MCP server.

Uses GROWW_API_KEY and GROWW_ACCESS_SECRET (or optional GROWW_TOTP_SECRET /
GROWW_ACCESS_TOKEN) from the repository root .env without printing secrets.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta
import hashlib
import json
import os
from pathlib import Path
import sys
import time
from typing import Any
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
import pyotp
import requests

IST = ZoneInfo("Asia/Kolkata")
BASE_URL = "https://api.groww.in/v1"
_HERE = Path(__file__).resolve()
REPO_ROOT = _HERE.parents[2] if len(_HERE.parents) > 2 and (_HERE.parents[2] / ".env").exists() else _HERE.parents[1]
DEFAULT_ENV_PATH = REPO_ROOT / ".env"
DEFAULT_CACHE_PATH = Path.home() / ".cache" / "sunil_backtesting" / "groww_token.json"
API_HEADERS = {"Accept": "application/json", "X-API-VERSION": "1.0"}


class GrowwAuthError(RuntimeError):
    """Raised when Groww authentication or session approval fails."""


class GrowwAPIError(RuntimeError):
    """Raised when a Groww Trading API request fails."""


def _redact(text: str, *secrets: str) -> str:
    cleaned = text
    for secret in secrets:
        if secret:
            cleaned = cleaned.replace(secret, "***")
    return cleaned


def _extract_error_message(resp: requests.Response) -> str:
    try:
        body = resp.json()
    except ValueError:
        return f"HTTP {resp.status_code}: {resp.text[:200]}"
    if isinstance(body, dict):
        err = body.get("error")
        if isinstance(err, dict):
            code = err.get("errorCode", resp.status_code)
            msg = err.get("errorMessage") or err.get("message") or str(err)
            return f"HTTP {resp.status_code} ({code}): {msg}"
        if body.get("message"):
            return f"HTTP {resp.status_code}: {body['message']}"
    return f"HTTP {resp.status_code}: {str(body)[:200]}"


def _parse_expiry_ist(expiry_raw: str | None) -> float | None:
    if not expiry_raw:
        return None
    try:
        dt = datetime.fromisoformat(expiry_raw)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=IST)
    return dt.timestamp()


class GrowwResearchClient:
    """Read-only Groww Trading API client for market data and research."""

    def __init__(
        self,
        env_path: Path = DEFAULT_ENV_PATH,
        cache_path: Path = DEFAULT_CACHE_PATH,
        timeout: int = 15,
    ) -> None:
        self.env_path = env_path
        self.cache_path = cache_path
        self.timeout = timeout
        if env_path.exists():
            load_dotenv(env_path, override=False)

    def _load_cached_token(self) -> tuple[str | None, str | None]:
        if not self.cache_path.exists():
            return None, None
        try:
            data = json.loads(self.cache_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None, None
        token = data.get("token")
        expiry_raw = data.get("expiry")
        exp_ts = _parse_expiry_ist(expiry_raw)
        if token and (exp_ts is None or exp_ts - time.time() > 60):
            return token, expiry_raw
        return None, None

    def _save_cached_token(self, token: str, expiry: str | None) -> None:
        try:
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            payload = {"token": token, "expiry": expiry, "saved_at": time.time()}
            self.cache_path.write_text(json.dumps(payload), encoding="utf-8")
        except OSError:
            pass

    def clear_cached_token(self) -> None:
        try:
            if self.cache_path.exists():
                self.cache_path.unlink()
        except OSError:
            pass

    def authenticate(self, force_refresh: bool = False) -> dict[str, Any]:
        """Return {'token', 'expiry', 'source'} without logging secret values."""
        direct_token = os.getenv("GROWW_ACCESS_TOKEN", "").strip()
        if direct_token:
            return {"token": direct_token, "expiry": None, "source": "env_token"}

        if not force_refresh:
            cached, expiry_raw = self._load_cached_token()
            if cached:
                return {"token": cached, "expiry": expiry_raw, "source": "cache"}

        api_key = os.getenv("GROWW_API_KEY", "").strip()
        api_secret = os.getenv("GROWW_ACCESS_SECRET", "").strip()
        totp_secret = os.getenv("GROWW_TOTP_SECRET", "").strip()
        if not api_key:
            raise GrowwAuthError("Missing GROWW_API_KEY in environment/.env.")

        if totp_secret:
            payload = {"key_type": "totp", "totp": pyotp.TOTP(totp_secret).now()}
            auth_mode = "totp"
        elif api_secret:
            ts = str(int(time.time()))
            checksum = hashlib.sha256((api_secret + ts).encode("utf-8")).hexdigest()
            payload = {"key_type": "approval", "checksum": checksum, "timestamp": ts}
            auth_mode = "approval"
        else:
            raise GrowwAuthError("Missing GROWW_ACCESS_SECRET or GROWW_TOTP_SECRET in .env.")

        resp = requests.post(
            f"{BASE_URL}/token/api/access",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload,
            timeout=self.timeout,
        )
        if resp.status_code != 200:
            msg = _redact(_extract_error_message(resp), api_key, api_secret, totp_secret)
            if resp.status_code == 403 and "approval" in msg.lower():
                msg += " — Approve today's API session in Groww Web (Settings -> Trading APIs) or set GROWW_TOTP_SECRET."
            raise GrowwAuthError(msg)

        data = resp.json()
        token = data.get("token")
        if not token:
            raise GrowwAuthError("Token endpoint returned 200 without a token field.")
        expiry = data.get("expiry")
        self._save_cached_token(token, expiry)
        return {"token": token, "expiry": expiry, "source": auth_mode}

    def auth_status(self) -> dict[str, Any]:
        """Verify auth and return non-sensitive connection metadata."""
        try:
            info = self.authenticate(force_refresh=False)
            return {"connected": True, "source": info["source"], "expiry": info["expiry"]}
        except GrowwAuthError as exc:
            return {"connected": False, "error": str(exc)}

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        auth = self.authenticate(force_refresh=False)
        headers = {**API_HEADERS, "Authorization": f"Bearer {auth['token']}"}
        resp = requests.get(f"{BASE_URL}{path}", headers=headers, params=params, timeout=self.timeout)
        if resp.status_code == 401 and auth["source"] == "cache":
            self.clear_cached_token()
            auth = self.authenticate(force_refresh=True)
            headers["Authorization"] = f"Bearer {auth['token']}"
            resp = requests.get(f"{BASE_URL}{path}", headers=headers, params=params, timeout=self.timeout)
        if resp.status_code != 200:
            raise GrowwAPIError(_redact(_extract_error_message(resp), auth["token"]))
        return resp.json()

    def get_historical_candles(
        self,
        symbol: str,
        days: int = 5,
        interval_minutes: int = 1440,
        exchange: str = "NSE",
        segment: str = "CASH",
        start_time: str | None = None,
        end_time: str | None = None,
    ) -> Any:
        """Fetch historical OHLCV candles for a symbol over a time window."""
        now_ist = datetime.now(IST)
        if not end_time:
            end_time = now_ist.strftime("%Y-%m-%d %H:%M:%S")
        if not start_time:
            start_dt = (now_ist - timedelta(days=days)).replace(hour=9, minute=15, second=0, microsecond=0)
            start_time = start_dt.strftime("%Y-%m-%d %H:%M:%S")
        params = {
            "exchange": exchange.upper(),
            "segment": segment.upper(),
            "trading_symbol": symbol.upper(),
            "start_time": start_time,
            "end_time": end_time,
            "interval_in_minutes": str(interval_minutes),
        }
        return self._get("/historical/candle/range", params=params)

    def get_quote(self, symbol: str, exchange: str = "NSE", segment: str = "CASH") -> Any:
        """Fetch full live quote snapshot for one instrument."""
        return self._get(
            "/live-data/quote",
            params={"exchange": exchange.upper(), "segment": segment.upper(), "trading_symbol": symbol.upper()},
        )

    def get_ltp(self, exchange_symbols: list[str], segment: str = "CASH") -> Any:
        """Fetch LTP for up to 50 exchange_symbols (e.g. ['NSE_RELIANCE'])."""
        return self._get("/live-data/ltp", params={"segment": segment.upper(), "exchange_symbols": exchange_symbols})

    def get_ohlc(self, exchange_symbols: list[str], segment: str = "CASH") -> Any:
        """Fetch live OHLC snapshot for up to 50 exchange_symbols."""
        return self._get("/live-data/ohlc", params={"segment": segment.upper(), "exchange_symbols": exchange_symbols})

    def get_option_chain(self, underlying: str, expiry_date: str, exchange: str = "NSE") -> Any:
        """Fetch option chain with Greeks for an underlying and YYYY-MM-DD expiry."""
        return self._get(
            f"/option-chain/exchange/{exchange.upper()}/underlying/{underlying.upper()}",
            params={"expiry_date": expiry_date},
        )


MCP_TOOLS = [
    {
        "name": "groww_get_candles",
        "description": "Fetch read-only historical OHLCV candles from Groww Trading API.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {"type": "string", "description": "Exchange trading symbol, e.g. RELIANCE"},
                "days": {"type": "integer", "default": 5},
                "interval_minutes": {"type": "integer", "default": 1440},
                "exchange": {"type": "string", "default": "NSE"},
                "segment": {"type": "string", "default": "CASH"},
                "start_time": {"type": "string"},
                "end_time": {"type": "string"},
            },
            "required": ["symbol"],
        },
    },
    {
        "name": "groww_get_quote",
        "description": "Fetch live quote snapshot for a single NSE/BSE symbol.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {"type": "string"},
                "exchange": {"type": "string", "default": "NSE"},
                "segment": {"type": "string", "default": "CASH"},
            },
            "required": ["symbol"],
        },
    },
    {
        "name": "groww_get_ltp",
        "description": "Fetch LTP for up to 50 exchange_symbols like NSE_RELIANCE.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "exchange_symbols": {"type": "array", "items": {"type": "string"}},
                "segment": {"type": "string", "default": "CASH"},
            },
            "required": ["exchange_symbols"],
        },
    },
    {
        "name": "groww_get_ohlc",
        "description": "Fetch live OHLC snapshot for up to 50 exchange_symbols.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "exchange_symbols": {"type": "array", "items": {"type": "string"}},
                "segment": {"type": "string", "default": "CASH"},
            },
            "required": ["exchange_symbols"],
        },
    },
    {
        "name": "groww_get_option_chain",
        "description": "Fetch option chain with Greeks for an underlying and YYYY-MM-DD expiry.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "underlying": {"type": "string"},
                "expiry_date": {"type": "string"},
                "exchange": {"type": "string", "default": "NSE"},
            },
            "required": ["underlying", "expiry_date"],
        },
    },
]


def _dispatch_mcp_tool(client: GrowwResearchClient, name: str, args: dict[str, Any]) -> Any:
    dispatch = {
        "groww_get_candles": lambda a: client.get_historical_candles(**a),
        "groww_get_quote": lambda a: client.get_quote(**a),
        "groww_get_ltp": lambda a: client.get_ltp(**a),
        "groww_get_ohlc": lambda a: client.get_ohlc(**a),
        "groww_get_option_chain": lambda a: client.get_option_chain(**a),
    }
    if name not in dispatch:
        raise ValueError(f"Unknown tool: {name}")
    return dispatch[name](args)


def handle_mcp_message(client: GrowwResearchClient, msg: dict[str, Any]) -> dict[str, Any] | None:
    """Process one JSON-RPC 2.0 MCP request and return the response dict (or None)."""
    msg_id = msg.get("id")
    method = msg.get("method", "")
    if msg_id is None:
        return None
    if method == "initialize":
        result = {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "groww-research", "version": "1.0.0"},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": MCP_TOOLS}
    elif method == "tools/call":
        params = msg.get("params") or {}
        try:
            payload = _dispatch_mcp_tool(client, params.get("name", ""), params.get("arguments") or {})
            result = {"content": [{"type": "text", "text": json.dumps(payload, indent=2)}], "isError": False}
        except Exception as exc:  # noqa: BLE001
            result = {"content": [{"type": "text", "text": str(exc)}], "isError": True}
    else:
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": msg_id, "result": result}


def run_mcp_stdio(client: GrowwResearchClient) -> int:
    """Run line-delimited JSON-RPC 2.0 MCP server on stdin/stdout."""
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as exc:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
            sys.stdout.write(json.dumps(err) + "\n")
            sys.stdout.flush()
            continue
        resp = handle_mcp_message(client, msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only Groww Market Research CLI & MCP Server")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("auth-check", help="Verify Groww API authentication without printing secrets")
    sub.add_parser("mcp", help="Run read-only Stdio MCP server")

    p_candles = sub.add_parser("candles", help="Fetch historical candles")
    p_candles.add_argument("symbol")
    p_candles.add_argument("--days", type=int, default=5)
    p_candles.add_argument("--interval", type=int, default=1440)
    p_candles.add_argument("--exchange", default="NSE")
    p_candles.add_argument("--segment", default="CASH")
    p_candles.add_argument("--start", default=None)
    p_candles.add_argument("--end", default=None)

    p_quote = sub.add_parser("quote", help="Fetch live quote")
    p_quote.add_argument("symbol")
    p_quote.add_argument("--exchange", default="NSE")
    p_quote.add_argument("--segment", default="CASH")

    p_ltp = sub.add_parser("ltp", help="Fetch LTP for exchange_symbols")
    p_ltp.add_argument("symbols", nargs="+")
    p_ltp.add_argument("--segment", default="CASH")

    p_ohlc = sub.add_parser("ohlc", help="Fetch OHLC for exchange_symbols")
    p_ohlc.add_argument("symbols", nargs="+")
    p_ohlc.add_argument("--segment", default="CASH")

    p_oc = sub.add_parser("option-chain", help="Fetch option chain")
    p_oc.add_argument("underlying")
    p_oc.add_argument("expiry_date")
    p_oc.add_argument("--exchange", default="NSE")

    args = parser.parse_args(argv)
    client = GrowwResearchClient()
    if args.cmd == "mcp":
        return run_mcp_stdio(client)
    if args.cmd == "auth-check":
        res = client.auth_status()
        print(json.dumps(res, indent=2))
        return 0 if res.get("connected") else 1
    try:
        actions = {
            "candles": lambda: client.get_historical_candles(
                args.symbol, args.days, args.interval, args.exchange, args.segment, args.start, args.end
            ),
            "quote": lambda: client.get_quote(args.symbol, args.exchange, args.segment),
            "ltp": lambda: client.get_ltp(args.symbols, args.segment),
            "ohlc": lambda: client.get_ohlc(args.symbols, args.segment),
            "option-chain": lambda: client.get_option_chain(args.underlying, args.expiry_date, args.exchange),
        }
        print(json.dumps(actions[args.cmd](), indent=2))
        return 0
    except (GrowwAuthError, GrowwAPIError) as exc:
        print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
