# Codebase Health Report — `sunil_backtesting`

> Generated on **2026-11-20 16:03 IST** | Mode: **Semi-Automatic** (Read-Only Scan — no application files modified)

## 1. Executive Summary

| Metric | Result | Target / Policy |
|---|---|---|
| **Overall Status** | **PASS WITH WARNINGS** | Zero syntax/safety errors; keep modules modular |
| **Active Modules (`engine/` + `strategies/`)** | 29 files (12,430 Python lines) | Clean separation per `ARCHITECTURE_v2.md` |
| **AST Syntax Check** | 42/42 Python files valid | 100% valid syntax |
| **Paper-Only & OpenAlgo Gateway Rules** | 0 violations | 0 violations (`BUILD.md` Rules 1 & 5) |
| **Bloated Files (`>400` lines)** | 7 critical (`>700`L), 5 warning | Keep modules under 400 lines |
| **Oversized Functions (`>80` lines)** | 25 functions | Split functions > 80 lines |
| **Missing `requirements.txt` Packages** | 1 package(s) | Every import declared |
| **Git Version Control** | Initialized | Tracked on `main` |
| **Runtime Artifacts** | `engine.db`: 3788.0 KB, `engine.log`: 157.5 KB | Gitignored locally |

> Note on tests: `BUILD.md` Rule 3 intentionally omits a test framework (`No test suite`). Automated verification currently relies on AST syntax/safety checks and the UI's 11-point connection check.

## 2. Bloated & Monolithic Files

| Severity | File | Lines | Suggested Split |
|---|---|---:|---|
| `CRITICAL` | `engine/page.html` | 2129 | Separate CSS/JS into `engine/static/` or component partials while keeping zero-build vanilla JS |
| `CRITICAL` | `strategies/pdh_breakout_v1.002.py` | 1650 | Refactor into smaller single-purpose helpers |
| `CRITICAL` | `engine/session.py` | 1431 | Extract 5m cycle runner, live armed evaluator, and worker lifecycle helpers |
| `CRITICAL` | `engine/dryrun.py` | 1401 | Break `run_dry_session` (593 lines!) into bar replay loop, position simulator, and summary builder |
| `CRITICAL` | `engine/s3_archive.py` | 909 | Separate AWS SigV4 HTTP client from scan document builders |
| `CRITICAL` | `strategies/pdh_breakout.py` | 765 | Refactor into smaller single-purpose helpers |
| `CRITICAL` | `engine/socket_manager.py` | 723 | Separate qualification harness, OpenRouter verifier, and starter template strings |
| `WARN` | `engine/oa.py` | 582 | Extract the 11-step `run_connection_check` into dedicated check helpers |
| `WARN` | `engine/macro_compiler.py` | 528 | Refactor into smaller single-purpose helpers |
| `WARN` | `engine/bars.py` | 509 | Separate OHLCV bar builder from strategy context & RVOL evaluator |
| `WARN` | `engine/macro_pdf.py` | 507 | Refactor into smaller single-purpose helpers |
| `WARN` | `engine/store.py` | 417 | Split schema migrations from query/read/write repository methods |

## 3. Largest Functions (`>80` lines)

| File | Function | Lines | Range |
|---|---|---:|---|
| `strategies/pdh_breakout_v1.002.py` | `PDHBreakoutStrategy.evaluate` | 594 | L660-L1253 |
| `engine/oa.py` | `run_connection_check` | 247 | L336-L582 |
| `strategies/pdh_breakout.py` | `Strategy.evaluate_signal` | 247 | L430-L676 |
| `engine/socket_manager.py` | `qualify_strategy_file` | 244 | L287-L530 |
| `engine/s3_archive.py` | `build_all_stocks_rows` | 190 | L222-L411 |
| `engine/ui.py` | `make_server` | 155 | L37-L191 |
| `engine/bars.py` | `evaluate_strategy_bar` | 149 | L218-L366 |
| `engine/dryrun.py` | `_evaluate_armed_symbol` | 149 | L714-L862 |
| `strategies/pdh_breakout_v1.002.py` | `_normalize_ctx` | 145 | L228-L372 |
| `engine/dryrun_range.py` | `aggregate_multiday_summary` | 140 | L171-L310 |
| `engine/dryrun.py` | `_replay_day_bars` | 136 | L1100-L1235 |
| `strategies/pdh_breakout_v1.002.py` | `PDHBreakoutStrategy.on_exit_check` | 135 | L1263-L1397 |
| `engine/config.py` | `load_config` | 123 | L140-L262 |
| `strategies/orb_breakout.py` | `Strategy.evaluate_signal` | 120 | L63-L182 |
| `engine/dryrun.py` | `_finalize_and_archive_session` | 108 | L990-L1097 |

## 4. Dependency, Hygiene & Structure Findings

- **[HIGH] Undeclared dependency `fpdf` (`pip install fpdf2`)**: imported in `engine/macro_pdf.py` but missing from `requirements.txt`.
- **[LOW] Double-nested directory**: application sits at `intraday-engine/intraday-engine/` (keep in mind when running scripts or commands).
- **[LOW] Duplicate generated exports at repo root**: 5 files (`MACRO_DRYRUN_2026-11-11_09-40_to_16-00_22Scans_56Signals_1Passed.md, MACRO_DRYRUN_2026-11-11_09-40_to_16-00_22Scans_56Signals_1Passed.pdf, MACRO_DRYRUN_2026-11-13_11-10_to_15-30_52Scans_101Signals_0Passed.md`...) duplicate `data/scan_archive/` outputs (gitignored at root).

## 5. Actionable Recommendations (Copy-Paste Prompts for AI)

### Recommendation #1 — Fix Missing `fpdf2` Dependency in `requirements.txt` `[LOW RISK]`
```text
In intraday-engine/intraday-engine/requirements.txt, add fpdf2 (required by engine/macro_report.py) and update BUILD.md Rule 4 note if approved so fresh installs don't fail with ModuleNotFoundError.
```

### Recommendation #2 — Modularize `engine/dryrun.py` (`run_dry_session` = 593 lines) `[MEDIUM RISK]`
```text
Refactor run_dry_session in intraday-engine/intraday-engine/engine/dryrun.py into small single-purpose helper functions (bar preparation, armed evaluation, simulated exits, and archive/report output) without changing dry-run numbers or output format.
```

### Recommendation #3 — Split `engine/macro_report.py` (1,567 lines) & `engine/session.py` (1,250 lines) `[MEDIUM RISK]`
```text
Split engine/macro_report.py into compilation vs Markdown/PDF rendering modules, and split Controller._build / _evaluate_armed_live in engine/session.py into focused helpers while keeping runtime behavior identical.
```
