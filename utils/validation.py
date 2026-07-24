"""
validation.py
-------------
Input validation helpers used to keep the app crash-free.
Every function returns (is_valid: bool, message: str).
"""


def validate_age(age) -> tuple:
    try:
        age = int(age)
    except (ValueError, TypeError):
        return False, "Age must be a whole number."
    if age < 10 or age > 100:
        return False, "Age must be between 10 and 100."
    return True, ""


def validate_height(height) -> tuple:
    try:
        height = float(height)
    except (ValueError, TypeError):
        return False, "Height must be a number."
    if height < 100 or height > 250:
        return False, "Height must be between 100 cm and 250 cm."
    return True, ""


def validate_weight(weight) -> tuple:
    try:
        weight = float(weight)
    except (ValueError, TypeError):
        return False, "Weight must be a number."
    if weight < 30 or weight > 300:
        return False, "Weight must be between 30 kg and 300 kg."
    return True, ""


def validate_sleep_hours(hours) -> tuple:
    try:
        hours = float(hours)
    except (ValueError, TypeError):
        return False, "Sleep hours must be a number."
    if hours < 0 or hours > 16:
        return False, "Sleep hours must be between 0 and 16."
    return True, ""


def validate_water_intake(liters) -> tuple:
    try:
        liters = float(liters)
    except (ValueError, TypeError):
        return False, "Water intake must be a number."
    if liters < 0 or liters > 15:
        return False, "Water intake must be between 0 and 15 liters."
    return True, ""


def validate_exercise_days(days) -> tuple:
    try:
        days = int(days)
    except (ValueError, TypeError):
        return False, "Exercise days must be a whole number."
    if days < 0 or days > 7:
        return False, "Exercise days must be between 0 and 7."
    return True, ""


def validate_all_inputs(age, height, weight, sleep_hours, water_intake, exercise_days) -> tuple:
    """Run all validators; returns (is_valid, list_of_error_messages)."""
    checks = [
        validate_age(age),
        validate_height(height),
        validate_weight(weight),
        validate_sleep_hours(sleep_hours),
        validate_water_intake(water_intake),
        validate_exercise_days(exercise_days),
    ]
    errors = [msg for valid, msg in checks if not valid]
    return len(errors) == 0, errors
