# agents/chat_agent.py

from core.user_profile import UserProfile


class ChatAgent:
    def __init__(self):
        pass

    def reply(self, query: str, profile: UserProfile | None = None) -> str:
        q = query.lower()

        if "who are you" in q or "what are you" in q:
            return "I'm Fitrion, your personal fitness and nutrition assistant 💪."

        if "hello" in q or "hi " in q or q.strip() == "hi":
            return "Hey! How can I help you today with your fitness or nutrition?"

        if "thank" in q:
            return "You’re welcome! Keep going, small steps every day add up. 🔥"

        # Generic fallback
        if profile:
            return (
                "I don't have a specific answer for that yet, "
                "but based on your goal and stats we can adjust your calories, "
                "meal plan or workout if you'd like."
            )
        return "I don't have a specific answer for that yet, but I'm here to help with your fitness and nutrition basics."
