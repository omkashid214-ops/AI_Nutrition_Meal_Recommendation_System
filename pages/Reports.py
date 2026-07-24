"""
Reports.py
----------
Lets the user download a complete PDF health & nutrition report
(generated with ReportLab), plus a CSV export of their raw metrics.
"""

import streamlit as st
import pandas as pd
from datetime import datetime

from config.config import APP_TITLE, APP_ICON, STYLES_PATH
from utils.helpers import load_css, dataframe_to_csv_bytes
from utils.report_generator import generate_pdf_report
from utils.recommendations import foods_to_avoid, healthy_alternatives, lifestyle_suggestions

st.set_page_config(page_title=f"Reports | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)

st.title("📄 Download Your Report")

profile = st.session_state.get("user_profile")
metrics = st.session_state.get("last_metrics")
meals = st.session_state.get("last_meals")
workout = st.session_state.get("last_workout")
weekly_plan = st.session_state.get("last_weekly_plan")

if not profile or not metrics:
    st.warning("⚠️ Please fill in your profile on the **Dashboard** page first.")
    st.stop()

st.write("Generate a professional, downloadable summary of your personalized nutrition profile.")

avoid_list = foods_to_avoid(profile["medical_condition"])
alt_list = healthy_alternatives()
tips = lifestyle_suggestions(profile["sleep_hours"], profile["exercise_days"], profile["water_intake"])

c1, c2 = st.columns(2)

with c1:
    st.markdown("#### 📑 PDF Report")
    st.write("Includes your personal details, full health metrics, meal plan, workout, and lifestyle tips.")
    try:
        pdf_bytes = generate_pdf_report(
            user_info=profile, metrics=metrics, meals=meals, workout=workout,
            avoid_list=avoid_list, alternatives=alt_list, tips=tips, weekly_plan=weekly_plan,
        )
        filename = f"nutrition_report_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf"
        st.download_button(
            "⬇️ Download PDF Report", data=pdf_bytes, file_name=filename,
            mime="application/pdf", use_container_width=True,
        )
    except Exception as e:
        st.error(f"❌ Could not generate PDF report: {e}")

with c2:
    st.markdown("#### 📊 CSV Export")
    st.write("Export your raw calculated metrics as a CSV file for your own records or further analysis.")
    try:
        export_data = {**profile, **metrics}
        df_export = pd.DataFrame([export_data])
        csv_bytes = dataframe_to_csv_bytes(df_export)
        st.download_button(
            "⬇️ Download CSV", data=csv_bytes,
            file_name=f"nutrition_metrics_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            mime="text/csv", use_container_width=True,
        )
    except Exception as e:
        st.error(f"❌ Could not generate CSV export: {e}")

st.divider()
st.markdown("#### 👀 Report Preview")
st.json({**profile, **metrics})
