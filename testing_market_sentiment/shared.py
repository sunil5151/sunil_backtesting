"""Shared constants, context state, env/universe loaders, and pure math helpers."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
import hashlib
import os
from pathlib import Path
import re
import time
from typing import Any
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
import requests

BASE_DIR = Path(__file__).resolve().parent
IST = ZoneInfo("Asia/Kolkata")

SECTOR_INDEX_MAP: dict[str, str] = {
    "Bank": "Nifty Bank",
    "IT": "Nifty IT",
    "Auto": "Nifty Auto",
    "Pharma": "Nifty Pharma",
    "Metal": "Nifty Metal",
    "FMCG": "Nifty FMCG",
    "Energy": "Nifty Energy",
    "Realty": "Nifty Realty",
    "Infra": "Nifty Infrastructure",
    "FinServ": "Nifty Financial Services",
}
INDEX_TO_SECTOR: dict[str, str] = {v: k for k, v in SECTOR_INDEX_MAP.items()}

BULL_WORDS: set[str] = {
    "surge", "rally", "gain", "jump", "beat", "record", "upgrade", "profit", "order",
    "win", "expansion", "bullish", "inflow", "buyback", "dividend", "strong", "growth", "approval",
}
BEAR_WORDS: set[str] = {
    "fall", "drop", "slump", "crash", "miss", "downgrade", "loss", "penalty", "probe",
    "fraud", "outflow", "bearish", "weak", "cut", "deficit", "inflation", "tariff", "war", "default",
}
ENV_KEY_NAMES: tuple[str, ...] = (
    "OPENALGO_API_KEY",
    "GROWW_API_KEY",
    "GROWW_ACCESS_SECRET",
    "GROWW_ACCESS_TOKEN",
    "FRED_API_KEY",
    "NEWSDATA_API_KEY",
    "MARKETAUX_API_KEY",
    "OPENROUTER_API_KEY",
)
TEXT_FETCHER_TAGS: tuple[str, ...] = ("08", "10", "11", "12", "13")
_GROWW_TOKEN_CACHE: dict[str, str] = {"token": "", "expiry": "", "key_sig": ""}


def load_env_keys(base_dir: Path = BASE_DIR) -> dict[str, str]:
    """Load API keys from workspace `.env` files read-only without printing secrets."""
    env_files = [p / ".env" for p in [base_dir, *base_dir.parents[:3]] if (p / ".env").exists()]
    try:
        from dotenv import load_dotenv
        for env_path in reversed(env_files):
            load_dotenv(env_path, override=True, encoding="utf-8-sig")
    except ImportError:
        for env_path in reversed(env_files):
            for line in env_path.read_text(encoding="utf-8-sig").splitlines():
                stripped = line.strip()
                if stripped and not stripped.startswith("#") and "=" in stripped:
                    k, v = stripped.split("=", 1)
                    os.environ[k.strip()] = v.strip().strip('"').strip("'")
    return {k: os.getenv(k, "").strip() for k in ENV_KEY_NAMES}


def load_universe(base_dir: Path = BASE_DIR) -> tuple[pd.DataFrame, list[str], dict[str, str]]:
    """Load Nifty-100 symbol and sector map read-only from intraday-engine config."""
    csv_path = next(
        (
            p / "intraday-engine" / "intraday-engine" / "config" / "nifty100_isin_map.csv"
            for p in [base_dir, *base_dir.parents[:3]]
            if (p / "intraday-engine" / "intraday-engine" / "config" / "nifty100_isin_map.csv").exists()
        ),
        None,
    )
    if csv_path is None:
        raise FileNotFoundError("Could not locate intraday-engine/intraday-engine/config/nifty100_isin_map.csv")
    df = pd.read_csv(csv_path)
    df["symbol"] = df["symbol"].astype(str).str.strip().str.upper()
    df["sector"] = df["sector"].astype(str).str.strip()
    symbols = df["symbol"].tolist()
    sym_to_sec = dict(zip(df["symbol"], df["sector"]))
    return df, symbols, sym_to_sec


@dataclass
class PipelineContext:
    """Shared execution state passed across all tagged modules 01..22."""

    base_dir: Path
    output_dir: Path
    registry: dict[str, Any]
    settings: dict[str, Any]
    api_keys: dict[str, str]
    universe_df: pd.DataFrame
    nifty100_symbols: list[str]
    symbol_to_sector: dict[str, str]
    sector_index_map: dict[str, str] = field(default_factory=lambda: dict(SECTOR_INDEX_MAP))
    raw: dict[str, Any] = field(default_factory=dict)
    headlines_pool: list[dict] = field(default_factory=list)
    live_quotes: dict[str, dict] = field(default_factory=dict)
    eod_sector_base: pd.DataFrame = field(default_factory=pd.DataFrame)
    eod_stock_base: pd.DataFrame = field(default_factory=pd.DataFrame)
    eod_as_of_date: str = ""
    detected_expiry: str = ""
    detected_option_symbols: dict[str, str] = field(default_factory=dict)
    morning_brief: list[str] = field(default_factory=list)
    sector_news_map: dict[str, float] = field(default_factory=dict)
    stock_news_map: dict[str, float] = field(default_factory=dict)
    module_audit: dict[str, dict] = field(default_factory=dict)
    scored_entries: list[dict] = field(default_factory=list)
    matrix: dict[str, Any] = field(default_factory=dict)
    artifacts: dict[str, Any] = field(default_factory=dict)

    def module_cfg(self, tag: str) -> dict[str, Any]:
        for mod in self.registry.get("modules", []):
            if str(mod.get("tag")) == str(tag):
                return mod
        return {}


def clamp(val: float, lo: float = -1.0, hi: float = 1.0) -> float:
    return float(max(lo, min(hi, val)))


def nan_weighted_mean(pairs: list[tuple[float | None, float]], min_weight: float = 0.0) -> float:
    num, den = 0.0, 0.0
    for val, w in pairs:
        if val is not None and not pd.isna(val):
            num += float(val) * w
            den += w
    if den <= 0 or den < min_weight:
        return float("nan")
    return round(clamp(num / den), 4)


def score_to_label(score: float | None) -> str:
    if score is None or pd.isna(score):
        return "N/A"
    if score >= 0.25:
        return "BULLISH"
    if score >= 0.10:
        return "MILD BULLISH"
    if score <= -0.25:
        return "BEARISH"
    if score <= -0.10:
        return "MILD BEARISH"
    return "NEUTRAL"


def lexicon_headline_score(texts: list[str]) -> float:
    if not texts:
        return 0.0
    vals = []
    for txt in texts:
        tokens = re.findall(r"[a-z]+", (txt or "").lower())
        pos = sum(1 for t in tokens if t in BULL_WORDS)
        neg = sum(1 for t in tokens if t in BEAR_WORDS)
        vals.append(((pos - neg) / (pos + neg)) if (pos + neg) > 0 else 0.0)
    return round(clamp(float(np.mean(vals)) * 1.5), 4)


def rebuild_headlines_pool(ctx: PipelineContext) -> int:
    """Build deduplicated headline pool from active raw text fetchers (08, 10, 11, 12, 13)."""
    ctx.headlines_pool.clear()
    seen: set[str] = set()
    for tag in TEXT_FETCHER_TAGS:
        payload = ctx.raw.get(tag)
        if not isinstance(payload, dict):
            continue
        source_tag = str(payload.get("source_tag") or f"SRC_{tag}")
        for it in payload.get("items") or []:
            title = str(it.get("title") or "").strip()
            key = title.lower()[:70]
            if len(title) < 8 or key in seen:
                continue
            seen.add(key)
            ctx.headlines_pool.append({
                "source": str(it.get("source") or source_tag),
                "source_tag": source_tag,
                "fetcher_tag": tag,
                "title": title,
                "summary": str(it.get("summary") or "").strip()[:240],
                "published": str(it.get("published") or ""),
            })
    return len(ctx.headlines_pool)


def has_groww_auth(ctx: PipelineContext) -> bool:
    manual = bool(ctx.api_keys.get("GROWW_ACCESS_TOKEN", "").strip())
    pair = bool(ctx.api_keys.get("GROWW_API_KEY", "").strip() and ctx.api_keys.get("GROWW_ACCESS_SECRET", "").strip())
    return manual or pair


def get_groww_access_token(ctx: PipelineContext, force_refresh: bool = False) -> tuple[str, str]:
    """Authenticate Groww via GROWW_ACCESS_TOKEN or GROWW_API_KEY + GROWW_ACCESS_SECRET."""
    manual_tok = ctx.api_keys.get("GROWW_ACCESS_TOKEN", "").strip()
    if manual_tok:
        return manual_tok, "manual_access_token"
    api_key = ctx.api_keys.get("GROWW_API_KEY", "").strip()
    api_secret = ctx.api_keys.get("GROWW_ACCESS_SECRET", "").strip()
    if not api_key or not api_secret:
        raise ValueError("Missing GROWW_API_KEY + GROWW_ACCESS_SECRET in .env.")

    key_sig = hashlib.sha256(f"{api_key}:{api_secret}".encode("utf-8")).hexdigest()[:16]
    if not force_refresh and _GROWW_TOKEN_CACHE["token"] and _GROWW_TOKEN_CACHE["key_sig"] == key_sig:
        exp_raw = _GROWW_TOKEN_CACHE.get("expiry", "")
        if not exp_raw:
            return _GROWW_TOKEN_CACHE["token"], "api_key_plus_secret"
        try:
            exp_dt = datetime.fromisoformat(exp_raw)
            if exp_dt.tzinfo is None:
                exp_dt = exp_dt.replace(tzinfo=IST)
            if datetime.now(IST) < exp_dt - timedelta(minutes=2):
                return _GROWW_TOKEN_CACHE["token"], "api_key_plus_secret"
        except Exception:
            pass

    ts = str(int(time.time()))
    checksum = hashlib.sha256((api_secret + ts).encode("utf-8")).hexdigest()
    resp = requests.post(
        "https://api.groww.in/v1/token/api/access",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "X-API-VERSION": "1.0",
        },
        json={"key_type": "approval", "checksum": checksum, "timestamp": ts},
        timeout=ctx.settings.get("REQUEST_TIMEOUT_SEC", 12),
    )
    if resp.status_code != 200:
        raise RuntimeError(f"Groww token exchange HTTP {resp.status_code}: {resp.text[:200]}")
    body = resp.json() if resp.content else {}
    token = body.get("token") or body.get("access_token") or (body.get("payload") or {}).get("token")
    if not token:
        raise RuntimeError(f"Groww token response missing token field: {list(body.keys())}")
    _GROWW_TOKEN_CACHE.update({"token": str(token), "expiry": str(body.get("expiry") or ""), "key_sig": key_sig})
    return str(token), "api_key_plus_secret"


def record_audit(
    ctx: PipelineContext,
    cfg: dict[str, Any],
    status: str,
    score: float | None = None,
    summary: str = "",
    latency_ms: float = 0.0,
) -> dict[str, Any]:
    """Record module execution audit entry for tag 01..22."""
    clean_score = None if (score is None or pd.isna(score)) else round(clamp(float(score)), 4)
    entry = {
        "tag": str(cfg.get("tag", "")),
        "id": str(cfg.get("id", "")),
        "name": str(cfg.get("name", "")),
        "layer": str(cfg.get("layer", "")),
        "pillar": str(cfg.get("pillar", "")),
        "enabled": bool(cfg.get("enabled", False)),
        "status": status,
        "score": clean_score,
        "signal": score_to_label(clean_score),
        "latency_ms": round(float(latency_ms), 1),
        "summary": summary,
    }
    ctx.module_audit[entry["tag"]] = entry
    return entry


def add_scored_entry(
    ctx: PipelineContext,
    tag: str,
    source_tag: str,
    step_id: str,
    api_name: str,
    pillar: str,
    score: float,
    weight: float,
    summary: str,
    metrics: dict | None = None,
    latency_ms: float = 0.0,
) -> dict[str, Any]:
    """Append a normalized [-1, +1] scored contribution for aggregator [21]."""
    clean_score = round(clamp(float(score)), 4)
    row = {
        "tag": str(tag),
        "source_tag": str(source_tag),
        "step_id": step_id,
        "api_name": api_name,
        "pillar": pillar,
        "enabled": True,
        "status": "OK",
        "score": clean_score,
        "signal": score_to_label(clean_score),
        "weight": float(weight),
        "latency_ms": round(float(latency_ms), 1),
        "summary": summary,
        "metrics": metrics or {},
    }
    ctx.scored_entries.append(row)
    return row
