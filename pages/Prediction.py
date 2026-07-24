"""
Prediction.py
-------------
Machine Learning page: trains/loads regression models (Linear, Random
Forest, Gradient Boosting, Decision Tree) for calorie needs and health
score prediction, shows model comparison metrics, feature importance,
and predicts for the current user's profile.
"""

import streamlit as st
from config.config import APP_TITLE, APP_ICON, STYLES_PATH
from utils.helpers import load_css
from utils.charts import feature_importance_chart, prediction_scatter
from models.predictor import predict_calories_and_health
from models.train_model import train_all_models

st.set_page_config(page_title=f"Prediction | {APP_TITLE}", page_icon=APP_ICON, layout="wide")
load_css(STYLES_PATH)

st.title("🔮 ML-Powered Predictions")
st.write("This page trains and compares multiple regression models, then uses the best-performing "
         "one to predict your daily calorie needs and health score.")

profile = st.session_state.get("user_profile")
metrics = st.session_state.get("last_metrics")

if not profile or not metrics:
    st.warning("⚠️ Please fill in your profile on the **Dashboard** page first.")
    st.stop()

with st.spinner("Training / loading machine learning models... this may take a moment on first run."):
    try:
        training_output = train_all_models(save=True)
    except Exception as e:
        st.error(f"❌ Model training failed: {e}")
        st.stop()

# ---------------------------------------------------------------------------
# MODEL COMPARISON
# ---------------------------------------------------------------------------
st.subheader("📈 Model Comparison")

tab1, tab2 = st.tabs(["🔥 Calorie Prediction Model", "❤️ Health Score Prediction Model"])

for tab, result, title in zip(
    (tab1, tab2),
    (training_output["calorie_result"], training_output["health_result"]),
    ("Calories", "Health Score"),
):
    with tab:
        st.markdown(f"**Best Model Selected:** `{result['best_model_name']}`")
        c1, c2, c3 = st.columns(3)
        c1.metric("MAE", f"{result['mae']:.2f}")
        c2.metric("RMSE", f"{result['rmse']:.2f}")
        c3.metric("R² Score", f"{result['r2']:.3f}")

        st.markdown("##### Comparison across all candidate models")
        st.dataframe(
            {
                name: {"MAE": round(m["mae"], 2), "RMSE": round(m["rmse"], 2), "R²": round(m["r2"], 3)}
                for name, m in result["all_results"].items()
            },
            use_container_width=True,
        )

        cchart1, cchart2 = st.columns(2)
        with cchart1:
            fig_scatter = prediction_scatter(result["y_test"], result["y_pred"], title=f"Actual vs Predicted ({title})")
            st.plotly_chart(fig_scatter, use_container_width=True)
        with cchart2:
            if result["importances"]:
                fig_importance = feature_importance_chart(
                    list(result["importances"].keys()), list(result["importances"].values()),
                    title=f"Feature Importance ({title})"
                )
                st.plotly_chart(fig_importance, use_container_width=True)
            else:
                st.info("Feature importance is not available for this model type.")

st.divider()

# ---------------------------------------------------------------------------
# PREDICTION FOR CURRENT USER
# ---------------------------------------------------------------------------
st.subheader("🙋 Your Personalized Prediction")

try:
    prediction = predict_calories_and_health(
        age=profile["age"], gender=profile["gender"], height=profile["height"],
        weight=profile["weight"], bmi=metrics["bmi"], body_fat=metrics["body_fat"],
        activity_level=profile["activity_level"], goal=profile["goal"],
        sleep_hours=profile["sleep_hours"], exercise_days=profile["exercise_days"],
        medical_condition=profile["medical_condition"],
    )

    p1, p2 = st.columns(2)
    p1.metric("🔮 Predicted Daily Calories", f"{prediction['predicted_calories']:.0f} kcal",
              help=f"Model used: {prediction['calorie_model_name']}")
    p2.metric("🔮 Predicted Health Score", f"{prediction['predicted_health_score']:.1f} / 100",
              help=f"Model used: {prediction['health_model_name']}")

    st.caption("Note: these ML predictions are learned from a synthetic dataset modeled on standard "
               "nutrition formulas and are meant to complement — not replace — the rule-based metrics "
               "on the Dashboard page.")
except Exception as e:
    st.error(f"❌ Prediction failed: {e}")
