"""Unit tests for Strategy Socket Manager, UI regression guards, and strategy plug qualification."""
from __future__ import annotations

from pathlib import Path
import sys

import pytest

ENGINE_ROOT = Path(__file__).resolve().parent.parent
if str(ENGINE_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT))
if str(ENGINE_ROOT / "vendor") not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT / "vendor"))

from engine.bars import load_strategy_plug
from engine.config import load_config
from engine.socket_manager import qualify_strategy_file
import engine.ui as ui_mod


@pytest.mark.parametrize(
    "rel_path",
    [
        "strategies/orb_breakout.py",
        "strategies/pdh_breakout.py",
        "strategies/pdh_breakout_v1.002.py",
    ],
)
def test_builtin_and_overhauled_strategies_pass_qualification(rel_path: str):
    cfg = load_config()
    qual = qualify_strategy_file(cfg, rel_path)
    assert qual["can_use"] is True
    assert qual["passed_count"] == 6
    assert qual["failed_count"] == 0
    assert qual["total_count"] == 6
    assert all(c["passed"] for c in qual["checks"])


def test_pdh_v1_002_choppy_blocked_and_both_trend_sides():
    cfg = load_config()
    qual = qualify_strategy_file(cfg, "strategies/pdh_breakout_v1.002.py")
    by_step = {c["step"]: c for c in qual["checks"]}
    assert "Blocked trade" in by_step[4]["actual"]
    assert "TREND_UP=SIGNAL LONG" in by_step[5]["actual"]
    assert "TREND_DOWN=SIGNAL SHORT" in by_step[5]["actual"]
    assert "LowVol=REJECTED" in by_step[5]["actual"]

    mod, strat = load_strategy_plug(cfg, file_override="strategies/pdh_breakout_v1.002.py")
    assert getattr(mod, "NAME", None) == "PDH Breakout"
    assert callable(getattr(strat, "evaluate_signal", None))
    assert callable(getattr(strat, "on_bar", None))


def test_blocked_qualification_for_syntax_and_missing_strategy(tmp_path: Path):
    cfg = load_config()

    bad_syntax = tmp_path / "bad_syntax.py"
    bad_syntax.write_text("def broken(:\n    pass\n", encoding="utf-8")
    q_syn = qualify_strategy_file(cfg, str(bad_syntax))
    assert q_syn["can_use"] is False
    assert "BLOCKED" in q_syn["status"]

    no_cls = tmp_path / "missing_strategy.py"
    no_cls.write_text("NAME = 'no_strategy_class'\n", encoding="utf-8")
    q_cls = qualify_strategy_file(cfg, str(no_cls))
    assert q_cls["can_use"] is False
    assert "BLOCKED" in q_cls["status"]


def test_ui_body_limit_and_modal_selection_guards():
    assert ui_mod.MAX_BODY >= 1048576

    html = (ENGINE_ROOT / "engine" / "page.html").read_text(encoding="utf-8")
    assert "socketSelectedFile" in html
    assert "socketFeedback" in html
    plug_idx = html.index("btnPlug.onclick")
    plug_block = html[plug_idx : plug_idx + 800]
    assert "res.ok" in plug_block
