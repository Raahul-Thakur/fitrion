# agents/meal_planner_agent.py

from typing import List, Dict
from core.user_profile import UserProfile
from utils.data_loader import load_sample_meals
from utils.calculators import calculate_target_macros


class MealPlannerAgent:
    def __init__(self):
        self.meals_db = load_sample_meals()

    def _filter_meals_by_diet(self, diet_type: str) -> List[Dict]:
        diet_type = diet_type.lower()
        return [m for m in self.meals_db if diet_type in m.get("diet_types", [])]

    def generate_day_plan(self, profile: UserProfile) -> Dict:
        targets = calculate_target_macros(profile)
        goal_cal = targets["GoalCalories"]

        # Simple rule: 4 meals with fixed % splits
        splits = {
            "breakfast": 0.25,
            "lunch": 0.35,
            "snack": 0.15,
            "dinner": 0.25,
        }

        meals_filtered = self._filter_meals_by_diet(profile.diet_type)
        if not meals_filtered:
            meals_filtered = self.meals_db  # fallback

        plan = {}
        for meal_type, frac in splits.items():
            target_meal_cal = goal_cal * frac
            # Pick the meal closest in calories for this type
            candidates = [m for m in meals_filtered if m["type"] == meal_type]
            if not candidates:
                candidates = meals_filtered

            best = min(
                candidates,
                key=lambda m: abs(m.get("calories", 0) - target_meal_cal),
            )
            plan[meal_type] = {
                "name": best["name"],
                "calories": best["calories"],
                "items": best.get("items", []),
            }

        return {
            "daily_target_calories": goal_cal,
            "meals": plan,
        }
