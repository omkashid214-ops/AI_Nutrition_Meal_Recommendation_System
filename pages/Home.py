"""
Home.py
-------
Secondary Home page (mirrors app.py's landing content) so the app also
works when Streamlit lists pages/Home.py directly in navigation.
"""

import streamlit as st
import os
from config.config import APP_TITLE, APP_ICON, STYLES_PATH, BANNER_PATH
from utils.helpers import load_css

st.set_page_config(page_title=f"Home | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)

if os.path.exists(BANNER_PATH):
    st.image(BANNER_PATH, use_container_width=True)

st.markdown(f"""
<div class="banner-container">
    <h1>{APP_ICON} Welcome to {APP_TITLE}</h1>
    <p>Your one-stop AI dashboard for calories, macros, meal plans, and healthy living.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
### What can you do here?
- **📊 Dashboard** — Enter your profile and get instant health metrics.
- **🔮 Prediction** — See ML-predicted calorie needs & health score with model comparison.
- **📈 Visualizations** — Explore interactive charts of your health profile.
- **🍽️ Meal Planner** — Get daily & weekly personalized meal plans.
- **📄 Reports** — Download a complete PDF health & nutrition report.
- **🗂️ Dataset Explorer** — Explore the underlying synthetic training dataset.

Use the sidebar to navigate between pages. Your profile, once entered on the Dashboard, is
reused automatically across the rest of the app.
""")

st.success("Go to the **Dashboard** page from the sidebar to begin! 👉")
