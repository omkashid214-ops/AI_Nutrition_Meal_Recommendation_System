"""
Dataset Explorer.py
--------------------
Lets the user explore the synthetic nutrition dataset used to train the
ML models: summary stats, histograms, scatter plots, correlation
heatmap, and box plots.
"""

import streamlit as st
from config.config import APP_TITLE, APP_ICON, STYLES_PATH
from utils.helpers import load_css, dataframe_to_csv_bytes
from utils.dataset_generator import load_or_generate_dataset
from utils.charts import dataset_histogram, dataset_scatter, correlation_heatmap, box_plot

st.set_page_config(page_title=f"Dataset Explorer | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)

st.title("🗂️ Dataset Explorer")
st.write("Explore the synthetic 15,000-row nutrition dataset used to train the machine learning models.")

with st.spinner("Loading dataset..."):
    try:
        df = load_or_generate_dataset()
    except Exception as e:
        st.error(f"❌ Could not load dataset: {e}")
        st.stop()

st.success(f"Dataset loaded: {df.shape[0]:,} rows × {df.shape[1]} columns")

st.markdown("#### 🔍 Preview")
st.dataframe(df.head(20), use_container_width=True)

st.markdown("#### 📊 Summary Statistics")
st.dataframe(df.describe(), use_container_width=True)

numeric_cols = ["age", "height", "weight", "bmi", "body_fat", "sleep_hours",
                 "exercise_days", "water_intake", "calories", "protein", "carbs",
                 "fat", "fiber", "health_score"]

st.divider()
st.markdown("#### 📈 Distribution Explorer")
col_select = st.selectbox("Choose a column to visualize", numeric_cols, index=numeric_cols.index("calories"))
st.plotly_chart(dataset_histogram(df, col_select), use_container_width=True)

st.markdown("#### 🔗 Scatter Plot")
c1, c2 = st.columns(2)
with c1:
    x_col = st.selectbox("X-axis", numeric_cols, index=numeric_cols.index("bmi"))
with c2:
    y_col = st.selectbox("Y-axis", numeric_cols, index=numeric_cols.index("calories"))
st.plotly_chart(dataset_scatter(df, x_col, y_col, color="gender"), use_container_width=True)

st.markdown("#### 🧊 Correlation Heatmap")
st.plotly_chart(correlation_heatmap(df, numeric_cols), use_container_width=True)

st.markdown("#### 📦 Box Plot by Goal")
box_col = st.selectbox("Metric for box plot", numeric_cols, index=numeric_cols.index("health_score"))
st.plotly_chart(box_plot(df, "goal", box_col), use_container_width=True)

st.divider()
st.download_button(
    "⬇️ Download Full Dataset (CSV)",
    data=dataframe_to_csv_bytes(df),
    file_name="nutrition_dataset.csv",
    mime="text/csv",
)
