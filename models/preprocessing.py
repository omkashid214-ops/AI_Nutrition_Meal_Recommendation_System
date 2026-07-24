"""
preprocessing.py
-----------------
Feature engineering / preprocessing shared by both training and
inference so the exact same transformation is applied in both places.
"""

import pandas as pd
from config.config import ACTIVITY_LEVELS, GOALS, MEDICAL_CONDITIONS

GENDER_MAP = {"Male": 1, "Female": 0}
ACTIVITY_MAP = {name: idx for idx, name in enumerate(ACTIVITY_LEVELS.keys())}
GOAL_MAP = {name: idx for idx, name in enumerate(GOALS)}
CONDITION_MAP = {name: idx for idx, name in enumerate(MEDICAL_CONDITIONS)}

FEATURE_COLUMNS = [
    "age", "gender_enc", "height", "weight", "bmi", "body_fat",
    "activity_enc", "goal_enc", "sleep_hours", "exercise_days", "condition_enc",
]


def encode_features(df: pd.DataFrame) -> pd.DataFrame:
    """Encode categorical columns into numeric features for ML models."""
    out = df.copy()
    out["gender_enc"] = out["gender"].map(GENDER_MAP).fillna(0)
    out["activity_enc"] = out["activity_level"].map(ACTIVITY_MAP).fillna(0)
    out["goal_enc"] = out["goal"].map(GOAL_MAP).fillna(0)
    out["condition_enc"] = out["medical_condition"].map(CONDITION_MAP).fillna(0)
    return out


def build_feature_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Return the final numeric feature matrix used for model training/inference."""
    encoded = encode_features(df)
    return encoded[FEATURE_COLUMNS]


def build_single_input(age, gender, height, weight, bmi, body_fat,
                        activity_level, goal, sleep_hours, exercise_days,
                        medical_condition) -> pd.DataFrame:
    """Build a single-row feature DataFrame from raw user inputs for prediction."""
    row = pd.DataFrame([{
        "age": age,
        "gender": gender,
        "height": height,
        "weight": weight,
        "bmi": bmi,
        "body_fat": body_fat,
        "activity_level": activity_level,
        "goal": goal,
        "sleep_hours": sleep_hours,
        "exercise_days": exercise_days,
        "medical_condition": medical_condition,
    }])
    return build_feature_matrix(row)
