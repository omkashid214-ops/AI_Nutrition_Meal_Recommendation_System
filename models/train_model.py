"""
train_model.py
---------------
Trains regression models to predict:
  1. Daily calorie needs ("calories")
  2. Health score ("health_score")

Compares Linear Regression, Random Forest, Gradient Boosting, and
Decision Tree; picks the best model (lowest RMSE) for each target;
saves the winning models + metadata with Joblib.
"""

import os
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from config.config import (
    CALORIE_MODEL_PATH, HEALTH_MODEL_PATH, MODEL_META_PATH, RANDOM_STATE, MODEL_DIR
)
from models.preprocessing import build_feature_matrix, FEATURE_COLUMNS
from utils.dataset_generator import load_or_generate_dataset


def _candidate_models() -> dict:
    return {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=150, random_state=RANDOM_STATE, n_jobs=-1),
        "Gradient Boosting": GradientBoostingRegressor(random_state=RANDOM_STATE),
        "Decision Tree": DecisionTreeRegressor(random_state=RANDOM_STATE, max_depth=8),
    }


def _evaluate(model, X_test, y_test) -> dict:
    preds = model.predict(X_test)
    return {
        "mae": mean_absolute_error(y_test, preds),
        "rmse": np.sqrt(mean_squared_error(y_test, preds)),
        "r2": r2_score(y_test, preds),
        "y_test": y_test.reset_index(drop=True),
        "y_pred": pd.Series(preds),
    }


def train_target(df: pd.DataFrame, target_col: str) -> dict:
    """Train all candidate models for a target column and return the best one."""
    X = build_feature_matrix(df)
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE
    )

    results = {}
    for name, model in _candidate_models().items():
        model.fit(X_train, y_train)
        metrics = _evaluate(model, X_test, y_test)
        results[name] = {"model": model, **metrics}

    best_name = min(results, key=lambda k: results[k]["rmse"])
    best = results[best_name]

    # Feature importance if the model supports it, else None
    importances = None
    if hasattr(best["model"], "feature_importances_"):
        importances = dict(zip(FEATURE_COLUMNS, best["model"].feature_importances_))
    elif hasattr(best["model"], "coef_"):
        importances = dict(zip(FEATURE_COLUMNS, np.abs(best["model"].coef_)))

    return {
        "best_model_name": best_name,
        "best_model": best["model"],
        "mae": best["mae"],
        "rmse": best["rmse"],
        "r2": best["r2"],
        "y_test": best["y_test"],
        "y_pred": best["y_pred"],
        "importances": importances,
        "all_results": {
            name: {"mae": r["mae"], "rmse": r["rmse"], "r2": r["r2"]} for name, r in results.items()
        },
    }


def train_all_models(save: bool = True) -> dict:
    """Train both calorie and health-score models and persist them."""
    df = load_or_generate_dataset()

    calorie_result = train_target(df, "calories")
    health_result = train_target(df, "health_score")

    if save:
        os.makedirs(MODEL_DIR, exist_ok=True)
        joblib.dump(calorie_result["best_model"], CALORIE_MODEL_PATH)
        joblib.dump(health_result["best_model"], HEALTH_MODEL_PATH)

        meta = {
            "calorie_model_name": calorie_result["best_model_name"],
            "calorie_metrics": {
                "mae": calorie_result["mae"], "rmse": calorie_result["rmse"], "r2": calorie_result["r2"]
            },
            "calorie_all_results": calorie_result["all_results"],
            "calorie_importances": calorie_result["importances"],
            "health_model_name": health_result["best_model_name"],
            "health_metrics": {
                "mae": health_result["mae"], "rmse": health_result["rmse"], "r2": health_result["r2"]
            },
            "health_all_results": health_result["all_results"],
            "health_importances": health_result["importances"],
            "feature_columns": FEATURE_COLUMNS,
        }
        joblib.dump(meta, MODEL_META_PATH)

    return {"calorie_result": calorie_result, "health_result": health_result}


if __name__ == "__main__":
    output = train_all_models()
    print("Calorie model:", output["calorie_result"]["best_model_name"],
          "RMSE:", round(output["calorie_result"]["rmse"], 2))
    print("Health model:", output["health_result"]["best_model_name"],
          "RMSE:", round(output["health_result"]["rmse"], 2))
