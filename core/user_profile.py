# core/user_profile.py

from dataclasses import dataclass, asdict


@dataclass
class UserProfile:
    age: int
    gender: str           # "male" / "female" / "other"
    height_cm: float
    weight_kg: float
    activity_level: str   # "sedentary", "light", "moderate", "active", "very_active"
    goal: str             # "fat_loss", "maintenance", "muscle_gain"
    diet_type: str        # "veg", "non-veg", "vegan"
    access_type: str      # "home", "gym"

    def to_dict(self):
        return asdict(self)
