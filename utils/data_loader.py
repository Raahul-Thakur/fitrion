# utils/data_loader.py

import json
from pathlib import Path
from typing import List, Dict, Any

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


def load_json(file_name: str) -> Any:
    path = DATA_DIR / file_name
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_sample_meals() -> List[Dict]:
    return load_json("sample_meals.json").get("meals", [])


def load_sample_workouts() -> List[Dict]:
    return load_json("sample_workouts.json").get("workouts", [])


def load_calorie_db() -> Dict[str, float]:
    return load_json("calories_database.json").get("foods", {})
