# tracker/progress_tracker.py

from pathlib import Path
from typing import Optional
import pandas as pd
from datetime import date

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
LOG_FILE = DATA_DIR / "user_progress.csv"


def _ensure_file():
    DATA_DIR.mkdir(exist_ok=True)
    if not LOG_FILE.exists():
        df = pd.DataFrame(columns=["date", "weight_kg", "steps", "calories_eaten"])
        df.to_csv(LOG_FILE, index=False)


def add_entry(
    entry_date: Optional[date],
    weight_kg: Optional[float],
    steps: Optional[int],
    calories_eaten: Optional[int],
):
    _ensure_file()
    if entry_date is None:
        entry_date = date.today()

    df = pd.read_csv(LOG_FILE)
    new_row = {
        "date": entry_date.isoformat(),
        "weight_kg": weight_kg if weight_kg is not None else "",
        "steps": steps if steps is not None else "",
        "calories_eaten": calories_eaten if calories_eaten is not None else "",
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(LOG_FILE, index=False)


def get_entries() -> pd.DataFrame:
    _ensure_file()
    df = pd.read_csv(LOG_FILE)
    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])
    return df
