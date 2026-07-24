"""
helpers.py
----------
Miscellaneous helper functions: CSS loading, session-state helpers,
CSV export, and small formatting utilities.
"""

import os
import streamlit as st
import pandas as pd
from datetime import datetime


def load_css(css_path: str) -> None:
    """Inject a local CSS file into the Streamlit app, failing gracefully."""
    try:
        if os.path.exists(css_path):
            with open(css_path, "r", encoding="utf-8") as f:
                st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except Exception:
        # Never let a missing/broken CSS file crash the app.
        pass


def init_session_state(defaults: dict) -> None:
    """Ensure each key in `defaults` exists in st.session_state."""
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Convert a DataFrame to downloadable CSV bytes."""
    return df.to_csv(index=False).encode("utf-8")


def timestamp() -> str:
    """Human-readable current timestamp."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def safe_get(d: dict, key, default=None):
    """Dictionary get that never raises."""
    try:
        return d.get(key, default)
    except Exception:
        return default


def metric_delta_color(value: float, ideal_low: float, ideal_high: float) -> str:
    """Return 'normal', 'inverse', or 'off' delta color hint based on ideal range."""
    if ideal_low <= value <= ideal_high:
        return "normal"
    return "inverse"


def format_kg(value: float) -> str:
    return f"{value:.1f} kg"


def format_cal(value: float) -> str:
    return f"{value:.0f} kcal"


def format_g(value: float) -> str:
    return f"{value:.1f} g"


def format_l(value: float) -> str:
    return f"{value:.2f} L"
