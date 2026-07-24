"""
config.py
----------
Central configuration file for the AI Nutrition & Meal Recommendation System.
Holds constants, paths, and lookup tables used across the application.
"""

import os

# ---------------------------------------------------------------------------
# PATH CONFIGURATION
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

DATASET_PATH = os.path.join(DATA_DIR, "nutrition_dataset.csv")
CALORIE_MODEL_PATH = os.path.join(MODEL_DIR, "calorie_model.pkl")
HEALTH_MODEL_PATH = os.path.join(MODEL_DIR, "health_model.pkl")
MODEL_META_PATH = os.path.join(MODEL_DIR, "model_meta.pkl")

LOGO_PATH = os.path.join(ASSETS_DIR, "logo.png")
BANNER_PATH = os.path.join(ASSETS_DIR, "banner.png")
STYLES_PATH = os.path.join(ASSETS_DIR, "styles.css")

# ---------------------------------------------------------------------------
# APP METADATA
# ---------------------------------------------------------------------------
APP_TITLE = "AI Nutrition & Meal Recommendation System"
APP_ICON = "🥗"
APP_VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# LOOKUP TABLES
# ---------------------------------------------------------------------------
ACTIVITY_LEVELS = {
    "Sedentary (little or no exercise)": 1.2,
    "Lightly active (1-3 days/week)": 1.375,
    "Moderately active (3-5 days/week)": 1.55,
    "Very active (6-7 days/week)": 1.725,
    "Extremely active (athlete / physical job)": 1.9,
}

GOALS = ["Weight Loss", "Weight Gain", "Maintain Weight", "Body Recomposition"]

MEDICAL_CONDITIONS = [
    "None",
    "Diabetes",
    "Hypertension",
    "High Cholesterol",
    "Food Allergy",
]

GENDERS = ["Male", "Female"]

DAILY_MEALS_OPTIONS = [2, 3, 4, 5, 6]

RANDOM_STATE = 42
DATASET_ROWS = 15000
