"""
calculations.py
----------------
Core health & nutrition calculation engine.

All formulas used here are well-established, publicly documented
equations (Mifflin-St Jeor, Deurenberg body fat estimate, etc.) and are
implemented as small, reusable, pure functions so they can be unit
tested and reused across the Streamlit pages.
"""

from __future__ import annotations
import math
from config.config import ACTIVITY_LEVELS


# ---------------------------------------------------------------------------
# BASIC METRICS
# ---------------------------------------------------------------------------
def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """Calculate Body Mass Index (BMI)."""
    if height_cm <= 0:
        raise ValueError("Height must be greater than zero.")
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)


def bmi_category(bmi: float) -> str:
    """Classify BMI into a standard WHO category."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def calculate_body_fat(bmi: float, age: int, gender: str) -> float:
    """
    Estimate body fat percentage using the Deurenberg formula:
    BF% = (1.20 * BMI) + (0.23 * Age) - (10.8 * sex) - 5.4
    sex = 1 for male, 0 for female
    """
    sex = 1 if gender == "Male" else 0
    body_fat = (1.20 * bmi) + (0.23 * age) - (10.8 * sex) - 5.4
    return round(max(body_fat, 2.0), 2)


def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> float:
    """
    Calculate Basal Metabolic Rate using the Mifflin-St Jeor equation.
    Male:   BMR = 10*weight + 6.25*height - 5*age + 5
    Female: BMR = 10*weight + 6.25*height - 5*age - 161
    """
    bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age
    bmr += 5 if gender == "Male" else -161
    return round(bmr, 2)


def calculate_tdee(bmr: float, activity_level: str) -> float:
    """Calculate Total Daily Energy Expenditure from BMR and activity factor."""
    factor = ACTIVITY_LEVELS.get(activity_level, 1.2)
    return round(bmr * factor, 2)


def calculate_daily_calories(tdee: float, goal: str) -> float:
    """Adjust TDEE based on the user's goal."""
    if goal == "Weight Loss":
        calories = tdee - 500
    elif goal == "Weight Gain":
        calories = tdee + 500
    elif goal == "Body Recomposition":
        calories = tdee - 200
    else:  # Maintain Weight
        calories = tdee
    return round(max(calories, 1200), 2)


def calculate_water_intake(weight_kg: float, exercise_days: int) -> float:
    """
    Estimate daily water intake (liters) - baseline 33ml/kg
    plus an allowance for exercise days.
    """
    base_liters = (weight_kg * 33) / 1000
    exercise_bonus = 0.35 * exercise_days
    return round(base_liters + exercise_bonus, 2)


def calculate_macros(daily_calories: float, goal: str, weight_kg: float) -> dict:
    """
    Calculate macronutrient split (protein, carbs, fat, fiber) in grams.
    Protein target is anchored to bodyweight; remaining calories split
    between carbs and fat according to the user's goal.
    """
    if goal == "Weight Gain":
        protein_per_kg = 1.6
    elif goal in ("Weight Loss", "Body Recomposition"):
        protein_per_kg = 2.0
    else:
        protein_per_kg = 1.8

    protein_g = protein_per_kg * weight_kg
    protein_cal = protein_g * 4

    if goal == "Weight Loss":
        fat_pct = 0.30
    elif goal == "Weight Gain":
        fat_pct = 0.25
    else:
        fat_pct = 0.28

    fat_cal = daily_calories * fat_pct
    fat_g = fat_cal / 9

    carbs_cal = max(daily_calories - protein_cal - fat_cal, 0)
    carbs_g = carbs_cal / 4

    fiber_g = (daily_calories / 1000) * 14  # 14g fiber per 1000 kcal (standard guideline)

    return {
        "protein_g": round(protein_g, 1),
        "carbs_g": round(carbs_g, 1),
        "fat_g": round(fat_g, 1),
        "fiber_g": round(fiber_g, 1),
    }


def calculate_ideal_weight_range(height_cm: float) -> tuple:
    """Return the healthy weight range (kg) for a given height using BMI 18.5-24.9."""
    height_m = height_cm / 100
    low = round(18.5 * (height_m ** 2), 1)
    high = round(24.9 * (height_m ** 2), 1)
    return low, high


def estimate_metabolic_age(bmr: float, age: int, gender: str, weight_kg: float, height_cm: float) -> int:
    """
    Rough metabolic-age estimate: compares a person's BMR against the
    average BMR of their chronological age group and nudges the
    metabolic age up/down accordingly. This is an approximation for
    educational purposes, not a medical diagnostic.
    """
    reference_bmr = calculate_bmr(weight_kg, height_cm, age, gender)
    diff_ratio = (reference_bmr - bmr) / max(bmr, 1)
    metabolic_age = age + (diff_ratio * 20)
    metabolic_age = max(int(round(metabolic_age)), 10)
    return metabolic_age


def calculate_health_score(bmi: float, body_fat: float, water_l: float, weight_kg: float,
                            sleep_hours: float, exercise_days: int, medical_condition: str) -> int:
    """
    Composite health score (0-100) combining BMI, body fat, hydration,
    sleep, exercise frequency, and medical condition penalty.
    """
    score = 100.0

    # BMI penalty (ideal 18.5-24.9)
    if bmi < 18.5:
        score -= (18.5 - bmi) * 3
    elif bmi > 24.9:
        score -= (bmi - 24.9) * 2.5

    # Body fat penalty (very rough healthy ranges)
    if body_fat > 30:
        score -= (body_fat - 30) * 1.5
    elif body_fat < 8:
        score -= (8 - body_fat) * 1.5

    # Hydration
    ideal_water = (weight_kg * 33) / 1000
    if water_l < ideal_water * 0.6:
        score -= 10
    elif water_l < ideal_water * 0.85:
        score -= 4

    # Sleep
    if sleep_hours < 6:
        score -= 12
    elif sleep_hours < 7:
        score -= 5
    elif sleep_hours > 9:
        score -= 3

    # Exercise
    if exercise_days == 0:
        score -= 15
    elif exercise_days <= 2:
        score -= 6
    elif exercise_days >= 6:
        score -= 2  # over-training caution

    # Medical condition penalty
    if medical_condition != "None":
        score -= 5

    score = max(0, min(100, score))
    return int(round(score))


def calculate_all_metrics(age: int, gender: str, height_cm: float, weight_kg: float,
                           activity_level: str, goal: str, water_intake: float,
                           sleep_hours: float, exercise_days: int, medical_condition: str) -> dict:
    """Convenience wrapper that runs the full calculation pipeline at once."""
    bmi = calculate_bmi(weight_kg, height_cm)
    category = bmi_category(bmi)
    body_fat = calculate_body_fat(bmi, age, gender)
    bmr = calculate_bmr(weight_kg, height_cm, age, gender)
    tdee = calculate_tdee(bmr, activity_level)
    daily_calories = calculate_daily_calories(tdee, goal)
    recommended_water = calculate_water_intake(weight_kg, exercise_days)
    macros = calculate_macros(daily_calories, goal, weight_kg)
    ideal_weight_low, ideal_weight_high = calculate_ideal_weight_range(height_cm)
    metabolic_age = estimate_metabolic_age(bmr, age, gender, weight_kg, height_cm)
    health_score = calculate_health_score(
        bmi, body_fat, water_intake, weight_kg, sleep_hours, exercise_days, medical_condition
    )

    return {
        "bmi": bmi,
        "bmi_category": category,
        "body_fat": body_fat,
        "bmr": bmr,
        "tdee": tdee,
        "daily_calories": daily_calories,
        "recommended_water": recommended_water,
        "protein_g": macros["protein_g"],
        "carbs_g": macros["carbs_g"],
        "fat_g": macros["fat_g"],
        "fiber_g": macros["fiber_g"],
        "ideal_weight_low": ideal_weight_low,
        "ideal_weight_high": ideal_weight_high,
        "metabolic_age": metabolic_age,
        "health_score": health_score,
    }
