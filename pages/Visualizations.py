"""
Visualizations.py
-----------------
Interactive Plotly visualizations of the user's own health profile:
macro split, radar chart, and energy expenditure comparison.
"""

import streamlit as st
from config.config import APP_TITLE, APP_ICON, STYLES_PATH
from utils.helpers import load_css
from utils.charts import macro_pie_chart, health_radar_chart, calorie_bar_chart

st.set_page_config(page_title=f"Visualizations | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)

st.title("📈 Your Health Visualizations")

profile = st.session_state.get("user_profile")
metrics = st.session_state.get("last_metrics")

if not profile or not metrics:
    st.warning("⚠️ Please fill in your profile on the **Dashboard** page first.")
    st.stop()

col1, col2 = st.columns(2)
with col1:
    fig_pie = macro_pie_chart(metrics["protein_g"], metrics["carbs_g"], metrics["fat_g"])
    st.plotly_chart(fig_pie, use_container_width=True)

with col2:
    fig_bar = calorie_bar_chart(metrics["bmr"], metrics["tdee"], metrics["daily_calories"])
    st.plotly_chart(fig_bar, use_container_width=True)

st.markdown("### 🕸️ Overall Health Radar")
radar_metrics = {
    "bmi": metrics["bmi"],
    "body_fat": metrics["body_fat"],
    "water_l": profile["water_intake"],
    "sleep_hours": profile["sleep_hours"],
    "exercise_days": profile["exercise_days"],
    "health_score": metrics["health_score"],
}
fig_radar = health_radar_chart(radar_metrics)
st.plotly_chart(fig_radar, use_container_width=True)

st.caption("The radar chart normalizes each dimension to a 0-100 scale so you can quickly spot "
           "which areas of your lifestyle need the most attention.")
