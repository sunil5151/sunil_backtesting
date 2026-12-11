"""Free external market data fetchers for Market Intelligence Google Sheets."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from datetime import date, datetime, timedelta
import io
import os
from urllib.parse import quote
from zoneinfo import ZoneInfo

import requests

try:
    from dotenv import load_dotenv
    load_dotenv(".env")
except ImportError:
    pass

IST = ZoneInfo("Asia/Kolkata")
NSE_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/128.0.0.0 Safari/537.36",
    "Accept": "*/*",
    "Referer": "https://www.nseindia.com/",
}
TARGET_NSE_INDICES = {
    "Nifty 50", "Nifty Bank", "India VIX",
    "Nifty IT", "Nifty Pharma", "Nifty Financial Services",
    "Nifty Metal", "Nifty Auto", "Nifty FMCG", "Nifty Realty",
    "Nifty Energy", "Nifty Media", "Nifty Consumer Durables",
}


def fetch_fred_series(series_id: str, start_iso: str = "2025-12-01", timeout: int = 12) -> dict[str, float]:
    """Fetch FRED daily observations via official API (if key set), NY Fed EFFR, or CSV fallback."""
    out: dict[str, float] = {}
    api_key = os.getenv("FRED_API_KEY", "").strip()
    if api_key:
        try:
            r = requests.get(
                "https://api.stlouisfed.org/fred/series/observations",
                params={"series_id": series_id, "api_key": api_key, "file_type": "json", "observation_start": start_iso},
                timeout=timeout,
            )
            if r.status_code == 200:
                for obs in r.json().get("observations") or []:
                    d_iso, raw_val = str(obs.get("date", "")).strip(), str(obs.get("value", "")).strip()
                    if d_iso >= start_iso and raw_val not in ("", "."):
                        try:
                            out[d_iso] = float(raw_val)
                        except ValueError:
                            continue
                if out:
                    return out
        except (requests.RequestException, ValueError):
            pass

    if series_id == "DFF":
        try:
            end_iso = datetime.now(IST).date().isoformat()
            r = requests.get(
                f"https://markets.newyorkfed.org/api/rates/unsecured/effr/search.json?startDate={start_iso}&endDate={end_iso}",
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=timeout,
            )
            if r.status_code == 200:
                for item in r.json().get("refRates") or []:
                    d_iso = str(item.get("effectiveDate", "")).strip()
                    val = item.get("percentRate")
                    if d_iso >= start_iso and val is not None:
                        out[d_iso] = float(val)
                if out:
                    return out
        except (requests.RequestException, ValueError, TypeError):
            pass

    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={quote(series_id, safe='')}&cosd={start_iso}"
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=timeout)
        if r.status_code != 200:
            return out
        reader = csv.reader(io.StringIO(r.text))
        next(reader, None)
        for row in reader:
            if len(row) < 2:
                continue
            d_iso, raw_val = row[0].strip(), row[1].strip()
            if d_iso < start_iso or raw_val in ("", "."):
                continue
            try:
                out[d_iso] = float(raw_val)
            except ValueError:
                continue
    except requests.RequestException:
        return out
    return out


def fetch_yahoo_series(symbol: str, range_str: str = "2y", timeout: int = 12) -> dict[str, float]:
    """Fetch Yahoo Finance 1d closes mapped to exchange-local YYYY-MM-DD."""
    out: dict[str, float] = {}
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{quote(symbol, safe='')}?interval=1d&range={range_str}"
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=timeout)
        if r.status_code != 200:
            return out
        res = ((r.json() or {}).get("chart") or {}).get("result") or []
        if not res:
            return out
        tz_name = ((res[0].get("meta") or {}).get("exchangeTimezoneName")) or "America/New_York"
        tz = ZoneInfo(tz_name)
        ts_list = res[0].get("timestamp") or []
        closes = (((res[0].get("indicators") or {}).get("quote") or [{}])[0].get("close")) or []
        for ts, cls in zip(ts_list, closes):
            if ts is None or cls is None:
                continue
            d_iso = datetime.fromtimestamp(int(ts), tz=tz).date().isoformat()
            out[d_iso] = float(cls)
    except (requests.RequestException, ValueError, KeyError, IndexError):
        return out
    return out


def _fetch_one_nse_day(d_iso: str, timeout: int = 12) -> tuple[str, dict[str, float], tuple[int, int, float] | None]:
    ddmmyyyy = datetime.strptime(d_iso, "%Y-%m-%d").strftime("%d%m%Y")
    sess = requests.Session()
    sess.headers.update(NSE_HEADERS)
    idx_map: dict[str, float] = {}
    breadth: tuple[int, int, float] | None = None

    ind_url = f"https://nsearchives.nseindia.com/content/indices/ind_close_all_{ddmmyyyy}.csv"
    try:
        r_ind = sess.get(ind_url, timeout=timeout)
        if r_ind.status_code == 200 and len(r_ind.text) > 300:
            reader = csv.DictReader(io.StringIO(r_ind.text))
            for row in reader:
                norm = {str(k).strip(): str(v).strip() for k, v in row.items() if k}
                name = norm.get("Index Name", "")
                if name in TARGET_NSE_INDICES:
                    try:
                        idx_map[name] = float(norm.get("Closing Index Value", ""))
                    except ValueError:
                        continue
    except requests.RequestException:
        pass

    if not idx_map:
        return d_iso, idx_map, breadth

    bhav_url = f"https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{ddmmyyyy}.csv"
    try:
        r_bhav = sess.get(bhav_url, timeout=timeout)
        if r_bhav.status_code == 200 and len(r_bhav.text) > 1000:
            reader = csv.DictReader(io.StringIO(r_bhav.text))
            adv, dec = 0, 0
            for row in reader:
                norm = {str(k).strip(): str(v).strip() for k, v in row.items() if k}
                if norm.get("SERIES", "").upper() != "EQ":
                    continue
                try:
                    prev = float(norm.get("PREV_CLOSE", ""))
                    cls = float(norm.get("CLOSE_PRICE", ""))
                except ValueError:
                    continue
                if cls > prev:
                    adv += 1
                elif cls < prev:
                    dec += 1
            if adv + dec > 0:
                breadth = (adv, dec, round(adv / dec, 2) if dec > 0 else 0.0)
    except requests.RequestException:
        pass

    return d_iso, idx_map, breadth


def fetch_nse_archives_parallel(
    dates_iso: list[str], max_workers: int = 8,
) -> tuple[dict[str, dict[str, float]], dict[str, tuple[int, int, float]]]:
    """Pull official NSE daily index CSVs and full EQ Bhavcopy breadth in parallel."""
    idx_out: dict[str, dict[str, float]] = {}
    breadth_out: dict[str, tuple[int, int, float]] = {}
    if not dates_iso:
        return idx_out, breadth_out
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = [pool.submit(_fetch_one_nse_day, d) for d in dates_iso]
        for fut in as_completed(futures):
            d_iso, imap, br = fut.result()
            if imap:
                idx_out[d_iso] = imap
            if br:
                breadth_out[d_iso] = br
    return idx_out, breadth_out


def fetch_nse_fiidii_latest(timeout: int = 12) -> dict[str, dict[str, float]]:
    """Fetch latest provisional cash-market FII/DII net flows (Rs Cr) from NSE."""
    out: dict[str, dict[str, float]] = {}
    sess = requests.Session()
    sess.headers.update({**NSE_HEADERS, "Accept": "application/json"})
    try:
        sess.get("https://www.nseindia.com", timeout=timeout)
        r = sess.get("https://www.nseindia.com/api/fiidiiTradeReact", timeout=timeout)
        if r.status_code != 200:
            return out
        for item in r.json():
            raw_d = str(item.get("date", "")).strip()
            cat = str(item.get("category", "")).upper()
            try:
                d_iso = datetime.strptime(raw_d, "%d-%b-%Y").date().isoformat()
                net = float(item.get("netValue"))
            except (ValueError, TypeError):
                continue
            bucket = out.setdefault(d_iso, {})
            if "FII" in cat:
                bucket["fii"] = net
            elif "DII" in cat:
                bucket["dii"] = net
    except (requests.RequestException, ValueError, TypeError):
        return out
    return out


def fetch_cnbc_india10y_latest(timeout: int = 10) -> dict[str, float]:
    """Fetch latest India 10Y G-Sec yield quote (%) keyed to IST YYYY-MM-DD."""
    url = (
        "https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol"
        "?symbols=IN10Y&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json"
    )
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=timeout)
        if r.status_code != 200:
            return {}
        q = ((r.json().get("FormattedQuoteResult") or {}).get("FormattedQuote") or [{}])[0]
        raw_val = str(q.get("last", "")).replace("%", "").strip()
        raw_ts = str(q.get("last_time", "")).strip()
        if not raw_val or not raw_ts:
            return {}
        dt = datetime.fromisoformat(raw_ts)
        d_iso = dt.astimezone(IST).date().isoformat()
        return {d_iso: float(raw_val)}
    except (requests.RequestException, ValueError, KeyError, IndexError):
        return {}


def weekday_dates(start_iso: str, end_iso: str) -> list[str]:
    """Return all Mon-Fri YYYY-MM-DD strings between start_iso and end_iso inclusive."""
    cur = date.fromisoformat(start_iso)
    end = date.fromisoformat(end_iso)
    out: list[str] = []
    while cur <= end:
        if cur.weekday() < 5:
            out.append(cur.isoformat())
        cur += timedelta(days=1)
    return out
