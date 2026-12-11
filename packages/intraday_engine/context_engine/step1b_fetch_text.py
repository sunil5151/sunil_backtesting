"""Step 1B: Fresh text ingestion (<16h RSS, deduplication, and <15KB transcript slicing)."""
from __future__ import annotations

from calendar import timegm
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import json
from pathlib import Path
import re

import feedparser
import requests

from context_engine.settings import IST, load_settings
from context_engine.universe_builder import build_or_load_universe_map

RSS_FEEDS: list[tuple[str, str]] = [
    ("Livemint Markets", "https://www.livemint.com/rss/markets"),
    ("ET Markets", "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms"),
    (
        "Google News India",
        "https://news.google.com/rss/search?q=(site:livemint.com+OR+site:business-standard.com+OR+site:reuters.com)+NSE+OR+Nifty&hl=en-IN&gl=IN&ceid=IN:en",
    ),
]

MAX_HEADLINES = 20
MAX_AGE_HOURS = 16
MAX_MANUAL_BYTES = 15 * 1024
MACRO_KEYWORDS = {"nifty", "sensex", "rbi", "fii", "dii", "outlook", "guidance", "results", "nse", "bank", "auto", "pharma", "metal", "fmcg", "energy", "realty", "infra", "finserv"}


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]{2,}", (text or "").lower()))


def is_similar_title(title_a: str, title_b: str, threshold: float = 0.70) -> bool:
    """Return True if token Jaccard overlap exceeds threshold."""
    ta, tb = _tokens(title_a), _tokens(title_b)
    if not ta or not tb:
        return False
    return (len(ta & tb) / len(ta | tb)) > threshold


def _parse_entry_dt(entry: dict) -> datetime | None:
    for field in ("published", "updated"):
        raw = entry.get(field)
        if raw:
            try:
                dt = parsedate_to_datetime(raw)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                return dt.astimezone(IST)
            except Exception:
                pass
    for field in ("published_parsed", "updated_parsed"):
        val = entry.get(field)
        if val:
            return datetime.fromtimestamp(timegm(val), timezone.utc).astimezone(IST)
    return None


def filter_fresh_headlines(
    items: list[dict],
    cutoff_ist: datetime,
    max_age_hours: int = MAX_AGE_HOURS,
    max_items: int = MAX_HEADLINES,
) -> list[dict]:
    """Keep items published within max_age_hours, deduplicate >70% overlap, cap at max_items."""
    min_dt = cutoff_ist - timedelta(hours=max_age_hours)
    fresh = []
    for item in items:
        pub = item.get("published_dt")
        if pub is None or pub < min_dt or pub > cutoff_ist + timedelta(minutes=15):
            continue
        fresh.append(item)

    fresh.sort(key=lambda x: x["published_dt"], reverse=True)
    deduped = []
    for item in fresh:
        title = str(item.get("title", "")).strip()
        if not title or any(is_similar_title(title, prev["title"]) for prev in deduped):
            continue
        deduped.append({
            "source": item.get("source", "RSS"),
            "title": title,
            "published_ist": item["published_dt"].isoformat(),
            "summary": str(item.get("summary", ""))[:280],
        })
        if len(deduped) >= max_items:
            break
    return deduped


def _poll_rss_feeds() -> list[dict]:
    collected = []
    headers = {"User-Agent": "Mozilla/5.0"}
    for name, url in RSS_FEEDS:
        try:
            resp = requests.get(url, headers=headers, timeout=8)
            resp.raise_for_status()
            parsed = feedparser.parse(resp.text)
            for entry in parsed.entries:
                dt = _parse_entry_dt(entry)
                if dt is not None:
                    collected.append({
                        "source": name,
                        "title": str(entry.get("title", "")).strip(),
                        "summary": re.sub(r"<[^>]+>", " ", str(entry.get("summary", ""))).strip(),
                        "published_dt": dt,
                    })
        except Exception:
            continue
    return collected


def _poll_optional_apis(settings) -> list[dict]:
    items = []
    if settings.newsdata_api_key:
        try:
            r = requests.get(
                "https://newsdata.io/api/1/latest",
                params={"apikey": settings.newsdata_api_key, "country": "in", "category": "business"},
                timeout=8,
            )
            for art in (r.json().get("results") or [])[:10]:
                pub_raw = art.get("pubDate")
                try:
                    dt = datetime.fromisoformat(str(pub_raw).replace("Z", "+00:00"))
                    if dt.tzinfo is None:
                        dt = dt.replace(tzinfo=timezone.utc)
                    items.append({
                        "source": "NewsData",
                        "title": str(art.get("title", "")).strip(),
                        "summary": str(art.get("description", "") or "")[:280],
                        "published_dt": dt.astimezone(IST),
                    })
                except Exception:
                    pass
        except Exception:
            pass
    return items


def slice_manual_transcript(text: str, symbols: set[str], max_bytes: int = MAX_MANUAL_BYTES) -> str:
    """Keep raw text if <= 15KB; otherwise extract lines matching symbols/sectors/macro keywords."""
    raw_bytes = text.encode("utf-8", errors="ignore")
    if len(raw_bytes) <= max_bytes:
        return text.strip()

    keywords = {s.lower() for s in symbols if len(s) >= 2} | MACRO_KEYWORDS
    selected: list[str] = []
    used = 0
    for line in text.splitlines():
        clean = line.strip()
        if not clean:
            continue
        low = clean.lower()
        if any(k in low for k in keywords):
            chunk = (clean + "\n").encode("utf-8", errors="ignore")
            if used + len(chunk) > max_bytes:
                break
            selected.append(clean)
            used += len(chunk)
    return "\n".join(selected)


def _read_manual_drops(manual_dir: Path, symbols: set[str]) -> list[dict]:
    drops = []
    for path in sorted(manual_dir.glob("*.txt")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        sliced = slice_manual_transcript(raw, symbols)
        if sliced:
            drops.append({"file": path.name, "excerpt": sliced})
    return drops


def fetch_fresh_text(
    as_of_ist: datetime | None = None,
    quant_root: Path | None = None,
) -> dict:
    """Ingest RSS + optional APIs + sliced manual transcripts and write step1b_fresh_text.json."""
    settings = load_settings(quant_root=quant_root)
    now_ist = as_of_ist or datetime.now(IST)
    day_iso = now_ist.date().isoformat()
    universe = build_or_load_universe_map()
    symbols = set(universe["symbol"].astype(str).str.upper()) | set(universe["engine_symbol"].astype(str).str.upper())

    raw_items = _poll_rss_feeds() + _poll_optional_apis(settings)
    headlines = filter_fresh_headlines(raw_items, now_ist)
    manual_drops = _read_manual_drops(settings.manual_drop_dir, symbols)

    payload = {
        "as_of_ist": now_ist.isoformat(),
        "day": day_iso,
        "headline_count": len(headlines),
        "manual_count": len(manual_drops),
        "headlines": headlines,
        "manual_drops": manual_drops,
    }
    out_dir = settings.text_inputs_dir / day_iso
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "step1b_fresh_text.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload
