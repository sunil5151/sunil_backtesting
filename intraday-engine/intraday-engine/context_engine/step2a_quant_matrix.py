"""Step 2A: Pure-math 5 numeric quantitative factors in [-1.0, +1.0] or NaN."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm

from context_engine.settings import SECTOR_INDEX_MAP, load_settings
from context_engine.universe_builder import build_or_load_universe_map


def rolling_zscore(df_or_s: pd.DataFrame | pd.Series, window: int = 20, min_periods: int = 10):
    """Compute rolling Z-score preserving NaN where inputs or std are invalid."""
    mean = df_or_s.rolling(window=window, min_periods=min_periods).mean()
    std = df_or_s.rolling(window=window, min_periods=min_periods).std(ddof=0)
    return (df_or_s - mean) / std.replace(0.0, np.nan)


def cross_sectional_rank_z(wide_df: pd.DataFrame) -> pd.DataFrame:
    """Convert each row's cross-sectional values into normal-score Z-values keeping NaN."""
    if wide_df.empty:
        return wide_df.copy()
    ranks = wide_df.rank(axis=1, method="average", na_option="keep")
    counts = wide_df.notna().sum(axis=1).replace(0, np.nan)
    pct = (ranks - 0.5).div(counts, axis=0).clip(lower=1e-4, upper=1.0 - 1e-4)
    arr = norm.ppf(pct.to_numpy(dtype=float))
    arr = np.clip(arr, -3.0, 3.0)
    return pd.DataFrame(arr, index=wide_df.index, columns=wide_df.columns)


def scale_tanh(val, k: float = 2.0):
    """Squash numeric values into [-1.0, +1.0] while keeping NaN untouched."""
    return np.tanh(val / float(k))


def nan_weighted_df(items: list[tuple[pd.DataFrame | pd.Series, float]]):
    """NaN-aware weighted average across aligned DataFrames or Series."""
    num = None
    den = None
    for data, weight in items:
        valid = data.notna()
        filled = data.fillna(0.0) * weight
        w_mat = valid.astype(float) * weight
        num = filled if num is None else (num + filled)
        den = w_mat if den is None else (den + w_mat)
    return num / den.replace(0.0, np.nan)


def _wilder_atr_and_adx(high: pd.DataFrame, low: pd.DataFrame, close: pd.DataFrame, period: int = 14) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Fast vectorized Wilder ATR(14) and ADX(14) across wide (date x symbol) matrices."""
    prev_c = close.shift(1)
    h_l, h_pc, l_pc = (high - low).abs(), (high - prev_c).abs(), (low - prev_c).abs()
    tr = pd.DataFrame(
        np.maximum(h_l.to_numpy(), np.maximum(h_pc.to_numpy(), l_pc.to_numpy())),
        index=close.index,
        columns=close.columns,
    )
    up_move = high - high.shift(1)
    down_move = low.shift(1) - low
    plus_dm = up_move.where((up_move > down_move) & (up_move > 0), 0.0)
    minus_dm = down_move.where((down_move > up_move) & (down_move > 0), 0.0)

    atr = tr.ewm(alpha=1.0 / period, min_periods=period, adjust=False).mean()
    atr_safe = atr.replace(0.0, np.nan)
    plus_di = 100.0 * (plus_dm.ewm(alpha=1.0 / period, min_periods=period, adjust=False).mean() / atr_safe)
    minus_di = 100.0 * (minus_dm.ewm(alpha=1.0 / period, min_periods=period, adjust=False).mean() / atr_safe)
    dx = 100.0 * (plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, np.nan)
    adx = dx.ewm(alpha=1.0 / period, min_periods=period, adjust=False).mean()
    return atr, adx


def _rolling_rms_z(df_or_s: pd.DataFrame | pd.Series, window: int = 40, min_periods: int = 15):
    """Sign-preserving directional Z-scale (value / rolling RMS) keeping NaN untouched."""
    rms = np.sqrt((df_or_s ** 2).rolling(window=window, min_periods=min_periods).mean())
    return df_or_s / rms.replace(0.0, np.nan)


def _compute_trend_wide(close: pd.DataFrame, adx: pd.DataFrame) -> pd.DataFrame:
    ema20 = close.ewm(span=20, min_periods=10, adjust=False).mean()
    ema50 = close.ewm(span=50, min_periods=20, adjust=False).mean()
    z_d20 = _rolling_rms_z(close / ema20 - 1.0, window=40, min_periods=15)
    z_em = _rolling_rms_z(ema20 / ema50 - 1.0, window=40, min_periods=15)
    z_s5 = _rolling_rms_z(close.pct_change(5, fill_method=None), window=40, min_periods=15)
    raw_z = nan_weighted_df([(z_d20, 0.40), (z_em, 0.35), (z_s5, 0.25)])
    adx_mult = (adx / 25.0).clip(lower=0.5, upper=1.5).fillna(1.0)
    return scale_tanh(raw_z * adx_mult, k=2.0)


def _apply_global_overrides(dates, flow_z: pd.Series, vol_z: pd.Series, vol_score: pd.Series, global_df: pd.DataFrame | None):
    if global_df is None or global_df.empty or len(dates) == 0:
        return flow_z, vol_score
    gmap = global_df.set_index("key")["ret_1d"].to_dict()
    last_dt = dates[-1]
    fx_ret, us10_chg, cboe_ret = gmap.get("usdinr", np.nan), gmap.get("us10y", np.nan), gmap.get("cboe_vix", np.nan)
    if pd.notna(fx_ret) or pd.notna(us10_chg):
        fx_z = -float(fx_ret) / 0.004 if pd.notna(fx_ret) else np.nan
        y10_z = -float(us10_chg) / 0.08 if pd.notna(us10_chg) else np.nan
        valid = [(v, w) for v, w in ((flow_z.loc[last_dt], 0.70), (fx_z, 0.15), (y10_z, 0.15)) if pd.notna(v)]
        if valid:
            flow_z.loc[last_dt] = sum(v * w for v, w in valid) / sum(w for _, w in valid)
    if pd.notna(cboe_ret) and pd.notna(vol_z.loc[last_dt]):
        vol_score.loc[last_dt] = float(np.tanh((vol_z.loc[last_dt] * 0.85 + (float(cboe_ret) / 0.05) * 0.15) / 2.0))
    return flow_z, vol_score


def _market_trend_label(t_val: float, a_val: float) -> str:
    if pd.isna(t_val) or pd.isna(a_val):
        return "CHOPPY"
    if t_val >= 0.20 and a_val >= 18.0:
        return "UPTREND"
    if t_val <= -0.20 and a_val >= 18.0:
        return "DOWNTREND"
    return "CHOPPY"


def _vol_regime_label(v_val: float) -> str:
    if pd.isna(v_val):
        return "NORMAL_VOL"
    return "LOW_VOL" if v_val < -0.35 else ("HIGH_VOL" if v_val > 0.35 else "NORMAL_VOL")


def _compute_market_panel(
    idx_close: pd.DataFrame,
    idx_high: pd.DataFrame,
    idx_low: pd.DataFrame,
    breadth_df: pd.DataFrame,
    fao_df: pd.DataFrame,
    global_df: pd.DataFrame | None = None,
) -> pd.DataFrame:
    dates = idx_close.index
    n50_c, n50_h, n50_l = idx_close["Nifty 50"], idx_high["Nifty 50"], idx_low["Nifty 50"]
    vix = idx_close["India VIX"] if "India VIX" in idx_close.columns else pd.Series(np.nan, index=dates)

    n50_atr_df, n50_adx_df = _wilder_atr_and_adx(n50_h.to_frame("N50"), n50_l.to_frame("N50"), n50_c.to_frame("N50"), period=14)
    n50_adx = n50_adx_df["N50"]
    atr_pct = (n50_atr_df["N50"] / n50_c.replace(0.0, np.nan)) * 100.0
    mkt_trend = _compute_trend_wide(n50_c.to_frame("N50"), n50_adx_df)["N50"]

    vol_z = nan_weighted_df([(rolling_zscore(vix, 60, 15), 0.65), (rolling_zscore(atr_pct, 60, 15), 0.35)])
    vol_score = scale_tanh(vol_z, k=2.0)

    br = breadth_df.drop_duplicates("date").set_index("date").reindex(dates) if not breadth_df.empty else pd.DataFrame(index=dates)
    adv = pd.to_numeric(br.get("advancers", pd.Series(np.nan, index=dates)), errors="coerce")
    dec = pd.to_numeric(br.get("decliners", pd.Series(np.nan, index=dates)), errors="coerce")
    z_ad = _rolling_rms_z(np.log((adv + 1.0) / (dec + 1.0)).where(adv.notna() & dec.notna(), np.nan), 20, 10)

    fa = fao_df.drop_duplicates("date").set_index("date").reindex(dates) if not fao_df.empty else pd.DataFrame(index=dates)
    z_fii = _rolling_rms_z(pd.to_numeric(fa.get("fii_fut_net", pd.Series(np.nan, index=dates)), errors="coerce").diff(5), 30, 10)
    flow_z = nan_weighted_df([(z_fii, 0.50), (z_ad, 0.50)])
    flow_z, vol_score = _apply_global_overrides(dates, flow_z, vol_z, vol_score, global_df)
    flow_score = scale_tanh(flow_z, k=2.0)

    return pd.DataFrame({
        "date": dates, "nifty_close": n50_c.values, "nifty_high": n50_h.values,
        "nifty_low": n50_l.values, "nifty_open": np.nan, "adx14": n50_adx.values,
        "india_vix": vix.values, "market_trend": mkt_trend.values,
        "trend_state": [_market_trend_label(t, a) for t, a in zip(mkt_trend, n50_adx)],
        "volatility_score": vol_score.values,
        "volatility_regime": [_vol_regime_label(v) for v in vol_score],
        "flow_fx_sentiment": flow_score.values,
    })


def _compute_sector_panel(idx_close: pd.DataFrame, idx_high: pd.DataFrame, idx_low: pd.DataFrame) -> pd.DataFrame:
    rev_map = {v: k for k, v in SECTOR_INDEX_MAP.items() if v in idx_close.columns}
    sec_cols = list(rev_map.keys())
    if not sec_cols:
        return pd.DataFrame()

    sc = idx_close[sec_cols].rename(columns=rev_map)
    sh = idx_high[sec_cols].rename(columns=rev_map)
    sl = idx_low[sec_cols].rename(columns=rev_map)
    _, sadx = _wilder_atr_and_adx(sh, sl, sc, period=14)
    sec_trend = _compute_trend_wide(sc, sadx)

    n50 = idx_close["Nifty 50"]
    ex1 = sc.pct_change(1, fill_method=None).sub(n50.pct_change(1, fill_method=None), axis=0)
    ex5 = sc.pct_change(5, fill_method=None).sub(n50.pct_change(5, fill_method=None), axis=0)
    ex20 = sc.pct_change(20, fill_method=None).sub(n50.pct_change(20, fill_method=None), axis=0)
    blend_rs = 0.20 * ex1 + 0.50 * ex5 + 0.30 * ex20
    sec_rs = scale_tanh(cross_sectional_rank_z(blend_rs), k=1.5)
    sec_comp = nan_weighted_df([(sec_trend, 0.50), (sec_rs, 0.50)])

    t_long = sec_trend.stack(future_stack=True).rename("sector_trend")
    r_long = sec_rs.stack(future_stack=True).rename("sector_rs")
    c_long = sec_comp.stack(future_stack=True).rename("numeric_composite")
    ret1_long = sc.pct_change(1, fill_method=None).stack(future_stack=True).mul(100.0).rename("ret_1d_pct")
    out = pd.concat([t_long, r_long, c_long, ret1_long], axis=1).reset_index()
    out.columns = ["date", "sector", "sector_trend", "sector_rs", "numeric_composite", "ret_1d_pct"]
    return out


def _compute_stock_panel(stocks_df: pd.DataFrame, idx_close: pd.DataFrame, universe_df: pd.DataFrame) -> pd.DataFrame:
    st = stocks_df.drop_duplicates(["date", "symbol"])
    c = st.pivot(index="date", columns="symbol", values="close").sort_index()
    h = st.pivot(index="date", columns="symbol", values="high").sort_index()
    l = st.pivot(index="date", columns="symbol", values="low").sort_index()
    v = st.pivot(index="date", columns="symbol", values="volume").sort_index()
    pc = st.pivot(index="date", columns="symbol", values="prev_close").sort_index()
    dlv = st.pivot(index="date", columns="symbol", values="deliv_pct").sort_index()

    _, sadx = _wilder_atr_and_adx(h, l, c, period=14)
    st_trend = _compute_trend_wide(c, sadx)

    # RVOL + Delivery Quality
    vol_ma = v.rolling(window=20, min_periods=10).mean()
    log_rvol = np.log((v + 1.0) / (vol_ma + 1.0)).where(v.notna() & vol_ma.notna(), np.nan)
    z_rvol = rolling_zscore(log_rvol, window=20, min_periods=10)
    z_deliv = rolling_zscore(dlv, window=20, min_periods=10)
    sign_1d = np.sign((c / pc.replace(0.0, np.nan)) - 1.0).replace(0.0, np.nan)
    rvol_deliv = scale_tanh(sign_1d * nan_weighted_df([(z_rvol, 0.55), (z_deliv, 0.45)]), k=2.0)

    # Stock RS vs its mapped NSE sector index
    sym_to_sec = dict(zip(universe_df["symbol"], universe_df["sector"]))
    sec_ret_b = {}
    for sec, idx_name in SECTOR_INDEX_MAP.items():
        if idx_name in idx_close.columns:
            s_ser = idx_close[idx_name].dropna()
            s_blend = (
                0.2 * s_ser.pct_change(1, fill_method=None)
                + 0.5 * s_ser.pct_change(5, fill_method=None)
                + 0.3 * s_ser.pct_change(20, fill_method=None)
            )
            sec_ret_b[sec] = s_blend.reindex(c.index)

    st_blend = 0.2 * c.pct_change(1, fill_method=None) + 0.5 * c.pct_change(5, fill_method=None) + 0.3 * c.pct_change(20, fill_method=None)
    ex_df = pd.DataFrame(index=c.index, columns=c.columns, dtype=float)
    for col in c.columns:
        sec_s = sec_ret_b.get(sym_to_sec.get(col, ""))
        ex_df[col] = st_blend[col] - sec_s if sec_s is not None else st_blend[col]
    st_rs = scale_tanh(cross_sectional_rank_z(ex_df), k=1.5)
    st_comp = nan_weighted_df([(st_trend, 0.40), (st_rs, 0.40), (rvol_deliv, 0.20)])

    ret1 = ((c / pc.replace(0.0, np.nan)) - 1.0) * 100.0
    out = pd.concat([
        st_trend.stack(future_stack=True).rename("stock_trend"),
        st_rs.stack(future_stack=True).rename("stock_rs_vs_sector"),
        rvol_deliv.stack(future_stack=True).rename("rvol_delivery"),
        st_comp.stack(future_stack=True).rename("numeric_composite"),
        c.stack(future_stack=True).rename("close"),
        ret1.stack(future_stack=True).rename("ret_1d_pct"),
        dlv.stack(future_stack=True).rename("deliv_pct"),
    ], axis=1).reset_index()
    out.columns = [
        "date", "symbol", "stock_trend", "stock_rs_vs_sector",
        "rvol_delivery", "numeric_composite", "close", "ret_1d_pct", "deliv_pct",
    ]
    out["sector"] = out["symbol"].map(sym_to_sec).fillna("Infra")
    return out


def compute_factor_panels(
    stocks_df: pd.DataFrame,
    indices_df: pd.DataFrame,
    breadth_df: pd.DataFrame,
    fao_df: pd.DataFrame,
    universe_df: pd.DataFrame,
    global_df: pd.DataFrame | None = None,
) -> dict[str, pd.DataFrame]:
    """Pure computation of all 3 tiers of 5 numeric factors across the entire panel."""
    idx_clean = indices_df.drop_duplicates(["date", "index_name"]).sort_values(["date", "index_name"])
    idx_close = idx_clean.pivot(index="date", columns="index_name", values="close").sort_index()
    idx_high = idx_clean.pivot(index="date", columns="index_name", values="high").sort_index()
    idx_low = idx_clean.pivot(index="date", columns="index_name", values="low").sort_index()
    idx_open = idx_clean.pivot(index="date", columns="index_name", values="open").sort_index()

    mkt = _compute_market_panel(idx_close, idx_high, idx_low, breadth_df, fao_df, global_df=global_df)
    if "Nifty 50" in idx_open.columns:
        mkt["nifty_open"] = mkt["date"].map(idx_open["Nifty 50"].to_dict())

    sec = _compute_sector_panel(idx_close, idx_high, idx_low)
    stk = _compute_stock_panel(stocks_df, idx_close, universe_df)
    return {"market": mkt, "sector": sec, "stock": stk}


def run_step2a(target_day_iso: str, eod_day_iso: str | None = None, quant_root: Path | None = None) -> dict:
    """Load cached Step 1A Parquets, compute 5 numeric factors, and save daily factor snapshot."""
    settings = load_settings(quant_root=quant_root)
    raw = settings.raw_dir
    stocks_df = pd.read_parquet(raw / "stocks_eod.parquet")
    indices_df = pd.read_parquet(raw / "indices_eod.parquet")
    breadth_df = pd.read_parquet(raw / "breadth_eod.parquet") if (raw / "breadth_eod.parquet").exists() else pd.DataFrame()
    fao_df = pd.read_parquet(raw / "fii_dii_eod.parquet") if (raw / "fii_dii_eod.parquet").exists() else pd.DataFrame()
    g_path = raw / f"global_0845_{target_day_iso}.parquet"
    global_df = pd.read_parquet(g_path) if g_path.exists() else None
    universe_df = build_or_load_universe_map()

    panels = compute_factor_panels(stocks_df, indices_df, breadth_df, fao_df, universe_df, global_df=global_df)
    avail_mkt_dates = set(panels["market"]["date"].astype(str)) if not panels["market"].empty else set()
    avail_stk_dates = set(panels["stock"]["date"].astype(str)) if not panels["stock"].empty else set()
    common_dates = avail_mkt_dates & avail_stk_dates
    if eod_day_iso and eod_day_iso in common_dates:
        use_day = eod_day_iso
    elif common_dates:
        use_day = max(common_dates)
    else:
        use_day = str(panels["market"]["date"].max())

    m_day = panels["market"][panels["market"]["date"] == use_day].assign(tier="MARKET")
    s_day = panels["sector"][panels["sector"]["date"] == use_day].assign(tier="SECTOR")
    k_day = panels["stock"][panels["stock"]["date"] == use_day].assign(tier="STOCK")
    combined = pd.concat([m_day, s_day, k_day], ignore_index=True)
    combined.to_parquet(settings.factors_dir / f"{target_day_iso}_numeric.parquet", index=False)
    return {"eod_date": use_day, "market": m_day, "sector": s_day, "stock": k_day}
