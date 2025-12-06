# core/router.py

from typing import Literal


def route_query(query: str) -> Literal["nutrition", "meal", "fitness", "chat"]:
    """Very simple keyword-based router for MVP."""
    q = query.lower()

    nutrition_keywords = ["calorie", "calories", "tdee", "bmr", "macro", "protein", "carbs", "fats"]
    meal_keywords = ["meal", "diet", "lunch", "breakfast", "dinner", "snack", "food", "recipe"]
    fitness_keywords = ["workout", "exercise", "training", "gym", "home workout", "routine", "split"]

    if any(k in q for k in nutrition_keywords):
        return "nutrition"
    if any(k in q for k in meal_keywords):
        return "meal"
    if any(k in q for k in fitness_keywords):
        return "fitness"
    return "chat"
