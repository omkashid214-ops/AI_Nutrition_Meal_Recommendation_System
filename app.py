"""
app.py
------
Main entry point for the AI Nutrition & Meal Recommendation System.
Sets up global page config, sidebar navigation, theme, and routes to
the Home page content. Additional pages live in the /pages folder and
are auto-discovered by Streamlit's multipage app feature.
"""

import streamlit as st
from config.config import APP_TITLE, APP_ICON, LOGO_PATH, STYLES_PATH, BANNER_PATH
from utils.helpers import load_css, init_session_state
import os

# ---------------------------------------------------------------------------
# PAGE CONFIGURATION (must be the first Streamlit call)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# GLOBAL STYLE + SESSION STATE
# ---------------------------------------------------------------------------
load_css(STYLES_PATH)

init_session_state({
    "theme": "Light",
    "user_profile": None,
    "last_metrics": None,
    "last_meals": None,
    "last_workout": None,
    "last_weekly_plan": None,
})

# ---------------------------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------------------------
with st.sidebar:
    if os.path.exists(LOGO_PATH):
        st.image(LOGO_PATH, width=90)
    st.title(APP_TITLE)
    st.caption("Your personal AI-powered nutrition & wellness coach")
    st.divider()

    st.markdown("### 🧭 Navigation")
    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/Dashboard.py", label="Dashboard", icon="📊")
    st.page_link("pages/Prediction.py", label="Prediction", icon="🔮")
    st.page_link("pages/Visualizations.py", label="Visualizations", icon="📈")
    st.page_link("pages/Meal Planner.py", label="Meal Planner", icon="🍽️")
    st.page_link("pages/Reports.py", label="Reports", icon="📄")
    st.page_link("pages/Dataset Explorer.py", label="Dataset Explorer", icon="🗂️")
    st.page_link("pages/About.py", label="About", icon="ℹ️")

    st.divider()
    theme_choice = st.radio("🎨 Theme", ["Light", "Dark"], index=0 if st.session_state.theme == "Light" else 1,
                             horizontal=True)
    st.session_state.theme = theme_choice
    st.caption("v1.0.0 · Built with Streamlit")

# ---------------------------------------------------------------------------
# DARK THEME OVERRIDE (simple CSS injection)
# ---------------------------------------------------------------------------
if st.session_state.theme == "Dark":
    st.markdown("""
        <style>
        .stApp { background-color: #121815; color: #EAEAEA; }
        h1, h2, h3, h4, p, span, label { color: #EAEAEA !important; }
        div[data-testid="stMetric"] { background-color: #1c2420; border-color: #2b352f; }
        .info-card { background-color: #1c2420; border-color: #2b352f; }
        </style>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# HOME PAGE CONTENT
# ---------------------------------------------------------------------------
if os.path.exists(BANNER_PATH):
    st.image(BANNER_PATH, use_container_width=True)

st.markdown(f"""
<div class="banner-container">
    <h1>{APP_ICON} AI Nutrition & Meal Recommendation System</h1>
    <p>Personalized calorie, macro, and meal recommendations powered by data science & machine learning.</p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="info-card">
    <h4>📊 Smart Health Metrics</h4>
    <p>Instantly calculate BMI, BMR, TDEE, body fat %, macros, and a composite Health Score from your profile.</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="info-card">
    <h4>🤖 ML-Powered Predictions</h4>
    <p>Trained regression models (Linear, Random Forest, Gradient Boosting, Decision Tree) predict calorie needs and health score, automatically selecting the best performer.</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="info-card">
    <h4>🍽️ Personalized Meal Plans</h4>
    <p>Get breakfast, lunch, dinner, snack, and full weekly meal plans tailored to your goals and dietary preferences.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("### 🚀 Get Started")
st.write(
    "Head to the **Dashboard** page from the sidebar to enter your details and generate your "
    "personalized nutrition profile, or explore **Prediction**, **Visualizations**, **Meal Planner**, "
    "**Reports**, and **Dataset Explorer** for deeper insights."
)

st.info("💡 Tip: Fill in your profile once on the Dashboard page — it will be reused across all other pages.")

st.markdown("""
<div class="app-footer">
    Made with ❤️ using Streamlit, Scikit-Learn & Plotly · AI Nutrition & Meal Recommendation System v1.0.0
</div>
""", unsafe_allow_html=True)
