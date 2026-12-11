"""[13] Local Sonar CSV dataset fetcher (dataset/sonar_data_v1.csv)."""
from __future__ import annotations

from pathlib import Path
import csv
import time
from typing import Any

import pandas as pd

from shared import PipelineContext

TAG = "13"
NAME = "Local Sonar CSV News Dataset"
LAYER = "fetcher"

SENTIMENT_MAP = {"bullish": 1.0, "bearish": -1.0, "neutral": 0.0}


def _read_sonar_rows(csv_path: Path) -> pd.DataFrame:
    """Read CSV safely, tolerating a truncated final line/unclosed quote."""
    try:
        return pd.read_csv(csv_path)
    except pd.errors.ParserError:
        raw_lines = csv_path.read_text(encoding="utf-8", errors="replace").splitlines()
        if not raw_lines:
            return pd.DataFrame()
        header = next(csv.reader([raw_lines[0]]))
        parsed_rows = []
        for ln in raw_lines[1:]:
            if not ln.strip():
                continue
            fixed = ln + '"' if ln.count('"') % 2 == 1 else ln
            try:
                vals = next(csv.reader([fixed]))
            except csv.Error:
                continue
            if len(vals) >= 7:
                vals = (vals + [""] * len(header))[: len(header)]
                parsed_rows.append(vals)
        return pd.DataFrame(parsed_rows, columns=header)


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        rel_path = str((cfg.get("params") or {}).get("csv_path", "dataset/sonar_data_v1.csv"))
        csv_path = Path(rel_path)
        if not csv_path.is_absolute():
            csv_path = ctx.base_dir / csv_path
        if not csv_path.exists():
            return {"status": "ERROR", "summary": f"CSV not found: {csv_path}", "latency_ms": (time.perf_counter() - t0) * 1000.0}

        df = _read_sonar_rows(csv_path)
        items, sentiments = [], []
        for _, row in df.iterrows():
            headline = str(row.get("Headline") or "").strip()
            if not headline:
                continue
            impact = str(row.get("Market_Impact_Stocks_Sectors") or "").strip()
            src = str(row.get("Source") or "SONAR_CSV").strip()
            pub = str(row.get("Published_Timestamp_IST") or "").strip()
            sent_raw = str(row.get("Sentiment") or "").strip().lower()
            if sent_raw in SENTIMENT_MAP:
                sentiments.append(SENTIMENT_MAP[sent_raw])
            items.append({
                "source": src,
                "title": headline,
                "summary": f"Impact: {impact}" if impact else "",
                "published": pub,
                "sentiment": sent_raw,
            })

        ms = (time.perf_counter() - t0) * 1000.0
        ctx.raw[TAG] = {
            "source_tag": "SONAR_CSV",
            "step_id": "13_sonar_csv",
            "api_name": NAME,
            "items": items,
            "sentiments": sentiments,
        }
        return {"status": "OK", "summary": f"Loaded {len(items)} rows from {csv_path.name}.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
