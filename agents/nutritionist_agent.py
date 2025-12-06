# agents/nutritionist_agent.py

from core.user_profile import UserProfile
from utils.calculators import calculate_target_macros


class NutritionistAgent:
    def __init__(self):
        pass

    def analyze(self, profile: UserProfile) -> dict:
        """Return BMR, TDEE, and macro targets."""
        return calculate_target_macros(profile)

    def explain(self, profile: UserProfile) -> str:
        data = self.analyze(profile)
        lines = [
            f"👤 Based on your profile:",
            f"- Age: {profile.age}, Gender: {profile.gender}",
            f"- Height: {profile.height_cm} cm, Weight: {profile.weight_kg} kg",
            f"- Goal: {profile.goal.replace('_', ' ').title()}",
            "",
            f"📊 Calculations:",
            f"- BMR: {data['BMR']} kcal/day",
            f"- TDEE: {data['TDEE']} kcal/day",
            f"- Goal Calories: {data['GoalCalories']} kcal/day",
            "",
            f"🍽 Recommended macros:",
            f"- Protein: {data['Protein_g']} g",
            f"- Carbs: {data['Carbs_g']} g",
            f"- Fats: {data['Fats_g']} g",
        ]
        return "\n".join(lines)
