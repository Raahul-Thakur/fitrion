# utils/prompts.py

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
PROMPT_DIR = BASE_DIR / "prompts"


def read_prompt(file_name: str) -> str:
    path = PROMPT_DIR / file_name
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")
