"""Settings, paths, NSE sector maps, and .env configuration for context_engine."""
from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

IST = ZoneInfo("Asia/Kolkata")
APP_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = APP_ROOT.parent.parent
_SHARED_CANDIDATES = (
    WORKSPACE_ROOT / "shared_data" / "nifty100_isin_map.csv",
    APP_ROOT.parent / "shared_data" / "nifty100_isin_map.csv",
    APP_ROOT / "config" / "nifty100_isin_map.csv",
)
CONFIG_CSV = next((p for p in _SHARED_CANDIDATES if p.exists()), _SHARED_CANDIDATES[0])
QUANT_ROOT = APP_ROOT / "data" / "quant_context"

SECTOR_INDEX_MAP: dict[str, str] = {
    "Bank": "Nifty Bank",
    "IT": "Nifty IT",
    "Auto": "Nifty Auto",
    "Pharma": "Nifty Pharma",
    "Metal": "Nifty Metal",
    "FMCG": "Nifty FMCG",
    "Energy": "Nifty Energy",
    "Realty": "Nifty Realty",
    "Infra": "Nifty Infrastructure",
    "FinServ": "Nifty Financial Services",
}

SYMBOL_ALIASES: dict[str, str] = {
    "TATAMOTORS": "TMPV",
    "LTIM": "LTM",
    "PVR": "PVRINOX",
}

OPENROUTER_MODEL_ALIASES: dict[str, str] = {
    "glm 5.3 flash": "z-ai/glm-5.3-flash",
    "glm-5.3-flash": "z-ai/glm-5.3-flash",
    "gpt-4o-mini": "openai/gpt-4o-mini",
    "gemini 2.5 flash": "google/gemini-2.5-flash",
    "gemini-2.5-flash": "google/gemini-2.5-flash",
}

NSE_HEADERS: dict[str, str] = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
    ),
    "Accept": "*/*",
    "Referer": "https://www.nseindia.com/",
}


@dataclass(frozen=True)
class ContextSettings:
    """Immutable configuration snapshot loaded from .env without logging secrets."""

    app_root: Path
    config_csv: Path
    quant_root: Path
    openrouter_api_key: str
    openrouter_model: str
    openrouter_base_url: str
    openrouter_timeout_seconds: int
    newsdata_api_key: str
    marketaux_api_key: str

    @property
    def has_openrouter(self) -> bool:
        key = self.openrouter_api_key
        return bool(key) and not key.startswith("paste_") and not key.startswith("your_")

    @property
    def raw_dir(self) -> Path:
        return self.quant_root / "raw"

    @property
    def text_inputs_dir(self) -> Path:
        return self.quant_root / "text_inputs"

    @property
    def manual_drop_dir(self) -> Path:
        return self.quant_root / "text_inputs" / "manual_drop"

    @property
    def text_scores_dir(self) -> Path:
        return self.quant_root / "text_scores"

    @property
    def factors_dir(self) -> Path:
        return self.quant_root / "factors"

    @property
    def context_dir(self) -> Path:
        return self.quant_root / "context"

    @property
    def results_dir(self) -> Path:
        return self.quant_root / "results"

    @property
    def snapshots_dir(self) -> Path:
        return self.quant_root / "snapshots"


def ensure_quant_dirs(quant_root: Path = QUANT_ROOT) -> dict[str, Path]:
    """Create all isolated quant_context data directories safely."""
    dirs = {
        "root": quant_root,
        "raw": quant_root / "raw",
        "text_inputs": quant_root / "text_inputs",
        "manual_drop": quant_root / "text_inputs" / "manual_drop",
        "text_scores": quant_root / "text_scores",
        "factors": quant_root / "factors",
        "context": quant_root / "context",
        "results": quant_root / "results",
        "snapshots": quant_root / "snapshots",
    }
    for path in dirs.values():
        path.mkdir(parents=True, exist_ok=True)
    return dirs


def _resolve_openrouter_model(raw_model: str) -> str:
    cleaned = (raw_model or "").strip()
    if not cleaned:
        return "openai/gpt-4o-mini"
    return OPENROUTER_MODEL_ALIASES.get(cleaned.lower(), cleaned)


def load_settings(quant_root: Path | None = None, config_csv: Path | None = None) -> ContextSettings:
    """Load environment variables from workspace/app .env without modifying engine files."""
    for env_path in (WORKSPACE_ROOT / ".env", APP_ROOT.parent / ".env", APP_ROOT / ".env"):
        if env_path.exists():
            load_dotenv(env_path, override=True, encoding="utf-8-sig")

    q_root = quant_root or QUANT_ROOT
    ensure_quant_dirs(q_root)

    timeout_raw = os.getenv("OPENROUTER_TIMEOUT_SECONDS", "60").strip()
    try:
        timeout_s = max(10, int(timeout_raw))
    except ValueError:
        timeout_s = 60

    return ContextSettings(
        app_root=APP_ROOT,
        config_csv=config_csv or CONFIG_CSV,
        quant_root=q_root,
        openrouter_api_key=(os.getenv("OPENROUTER_API_KEY") or os.getenv("OPEN_ROUTER_API_KEY") or "").strip(),
        openrouter_model=_resolve_openrouter_model(os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")),
        openrouter_base_url=(
            os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1/chat/completions").strip()
            or "https://openrouter.ai/api/v1/chat/completions"
        ),
        openrouter_timeout_seconds=timeout_s,
        newsdata_api_key=os.getenv("NEWSDATA_API_KEY", "").strip(),
        marketaux_api_key=os.getenv("MARKETAUX_API_KEY", "").strip(),
    )
