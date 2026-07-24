"""
dataset_generator.py
---------------------
Generates a realistic SYNTHETIC nutrition dataset (15,000 rows) used to
train the calorie-need and health-score regression models. The data is
generated from the same formulas used in calculations.py, plus random
noise, so relationships are realistic without needing any external API
or real personal data.
"""

import os
import numpy as np
import pandas as pd

from config.config import DATASET_PATH, DATASET_ROWS, RANDOM_STATE, ACTIVITY_LEVELS, GOALS
from utils.calculations import (
    calculate_bmi, calculate_body_fat, calculate_bmr, calculate_tdee,
    calculate_daily_calories, calculate_water_intake, calculate_macros,
    calculate_health_score,
)


def generate_dataset(n_rows: int = DATASET_ROWS, save: bool = True) -> pd.DataFrame:
    """Generate the synthetic nutrition dataset and optionally save to CSV."""
    rng = np.random.default_rng(RANDOM_STATE)

    genders = rng.choice(["Male", "Female"], size=n_rows)
    ages = rng.integers(16, 70, size=n_rows)
    heights = np.where(
        genders == "Male",
        rng.normal(172, 7, size=n_rows),
        rng.normal(160, 6, size=n_rows),
    ).clip(140, 210)
    weights = np.where(
        genders == "Male",
        rng.normal(75, 14, size=n_rows),
        rng.normal(62, 12, size=n_rows),
    ).clip(40, 160)

    activity_levels = rng.choice(list(ACTIVITY_LEVELS.keys()), size=n_rows)
    goals = rng.choice(GOALS, size=n_rows)
    sleep_hours = rng.normal(7, 1.3, size=n_rows).clip(3, 11)
    exercise_days = rng.integers(0, 8, size=n_rows)
    medical_conditions = rng.choice(
        ["None", "Diabetes", "Hypertension", "High Cholesterol", "Food Allergy"],
        size=n_rows, p=[0.55, 0.15, 0.15, 0.1, 0.05]
    )

    rows = []
    for i in range(n_rows):
        age = int(ages[i])
        gender = genders[i]
        height = float(heights[i])
        weight = float(weights[i])
        activity = activity_levels[i]
        goal = goals[i]

        bmi = calculate_bmi(weight, height)
        body_fat = calculate_body_fat(bmi, age, gender)
        bmr = calculate_bmr(weight, height, age, gender)
        tdee = calculate_tdee(bmr, activity)
        # add small noise to calories/health score to simulate real-world variance
        daily_calories = calculate_daily_calories(tdee, goal) + rng.normal(0, 40)
        water = calculate_water_intake(weight, int(exercise_days[i]))
        macros = calculate_macros(daily_calories, goal, weight)
        health_score = calculate_health_score(
            bmi, body_fat, water, weight, float(sleep_hours[i]),
            int(exercise_days[i]), medical_conditions[i]
        ) + rng.normal(0, 2)
        health_score = float(np.clip(health_score, 0, 100))

        rows.append({
            "age": age,
            "gender": gender,
            "height": round(height, 1),
            "weight": round(weight, 1),
            "bmi": bmi,
            "body_fat": body_fat,
            "activity_level": activity,
            "goal": goal,
            "sleep_hours": round(float(sleep_hours[i]), 1),
            "exercise_days": int(exercise_days[i]),
            "medical_condition": medical_conditions[i],
            "water_intake": water,
            "calories": round(daily_calories, 1),
            "protein": macros["protein_g"],
            "carbs": macros["carbs_g"],
            "fat": macros["fat_g"],
            "fiber": macros["fiber_g"],
            "health_score": round(health_score, 1),
        })

    df = pd.DataFrame(rows)

    if save:
        os.makedirs(os.path.dirname(DATASET_PATH), exist_ok=True)
        df.to_csv(DATASET_PATH, index=False)

    return df


def load_or_generate_dataset() -> pd.DataFrame:
    """Load the dataset from disk, generating it first if it doesn't exist."""
    if os.path.exists(DATASET_PATH):
        try:
            return pd.read_csv(DATASET_PATH)
        except Exception:
            pass
    return generate_dataset()


if __name__ == "__main__":
    data = generate_dataset()
    print(f"Generated dataset with shape: {data.shape}")
