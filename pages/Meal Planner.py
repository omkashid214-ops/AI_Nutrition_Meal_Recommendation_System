"""
Meal Planner.py
----------------
Displays the daily meal recommendation plus a full 7-day meal plan,
with an option to regenerate a fresh plan on demand.
"""

import streamlit as st
from config.config import APP_TITLE, APP_ICON, STYLES_PATH
from utils.helpers import load_css
from utils.recommendations import generate_weekly_meal_plan, recommend_workout

st.set_page_config(page_title=f"Meal Planner | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)

st.title("🍽️ Weekly Meal Planner")

profile = st.session_state.get("user_profile")
meals = st.session_state.get("last_meals")
weekly_plan = st.session_state.get("last_weekly_plan")

if not profile:
    st.warning("⚠️ Please fill in your profile on the **Dashboard** page first.")
    st.stop()

st.subheader("📅 Today's Recommendation")
if meals:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"**🍳 Breakfast:** {meals['breakfast']}")
        st.markdown(f"**🍛 Lunch:** {meals['lunch']}")
    with c2:
        st.markdown(f"**🍲 Dinner:** {meals['dinner']}")
        st.markdown(f"**🥜 Snacks:** {', '.join(meals['snacks'])}")

st.divider()

col_a, col_b = st.columns([3, 1])
with col_a:
    st.subheader("🗓️ Your 7-Day Meal Plan")
with col_b:
    if st.button("🔄 Regenerate Plan", use_container_width=True):
        st.session_state.last_weekly_plan = generate_weekly_meal_plan(profile["vegetarian"])
        weekly_plan = st.session_state.last_weekly_plan
        st.success("New weekly plan generated!")

if weekly_plan:
    for day, day_meals in weekly_plan.items():
        with st.expander(f"📌 {day}"):
            st.markdown(f"**Breakfast:** {day_meals['breakfast']}")
            st.markdown(f"**Lunch:** {day_meals['lunch']}")
            st.markdown(f"**Dinner:** {day_meals['dinner']}")
            st.markdown(f"**Snacks:** {', '.join(day_meals['snacks'])}")
else:
    st.info("Generate your profile on the Dashboard page to see a weekly plan here.")

st.divider()
st.subheader("🏋️ Workout Recommendation")
st.info(recommend_workout(profile["goal"]))
