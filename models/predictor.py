"""
predictor.py
------------
Loads trained models (training them first if they don't exist yet)
and exposes simple predict functions for use inside the Streamlit app.
"""

import os
import joblib

from config.config import CALORIE_MODEL_PATH, HEALTH_MODEL_PATH, MODEL_META_PATH
from models.preprocessing import build_single_input
from models.train_model import train_all_models


def _ensure_models_exist():
    """Train models on first run if the .pkl files are missing."""
    if not (os.path.exists(CALORIE_MODEL_PATH) and os.path.exists(HEALTH_MODEL_PATH)
            and os.path.exists(MODEL_META_PATH)):
        train_all_models(save=True)


def load_models():
    """Load (or train + load) the calorie and health-score models plus metadata."""
    _ensure_models_exist()
    calorie_model = joblib.load(CALORIE_MODEL_PATH)
    health_model = joblib.load(HEALTH_MODEL_PATH)
    meta = joblib.load(MODEL_META_PATH)
    return calorie_model, health_model, meta


def predict_calories_and_health(age, gender, height, weight, bmi, body_fat,
                                 activity_level, goal, sleep_hours, exercise_days,
                                 medical_condition) -> dict:
    """Run both models on a single user's inputs and return predictions."""
    calorie_model, health_model, meta = load_models()
    X = build_single_input(
        age, gender, height, weight, bmi, body_fat,
        activity_level, goal, sleep_hours, exercise_days, medical_condition
    )
    predicted_calories = float(calorie_model.predict(X)[0])
    predicted_health_score = float(health_model.predict(X)[0])
    predicted_health_score = max(0.0, min(100.0, predicted_health_score))

    return {
        "predicted_calories": round(predicted_calories, 1),
        "predicted_health_score": round(predicted_health_score, 1),
        "calorie_model_name": meta.get("calorie_model_name", "Unknown"),
        "health_model_name": meta.get("health_model_name", "Unknown"),
    }
