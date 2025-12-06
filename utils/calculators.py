# utils/calculators.py

from core.user_profile import UserProfile

ACTIVITY_MAP = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

GOAL_MODIFIERS = {
    "fat_loss": -0.20,
    "maintenance": 0.0,
    "muscle_gain": 0.15,
}


def calculate_bmr(profile: UserProfile) -> float:
    """Mifflin-St Jeor Equation."""
    if profile.gender.lower() == "male":
        return 10 * profile.weight_kg + 6.25 * profile.height_cm - 5 * profile.age + 5
    else:
        return 10 * profile.weight_kg + 6.25 * profile.height_cm - 5 * profile.age - 161


def calculate_tdee(profile: UserProfile) -> float:
    bmr = calculate_bmr(profile)
    factor = ACTIVITY_MAP.get(profile.activity_level, 1.375)
    return bmr * factor


def calculate_target_macros(profile: UserProfile) -> dict:
    tdee = calculate_tdee(profile)
    modifier = GOAL_MODIFIERS.get(profile.goal, 0.0)
    target_cal = tdee * (1 + modifier)

    # Simple heuristic:
    # protein: 2 g / kg
    # fats: 0.8 g / kg
    # rest = carbs
    protein_g = 2.0 * profile.weight_kg
    fats_g = 0.8 * profile.weight_kg

    protein_cal = protein_g * 4
    fats_cal = fats_g * 9
    remaining_cal = max(target_cal - (protein_cal + fats_cal), 0)
    carbs_g = remaining_cal / 4

    return {
        "BMR": round(bmr := calculate_bmr(profile)),
        "TDEE": round(tdee),
        "GoalCalories": round(target_cal),
        "Protein_g": round(protein_g),
        "Carbs_g": round(carbs_g),
        "Fats_g": round(fats_g),
    }
