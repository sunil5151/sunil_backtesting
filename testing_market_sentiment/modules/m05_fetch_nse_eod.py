"""[05] NSE official EOD archives fetcher (last N trading days)."""
from __future__ import annotations

from datetime import datetime, timedelta
import io
import time
from typing import Any

import pandas as pd
import requests

from shared import IST, PipelineContext

TAG = "05"
NAME = "NSE EOD Archives (Indices + Bhavcopy + FII OI)"
LAYER = "fetcher"


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        sess = requests.Session()
        sess.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/128.0.0.0 Safari/537.36",
            "Accept": "*/*",
            "Referer": "https://www.nseindia.com/",
        })

        lookback = int(ctx.settings.get("EOD_LOOKBACK_DAYS", 5))
        max_back = int((cfg.get("params") or {}).get("max_calendar_back", 15))
        today_ist = datetime.now(IST).date()

        ind_frames, bhav_frames, valid_days = [], [], []
        fao_txt_latest = None

        for back in range(0, max_back):
            if len(valid_days) >= lookback:
                break
            cand = today_ist - timedelta(days=back)
            if cand.weekday() >= 5:
                continue
            ddmmyyyy = cand.strftime("%d%m%Y")
            d_iso = cand.isoformat()

            r_ind = sess.get(f"https://nsearchives.nseindia.com/content/indices/ind_close_all_{ddmmyyyy}.csv", timeout=10)
            if r_ind.status_code != 200 or len(r_ind.text) < 500:
                continue
            r_bhav = sess.get(f"https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{ddmmyyyy}.csv", timeout=12)
            if r_bhav.status_code != 200 or len(r_bhav.text) < 1000:
                continue

            if not valid_days:
                r_fao = sess.get(f"https://nsearchives.nseindia.com/content/nsccl/fao_participant_oi_{ddmmyyyy}.csv", timeout=10)
                if r_fao.status_code == 200:
                    fao_txt_latest = r_fao.text

            valid_days.append(d_iso)

            idf = pd.read_csv(io.StringIO(r_ind.text), dtype=str)
            idf.columns = [c.strip() for c in idf.columns]
            idf["date"] = d_iso
            idf["Index Name"] = idf["Index Name"].astype(str).str.strip()
            idf["close"] = pd.to_numeric(idf["Closing Index Value"].astype(str).str.strip(), errors="coerce")
            idf["chg_pct"] = pd.to_numeric(idf.get("Change(%)", "").astype(str).str.strip(), errors="coerce")
            ind_frames.append(idf[["date", "Index Name", "close", "chg_pct"]])

            bdf = pd.read_csv(io.StringIO(r_bhav.text), dtype=str)
            bdf.columns = [c.strip() for c in bdf.columns]
            bdf["SYMBOL"] = bdf["SYMBOL"].astype(str).str.strip().str.upper()
            bdf["SERIES"] = bdf["SERIES"].astype(str).str.strip().str.upper()
            eq_all = bdf[bdf["SERIES"] == "EQ"].copy()
            eq_all["close"] = pd.to_numeric(eq_all["CLOSE_PRICE"].astype(str).str.strip(), errors="coerce")
            eq_all["prev_close"] = pd.to_numeric(eq_all["PREV_CLOSE"].astype(str).str.strip(), errors="coerce")
            eq_all["volume"] = pd.to_numeric(eq_all["TTL_TRD_QNTY"].astype(str).str.strip(), errors="coerce")
            eq_all["deliv_pct"] = pd.to_numeric(eq_all.get("DELIV_PER", pd.Series(dtype=str)).astype(str).str.strip(), errors="coerce")
            eq_all["date"] = d_iso
            bhav_frames.append(eq_all[["date", "SYMBOL", "close", "prev_close", "volume", "deliv_pct"]])

        ms = (time.perf_counter() - t0) * 1000.0
        if not valid_days:
            return {"status": "ERROR", "summary": f"No NSE EOD archives found in last {max_back} calendar days.", "latency_ms": ms}

        valid_days_sorted = sorted(valid_days)
        eod_date = valid_days_sorted[-1]
        ctx.eod_as_of_date = eod_date
        ctx.raw[TAG] = {
            "valid_days_sorted": valid_days_sorted,
            "eod_as_of_date": eod_date,
            "ind_all": pd.concat(ind_frames, ignore_index=True).sort_values("date"),
            "bhav_all": pd.concat(bhav_frames, ignore_index=True).sort_values("date"),
            "fao_txt_latest": fao_txt_latest,
        }
        return {"status": "OK", "summary": f"Fetched {len(valid_days_sorted)}d NSE EOD up to {eod_date}.", "latency_ms": ms}
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
