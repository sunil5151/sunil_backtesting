/**
 * Market Intelligence 4-Tab Google Sheets Automation (Apps Script)
 * Strict 4 tabs: Global_Daily, India_Daily, Sector_Daily, Weekly_Summary
 */
const CFG = {
  TABS: { GLOBAL: 'Global_Daily', INDIA: 'India_Daily', SECTOR: 'Sector_Daily', WEEKLY: 'Weekly_Summary' },
  SCRATCH_COL: 26, // Col Z (always cleared in finally)
  ALLOW_NA_ONLY_BACKFILL: false, // Strict immutability by default
};

function installDailyTriggers() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  [ScriptApp.WeekDay.TUESDAY, ScriptApp.WeekDay.WEDNESDAY, ScriptApp.WeekDay.THURSDAY, ScriptApp.WeekDay.FRIDAY, ScriptApp.WeekDay.SATURDAY]
    .forEach(d => ScriptApp.newTrigger('runGlobalDailyAppend').timeBased().onWeekDay(d).atHour(7).inTimezone('Asia/Kolkata').create());
  [ScriptApp.WeekDay.MONDAY, ScriptApp.WeekDay.TUESDAY, ScriptApp.WeekDay.WEDNESDAY, ScriptApp.WeekDay.THURSDAY, ScriptApp.WeekDay.FRIDAY]
    .forEach(d => ScriptApp.newTrigger('runIndiaAndSectorDailyAppend').timeBased().onWeekDay(d).atHour(19).nearMinute(15).inTimezone('Asia/Kolkata').create());
}

/** Run Tue-Sat 07:00 IST for completed Mon-Fri US/Global session */
function runGlobalDailyAppend() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(25000)) return;
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sh = ss.getSheetByName(CFG.TABS.GLOBAL);
    const spx = evalGoogleFinance_(sh, 'INDEXSP:.INX', 10);
    if (!spx.date) return;
    const d = spx.date;
    if (getExistingDateSet_(sh).has(d)) return;

    const ixic = evalGoogleFinance_(sh, 'INDEXNASDAQ:.IXIC', 10, d);
    const vixGf = evalGoogleFinance_(sh, 'INDEXCBOE:VIX', 10, d);
    const dxy = fetchYahooForDate_('DX-Y.NYB', d);
    const brent = fetchYahooForDate_('BZ=F', d);
    const gold = fetchYahooForDate_('GC=F', d);
    const us10yF = fetchFredForDate_('DGS10', d);
    const us10y = us10yF.val !== 'NA' ? us10yF : fetchYahooForDate_('^TNX', d);
    const vix = vixGf.close !== 'NA' ? { val: vixGf.close, src: 'GF' } : fetchFredForDate_('VIXCLS', d);
    const dff = fetchNyFedEffr_(d);
    const dffFinal = dff.val !== 'NA' ? dff : fetchFredForDate_('DFF', d);

    const cols = [
      cleanNum_(dxy.val, 50, 200), cleanNum_(us10y.val, 0, 20),
      cleanNum_(spx.close, 1000, 25000), cleanNum_(spx.chgPct, -25, 25),
      cleanNum_(ixic.close, 2000, 60000), cleanNum_(ixic.chgPct, -25, 25),
      cleanNum_(brent.val, 10, 300), cleanNum_(gold.val, 500, 10000),
      cleanNum_(vix.val, 5, 150), cleanNum_(dffFinal.val, 0, 25),
    ];
    const row = [d, ...cols, `GF:SPX,IXIC|VIX:${vix.src}|YF:DXY,BZ,GC|10Y:${us10y.src}|EFFR:${dffFinal.src}`, cols.includes('NA') ? 'PARTIAL_NA' : 'OK', new Date().toISOString()];
    appendStaticRow_(sh, row);
  } finally { lock.releaseLock(); }
}

/** Run Mon-Fri 19:15 IST after NSE close, Bhavcopy & FII/DII release */
function runIndiaAndSectorDailyAppend() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(25000)) return;
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const shInd = ss.getSheetByName(CFG.TABS.INDIA);
    const shSec = ss.getSheetByName(CFG.TABS.SECTOR);
    const todayIst = Utilities.formatDate(new Date(), 'Asia/Kolkata', 'yyyy-MM-dd');
    const ddmmyyyy = todayIst.split('-').reverse().join('');

    const n50Gf = evalGoogleFinance_(shInd, 'INDEXNSE:NIFTY_50', 10, todayIst);
    const nseIdx = fetchNseIndicesMap_(ddmmyyyy);
    if (n50Gf.close === 'NA' && Object.keys(nseIdx).length === 0) {
      appendWeeklySummaryIfWeekEnded_(ss, todayIst);
      return;
    }

    if (!getExistingDateSet_(shInd).has(todayIst)) {
      const bnfGf = evalGoogleFinance_(shInd, 'INDEXNSE:NIFTY_BANK', 10, todayIst);
      const fxGf = evalGoogleFinance_(shInd, 'CURRENCY:USDINR', 10, todayIst);
      const vixGf = evalGoogleFinance_(shInd, 'INDEXNSE:INDIA_VIX', 10, todayIst);
      const n50 = n50Gf.close !== 'NA' ? n50Gf : (nseIdx['Nifty 50'] || { close: 'NA', chgPct: 'NA' });
      const bnf = bnfGf.close !== 'NA' ? bnfGf : (nseIdx['Nifty Bank'] || { close: 'NA', chgPct: 'NA' });
      const fx = fxGf.close !== 'NA' ? fxGf.close : fetchYahooForDate_('INR=X', todayIst).val;
      const ivix = vixGf.close !== 'NA' ? vixGf.close : ((nseIdx['India VIX'] || {}).close || 'NA');
      const in10y = fetchCnbcIndia10Y_(todayIst);
      const fiiDii = fetchNseFiiDii_(todayIst);
      const br = fetchNseBreadth_(ddmmyyyy);
      const cols = [
        cleanNum_(n50.close, 5000, 100000), cleanNum_(n50.chgPct, -25, 25),
        cleanNum_(bnf.close, 10000, 200000), cleanNum_(bnf.chgPct, -25, 25),
        cleanNum_(fx, 40, 150), cleanNum_(in10y, 3, 15),
        cleanNum_(fiiDii.fii, -100000, 100000), cleanNum_(fiiDii.dii, -100000, 100000),
        cleanNum_(ivix, 5, 120), br.adv, br.dec, br.ratio,
      ];
      appendStaticRow_(shInd, [todayIst, ...cols, 'GF+NSE_ARCH+FIIDII+CNBC', cols.includes('NA') ? 'PARTIAL_NA' : 'OK', Utilities.formatDate(new Date(), 'Asia/Kolkata', "yyyy-MM-dd'T'HH:mm:ss'+05:30'")]);
    }

    if (!getExistingDateSet_(shSec).has(todayIst)) {
      const SECTORS = [
        ['INDEXNSE:NIFTY_IT', 'Nifty IT'], ['INDEXNSE:NIFTY_PHARMA', 'Nifty Pharma'],
        ['INDEXNSE:NIFTY_BANK', 'Nifty Bank'], ['INDEXNSE:NIFTY_FIN_SERVICE', 'Nifty Financial Services'],
        ['INDEXNSE:NIFTY_METAL', 'Nifty Metal'], ['INDEXNSE:NIFTY_AUTO', 'Nifty Auto'],
        ['INDEXNSE:NIFTY_FMCG', 'Nifty FMCG'], ['INDEXNSE:NIFTY_REALTY', 'Nifty Realty'],
        ['INDEXNSE:NIFTY_ENERGY', 'Nifty Energy'], ['INDEXNSE:NIFTY_MEDIA', 'Nifty Media'],
        ['INDEXNSE:NIFTY_CONSR_DURBL', 'Nifty Consumer Durables'],
      ];
      let gfCnt = 0, nseCnt = 0;
      const vals = SECTORS.map(([gfSym, nseName]) => {
        const gf = evalGoogleFinance_(shSec, gfSym, 10, todayIst);
        if (gf.close !== 'NA') { gfCnt++; return cleanNum_(gf.close, 100, 500000); }
        const fb = (nseIdx[nseName] || {}).close;
        if (fb !== undefined && fb !== 'NA') { nseCnt++; return cleanNum_(fb, 100, 500000); }
        return 'NA';
      });
      appendStaticRow_(shSec, [todayIst, ...vals, `GF:${gfCnt}|NSE:${nseCnt}`, vals.includes('NA') ? 'PARTIAL_NA' : 'OK', Utilities.formatDate(new Date(), 'Asia/Kolkata', "yyyy-MM-dd'T'HH:mm:ss'+05:30'")]);
    }
    appendWeeklySummaryIfWeekEnded_(ss, todayIst);
  } finally { lock.releaseLock(); }
}

function evalGoogleFinance_(sheet, ticker, lookbackDays, reqDateOpt) {
  const scratch = sheet.getRange(1, CFG.SCRATCH_COL, 20, 2);
  try {
    const end = new Date(), start = new Date(end.getTime() - lookbackDays * 86400000);
    const f = `=GOOGLEFINANCE("${ticker}","close",DATE(${start.getFullYear()},${start.getMonth()+1},${start.getDate()}),DATE(${end.getFullYear()},${end.getMonth()+1},${end.getDate()}),"DAILY")`;
    sheet.getRange(1, CFG.SCRATCH_COL).setFormula(f);
    SpreadsheetApp.flush();
    let grid = null;
    for (let i = 0; i < 5; i++) {
      Utilities.sleep(1500);
      SpreadsheetApp.flush();
      grid = scratch.getValues();
      if (grid[0][0] !== 'Loading...') break;
    }
    if (!grid || String(grid[0][0]).startsWith('#') || grid[0][0] === 'Loading...') return { date: null, close: 'NA', chgPct: 'NA' };
    const tz = ticker.startsWith('INDEXNSE') ? 'Asia/Kolkata' : 'America/New_York';
    const rows = [];
    for (let r = 1; r < grid.length; r++) {
      if (grid[r][0] instanceof Date && typeof grid[r][1] === 'number') {
        rows.push({ d: Utilities.formatDate(grid[r][0], tz, 'yyyy-MM-dd'), c: grid[r][1] });
      }
    }
    if (!rows.length) return { date: null, close: 'NA', chgPct: 'NA' };
    const idx = reqDateOpt ? rows.findIndex(x => x.d === reqDateOpt) : rows.length - 1;
    if (idx < 0) return { date: null, close: 'NA', chgPct: 'NA' };
    const curr = rows[idx].c, prev = idx > 0 ? rows[idx - 1].c : null;
    return { date: rows[idx].d, close: Number(curr.toFixed(2)), chgPct: prev ? Number(((curr - prev) / prev * 100).toFixed(2)) : 'NA' };
  } catch (e) { return { date: null, close: 'NA', chgPct: 'NA' }; }
  finally { scratch.clearContent(); SpreadsheetApp.flush(); }
}

function getExistingDateSet_(sh) {
  const last = sh.getLastRow();
  if (last < 2) return new Set();
  return new Set(sh.getRange(2, 1, last - 1, 1).getDisplayValues().map(r => String(r[0]).trim()).filter(Boolean));
}
function appendStaticRow_(sh, row) { sh.getRange(sh.getLastRow() + 1, 1, 1, row.length).setValues([row]); }
function cleanNum_(v, min, max) {
  const n = typeof v === 'number' ? v : Number(v);
  return (typeof v !== 'boolean' && v !== '' && v !== 'NA' && isFinite(n) && n >= min && n <= max) ? Number(n.toFixed(2)) : 'NA';
}

function fetchNyFedEffr_(dIso) {
  try {
    const r = UrlFetchApp.fetch(`https://markets.newyorkfed.org/api/rates/unsecured/effr/search.json?startDate=${dIso}&endDate=${dIso}`, { muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return { val: 'NA', src: 'NA' };
    const arr = JSON.parse(r.getContentText()).refRates || [];
    if (arr.length && arr[0].effectiveDate === dIso && arr[0].percentRate != null) return { val: Number(arr[0].percentRate), src: 'NYFED' };
  } catch (e) {}
  return { val: 'NA', src: 'NA' };
}

function fetchFredForDate_(sid, dIso) {
  try {
    const r = UrlFetchApp.fetch(`https://fred.stlouisfed.org/graph/fredgraph.csv?id=${sid}&cosd=${dIso}`, { muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return { val: 'NA', src: 'NA' };
    const lines = r.getContentText().trim().split('\n');
    for (let i = lines.length - 1; i >= 1; i--) {
      const [d, v] = lines[i].split(',');
      if (d === dIso && v && v.trim() !== '.') return { val: Number(v), src: 'FRED' };
    }
  } catch (e) {}
  return { val: 'NA', src: 'NA' };
}

function fetchYahooForDate_(sym, dIso) {
  try {
    const r = UrlFetchApp.fetch(`https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(sym)}?interval=1d&range=10d`, { headers: { 'User-Agent': 'Mozilla/5.0' }, muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return { val: 'NA', src: 'NA' };
    const res = JSON.parse(r.getContentText()).chart.result[0], ts = res.timestamp || [], cls = res.indicators.quote[0].close || [];
    const tz = res.meta.exchangeTimezoneName || 'America/New_York';
    for (let i = ts.length - 1; i >= 0; i--) {
      if (Utilities.formatDate(new Date(ts[i] * 1000), tz, 'yyyy-MM-dd') === dIso && cls[i] != null) return { val: Number(cls[i]), src: 'YF' };
    }
  } catch (e) {}
  return { val: 'NA', src: 'NA' };
}

function fetchNseIndicesMap_(ddmmyyyy) {
  const out = {};
  try {
    const r = UrlFetchApp.fetch(`https://nsearchives.nseindia.com/content/indices/ind_close_all_${ddmmyyyy}.csv`, { headers: { 'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.nseindia.com/' }, muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return out;
    Utilities.parseCsv(r.getContentText()).slice(1).forEach(row => {
      const name = String(row[0] || '').trim(), close = Number(row[5]), chg = Number(row[7]);
      if (name && isFinite(close)) out[name] = { close, chgPct: isFinite(chg) ? chg : 'NA' };
    });
  } catch (e) {}
  return out;
}

function fetchNseBreadth_(ddmmyyyy) {
  try {
    const r = UrlFetchApp.fetch(`https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_${ddmmyyyy}.csv`, { headers: { 'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.nseindia.com/' }, muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return { adv: 'NA', dec: 'NA', ratio: 'NA' };
    let adv = 0, dec = 0;
    Utilities.parseCsv(r.getContentText()).slice(1).forEach(row => {
      if (String(row[1] || '').trim() !== 'EQ') return;
      const p = Number(row[7]), c = Number(row[8]);
      if (isFinite(p) && isFinite(c)) { if (c > p) adv++; else if (c < p) dec++; }
    });
    return (adv + dec > 0) ? { adv, dec, ratio: dec > 0 ? Number((adv / dec).toFixed(2)) : 'NA' } : { adv: 'NA', dec: 'NA', ratio: 'NA' };
  } catch (e) { return { adv: 'NA', dec: 'NA', ratio: 'NA' }; }
}

function fetchNseFiiDii_(dIso) {
  try {
    const b = UrlFetchApp.fetch('https://www.nseindia.com', { headers: { 'User-Agent': 'Mozilla/5.0' }, muteHttpExceptions: true });
    const rawC = b.getAllHeaders()['Set-Cookie'] || [];
    const ck = (Array.isArray(rawC) ? rawC : [rawC]).map(c => String(c).split(';')[0]).join('; ');
    const r = UrlFetchApp.fetch('https://www.nseindia.com/api/fiidiiTradeReact', { headers: { 'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json', 'Cookie': ck, 'Referer': 'https://www.nseindia.com/reports/fii-dii' }, muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return { fii: 'NA', dii: 'NA' };
    let fii = 'NA', dii = 'NA';
    JSON.parse(r.getContentText()).forEach(it => {
      if (Utilities.formatDate(new Date(it.date), 'Asia/Kolkata', 'yyyy-MM-dd') === dIso) {
        if (String(it.category).includes('FII')) fii = Number(it.netValue);
        if (String(it.category).includes('DII')) dii = Number(it.netValue);
      }
    });
    return { fii, dii };
  } catch (e) { return { fii: 'NA', dii: 'NA' }; }
}

function fetchCnbcIndia10Y_(dIso) {
  try {
    const r = UrlFetchApp.fetch('https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols=IN10Y&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json', { muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return 'NA';
    const q = JSON.parse(r.getContentText()).FormattedQuoteResult.FormattedQuote[0];
    return Utilities.formatDate(new Date(q.last_time), 'Asia/Kolkata', 'yyyy-MM-dd') === dIso ? parseFloat(String(q.last).replace('%', '')) : 'NA';
  } catch (e) { return 'NA'; }
}

function appendWeeklySummaryIfWeekEnded_(ss, todayIst) {
  const dt = new Date(todayIst + 'T12:00:00+05:30');
  if (dt.getDay() !== 5) return;
  const shWk = ss.getSheetByName(CFG.TABS.WEEKLY), shInd = ss.getSheetByName(CFG.TABS.INDIA);
  const mon = new Date(dt.getTime() - 4 * 86400000), sun = new Date(dt.getTime() + 2 * 86400000);
  const wkS = Utilities.formatDate(mon, 'Asia/Kolkata', 'yyyy-MM-dd'), wkE = Utilities.formatDate(sun, 'Asia/Kolkata', 'yyyy-MM-dd');
  const wkId = getIsoWeekId_(dt);
  if (getExistingDateSet_(shWk).has(wkId)) return;
  if (!Array.from(getExistingDateSet_(shInd)).some(d => d >= wkS && d <= wkE)) return;
  const r = shWk.getLastRow() + 1;
  shWk.getRange(r, 1, 1, 3).setValues([[wkId, wkS, wkE]]);
  shWk.getRange(r, 4, 1, 28).setFormulas([buildWeeklyFormulaRow_(r)]);
}

function pctF_(s, c, r) { return `=IFERROR(LET(dts,${s}!$A$2:$A,vals,${s}!$${c}$2:$${c},wk,FILTER(vals,dts>=$B${r},dts<=$C${r},ISNUMBER(vals)),prev,FILTER(vals,dts<$B${r},ISNUMBER(vals)),currClose,INDEX(wk,ROWS(wk)),baseClose,IFERROR(INDEX(prev,ROWS(prev)),INDEX(wk,1)),ROUND((currClose-baseClose)/baseClose*100,2)),"NA")`; }
function bpsF_(s, c, r) { return `=IFERROR(LET(dts,${s}!$A$2:$A,vals,${s}!$${c}$2:$${c},wk,FILTER(vals,dts>=$B${r},dts<=$C${r},ISNUMBER(vals)),prev,FILTER(vals,dts<$B${r},ISNUMBER(vals)),currVal,INDEX(wk,ROWS(wk)),baseVal,IFERROR(INDEX(prev,ROWS(prev)),INDEX(wk,1)),ROUND((currVal-baseVal)*100,1)),"NA")`; }
function flowF_(c, r) { return `=IF(COUNTIFS(India_Daily!$A$2:$A,">="&$B${r},India_Daily!$A$2:$A,"<="&$C${r},India_Daily!$${c}$2:$${c},"<>NA",India_Daily!$${c}$2:$${c},"<>")=0,"NA",ROUND(SUMIFS(India_Daily!$${c}$2:$${c},India_Daily!$A$2:$A,">="&$B${r},India_Daily!$A$2:$A,"<="&$C${r}),2))`; }

function buildWeeklyFormulaRow_(r) {
  const secs = ['B','C','D','E','F','G','H','I','J','K','L'].map(c => pctF_('Sector_Daily', c, r));
  return [
    `=COUNTIFS(India_Daily!$A$2:$A,">="&$B${r},India_Daily!$A$2:$A,"<="&$C${r})`,
    pctF_('Global_Daily','B',r), bpsF_('Global_Daily','C',r), pctF_('Global_Daily','D',r), pctF_('Global_Daily','F',r),
    pctF_('Global_Daily','H',r), pctF_('Global_Daily','I',r), pctF_('Global_Daily','J',r), bpsF_('Global_Daily','K',r),
    pctF_('India_Daily','B',r), pctF_('India_Daily','D',r), pctF_('India_Daily','F',r), bpsF_('India_Daily','G',r),
    flowF_('H', r), flowF_('I', r), ...secs,
    `=IF(COUNT(S${r}:AC${r})=0,"NA",LET(mx,MAX(S${r}:AC${r}),idx,XMATCH(mx,S${r}:AC${r}),SUBSTITUTE(INDEX($S$1:$AC$1,1,idx),"_Wk_Pct","")&" ("&TEXT(mx,"+0.00;-0.00;0.00")&"%)"))`,
    `=IF(COUNT(S${r}:AC${r})=0,"NA",LET(mn,MIN(S${r}:AC${r}),idx,XMATCH(mn,S${r}:AC${r}),SUBSTITUTE(INDEX($S$1:$AC$1,1,idx),"_Wk_Pct","")&" ("&TEXT(mn,"+0.00;-0.00;0.00")&"%)"))`,
  ];
}

function getIsoWeekId_(d) {
  const tmp = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
  tmp.setUTCDate(tmp.getUTCDate() + 4 - (tmp.getUTCDay() || 7));
  const weekNo = Math.ceil((((tmp - new Date(Date.UTC(tmp.getUTCFullYear(), 0, 1))) / 86400000) + 1) / 7);
  return `${tmp.getUTCFullYear()}-W${String(weekNo).padStart(2, '0')}`;
}
