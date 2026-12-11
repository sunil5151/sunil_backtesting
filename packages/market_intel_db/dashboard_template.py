"""HTML/CSS/JS template for the 2Y Sector Cycle, Risk, Turnover & RVOL Dashboard."""

DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Indian Sector Cycle, Risk &amp; Activity Study — 2Y Validated</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<style>
  :root { --bg:#0b0f17; --card:#121826; --border:#1f2937; --text:#e5e7eb; --muted:#9ca3af; --accent:#38bdf8; --green:#22c55e; --red:#ef4444; --amber:#f59e0b; }
  * { box-sizing: border-box; }
  body { margin:0; padding:20px 24px 56px; background:var(--bg); color:var(--text); font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; font-size:13px; line-height:1.45; }
  h1 { margin:0 0 4px; font-size:20px; font-weight:700; }
  h2 { margin:0 0 6px; font-size:15px; font-weight:600; color:#f3f4f6; }
  .sub { color:var(--muted); font-size:12px; margin-bottom:14px; }
  .topbar { display:flex; flex-wrap:wrap; justify-content:space-between; align-items:flex-start; gap:12px; margin-bottom:12px; }
  .grid-kpi { display:grid; grid-template-columns:repeat(auto-fit,minmax(175px,1fr)); gap:10px; margin-bottom:16px; }
  .kpi { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:11px 13px; }
  .kpi .label { color:var(--muted); font-size:11px; text-transform:uppercase; letter-spacing:.04em; }
  .kpi .val { font-size:17px; font-weight:700; margin-top:3px; }
  .card { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px; margin-bottom:16px; }
  .toolbar { display:flex; flex-wrap:wrap; gap:8px; align-items:center; justify-content:space-between; margin-bottom:10px; }
  .btn-group { display:inline-flex; background:#0d1320; border:1px solid var(--border); border-radius:8px; padding:2px; gap:2px; }
  .btn { background:transparent; color:var(--muted); border:none; padding:5px 11px; border-radius:6px; cursor:pointer; font-size:12px; font-weight:500; }
  .btn.active { background:#1e293b; color:#fff; }
  .pills { display:flex; flex-wrap:wrap; gap:6px; margin-bottom:10px; }
  .pill { display:inline-flex; align-items:center; gap:6px; padding:4px 10px; border-radius:999px; font-size:11px; font-weight:600; background:#0d1320; border:1px solid var(--border); color:var(--text); cursor:pointer; opacity:0.42; transition:opacity .15s; }
  .pill.on { opacity:1; border-color:#475569; }
  .dot { width:8px; height:8px; border-radius:50%; display:inline-block; }
  .chart-wrap { position:relative; height:320px; width:100%; }
  canvas#heatmapCanvas { display:block; width:100%; height:285px; cursor:crosshair; }
  .tooltip { position:fixed; pointer-events:none; z-index:999; background:rgba(15,23,42,0.96); border:1px solid #334155; border-radius:8px; padding:8px 10px; font-size:11px; color:#f8fafc; box-shadow:0 8px 24px rgba(0,0,0,0.45); display:none; }
  table { width:100%; border-collapse:collapse; font-size:12px; }
  th, td { padding:7px 9px; text-align:right; border-bottom:1px solid var(--border); white-space:nowrap; }
  th { color:var(--muted); font-weight:600; font-size:11px; text-transform:uppercase; cursor:pointer; user-select:none; }
  th:first-child, td:first-child { text-align:left; font-weight:600; }
  tr:hover td { background:rgba(255,255,255,0.025); }
  .tag-up { color:var(--green); font-weight:700; }
  .tag-dn { color:var(--red); font-weight:700; }
  .tag-ca { background:#1e293b; color:var(--accent); border-radius:4px; padding:1px 5px; font-size:10px; }
  .bar-bg { width:78px; height:7px; background:#1e293b; border-radius:4px; overflow:hidden; display:inline-block; vertical-align:middle; }
  .bar-fill { height:100%; }
  .corr-grid { display:grid; gap:2px; margin-top:8px; overflow-x:auto; }
  .corr-cell { display:flex; align-items:center; justify-content:center; height:30px; font-size:11px; font-weight:600; border-radius:4px; }
  .corr-hdr { font-size:11px; font-weight:600; color:var(--muted); display:flex; align-items:center; justify-content:center; }
  .corr-row-lbl { font-size:11px; font-weight:600; color:var(--text); display:flex; align-items:center; padding-right:8px; }
  .two-col { display:grid; grid-template-columns:1.4fr 1fr; gap:16px; }
  @media (max-width:1024px) { .two-col { grid-template-columns:1fr; } }
  .theme-box { background:#0d1320; border:1px solid var(--border); border-radius:8px; padding:11px; margin-bottom:10px; }
  .theme-box h3 { margin:0 0 4px; font-size:13px; color:var(--accent); }
  .theme-box p { margin:0; color:var(--muted); font-size:12px; }
  .ctrl-input { background:#0d1320; color:var(--text); border:1px solid var(--border); border-radius:6px; padding:5px 9px; font-size:12px; }
  .note-banner { background:#0d1320; border-left:3px solid var(--accent); padding:8px 12px; border-radius:6px; color:var(--muted); font-size:12px; margin-bottom:10px; }
</style>
</head>
<body>

<div class="topbar">
  <div>
    <h1>Indian Sector Cycle, Risk &amp; Trading Activity Study (2Y Validated)</h1>
    <div class="sub" style="margin:0">Source: Market Intelligence DB (Phase 4 PASS) &bull; 496 NSE sessions (2024-12-09 to 2026-12-08) &bull; 11 Sectors &bull; 178 CA-Adjusted Stocks</div>
  </div>
  <div class="btn-group" id="winToggle">
    <button class="btn active" data-win="2y">2Y Window (496d)</button>
    <button class="btn" data-win="1y">1Y Window (252d)</button>
  </div>
</div>

<div class="grid-kpi" id="kpiStrip"></div>

<!-- SECTION 1: RELATIVE STRENGTH & CYCLES -->
<div class="card">
  <div class="toolbar">
    <div>
      <h2>1. Relative Strength vs. Nifty 50 &amp; Rotation Curves</h2>
      <div class="sub" style="margin:0">Base-100 at window start. Click pills to isolate sectors.</div>
    </div>
    <div style="display:flex;gap:8px;align-items:center;">
      <div class="btn-group" id="modeToggle">
        <button class="btn active" data-mode="rs">Relative vs Nifty 50</button>
        <button class="btn" data-mode="abs">Absolute Base-100</button>
      </div>
      <button class="btn" id="btnAll" style="border:1px solid var(--border)">All</button>
      <button class="btn" id="btnTop3" style="border:1px solid var(--border)">Top 3 vs Bottom 3</button>
    </div>
  </div>
  <div class="pills" id="sectorPills"></div>
  <div class="chart-wrap"><canvas id="lineChart"></canvas></div>
</div>

<div class="card">
  <div class="toolbar">
    <div>
      <h2>1B. Cycle Position Heatmap (High vs. Low Across Time)</h2>
      <div class="sub" style="margin:0">0% Red = Window Low, 50% Dark = Mid, 100% Green = Window High.</div>
    </div>
  </div>
  <canvas id="heatmapCanvas"></canvas>
</div>

<div class="card">
  <div class="toolbar">
    <div>
      <h2>1C. Cycle Duration &amp; 20D-SMA Regime Stats</h2>
      <div class="sub" style="margin:0">Click any column header to sort.</div>
    </div>
  </div>
  <div style="overflow-x:auto">
    <table id="cycleTable">
      <thead><tr>
        <th data-k="sector">Sector</th><th data-k="total_ret_pct">Return %</th><th data-k="high_date">Peak Date</th>
        <th data-k="low_date">Trough Date</th><th data-k="pct_in_range">Range Pos</th><th data-k="sma20_above_days">20D Up</th>
        <th data-k="sma20_below_days">20D Down</th><th data-k="avg_up_streak">Avg Up</th><th data-k="avg_down_streak">Avg Dn</th>
        <th data-k="max_up_streak">Max Up/Dn</th><th data-k="cur_regime">Regime</th>
      </tr></thead>
      <tbody></tbody>
    </table>
  </div>
</div>

<!-- SECTION 2: CORRELATION -->
<div class="card">
  <div class="toolbar">
    <div>
      <h2>2. Theme Grouping &amp; Correlation Matrix</h2>
      <div class="sub" style="margin:0">Excess Return (Alpha) strips Nifty 50 beta to expose true rotation pairs.</div>
    </div>
    <div class="btn-group" id="corrToggle">
      <button class="btn active" data-corr="exc">Excess Return (Alpha)</button>
      <button class="btn" data-corr="raw">Raw Daily Return</button>
    </div>
  </div>
  <div class="two-col">
    <div id="corrMatrixContainer"></div>
    <div id="themeClusters"></div>
  </div>
</div>

<!-- SECTION 3: RISK, VOLATILITY, MAX DRAWDOWN & ATR -->
<div class="card">
  <div class="toolbar">
    <div>
      <h2>3. Sector Risk: Historical Volatility, Maximum Drawdown &amp; ATR(14)</h2>
      <div class="sub" style="margin:0">Computed from validated Sector_OHLC (496 NSE sessions). Click pills above to toggle sectors.</div>
    </div>
    <div class="btn-group" id="riskToggle">
      <button class="btn active" data-risk="dd">Underwater Drawdown (%)</button>
      <button class="btn" data-risk="hv20">20D Rolling Vol (%)</button>
      <button class="btn" data-risk="atrp">ATR(14) % of Close</button>
    </div>
  </div>
  <div class="chart-wrap"><canvas id="riskChart"></canvas></div>
  <div style="overflow-x:auto;margin-top:12px;">
    <table id="riskTable">
      <thead><tr>
        <th data-k="sector">Sector</th><th data-k="ret_pct">Return %</th><th data-k="ann_vol">Ann Vol %</th>
        <th data-k="vol_20d">20D Vol %</th><th data-k="max_dd_pct">Max DD %</th><th data-k="max_dd_date">Max DD Date</th>
        <th data-k="cur_dd_pct">Current DD %</th><th data-k="atr14">ATR(14)</th><th data-k="atr_pct">ATR %</th>
        <th data-k="atr_ratio">ATR / 2Y Med</th><th data-k="ret_vol">Ret / Vol</th>
      </tr></thead>
      <tbody></tbody>
    </table>
  </div>
</div>

<!-- SECTION 4: TRADING ACTIVITY, TURNOVER & RVOL -->
<div class="card">
  <div class="toolbar">
    <div>
      <h2>4. Sector Trading Activity: Traded Value (Turnover) &amp; Relative Volume</h2>
      <div class="sub" style="margin:0">Aggregated from 178 CA-adjusted constituent stocks (Stock_Daily).</div>
    </div>
    <div class="btn-group" id="actToggle">
      <button class="btn active" data-act="turn20">20D Avg Sector Turnover (Rs Cr)</button>
      <button class="btn" data-act="rvolbar">Latest Turnover Share &amp; Wtd RVOL</button>
    </div>
  </div>
  <div class="note-banner"><b>Methodology Note:</b> Raw share counts across companies of different prices are never summed as sector volume. Sector activity uses <b>Constituent Traded Value (Rs. Cr.)</b>, <b>Turnover-Weighted Constituent RVOL</b>, and <b>Median Constituent RVOL</b> vs. 20D prior average.</div>
  <div class="chart-wrap"><canvas id="actChart"></canvas></div>
  <div style="overflow-x:auto;margin-top:12px;">
    <table id="actTable">
      <thead><tr>
        <th data-k="sector">Sector</th><th data-k="constituents">Stocks</th><th data-k="latest_turn_cr">Latest Turn (Cr)</th>
        <th data-k="avg20_turn_cr">20D Avg Turn (Cr)</th><th data-k="turn_ratio">Turn Ratio</th><th data-k="turn_share_pct">Turn Share %</th>
        <th data-k="turn_wtd_rvol">Wtd RVOL</th><th data-k="median_rvol">Median RVOL</th><th data-k="pct_gt_1_5x">&gt;1.5x Vol %</th>
        <th data-k="index_turn_cr_latest">Idx Turn (Cr)</th><th data-k="top_stock_label">Top Stock (Cr)</th>
      </tr></thead>
      <tbody></tbody>
    </table>
  </div>
</div>

<!-- STOCK SCANNER -->
<div class="card">
  <div class="toolbar">
    <div>
      <h2>4B. Individual Constituent Scanner (178 Stocks &bull; CA-Adjusted)</h2>
      <div class="sub" style="margin:0">Filter by sector or ticker, click headers to sort. RVOL compares latest Adj Volume to prior 20-day mean.</div>
    </div>
    <div style="display:flex;gap:8px;align-items:center;">
      <select id="stkSectorFilter" class="ctrl-input"><option value="ALL">All 11 Sectors</option></select>
      <input id="stkSearch" class="ctrl-input" type="text" placeholder="Search symbol (e.g. HDFCBANK)" />
    </div>
  </div>
  <div style="overflow-x:auto;max-height:420px;overflow-y:auto;">
    <table id="stockTable">
      <thead><tr>
        <th data-k="symbol">Symbol</th><th data-k="sectors">Sectors</th><th data-k="bars">Bars</th>
        <th data-k="adj_close">Adj Close</th><th data-k="ret_1d_pct">1D %</th><th data-k="ret_20d_pct">20D %</th>
        <th data-k="ret_1y_pct">1Y %</th><th data-k="ann_vol_1y">1Y Vol %</th><th data-k="max_dd_1y">1Y Max DD %</th>
        <th data-k="atr14_pct">ATR %</th><th data-k="rvol_20d">RVOL (20D)</th><th data-k="turnover_cr_latest">Turn (Cr)</th>
        <th data-k="avg_turnover_cr_20d">20D Turn (Cr)</th><th data-k="ca_adjusted">CA</th>
      </tr></thead>
      <tbody></tbody>
    </table>
  </div>
</div>

<div class="tooltip" id="tooltip"></div>

<script>
const DATA = __PAYLOAD_JSON__;
const COLORS = {
  IT:'#38bdf8', Pharma:'#22c55e', Banking:'#f59e0b', FinServ:'#fb923c',
  Metals:'#a855f7', Auto:'#ec4899', FMCG:'#94a3b8', Realty:'#14b8a6',
  Energy:'#eab308', Media:'#f43f5e', ConsDur:'#6366f1', NIFTY50:'#64748b'
};

let curWin = '2y', curMode = 'rs', curCorr = 'exc', curRisk = 'dd', curAct = 'turn20';
let activeSectors = new Set(DATA.sectors);
let sortState = {
  cycle: { k:'total_ret_pct', asc:false },
  risk: { k:'ann_vol', asc:false },
  act: { k:'latest_turn_cr', asc:false },
  stock: { k:'turnover_cr_latest', asc:false }
};
let charts = { line:null, risk:null, act:null };

const fmtPct = (v) => v === null || v === undefined ? '—' : `${v >= 0 ? '+' : ''}${v.toFixed(2)}%`;
const fmtNum = (v, d=2) => v === null || v === undefined ? '—' : Number(v).toLocaleString('en-IN', { minimumFractionDigits:d, maximumFractionDigits:d });
const winSlice = (arr) => curWin === '2y' ? arr : arr.slice(-252);

function renderKPIs() {
  const w = DATA.windows[curWin];
  const stats = curMode === 'rs' ? w.rs_stats : w.abs_stats;
  const topRS = [...DATA.sectors].sort((a,b) => stats[b].total_ret_pct - stats[a].total_ret_pct)[0];
  const nRisk = DATA.risk[curWin].NIFTY50;
  const topVol = [...DATA.sectors].sort((a,b) => DATA.risk[curWin][b].ann_vol - DATA.risk[curWin][a].ann_vol)[0];
  const topTurn = [...DATA.sectors].sort((a,b) => DATA.activity[b].latest_turn_cr - DATA.activity[a].latest_turn_cr)[0];
  const topRvol = [...DATA.sectors].sort((a,b) => DATA.activity[b].turn_wtd_rvol - DATA.activity[a].turn_wtd_rvol)[0];
  const dts = winSlice(DATA.dates);
  document.getElementById('kpiStrip').innerHTML = `
    <div class="kpi"><div class="label">Window</div><div class="val">${dts.length} Sessions</div><div class="sub" style="margin:2px 0 0">${dts[0]} &rarr; ${dts[dts.length-1]}</div></div>
    <div class="kpi"><div class="label">Nifty 50 (${curWin.toUpperCase()})</div><div class="val" style="color:${nRisk.ret_pct>=0?'var(--green)':'var(--red)'}">${fmtPct(nRisk.ret_pct)}</div><div class="sub" style="margin:2px 0 0">Vol ${nRisk.ann_vol}% | MaxDD ${nRisk.max_dd_pct}%</div></div>
    <div class="kpi"><div class="label">Top Leader (${curMode.toUpperCase()})</div><div class="val" style="color:var(--green)">${topRS} (${fmtPct(stats[topRS].total_ret_pct)})</div><div class="sub" style="margin:2px 0 0">Peak: ${stats[topRS].high_date}</div></div>
    <div class="kpi"><div class="label">Highest Volatility</div><div class="val" style="color:var(--amber)">${topVol} (${DATA.risk[curWin][topVol].ann_vol}%)</div><div class="sub" style="margin:2px 0 0">MaxDD: ${DATA.risk[curWin][topVol].max_dd_pct}%</div></div>
    <div class="kpi"><div class="label">Top Turnover (Latest)</div><div class="val" style="color:var(--accent)">${topTurn}</div><div class="sub" style="margin:2px 0 0">Rs ${fmtNum(DATA.activity[topTurn].latest_turn_cr, 0)} Cr (${DATA.activity[topTurn].turn_share_pct}%)</div></div>
    <div class="kpi"><div class="label">Highest Wtd RVOL</div><div class="val" style="color:${DATA.activity[topRvol].turn_wtd_rvol>=1.2?'var(--green)':'var(--text)'}">${topRvol} (${DATA.activity[topRvol].turn_wtd_rvol}x)</div><div class="sub" style="margin:2px 0 0">Med ${DATA.activity[topRvol].median_rvol}x | &gt;1.5x: ${DATA.activity[topRvol].pct_gt_1_5x}%</div></div>
  `;
}

function renderPills() {
  const el = document.getElementById('sectorPills');
  el.innerHTML = DATA.sectors.map(s => `<span class="pill ${activeSectors.has(s)?'on':''}" data-sec="${s}"><span class="dot" style="background:${COLORS[s]}"></span>${s}</span>`).join('');
  el.querySelectorAll('.pill').forEach(p => {
    p.onclick = () => {
      const s = p.dataset.sec;
      if (activeSectors.has(s) && activeSectors.size > 1) activeSectors.delete(s); else activeSectors.add(s);
      renderPills(); updateLineChart(); updateRiskChart();
    };
  });
}

function mkLineOpts(ySuffix='') {
  return {
    responsive:true, maintainAspectRatio:false, interaction:{ mode:'index', intersect:false },
    plugins:{ legend:{ display:false }, tooltip:{ backgroundColor:'rgba(15,23,42,0.95)', borderColor:'#334155', borderWidth:1 } },
    scales:{
      x:{ ticks:{ color:'#9ca3af', maxTicksLimit:12 }, grid:{ color:'rgba(255,255,255,0.04)' } },
      y:{ ticks:{ color:'#9ca3af', callback: v => ySuffix ? `${v}${ySuffix}` : v }, grid:{ color:'rgba(255,255,255,0.06)' } }
    }
  };
}

function updateLineChart() {
  const w = DATA.windows[curWin], smap = curMode === 'rs' ? w.rs_b100 : w.abs_b100, dts = winSlice(DATA.dates);
  const datasets = DATA.sectors.filter(s => activeSectors.has(s)).map(s => ({
    label:s, data:smap[s], borderColor:COLORS[s], borderWidth:2, pointRadius:0, tension:0.15
  }));
  datasets.push({ label:'Nifty 50', data: curMode==='rs' ? dts.map(()=>100) : w.nifty_b100, borderColor:'#64748b', borderDash:[5,5], borderWidth:1.5, pointRadius:0 });
  if (charts.line) charts.line.destroy();
  charts.line = new Chart(document.getElementById('lineChart').getContext('2d'), { type:'line', data:{ labels:dts, datasets }, options:mkLineOpts() });
}

function pctColor(p) {
  const t = p <= 0.5 ? p / 0.5 : (p - 0.5) / 0.5;
  const c = p <= 0.5 ? [220 + (30-220)*t, 38 + (41-38)*t, 38 + (59-38)*t] : [30 + (34-30)*t, 41 + (197-41)*t, 59 + (94-59)*t];
  return `rgb(${Math.round(c[0])},${Math.round(c[1])},${Math.round(c[2])})`;
}

function renderHeatmap() {
  const canvas = document.getElementById('heatmapCanvas'), dpr = window.devicePixelRatio || 1;
  const W = canvas.parentElement.clientWidth, H = 285;
  canvas.width = W * dpr; canvas.height = H * dpr; canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
  const ctx = canvas.getContext('2d'); ctx.scale(dpr, dpr);
  const w = DATA.windows[curWin], smap = curMode === 'rs' ? w.rs_b100 : w.abs_b100, stats = curMode === 'rs' ? w.rs_stats : w.abs_stats;
  const dts = winSlice(DATA.dates), ordered = [...DATA.sectors].sort((a,b) => stats[b].total_ret_pct - stats[a].total_ret_pct);
  const lp = 72, tp = 8, bp = 24, rp = 10, gw = W - lp - rp, gh = H - tp - bp, rh = gh / ordered.length, cw = gw / dts.length;
  ctx.clearRect(0,0,W,H); ctx.font = '11px Inter, sans-serif';
  const norms = {};
  ordered.forEach((s, ri) => {
    const arr = smap[s], mn = Math.min(...arr), mx = Math.max(...arr);
    norms[s] = arr.map(v => mx > mn ? (v - mn) / (mx - mn) : 0.5);
    const y = tp + ri * rh;
    ctx.fillStyle = '#e5e7eb'; ctx.textAlign = 'right'; ctx.textBaseline = 'middle'; ctx.fillText(s, lp - 8, y + rh / 2);
    for (let c = 0; c < arr.length; c++) { ctx.fillStyle = pctColor(norms[s][c]); ctx.fillRect(lp + c*cw, y + 1, Math.ceil(cw), rh - 2); }
  });
  ctx.fillStyle = '#9ca3af'; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for (let i = 0; i < dts.length; i += Math.max(1, Math.floor(dts.length / 8))) ctx.fillText(dts[i].slice(0,7), lp + i*cw, H - 16);
  const tip = document.getElementById('tooltip');
  canvas.onmousemove = (e) => {
    const r = canvas.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
    if (x < lp || x > W - rp || y < tp || y > H - bp) { tip.style.display = 'none'; return; }
    const s = ordered[Math.min(ordered.length - 1, Math.floor((y - tp) / rh))];
    const ci = Math.min(dts.length - 1, Math.floor((x - lp) / cw));
    tip.innerHTML = `<b>${s}</b> &bull; ${dts[ci]}<br>${curMode==='rs'?'RS':'Abs'}: <b>${smap[s][ci]}</b><br>Range Pos: <b>${(norms[s][ci]*100).toFixed(1)}%</b>`;
    tip.style.left = (e.clientX + 12) + 'px'; tip.style.top = (e.clientY + 12) + 'px'; tip.style.display = 'block';
  };
  canvas.onmouseleave = () => { tip.style.display = 'none'; };
}

function sortRows(rows, st) {
  return [...rows].sort((a,b) => {
    const va = a[st.k], vb = b[st.k];
    if (va === null || va === undefined) return 1;
    if (vb === null || vb === undefined) return -1;
    if (typeof va === 'number' && typeof vb === 'number') return st.asc ? va - vb : vb - va;
    return st.asc ? String(va).localeCompare(String(vb)) : String(vb).localeCompare(String(va));
  });
}

function renderCycleTable() {
  const w = DATA.windows[curWin], stats = curMode === 'rs' ? w.rs_stats : w.abs_stats;
  const rows = sortRows(DATA.sectors.map(s => ({ sector:s, ...stats[s] })), sortState.cycle);
  document.querySelector('#cycleTable tbody').innerHTML = rows.map(r => `<tr>
    <td><span class="dot" style="background:${COLORS[r.sector]};margin-right:6px"></span>${r.sector}</td>
    <td class="${r.total_ret_pct>=0?'tag-up':'tag-dn'}">${fmtPct(r.total_ret_pct)}</td>
    <td>${r.high_date}</td><td>${r.low_date}</td>
    <td><div class="bar-bg"><div class="bar-fill" style="width:${r.pct_in_range}%;background:${r.pct_in_range>65?'var(--green)':r.pct_in_range<35?'var(--red)':'var(--amber)'}"></div></div> ${r.pct_in_range}%</td>
    <td style="color:var(--green)">${r.sma20_above_days}d</td><td style="color:var(--red)">${r.sma20_below_days}d</td>
    <td>${r.avg_up_streak}d</td><td>${r.avg_down_streak}d</td><td>${r.max_up_streak}d / ${r.max_down_streak}d</td>
    <td class="${r.cur_regime==='UP'?'tag-up':'tag-dn'}">${r.cur_regime}</td>
  </tr>`).join('');
}

function renderCorrelation() {
  const w = DATA.windows[curWin], mat = curCorr === 'exc' ? w.exc_corr : w.raw_corr;
  const names = curCorr === 'exc' ? DATA.sectors : ['Nifty50', ...DATA.sectors];
  let html = `<div class="corr-grid" style="grid-template-columns:68px repeat(${names.length},minmax(42px,1fr))"><div></div>` + names.map(x => `<div class="corr-hdr">${x.slice(0,6)}</div>`).join('');
  names.forEach(r => {
    html += `<div class="corr-row-lbl">${r}</div>`;
    names.forEach(c => {
      const v = mat[r][c];
      const bg = v >= 0.999 ? 'rgba(56,189,248,0.22)' : v > 0 ? `rgba(34,197,94,${Math.min(0.75,v*0.85)})` : `rgba(239,68,68,${Math.min(0.75,Math.abs(v)*1.1)})`;
      html += `<div class="corr-cell" style="background:${bg}" title="${r} vs ${c}: ${v}">${v.toFixed(2)}</div>`;
    });
  });
  document.getElementById('corrMatrixContainer').innerHTML = html + '</div>';
  const pairs = [];
  for (let i=0; i<DATA.sectors.length; i++) for (let j=i+1; j<DATA.sectors.length; j++) pairs.push({ a:DATA.sectors[i], b:DATA.sectors[j], v:w.exc_corr[DATA.sectors[i]][DATA.sectors[j]] });
  pairs.sort((x,y) => y.v - x.v);
  document.getElementById('themeClusters').innerHTML = `
    <div class="theme-box"><h3>Co-Moving Pairs (Alpha, ${curWin.toUpperCase()})</h3><p>${pairs.slice(0,5).map(p=>`<b>${p.a} + ${p.b}</b>: +${p.v.toFixed(2)}`).join('<br>')}</p></div>
    <div class="theme-box"><h3>Inverse Rotation Pairs (Alpha, ${curWin.toUpperCase()})</h3><p>${pairs.slice(-5).reverse().map(p=>`<b>${p.a} vs ${p.b}</b>: ${p.v.toFixed(2)}`).join('<br>')}</p></div>
  `;
}

function updateRiskChart() {
  const dts = winSlice(DATA.dates), keyMap = { dd:'dd_series', hv20:'hv20_series', atrp:'atr_pct_series' };
  const sKey = keyMap[curRisk];
  const datasets = DATA.sectors.filter(s => activeSectors.has(s)).map(s => ({
    label:s, data:winSlice(DATA.risk_series[s][sKey]), borderColor:COLORS[s], borderWidth:1.8, pointRadius:0, tension:0.15
  }));
  datasets.push({ label:'Nifty 50', data:winSlice(DATA.risk_series.NIFTY50[sKey]), borderColor:'#64748b', borderDash:[5,5], borderWidth:1.8, pointRadius:0 });
  if (charts.risk) charts.risk.destroy();
  charts.risk = new Chart(document.getElementById('riskChart').getContext('2d'), { type:'line', data:{ labels:dts, datasets }, options:mkLineOpts('%') });
}

function renderRiskTable() {
  const rmap = DATA.risk[curWin];
  const rows = sortRows(['NIFTY50', ...DATA.sectors].map(s => ({ sector:s, ...rmap[s] })), sortState.risk);
  document.querySelector('#riskTable tbody').innerHTML = rows.map(r => `<tr>
    <td><span class="dot" style="background:${COLORS[r.sector]};margin-right:6px"></span>${r.sector}</td>
    <td class="${r.ret_pct>=0?'tag-up':'tag-dn'}">${fmtPct(r.ret_pct)}</td>
    <td>${fmtNum(r.ann_vol)}%</td><td>${fmtNum(r.vol_20d)}%</td>
    <td class="tag-dn">${fmtNum(r.max_dd_pct)}%</td><td>${r.max_dd_date}</td>
    <td class="${r.cur_dd_pct>-2?'tag-up':'tag-dn'}">${fmtNum(r.cur_dd_pct)}%</td>
    <td>${fmtNum(r.atr14)}</td><td>${fmtNum(r.atr_pct)}%</td>
    <td>${fmtNum(r.atr_ratio)}x</td><td>${fmtNum(r.ret_vol)}</td>
  </tr>`).join('');
}

function updateActChart() {
  if (charts.act) charts.act.destroy();
  const ctx = document.getElementById('actChart').getContext('2d');
  if (curAct === 'turn20') {
    const dts = winSlice(DATA.dates);
    const datasets = DATA.sectors.filter(s => activeSectors.has(s)).map(s => ({
      label:s, data:winSlice(DATA.activity_series[s].turn20_cr), borderColor:COLORS[s], borderWidth:2, pointRadius:0, tension:0.15
    }));
    charts.act = new Chart(ctx, { type:'line', data:{ labels:dts, datasets }, options:mkLineOpts(' Cr') });
  } else {
    const ord = [...DATA.sectors].sort((a,b) => DATA.activity[b].latest_turn_cr - DATA.activity[a].latest_turn_cr);
    charts.act = new Chart(ctx, {
      type:'bar',
      data:{ labels:ord, datasets:[
        { label:'Turn Share %', data:ord.map(s=>DATA.activity[s].turn_share_pct), backgroundColor:ord.map(s=>COLORS[s]), yAxisID:'y' },
        { label:'Wtd RVOL (x)', data:ord.map(s=>DATA.activity[s].turn_wtd_rvol), type:'line', borderColor:'#f8fafc', backgroundColor:'#f8fafc', borderWidth:2, pointRadius:4, yAxisID:'y1' }
      ]},
      options:{
        responsive:true, maintainAspectRatio:false,
        plugins:{ legend:{ labels:{ color:'#e5e7eb' } } },
        scales:{
          x:{ ticks:{ color:'#9ca3af' }, grid:{ color:'rgba(255,255,255,0.04)' } },
          y:{ ticks:{ color:'#9ca3af', callback:v=>v+'%' }, grid:{ color:'rgba(255,255,255,0.06)' } },
          y1:{ position:'right', ticks:{ color:'#f8fafc', callback:v=>v+'x' }, grid:{ drawOnChartArea:false } }
        }
      }
    });
  }
}

function renderActTable() {
  const rows = sortRows(DATA.sectors.map(s => ({ sector:s, ...DATA.activity[s] })), sortState.act);
  document.querySelector('#actTable tbody').innerHTML = rows.map(r => `<tr>
    <td><span class="dot" style="background:${COLORS[r.sector]};margin-right:6px"></span>${r.sector}</td>
    <td>${r.constituents}</td><td>${fmtNum(r.latest_turn_cr,1)}</td><td>${fmtNum(r.avg20_turn_cr,1)}</td>
    <td class="${r.turn_ratio>=1.2?'tag-up':r.turn_ratio<0.8?'tag-dn':''}">${fmtNum(r.turn_ratio)}x</td>
    <td>${fmtNum(r.turn_share_pct,1)}%</td>
    <td class="${r.turn_wtd_rvol>=1.2?'tag-up':''}">${fmtNum(r.turn_wtd_rvol)}x</td>
    <td>${fmtNum(r.median_rvol)}x</td><td>${fmtNum(r.pct_gt_1_5x,1)}%</td>
    <td>${fmtNum(r.index_turn_cr_latest,1)}</td><td>${r.top_stock_label}</td>
  </tr>`).join('');
}

function renderStockTable() {
  const sec = document.getElementById('stkSectorFilter').value;
  const q = document.getElementById('stkSearch').value.trim().toUpperCase();
  const filtered = DATA.stocks.filter(s => (sec === 'ALL' || s.sectors.split('|').includes(sec)) && (!q || s.symbol.includes(q)));
  const rows = sortRows(filtered, sortState.stock);
  document.querySelector('#stockTable tbody').innerHTML = rows.map(r => `<tr>
    <td>${r.symbol}</td><td style="text-align:left;color:var(--muted)">${r.sectors}</td><td>${r.bars}</td>
    <td>${fmtNum(r.adj_close)}</td>
    <td class="${r.ret_1d_pct>=0?'tag-up':'tag-dn'}">${fmtPct(r.ret_1d_pct)}</td>
    <td class="${(r.ret_20d_pct||0)>=0?'tag-up':'tag-dn'}">${fmtPct(r.ret_20d_pct)}</td>
    <td class="${(r.ret_1y_pct||0)>=0?'tag-up':'tag-dn'}">${fmtPct(r.ret_1y_pct)}</td>
    <td>${fmtNum(r.ann_vol_1y)}%</td><td class="tag-dn">${fmtNum(r.max_dd_1y)}%</td>
    <td>${fmtNum(r.atr14_pct)}%</td>
    <td class="${(r.rvol_20d||0)>=1.5?'tag-up':''}">${r.rvol_20d===null?'—':fmtNum(r.rvol_20d)+'x'}</td>
    <td>${fmtNum(r.turnover_cr_latest,1)}</td><td>${fmtNum(r.avg_turnover_cr_20d,1)}</td>
    <td>${r.ca_adjusted?'<span class="tag-ca">CA</span>':'—'}</td>
  </tr>`).join('');
}

function bindSort(tableId, stateKey, renderFn) {
  document.querySelectorAll(`#${tableId} th`).forEach(th => {
    th.onclick = () => {
      const k = th.dataset.k, st = sortState[stateKey];
      if (st.k === k) st.asc = !st.asc; else { st.k = k; st.asc = false; }
      renderFn();
    };
  });
}

function bindToggle(groupId, fn) {
  document.querySelectorAll(`#${groupId} .btn`).forEach(b => {
    b.onclick = () => {
      document.querySelectorAll(`#${groupId} .btn`).forEach(x => x.classList.remove('active'));
      b.classList.add('active'); fn(b);
    };
  });
}

bindToggle('winToggle', b => { curWin = b.dataset.win; renderKPIs(); updateLineChart(); renderHeatmap(); renderCycleTable(); renderCorrelation(); updateRiskChart(); renderRiskTable(); updateActChart(); });
bindToggle('modeToggle', b => { curMode = b.dataset.mode; renderKPIs(); updateLineChart(); renderHeatmap(); renderCycleTable(); });
bindToggle('corrToggle', b => { curCorr = b.dataset.corr; renderCorrelation(); });
bindToggle('riskToggle', b => { curRisk = b.dataset.risk; updateRiskChart(); });
bindToggle('actToggle', b => { curAct = b.dataset.act; updateActChart(); });

document.getElementById('btnAll').onclick = () => { activeSectors = new Set(DATA.sectors); renderPills(); updateLineChart(); updateRiskChart(); updateActChart(); };
document.getElementById('btnTop3').onclick = () => {
  const stats = curMode === 'rs' ? DATA.windows[curWin].rs_stats : DATA.windows[curWin].abs_stats;
  const ord = [...DATA.sectors].sort((a,b) => stats[b].total_ret_pct - stats[a].total_ret_pct);
  activeSectors = new Set([...ord.slice(0,3), ...ord.slice(-3)]);
  renderPills(); updateLineChart(); updateRiskChart(); updateActChart();
};

const sel = document.getElementById('stkSectorFilter');
DATA.sectors.forEach(s => { const o = document.createElement('option'); o.value = s; o.textContent = s; sel.appendChild(o); });
sel.onchange = renderStockTable;
document.getElementById('stkSearch').oninput = renderStockTable;

bindSort('cycleTable', 'cycle', renderCycleTable);
bindSort('riskTable', 'risk', renderRiskTable);
bindSort('actTable', 'act', renderActTable);
bindSort('stockTable', 'stock', renderStockTable);
window.addEventListener('resize', renderHeatmap);

renderKPIs(); renderPills(); updateLineChart(); renderHeatmap(); renderCycleTable();
renderCorrelation(); updateRiskChart(); renderRiskTable(); updateActChart(); renderActTable(); renderStockTable();
</script>
</body>
</html>
"""
