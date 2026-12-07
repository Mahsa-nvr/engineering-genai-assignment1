import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = "gemini-3.5-flash-lite"
TEMPERATURE = 0.0


def load_config():
    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("Set GEMINI_API_KEY in .env or in your environment.")
    return api_key, os.getenv("GEMINI_MODEL", "").strip() or DEFAULT_MODEL
