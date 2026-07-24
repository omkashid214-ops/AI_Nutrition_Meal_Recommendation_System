"""
Dashboard.py
------------
Main user-input form. Collects profile data, validates it, computes all
health metrics, and stores the results in st.session_state so other
pages (Prediction, Visualizations, Meal Planner, Reports) can reuse it.
"""

import streamlit as st
from config.config import (
    APP_TITLE, APP_ICON, STYLES_PATH, ACTIVITY_LEVELS, GOALS,
    MEDICAL_CONDITIONS, GENDERS,
)
from utils.helpers import load_css, init_session_state, format_cal, format_g, format_l, format_kg
from utils.validation import validate_all_inputs
from utils.calculations import calculate_all_metrics
from utils.recommendations import (
    recommend_meals, recommend_workout, foods_to_avoid, healthy_alternatives,
    lifestyle_suggestions, generate_weekly_meal_plan,
)

st.set_page_config(page_title=f"Dashboard | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)
init_session_state({"user_profile": None, "last_metrics": None})

st.title("📊 Your Health & Nutrition Dashboard")
st.write("Fill in your details below to generate a complete, personalized nutrition profile.")

# ---------------------------------------------------------------------------
# INPUT FORM
# ---------------------------------------------------------------------------
with st.form("profile_form"):
    st.subheader("👤 Personal Information")
    c1, c2, c3 = st.columns(3)
    with c1:
        age = st.number_input("Age", min_value=10, max_value=100, value=25, step=1)
        gender = st.selectbox("Gender", GENDERS)
    with c2:
        height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0, step=0.5)
        weight = st.number_input("Weight (kg)", min_value=30.0, max_value=300.0, value=65.0, step=0.5)
    with c3:
        activity_level = st.selectbox("Activity Level", list(ACTIVITY_LEVELS.keys()))
        goal = st.selectbox("Goal", GOALS)

    st.subheader("🍽️ Diet & Health Preferences")
    c4, c5, c6 = st.columns(3)
    with c4:
        vegetarian = st.radio("Vegetarian?", ["Yes", "No"], horizontal=True)
        medical_condition = st.selectbox("Medical Condition", MEDICAL_CONDITIONS)
    with c5:
        daily_meals = st.selectbox("Daily Meals", [2, 3, 4, 5, 6], index=1)
        favorite_foods = st.text_input("Favorite Foods (optional)", placeholder="e.g. paneer, chicken, oats")
    with c6:
        water_intake = st.number_input("Current Water Intake (L/day)", min_value=0.0, max_value=15.0,
                                        value=2.0, step=0.1)
        sleep_hours = st.number_input("Sleep Hours (avg/night)", min_value=0.0, max_value=16.0,
                                       value=7.0, step=0.5)

    exercise_days = st.slider("Exercise Days per Week", min_value=0, max_value=7, value=3)

    submitted = st.form_submit_button("🔎 Generate My Nutrition Profile", use_container_width=True)

# ---------------------------------------------------------------------------
# PROCESS SUBMISSION
# ---------------------------------------------------------------------------
if submitted:
    is_valid, errors = validate_all_inputs(age, height, weight, sleep_hours, water_intake, exercise_days)

    if not is_valid:
        for err in errors:
            st.error(f"⚠️ {err}")
    else:
        try:
            metrics = calculate_all_metrics(
                age=age, gender=gender, height_cm=height, weight_kg=weight,
                activity_level=activity_level, goal=goal, water_intake=water_intake,
                sleep_hours=sleep_hours, exercise_days=exercise_days,
                medical_condition=medical_condition,
            )
            meals = recommend_meals(vegetarian, favorite_foods)
            workout = recommend_workout(goal)
            weekly_plan = generate_weekly_meal_plan(vegetarian)

            st.session_state.user_profile = {
                "age": age, "gender": gender, "height": height, "weight": weight,
                "activity_level": activity_level, "goal": goal, "vegetarian": vegetarian,
                "medical_condition": medical_condition, "daily_meals": daily_meals,
                "favorite_foods": favorite_foods, "water_intake": water_intake,
                "sleep_hours": sleep_hours, "exercise_days": exercise_days,
            }
            st.session_state.last_metrics = metrics
            st.session_state.last_meals = meals
            st.session_state.last_workout = workout
            st.session_state.last_weekly_plan = weekly_plan

            st.success("✅ Your nutrition profile has been generated successfully!")
        except Exception as e:
            st.error(f"❌ Something went wrong while calculating your profile: {e}")

# ---------------------------------------------------------------------------
# DISPLAY RESULTS (persists across reruns thanks to session_state)
# ---------------------------------------------------------------------------
metrics = st.session_state.get("last_metrics")
meals = st.session_state.get("last_meals")
workout = st.session_state.get("last_workout")
profile = st.session_state.get("user_profile")

if metrics:
    st.divider()
    st.subheader("🩺 Your Health Metrics")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("BMI", f"{metrics['bmi']}", metrics["bmi_category"])
    m2.metric("Body Fat %", f"{metrics['body_fat']} %")
    m3.metric("BMR", format_cal(metrics["bmr"]))
    m4.metric("TDEE", format_cal(metrics["tdee"]))

    m5, m6, m7, m8 = st.columns(4)
    m5.metric("Target Calories", format_cal(metrics["daily_calories"]))
    m6.metric("Water Intake", format_l(metrics["recommended_water"]))
    m7.metric("Metabolic Age", f"{metrics['metabolic_age']} yrs")
    m8.metric("Health Score", f"{metrics['health_score']} / 100")

    st.markdown("#### 🥩 Macronutrient Targets")
    n1, n2, n3, n4 = st.columns(4)
    n1.metric("Protein", format_g(metrics["protein_g"]))
    n2.metric("Carbohydrates", format_g(metrics["carbs_g"]))
    n3.metric("Fat", format_g(metrics["fat_g"]))
    n4.metric("Fiber", format_g(metrics["fiber_g"]))

    st.markdown("#### ⚖️ Healthy Weight Range")
    st.progress(min(1.0, max(0.0, (profile["weight"] - metrics["ideal_weight_low"]) /
                              max(metrics["ideal_weight_high"] - metrics["ideal_weight_low"], 1))))
    st.caption(f"Ideal range: {format_kg(metrics['ideal_weight_low'])} – {format_kg(metrics['ideal_weight_high'])} "
               f"(you: {format_kg(profile['weight'])})")

    st.divider()
    st.subheader("🍽️ Today's Meal Recommendation")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"**Breakfast:** {meals['breakfast']}")
        st.markdown(f"**Lunch:** {meals['lunch']}")
    with c2:
        st.markdown(f"**Dinner:** {meals['dinner']}")
        st.markdown(f"**Snacks:** {', '.join(meals['snacks'])}")

    st.subheader("🏋️ Workout Recommendation")
    st.info(workout)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown("#### 🚫 Foods to Avoid")
        for item in foods_to_avoid(profile["medical_condition"]):
            st.write(f"- {item}")
    with c4:
        st.markdown("#### ✅ Healthy Alternatives")
        for item in healthy_alternatives():
            st.write(f"- {item}")

    st.markdown("#### 💡 Lifestyle Suggestions")
    for tip in lifestyle_suggestions(profile["sleep_hours"], profile["exercise_days"], profile["water_intake"]):
        st.write(f"- {tip}")

    st.success("Head to **Prediction**, **Visualizations**, **Meal Planner**, or **Reports** in the sidebar "
               "to explore your profile further.")
else:
    st.info("👆 Fill in the form above and click **Generate My Nutrition Profile** to see your results.")
