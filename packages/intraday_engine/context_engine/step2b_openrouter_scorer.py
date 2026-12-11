"""Step 2B: OpenRouter JSON-mode text scorer with Pydantic validation and confidence weighting."""
from __future__ import annotations

import json
from pathlib import Path
import re

import numpy as np
import pandas as pd
from pydantic import BaseModel, Field, field_validator
import requests

from context_engine.settings import SECTOR_INDEX_MAP, load_settings
from context_engine.universe_builder import build_or_load_universe_map

MIN_CONFIDENCE = 0.40


class StockScoreItem(BaseModel):
    symbol: str
    score: float = Field(ge=-1.0, le=1.0)
    event: str = ""
    confidence: float = Field(ge=0.0, le=1.0)


class OpenRouterContextResponse(BaseModel):
    market_news_score: float | None = Field(default=None, ge=-1.0, le=1.0)
    market_summary: list[str] = Field(default_factory=list)
    sector_scores: dict[str, float | None] = Field(default_factory=dict)
    stock_scores: list[StockScoreItem] = Field(default_factory=list)

    @field_validator("market_summary", mode="before")
    @classmethod
    def _cap_summary(cls, v):
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:3]


def _build_prompt(text_payload: dict, valid_sectors: list[str]) -> str:
    headlines = [
        f"- [{h.get('source', '')}] {h.get('title', '')} | {h.get('summary', '')[:160]}"
        for h in (text_payload.get("headlines") or [])[:20]
    ]
    manuals = [
        f"[Manual:{m.get('file', '')}]\n{m.get('excerpt', '')[:4000]}"
        for m in (text_payload.get("manual_drops") or [])[:3]
    ]
    body = "\n".join(headlines + manuals)
    return (
        "Analyze these fresh Indian NSE overnight news/transcript excerpts.\n"
        "Return ONLY valid JSON matching this exact schema:\n"
        "{\n"
        '  "market_news_score": float in [-1.0, +1.0] or null,\n'
        '  "market_summary": ["bullet 1", "bullet 2", "bullet 3"],\n'
        f'  "sector_scores": {{only keys from {valid_sectors} -> float in [-1.0, +1.0] or null}},\n'
        '  "stock_scores": [{"symbol": "NSE_TICKER", "score": float in [-1.0, +1.0], "event": "short tag", "confidence": float in [0.0, 1.0]}]\n'
        "}\n"
        "Rules: Leave unmentioned sectors/stocks omitted or null. Never invent numeric prices.\n\n"
        f"TEXT INPUTS:\n{body}"
    )


def _strip_json_fences(raw_text: str) -> str:
    cleaned = (raw_text or "").strip()
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL)
    return m.group(1) if m else cleaned


def postprocess_openrouter_response(
    parsed: OpenRouterContextResponse,
    universe_df: pd.DataFrame,
    status: str = "OK",
) -> dict:
    """Apply deterministic Python filtering (symbol whitelist, conf>=0.40, weighted mean, NaN)."""
    valid_sym_map: dict[str, str] = {}
    for _, row in universe_df.iterrows():
        s = str(row["symbol"]).strip().upper()
        e = str(row.get("engine_symbol", "")).strip().upper()
        valid_sym_map[s] = s
        if e:
            valid_sym_map[e] = s

    valid_sectors = set(SECTOR_INDEX_MAP.keys())
    sec_out: dict[str, float] = {sec: float("nan") for sec in SECTOR_INDEX_MAP}
    for sec, val in (parsed.sector_scores or {}).items():
        if sec in valid_sectors and val is not None and not np.isnan(val):
            sec_out[sec] = round(float(np.clip(val, -1.0, 1.0)), 4)

    buckets: dict[str, list[tuple[float, float, str]]] = {}
    for item in parsed.stock_scores:
        canon = valid_sym_map.get(item.symbol.strip().upper())
        if not canon or item.confidence < MIN_CONFIDENCE:
            continue
        buckets.setdefault(canon, []).append((float(item.score), float(item.confidence), item.event.strip()))

    stock_rows = []
    for _, urow in universe_df.iterrows():
        sym = str(urow["symbol"]).strip().upper()
        hits = buckets.get(sym, [])
        if hits:
            w_sum = sum(conf for _, conf, _ in hits)
            w_score = sum(sc * conf for sc, conf, _ in hits) / w_sum
            events = "; ".join(ev for _, _, ev in hits if ev)
            score_val = round(float(np.clip(w_score, -1.0, 1.0)), 4)
            conf_val = round(w_sum / len(hits), 3)
        else:
            score_val, conf_val, events = float("nan"), float("nan"), ""
        stock_rows.append({
            "symbol": sym,
            "news_score": score_val,
            "confidence": conf_val,
            "event": events,
            "data_type": "OPINION",
            "verified": False,
        })

    mkt_score = (
        round(float(np.clip(parsed.market_news_score, -1.0, 1.0)), 4)
        if parsed.market_news_score is not None else float("nan")
    )
    return {
        "status": status,
        "data_type": "OPINION",
        "verified": False,
        "market_news_score": mkt_score,
        "market_summary": parsed.market_summary[:3],
        "sector_scores": sec_out,
        "stock_scores_df": pd.DataFrame(stock_rows),
    }


def _skipped_result(universe_df: pd.DataFrame, reason: str, status: str = "SKIPPED") -> dict:
    empty = OpenRouterContextResponse(
        market_news_score=None,
        market_summary=[reason],
        sector_scores={},
        stock_scores=[],
    )
    return postprocess_openrouter_response(empty, universe_df, status=status)


def run_openrouter_scorer(
    target_day_iso: str,
    text_payload: dict | None = None,
    quant_root: Path | None = None,
) -> dict:
    """Run single OpenRouter JSON call for Step 1B text inputs and save news_scores.parquet."""
    settings = load_settings(quant_root=quant_root)
    universe_df = build_or_load_universe_map()

    if text_payload is None:
        in_path = settings.text_inputs_dir / target_day_iso / "step1b_fresh_text.json"
        text_payload = json.loads(in_path.read_text(encoding="utf-8")) if in_path.exists() else {}

    headlines = text_payload.get("headlines") or []
    manuals = text_payload.get("manual_drops") or []

    if not settings.has_openrouter:
        res = _skipped_result(universe_df, "OpenRouter skipped (no OPENROUTER_API_KEY configured); numeric factors intact.")
    elif not headlines and not manuals:
        res = _skipped_result(universe_df, "OpenRouter skipped (0 fresh <16h headlines and 0 manual drops); scores set to NaN.")
    else:
        prompt = _build_prompt(text_payload, list(SECTOR_INDEX_MAP.keys()))
        try:
            resp = requests.post(
                settings.openrouter_base_url,
                headers={
                    "Authorization": f"Bearer {settings.openrouter_api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": settings.openrouter_model,
                    "temperature": 0.0,
                    "response_format": {"type": "json_object"},
                    "messages": [
                        {"role": "system", "content": "You are a strict financial news JSON extractor. Never output prose outside JSON."},
                        {"role": "user", "content": prompt},
                    ],
                },
                timeout=settings.openrouter_timeout_seconds,
            )
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"]
            raw_obj = json.loads(_strip_json_fences(content))
            parsed = OpenRouterContextResponse.model_validate(raw_obj)
            res = postprocess_openrouter_response(parsed, universe_df, status="OK")
        except requests.HTTPError as exc:
            code = exc.response.status_code if exc.response is not None else "?"
            msg = f"OpenRouter HTTP {code} (check/renew OPENROUTER_API_KEY or model in .env); news scores set to NaN."
            res = _skipped_result(universe_df, msg, status=f"FALLBACK_HTTP_{code}")
        except Exception as exc:
            res = _skipped_result(
                universe_df,
                f"OpenRouter call fallback ({type(exc).__name__}); news scores set to NaN.",
                status="FALLBACK_NAN",
            )

    out_dir = settings.text_scores_dir / target_day_iso
    out_dir.mkdir(parents=True, exist_ok=True)
    res["stock_scores_df"].to_parquet(out_dir / "news_scores.parquet", index=False)
    meta = {
        "day": target_day_iso,
        "status": res["status"],
        "data_type": res["data_type"],
        "verified": res["verified"],
        "market_news_score": None if np.isnan(res["market_news_score"]) else res["market_news_score"],
        "market_summary": res["market_summary"],
        "sector_scores": {k: (None if np.isnan(v) else v) for k, v in res["sector_scores"].items()},
    }
    (out_dir / "summary.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return res
