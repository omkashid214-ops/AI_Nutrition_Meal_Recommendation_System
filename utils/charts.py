"""
charts.py
---------
Reusable Plotly chart builders for the Streamlit app.
No Matplotlib is used anywhere in this project.
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def macro_pie_chart(protein_g: float, carbs_g: float, fat_g: float) -> go.Figure:
    """Pie chart showing macronutrient calorie split."""
    labels = ["Protein", "Carbohydrates", "Fat"]
    calories = [protein_g * 4, carbs_g * 4, fat_g * 9]
    fig = px.pie(
        names=labels,
        values=calories,
        title="Macronutrient Calorie Split",
        color_discrete_sequence=px.colors.qualitative.Set2,
        hole=0.45,
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(margin=dict(t=60, b=20, l=20, r=20))
    return fig


def health_radar_chart(metrics: dict) -> go.Figure:
    """Radar chart summarizing normalized health metrics (0-100 scale)."""
    categories = ["BMI Score", "Body Fat Score", "Hydration", "Sleep", "Exercise", "Health Score"]

    def bmi_score(bmi):
        if 18.5 <= bmi <= 24.9:
            return 100
        return max(0, 100 - abs(bmi - 21.7) * 5)

    values = [
        bmi_score(metrics.get("bmi", 22)),
        max(0, 100 - abs(metrics.get("body_fat", 20) - 20) * 2),
        min(100, (metrics.get("water_l", 2) / 3) * 100),
        min(100, (metrics.get("sleep_hours", 7) / 8) * 100),
        min(100, (metrics.get("exercise_days", 3) / 5) * 100),
        metrics.get("health_score", 70),
    ]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=values, theta=categories, fill="toself", name="Your Profile"))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=False,
        title="Health Profile Radar",
        margin=dict(t=60, b=20, l=20, r=20),
    )
    return fig


def calorie_bar_chart(bmr: float, tdee: float, daily_calories: float) -> go.Figure:
    """Bar chart comparing BMR, TDEE, and target daily calories."""
    df = pd.DataFrame({
        "Metric": ["BMR", "TDEE", "Target Calories"],
        "Calories": [bmr, tdee, daily_calories],
    })
    fig = px.bar(df, x="Metric", y="Calories", color="Metric", text="Calories",
                 color_discrete_sequence=px.colors.qualitative.Pastel,
                 title="Energy Expenditure Overview")
    fig.update_traces(texttemplate="%{text:.0f}", textposition="outside")
    fig.update_layout(showlegend=False, margin=dict(t=60, b=20, l=20, r=20))
    return fig


def dataset_histogram(df: pd.DataFrame, column: str) -> go.Figure:
    """Histogram for a numeric column of the dataset."""
    fig = px.histogram(df, x=column, nbins=40, title=f"Distribution of {column}",
                        color_discrete_sequence=["#2E8B57"])
    fig.update_layout(margin=dict(t=60, b=20, l=20, r=20))
    return fig


def dataset_scatter(df: pd.DataFrame, x: str, y: str, color: str = None) -> go.Figure:
    """Scatter plot between two numeric dataset columns."""
    fig = px.scatter(df, x=x, y=y, color=color, opacity=0.6,
                      title=f"{y} vs {x}", color_discrete_sequence=px.colors.qualitative.Set2)
    fig.update_layout(margin=dict(t=60, b=20, l=20, r=20))
    return fig


def correlation_heatmap(df: pd.DataFrame, numeric_cols: list) -> go.Figure:
    """Correlation heatmap for the given numeric columns."""
    corr = df[numeric_cols].corr()
    fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r",
                     title="Correlation Heatmap", aspect="auto")
    fig.update_layout(margin=dict(t=60, b=20, l=20, r=20))
    return fig


def box_plot(df: pd.DataFrame, x: str, y: str) -> go.Figure:
    """Box plot of y grouped by categorical x."""
    fig = px.box(df, x=x, y=y, color=x, title=f"{y} by {x}",
                 color_discrete_sequence=px.colors.qualitative.Set3)
    fig.update_layout(showlegend=False, margin=dict(t=60, b=20, l=20, r=20))
    return fig


def line_chart_weekly(labels: list, values: list, title: str = "Weekly Trend") -> go.Figure:
    """Simple line chart, e.g. for weekly calorie/progress trend."""
    fig = px.line(x=labels, y=values, markers=True, title=title,
                  color_discrete_sequence=["#3366CC"])
    fig.update_layout(xaxis_title="", yaxis_title="", margin=dict(t=60, b=20, l=20, r=20))
    return fig


def feature_importance_chart(feature_names: list, importances: list, title: str = "Feature Importance") -> go.Figure:
    """Horizontal bar chart of ML model feature importances."""
    df = pd.DataFrame({"Feature": feature_names, "Importance": importances}).sort_values(
        "Importance", ascending=True
    )
    fig = px.bar(df, x="Importance", y="Feature", orientation="h", title=title,
                 color="Importance", color_continuous_scale="Viridis")
    fig.update_layout(margin=dict(t=60, b=20, l=20, r=20))
    return fig


def prediction_scatter(y_true, y_pred, title: str = "Actual vs Predicted") -> go.Figure:
    """Scatter plot of actual vs predicted values with a reference diagonal line."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=y_true, y=y_pred, mode="markers",
                              marker=dict(color="#2E8B57", opacity=0.5), name="Predictions"))
    min_val, max_val = min(y_true), max(y_true)
    fig.add_trace(go.Scatter(x=[min_val, max_val], y=[min_val, max_val],
                              mode="lines", line=dict(color="red", dash="dash"), name="Ideal"))
    fig.update_layout(title=title, xaxis_title="Actual", yaxis_title="Predicted",
                       margin=dict(t=60, b=20, l=20, r=20))
    return fig
