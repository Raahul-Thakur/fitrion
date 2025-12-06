# app.py

import streamlit as st

from core.user_profile import UserProfile
from core.router import route_query
from agents.nutritionist_agent import NutritionistAgent
from agents.meal_planner_agent import MealPlannerAgent
from agents.fitness_agent import FitnessAgent
from agents.chat_agent import ChatAgent
from tracker import progress_tracker
from tracker.charts import weight_trend_chart


def init_state():
    if "user_profile" not in st.session_state:
        st.session_state.user_profile = None
    if "nutrition_data" not in st.session_state:
        st.session_state.nutrition_data = None


def onboarding_page():
    st.header("👤 Onboarding — Your Profile")

    with st.form("onboarding_form"):
        col1, col2 = st.columns(2)
        with col1:
            age = st.number_input("Age", min_value=10, max_value=100, value=25)
            gender = st.selectbox("Gender", ["male", "female", "other"])
            height_cm = st.number_input("Height (cm)", min_value=120.0, max_value=230.0, value=175.0)
        with col2:
            weight_kg = st.number_input("Weight (kg)", min_value=35.0, max_value=200.0, value=70.0)
            activity_level = st.selectbox(
                "Activity level",
                ["sedentary", "light", "moderate", "active", "very_active"],
                index=2,
            )
            goal = st.selectbox(
                "Goal",
                ["fat_loss", "maintenance", "muscle_gain"],
                index=0,
            )

        diet_type = st.selectbox("Diet Type", ["veg", "non-veg", "vegan"], index=0)
        access_type = st.selectbox("Access Type", ["home", "gym"], index=1)

        submitted = st.form_submit_button("Save Profile ✅")

    if submitted:
        st.session_state.user_profile = UserProfile(
            age=age,
            gender=gender,
            height_cm=height_cm,
            weight_kg=weight_kg,
            activity_level=activity_level,
            goal=goal,
            diet_type=diet_type,
            access_type=access_type,
        )
        st.success("Profile saved! You can now view dashboard, meals, workouts, etc.")


def dashboard_page():
    st.header("📊 Dashboard — Calories & Macros")

    profile: UserProfile | None = st.session_state.user_profile
    if not profile:
        st.warning("Please complete onboarding first.")
        return

    nut_agent = NutritionistAgent()
    data = nut_agent.analyze(profile)
    st.session_state.nutrition_data = data

    col1, col2, col3 = st.columns(3)
    col1.metric("BMR", f"{data['BMR']} kcal")
    col2.metric("TDEE", f"{data['TDEE']} kcal")
    col3.metric("Goal Calories", f"{data['GoalCalories']} kcal")

    st.subheader("🍽 Macro Targets")
    col1, col2, col3 = st.columns(3)
    col1.metric("Protein", f"{data['Protein_g']} g")
    col2.metric("Carbs", f"{data['Carbs_g']} g")
    col3.metric("Fats", f"{data['Fats_g']} g")

    with st.expander("Explanation"):
        st.text(nut_agent.explain(profile))


def meal_plan_page():
    st.header("🥗 Meal Plan")

    profile: UserProfile | None = st.session_state.user_profile
    if not profile:
        st.warning("Please complete onboarding first.")
        return

    planner = MealPlannerAgent()
    if st.button("Generate Today's Plan"):
        plan = planner.generate_day_plan(profile)
        st.session_state.meal_plan = plan

    plan = st.session_state.get("meal_plan")
    if not plan:
        st.info("Click the button above to generate a meal plan.")
        return

    st.subheader(f"Daily Target: {plan['daily_target_calories']} kcal")
    for meal_type, info in plan["meals"].items():
        with st.container():
            st.markdown(f"**{meal_type.title()}** — {info['name']} ({info['calories']} kcal)")
            if info["items"]:
                st.caption(", ".join(info["items"]))


def workout_page():
    st.header("🏋️ Workout Routine")

    profile: UserProfile | None = st.session_state.user_profile
    if not profile:
        st.warning("Please complete onboarding first.")
        return

    fit_agent = FitnessAgent()
    if st.button("Generate Workout Program"):
        plan = fit_agent.generate_program(profile)
        st.session_state.workout_plan = plan

    plan = st.session_state.get("workout_plan")
    if not plan:
        st.info("Click the button to generate your workout program.")
        return

    for day, exercises in plan.items():
        st.subheader(day)
        for ex in exercises:
            st.markdown(f"- **{ex['name']}** — {ex['sets']} x {ex['reps']} ({ex['muscle_group']})")


def progress_page():
    st.header("📈 Progress Tracker")

    with st.form("progress_form"):
        weight_kg = st.number_input("Weight today (kg)", min_value=30.0, max_value=200.0, value=70.0)
        steps = st.number_input("Steps (optional)", min_value=0, max_value=50000, value=0)
        calories_eaten = st.number_input("Calories eaten today (optional)", min_value=0, max_value=8000, value=0)
        submitted = st.form_submit_button("Log Today")

    if submitted:
        progress_tracker.add_entry(
            entry_date=None,
            weight_kg=weight_kg,
            steps=steps or None,
            calories_eaten=calories_eaten or None,
        )
        st.success("Entry logged ✅")

    df = progress_tracker.get_entries()
    if df.empty:
        st.info("No progress logged yet.")
        return

    st.subheader("Weight over time")
    fig = weight_trend_chart(df)
    if fig:
        st.pyplot(fig)

    with st.expander("Raw log data"):
        st.dataframe(df)


def chat_page():
    st.header("💬 Chat with Fitrion")

    profile: UserProfile | None = st.session_state.user_profile
    query = st.text_input("Ask anything about your diet, workout, or progress:")
    if not query:
        st.info("Type a question above to start.")
        return

    if st.button("Ask"):
        route = route_query(query)
        if route == "nutrition":
            agent = NutritionistAgent()
            resp = agent.explain(profile) if profile else "Set your profile first."
        elif route == "meal":
            agent = MealPlannerAgent()
            if profile:
                plan = agent.generate_day_plan(profile)
                lines = [f"Daily Target: {plan['daily_target_calories']} kcal", ""]
                for meal_type, info in plan["meals"].items():
                    lines.append(f"{meal_type.title()}: {info['name']} ({info['calories']} kcal)")
                resp = "\n".join(lines)
            else:
                resp = "Please complete onboarding so I know your diet type and calories."
        elif route == "fitness":
            agent = FitnessAgent()
            if profile:
                plan = agent.generate_program(profile)
                lines = []
                for day, exercises in plan.items():
                    lines.append(f"{day}:")
                    for ex in exercises:
                        lines.append(f"- {ex['name']} — {ex['sets']} x {ex['reps']} ({ex['muscle_group']})")
                    lines.append("")
                resp = "\n".join(lines)
            else:
                resp = "Please complete onboarding so I can tailor the workouts."
        else:
            agent = ChatAgent()
            resp = agent.reply(query, profile)

        st.markdown("**Fitrion:**")
        st.write(resp)


def main():
    st.set_page_config(page_title="Fitrion", page_icon="💪", layout="wide")
    init_state()

    st.sidebar.title("Fitrion")
    page = st.sidebar.radio(
        "Navigation",
        ["Onboarding", "Dashboard", "Meal Plan", "Workouts", "Progress", "Chat"],
    )

    if page == "Onboarding":
        onboarding_page()
    elif page == "Dashboard":
        dashboard_page()
    elif page == "Meal Plan":
        meal_plan_page()
    elif page == "Workouts":
        workout_page()
    elif page == "Progress":
        progress_page()
    elif page == "Chat":
        chat_page()


if __name__ == "__main__":
    main()
