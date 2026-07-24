"""
recommendations.py
-------------------
Rule-based recommendation engine for meals, workouts, foods to avoid,
healthy alternatives, and a 7-day meal plan. Pure Python + dictionaries
so it works fully offline with no external APIs.
"""

import random
from config.config import RANDOM_STATE

random.seed(RANDOM_STATE)

# ---------------------------------------------------------------------------
# MEAL POOLS
# ---------------------------------------------------------------------------
BREAKFAST_VEG = [
    "Oats porridge with banana and chia seeds",
    "Vegetable poha with peanuts",
    "Greek yogurt with mixed berries and granola",
    "Moong dal chilla with mint chutney",
    "Whole-grain toast with avocado and tomato",
    "Vegetable upma with sambar",
    "Smoothie bowl with oats, banana, and almond milk",
]
BREAKFAST_NONVEG = [
    "Boiled eggs with whole-grain toast",
    "Egg white omelette with spinach and mushrooms",
    "Grilled chicken sandwich with whole wheat bread",
    "Scrambled eggs with sauteed vegetables",
    "Turkey and cheese wrap",
]

LUNCH_VEG = [
    "Brown rice with rajma (kidney bean curry) and salad",
    "Quinoa salad with chickpeas, cucumber, and feta",
    "Whole wheat roti with paneer bhurji and vegetables",
    "Lentil soup with mixed vegetable stir-fry",
    "Vegetable pulao with curd (yogurt)",
    "Chana masala with brown rice and salad",
]
LUNCH_NONVEG = [
    "Grilled chicken breast with brown rice and steamed veggies",
    "Fish curry with brown rice and salad",
    "Turkey chili with whole-grain bread",
    "Chicken and vegetable stir-fry with quinoa",
    "Grilled fish with sweet potato and greens",
]

DINNER_VEG = [
    "Vegetable soup with grilled paneer",
    "Stir-fried tofu with mixed vegetables",
    "Khichdi (lentil-rice) with cucumber raita",
    "Grilled vegetable and hummus wrap",
    "Palak (spinach) dal with one roti",
]
DINNER_NONVEG = [
    "Grilled chicken with roasted vegetables",
    "Baked fish with steamed broccoli",
    "Egg curry with one roti and salad",
    "Lean turkey stir-fry with vegetables",
]

SNACKS = [
    "A handful of mixed nuts and seeds",
    "Fresh fruit (apple, orange, or berries)",
    "Greek yogurt with honey",
    "Roasted chickpeas",
    "Vegetable sticks with hummus",
    "Protein shake or smoothie",
    "Buttermilk (chaas) with roasted cumin",
]

WORKOUTS = {
    "Weight Loss": [
        "30-45 min brisk walking or jogging + 15 min bodyweight circuit",
        "HIIT cardio session (20-25 min) 3-4x/week",
        "Cycling or swimming for 30 min + core strengthening",
    ],
    "Weight Gain": [
        "Progressive strength training (compound lifts) 4-5x/week",
        "Hypertrophy-focused resistance training with adequate rest",
        "Strength training + light cardio for cardiovascular health",
    ],
    "Maintain Weight": [
        "Balanced mix of strength training (2-3x/week) and cardio (2x/week)",
        "Yoga or Pilates for flexibility + moderate cardio",
        "Full-body strength training twice a week + walking daily",
    ],
    "Body Recomposition": [
        "Strength training 4x/week with a slight calorie deficit",
        "Combination of resistance training and moderate cardio",
        "Circuit training focusing on compound movements",
    ],
}

FOODS_TO_AVOID_GENERAL = [
    "Sugary beverages and sodas",
    "Deep-fried and processed snacks",
    "Refined white bread and pastries",
    "Excess added sugar and sweets",
    "Highly processed packaged foods",
]

CONDITION_AVOID = {
    "Diabetes": ["White rice and refined carbs", "Sugary desserts", "Fruit juices with added sugar"],
    "Hypertension": ["High-sodium processed foods", "Pickles and salted snacks", "Canned soups"],
    "High Cholesterol": ["Fried foods", "Full-fat dairy and red meat", "Trans-fat-containing baked goods"],
    "Food Allergy": ["Known allergen foods (check labels carefully)"],
    "None": [],
}

HEALTHY_ALTERNATIVES = [
    "Swap white rice for brown rice or quinoa",
    "Choose baked or grilled over fried",
    "Use herbs and spices instead of excess salt",
    "Replace sugary drinks with infused water or green tea",
    "Snack on nuts and fruits instead of chips",
]

LIFESTYLE_TIPS = [
    "Aim for 7-9 hours of quality sleep each night.",
    "Stay consistent with hydration throughout the day, not just at meals.",
    "Include at least 30 minutes of movement most days of the week.",
    "Practice mindful eating - avoid distractions like screens during meals.",
    "Track your progress weekly rather than obsessing over daily fluctuations.",
    "Prioritize whole, minimally processed foods most of the time.",
    "Manage stress with breathing exercises, meditation, or a hobby you enjoy.",
]


def _pick(pool: list, n: int = 1) -> list:
    """Randomly sample n items (without repeats) from a pool."""
    n = min(n, len(pool))
    return random.sample(pool, n)


def recommend_meals(vegetarian: str, favorite_foods: str = "") -> dict:
    """Return one breakfast/lunch/dinner/snack suggestion."""
    is_veg = vegetarian == "Yes"
    breakfast_pool = BREAKFAST_VEG if is_veg else BREAKFAST_VEG + BREAKFAST_NONVEG
    lunch_pool = LUNCH_VEG if is_veg else LUNCH_VEG + LUNCH_NONVEG
    dinner_pool = DINNER_VEG if is_veg else DINNER_VEG + DINNER_NONVEG

    return {
        "breakfast": _pick(breakfast_pool, 1)[0],
        "lunch": _pick(lunch_pool, 1)[0],
        "dinner": _pick(dinner_pool, 1)[0],
        "snacks": _pick(SNACKS, 2),
    }


def recommend_workout(goal: str) -> str:
    """Return a workout recommendation string for the given goal."""
    return random.choice(WORKOUTS.get(goal, WORKOUTS["Maintain Weight"]))


def foods_to_avoid(medical_condition: str) -> list:
    """Combine general and condition-specific foods to avoid."""
    condition_list = CONDITION_AVOID.get(medical_condition, [])
    return FOODS_TO_AVOID_GENERAL + condition_list


def healthy_alternatives() -> list:
    """Return a static list of healthy swap suggestions."""
    return HEALTHY_ALTERNATIVES


def lifestyle_suggestions(sleep_hours: float, exercise_days: int, water_l: float) -> list:
    """Return personalized + general lifestyle tips based on user data."""
    tips = []
    if sleep_hours < 7:
        tips.append("Your sleep is below the recommended 7-9 hours - try to improve sleep hygiene.")
    if exercise_days < 3:
        tips.append("Consider increasing your weekly exercise frequency to at least 3-4 days.")
    if water_l < 2:
        tips.append("Your water intake seems low - aim to increase it gradually throughout the day.")
    tips.extend(_pick(LIFESTYLE_TIPS, 3))
    return tips


def generate_weekly_meal_plan(vegetarian: str) -> dict:
    """Generate a 7-day meal plan (breakfast/lunch/dinner/snack per day)."""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    plan = {}
    for day in days:
        meals = recommend_meals(vegetarian)
        plan[day] = meals
    return plan
