"""[05] NSE official EOD archives fetcher with S3 60-day RAM-only rolling cache."""
from __future__ import annotations

from datetime import datetime, timedelta
import io
import time
from typing import Any

import numpy as np
import pandas as pd
import requests

from shared import IST, PipelineContext, s3_read_csv_gz, s3_write_csv_gz

TAG = "05"
NAME = "NSE EOD Archives (60d S3 Cache: OHLCV + Indices + FII OI)"
LAYER = "fetcher"

STK_COLS = ["date", "SYMBOL", "open", "high", "low", "close", "prev_close", "volume", "deliv_pct"]
IND_COLS = ["date", "Index Name", "open", "high", "low", "close", "chg_pct"]
SUM_COLS = ["date", "advancers", "decliners", "avg_deliv_pct", "fii_idx_long", "fii_idx_short", "fii_idx_net"]


def _get_with_retry(sess: requests.Session, url: str, timeout: int) -> requests.Response | None:
    for attempt in range(2):
        try:
            resp = sess.get(url, timeout=timeout)
            return resp
        except requests.RequestException:
            if attempt == 0:
                time.sleep(0.5)
    return None


def _parse_fii_net(fao_text: str | None) -> tuple[float, float, float]:
    if not fao_text:
        return np.nan, np.nan, np.nan
    lines = str(fao_text).splitlines()
    hdr = next((i for i, ln in enumerate(lines) if ln.strip().startswith("Client Type")), None)
    if hdr is None:
        return np.nan, np.nan, np.nan
    fdf = pd.read_csv(io.StringIO("\n".join(lines[hdr:])), dtype=str)
    fdf.columns = [c.strip() for c in fdf.columns]
    fdf["Client Type"] = fdf["Client Type"].astype(str).str.strip().str.upper()
    fii_r = fdf[fdf["Client Type"] == "FII"]
    if fii_r.empty:
        return np.nan, np.nan, np.nan
    lng = pd.to_numeric(fii_r["Future Index Long"].iloc[0], errors="coerce")
    sht = pd.to_numeric(fii_r["Future Index Short"].iloc[0], errors="coerce")
    if pd.notna(lng) and pd.notna(sht):
        return float(lng), float(sht), float(lng - sht)
    return np.nan, np.nan, np.nan


def _parse_indices(csv_text: str, d_iso: str, target_indices: set[str]) -> pd.DataFrame:
    idf = pd.read_csv(io.StringIO(csv_text), dtype=str)
    idf.columns = [c.strip() for c in idf.columns]
    idf["Index Name"] = idf["Index Name"].astype(str).str.strip()
    idf = idf[idf["Index Name"].isin(target_indices)].copy()
    idf["date"] = d_iso
    for out_col, src_col in (
        ("open", "Open Index Value"),
        ("high", "High Index Value"),
        ("low", "Low Index Value"),
        ("close", "Closing Index Value"),
        ("chg_pct", "Change(%)"),
    ):
        raw_ser = idf.get(src_col, pd.Series(index=idf.index, dtype=str))
        idf[out_col] = pd.to_numeric(raw_ser.astype(str).str.strip(), errors="coerce")
    return idf[IND_COLS]


def _parse_bhav(csv_text: str, d_iso: str, nifty100_set: set[str]) -> tuple[pd.DataFrame, dict[str, Any]]:
    bdf = pd.read_csv(io.StringIO(csv_text), dtype=str)
    bdf.columns = [c.strip() for c in bdf.columns]
    bdf["SYMBOL"] = bdf["SYMBOL"].astype(str).str.strip().str.upper()
    bdf["SERIES"] = bdf["SERIES"].astype(str).str.strip().str.upper()
    eq_all = bdf[bdf["SERIES"] == "EQ"].copy()
    for out_col, src_col in (
        ("open", "OPEN_PRICE"),
        ("high", "HIGH_PRICE"),
        ("low", "LOW_PRICE"),
        ("close", "CLOSE_PRICE"),
        ("prev_close", "PREV_CLOSE"),
        ("volume", "TTL_TRD_QNTY"),
        ("deliv_pct", "DELIV_PER"),
    ):
        raw_ser = eq_all.get(src_col, pd.Series(index=eq_all.index, dtype=str))
        eq_all[out_col] = pd.to_numeric(raw_ser.astype(str).str.strip(), errors="coerce")

    adv = int((eq_all["close"] > eq_all["prev_close"]).sum())
    dec = int((eq_all["close"] < eq_all["prev_close"]).sum())
    avg_deliv = round(float(eq_all["deliv_pct"].dropna().mean()), 2) if eq_all["deliv_pct"].notna().any() else np.nan
    eq_sub = eq_all[eq_all["SYMBOL"].isin(nifty100_set)].copy()
    eq_sub["date"] = d_iso
    return eq_sub[STK_COLS], {"advancers": adv, "decliners": dec, "avg_deliv_pct": avg_deliv}


def _load_s3_cache(ctx: PipelineContext, prefix: str) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, set[str], bool]:
    stk_c = s3_read_csv_gz(ctx, f"{prefix}/nifty100_eod_60d.csv.gz")
    ind_c = s3_read_csv_gz(ctx, f"{prefix}/indices_eod_60d.csv.gz")
    sum_c = s3_read_csv_gz(ctx, f"{prefix}/market_summary_60d.csv.gz")
    valid = (
        stk_c is not None and not stk_c.empty and set(STK_COLS).issubset(stk_c.columns)
        and ind_c is not None and not ind_c.empty and set(IND_COLS).issubset(ind_c.columns)
        and sum_c is not None and not sum_c.empty and set(SUM_COLS).issubset(sum_c.columns)
    )
    if not valid:
        return pd.DataFrame(columns=STK_COLS), pd.DataFrame(columns=IND_COLS), pd.DataFrame(columns=SUM_COLS), set(), True

    for df in (stk_c, ind_c, sum_c):
        df["date"] = df["date"].astype(str).str.strip()
    cached_days = set(stk_c["date"]) & set(ind_c["date"]) & set(sum_c["date"])
    return stk_c[STK_COLS], ind_c[IND_COLS], sum_c[SUM_COLS], cached_days, False


def _merge_trim(dfs: list[pd.DataFrame], cols: list[str], subset: list[str], keep_days: list[str]) -> pd.DataFrame:
    non_empty = [d[cols] for d in dfs if d is not None and not d.empty]
    if not non_empty:
        return pd.DataFrame(columns=cols)
    out = pd.concat(non_empty, ignore_index=True)
    out["date"] = out["date"].astype(str).str.strip()
    out = out[out["date"].isin(keep_days)].drop_duplicates(subset=subset, keep="last").sort_values("date")
    return out.reset_index(drop=True)


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        lookback = int(ctx.settings.get("EOD_LOOKBACK_DAYS", 60))
        max_back = int((cfg.get("params") or {}).get("max_calendar_back", 105))
        use_cache = bool(ctx.settings.get("USE_S3_EOD_CACHE", True))
        prefix = str(ctx.settings.get("S3_CACHE_PREFIX", "market_sentiment/cache")).strip("/")

        stk_c, ind_c, sum_c, cached_days, needs_upload = (
            _load_s3_cache(ctx, prefix) if use_cache
            else (pd.DataFrame(columns=STK_COLS), pd.DataFrame(columns=IND_COLS), pd.DataFrame(columns=SUM_COLS), set(), False)
        )

        sess = requests.Session()
        sess.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/128.0.0.0 Safari/537.36",
            "Accept": "*/*",
            "Referer": "https://www.nseindia.com/",
        })
        target_indices = {"Nifty 50", "India VIX", *ctx.sector_index_map.values()}
        nifty100_set = set(ctx.nifty100_symbols)
        today_ist = datetime.now(IST).date()

        ind_new, stk_new, sum_new, fetched_days = [], [], [], set()
        fao_txt_latest: str | None = None

        for back in range(0, max_back):
            cand = today_ist - timedelta(days=back)
            if cand.weekday() >= 5:
                continue
            d_iso = cand.isoformat()
            if d_iso in cached_days:
                if len(cached_days | fetched_days) >= lookback:
                    break
                continue

            ddmmyyyy = cand.strftime("%d%m%Y")
            r_ind = _get_with_retry(sess, f"https://nsearchives.nseindia.com/content/indices/ind_close_all_{ddmmyyyy}.csv", 10)
            if r_ind is None or r_ind.status_code != 200 or len(r_ind.text) < 500:
                continue
            r_bhav = _get_with_retry(sess, f"https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{ddmmyyyy}.csv", 12)
            if r_bhav is None or r_bhav.status_code != 200 or len(r_bhav.text) < 1000:
                continue

            r_fao = _get_with_retry(sess, f"https://nsearchives.nseindia.com/content/nsccl/fao_participant_oi_{ddmmyyyy}.csv", 10)
            fao_txt = r_fao.text if (r_fao is not None and r_fao.status_code == 200) else None
            if fao_txt_latest is None and fao_txt:
                fao_txt_latest = fao_txt
            fii_l, fii_s, fii_n = _parse_fii_net(fao_txt)

            ind_new.append(_parse_indices(r_ind.text, d_iso, target_indices))
            stk_df_d, mkt_stat = _parse_bhav(r_bhav.text, d_iso, nifty100_set)
            stk_new.append(stk_df_d)
            sum_new.append(pd.DataFrame([{
                "date": d_iso,
                "advancers": mkt_stat["advancers"],
                "decliners": mkt_stat["decliners"],
                "avg_deliv_pct": mkt_stat["avg_deliv_pct"],
                "fii_idx_long": fii_l,
                "fii_idx_short": fii_s,
                "fii_idx_net": fii_n,
            }]))
            fetched_days.add(d_iso)
            if len(cached_days | fetched_days) >= lookback:
                break
            if len(fetched_days) >= 3:
                time.sleep(0.12)

        all_stk_dates = set(stk_c["date"]) | {d["date"].iloc[0] for d in stk_new if not d.empty}
        all_ind_dates = set(ind_c["date"]) | {d["date"].iloc[0] for d in ind_new if not d.empty}
        valid_days_sorted = sorted(all_stk_dates & all_ind_dates)[-lookback:]
        ms = (time.perf_counter() - t0) * 1000.0
        if not valid_days_sorted:
            return {"status": "ERROR", "summary": f"No NSE EOD archives found in last {max_back} calendar days.", "latency_ms": ms}

        stk_all = _merge_trim([stk_c, *stk_new], STK_COLS, ["date", "SYMBOL"], valid_days_sorted)
        ind_all = _merge_trim([ind_c, *ind_new], IND_COLS, ["date", "Index Name"], valid_days_sorted)
        sum_all = _merge_trim([sum_c, *sum_new], SUM_COLS, ["date"], valid_days_sorted)

        s3_synced = False
        s3_note = "S3 cache off"
        if use_cache:
            if fetched_days or needs_upload:
                try:
                    ok1 = s3_write_csv_gz(ctx, f"{prefix}/nifty100_eod_60d.csv.gz", stk_all)
                    ok2 = s3_write_csv_gz(ctx, f"{prefix}/indices_eod_60d.csv.gz", ind_all)
                    ok3 = s3_write_csv_gz(ctx, f"{prefix}/market_summary_60d.csv.gz", sum_all)
                    s3_synced = bool(ok1 and ok2 and ok3)
                    s3_note = "S3 synced" if s3_synced else "S3 skipped (no bucket)"
                except Exception as exc:
                    s3_note = f"S3 warn: {type(exc).__name__}"
            else:
                s3_synced = True
                s3_note = "S3 cache hit"

        eod_date = valid_days_sorted[-1]
        ctx.eod_as_of_date = eod_date
        ctx.raw[TAG] = {
            "valid_days_sorted": valid_days_sorted,
            "eod_as_of_date": eod_date,
            "ind_all": ind_all,
            "bhav_all": stk_all,
            "market_summary": sum_all,
            "fao_txt_latest": fao_txt_latest,
            "cache_stats": {"cached_days": len(cached_days), "fetched_days": len(fetched_days), "s3_synced": s3_synced},
        }
        ms = (time.perf_counter() - t0) * 1000.0
        return {
            "status": "OK",
            "summary": f"{len(valid_days_sorted)}d EOD up to {eod_date} (cached={len(cached_days)}, +new={len(fetched_days)}, {s3_note}).",
            "latency_ms": ms,
        }
    except Exception as exc:
        return {"status": "ERROR", "summary": f"{type(exc).__name__}: {exc}", "latency_ms": (time.perf_counter() - t0) * 1000.0}
