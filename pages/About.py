"""
About.py
--------
Static informational page describing the project, methodology, and
disclaimers.
"""

import streamlit as st
from config.config import APP_TITLE, APP_ICON, APP_VERSION, STYLES_PATH
from utils.helpers import load_css

st.set_page_config(page_title=f"About | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)

st.title(f"ℹ️ About {APP_TITLE}")

st.markdown(f"""
**Version:** {APP_VERSION}

### 🎯 Project Overview
The **AI Nutrition & Meal Recommendation System** is a complete, self-contained Streamlit
application that combines evidence-based nutrition formulas with machine learning to give
users a personalized health and meal plan — entirely offline, with no external APIs or
databases required.

### 🧮 Methodology
- **BMI** — Standard weight/height² formula.
- **Body Fat %** — Deurenberg formula (BMI, age, gender based).
- **BMR** — Mifflin-St Jeor equation.
- **TDEE** — BMR × activity multiplier.
- **Macros** — Goal-adjusted protein/carb/fat/fiber split.
- **Health Score** — Composite rule-based score (0-100) from BMI, body fat, hydration,
  sleep, exercise frequency, and medical conditions.
- **ML Predictions** — Linear Regression, Random Forest, Gradient Boosting, and Decision Tree
  models are trained on a 15,000-row synthetic dataset; the best performer (lowest RMSE) is
  automatically selected for calorie and health-score prediction.

### ⚠️ Disclaimer
This application is built for **educational and portfolio purposes**. It does not replace
professional medical, dietary, or fitness advice. Please consult a certified nutritionist,
dietitian, or physician before making significant changes to your diet or exercise routine.

### 🛠️ Built With
Streamlit · Pandas · NumPy · Scikit-Learn · Plotly · ReportLab · Pillow · Joblib
""")

st.info("Made with ❤️ as a demonstration of a full-stack, production-style data science project.")
