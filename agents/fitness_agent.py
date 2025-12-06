# agents/fitness_agent.py

from typing import Dict, List
from core.user_profile import UserProfile
from utils.data_loader import load_sample_workouts


class FitnessAgent:
    def __init__(self):
        self.workouts_db = load_sample_workouts()

    def generate_program(self, profile: UserProfile) -> Dict[str, List[Dict]]:
        """Return a simple 3–5 day workout plan based on goal + access_type."""
        goal = profile.goal.lower()
        access = profile.access_type.lower()

        filtered = [
            w
            for w in self.workouts_db
            if goal in w.get("goals", []) and access in w.get("access", [])
        ]
        if not filtered:
            filtered = self.workouts_db

        # Group by day
        plan: Dict[str, List[Dict]] = {}
        for w in filtered:
            day = w.get("day", "Day 1")
            plan.setdefault(day, []).append(w)

        return plan
