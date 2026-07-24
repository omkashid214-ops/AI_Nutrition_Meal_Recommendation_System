"""
report_generator.py
--------------------
Generates a downloadable PDF health & nutrition report using ReportLab.
Returns raw PDF bytes so Streamlit can offer it via st.download_button.
"""

import io
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem
)


def _styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="TitleGreen", fontSize=20, leading=24,
                               textColor=colors.HexColor("#2E8B57"), spaceAfter=10))
    styles.add(ParagraphStyle(name="SectionHeader", fontSize=13, leading=16,
                               textColor=colors.HexColor("#1F4E3D"), spaceBefore=14, spaceAfter=6))
    return styles


def generate_pdf_report(user_info: dict, metrics: dict, meals: dict, workout: str,
                         avoid_list: list, alternatives: list, tips: list,
                         weekly_plan: dict = None) -> bytes:
    """
    Build a complete PDF report and return it as bytes.

    Parameters mirror the data produced elsewhere in the app so this
    function can be called directly from the Streamlit pages.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                             topMargin=1.5 * cm, bottomMargin=1.5 * cm,
                             leftMargin=1.8 * cm, rightMargin=1.8 * cm)
    styles = _styles()
    story = []

    # Title
    story.append(Paragraph("🥗 AI Nutrition & Meal Recommendation Report", styles["TitleGreen"]))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}", styles["Normal"]))
    story.append(Spacer(1, 12))

    # Personal Details
    story.append(Paragraph("Personal Details", styles["SectionHeader"]))
    personal_table_data = [
        ["Age", str(user_info.get("age", "-"))],
        ["Gender", str(user_info.get("gender", "-"))],
        ["Height", f"{user_info.get('height', '-')} cm"],
        ["Weight", f"{user_info.get('weight', '-')} kg"],
        ["Goal", str(user_info.get("goal", "-"))],
        ["Activity Level", str(user_info.get("activity_level", "-"))],
        ["Medical Condition", str(user_info.get("medical_condition", "-"))],
    ]
    story.append(_make_table(personal_table_data))
    story.append(Spacer(1, 10))

    # Health Metrics
    story.append(Paragraph("Health Metrics", styles["SectionHeader"]))
    metrics_table_data = [
        ["BMI", f"{metrics.get('bmi', '-')} ({metrics.get('bmi_category', '-')})"],
        ["Body Fat %", f"{metrics.get('body_fat', '-')} %"],
        ["BMR", f"{metrics.get('bmr', '-')} kcal/day"],
        ["TDEE", f"{metrics.get('tdee', '-')} kcal/day"],
        ["Target Daily Calories", f"{metrics.get('daily_calories', '-')} kcal/day"],
        ["Protein", f"{metrics.get('protein_g', '-')} g"],
        ["Carbohydrates", f"{metrics.get('carbs_g', '-')} g"],
        ["Fat", f"{metrics.get('fat_g', '-')} g"],
        ["Fiber", f"{metrics.get('fiber_g', '-')} g"],
        ["Water Intake", f"{metrics.get('recommended_water', '-')} L"],
        ["Healthy Weight Range", f"{metrics.get('ideal_weight_low', '-')} - {metrics.get('ideal_weight_high', '-')} kg"],
        ["Metabolic Age", f"{metrics.get('metabolic_age', '-')} years"],
        ["Health Score", f"{metrics.get('health_score', '-')} / 100"],
    ]
    story.append(_make_table(metrics_table_data))
    story.append(Spacer(1, 10))

    # Meal Plan
    story.append(Paragraph("Today's Meal Recommendation", styles["SectionHeader"]))
    meal_items = [
        ListItem(Paragraph(f"<b>Breakfast:</b> {meals.get('breakfast', '-')}", styles["Normal"])),
        ListItem(Paragraph(f"<b>Lunch:</b> {meals.get('lunch', '-')}", styles["Normal"])),
        ListItem(Paragraph(f"<b>Dinner:</b> {meals.get('dinner', '-')}", styles["Normal"])),
        ListItem(Paragraph(f"<b>Snacks:</b> {', '.join(meals.get('snacks', []))}", styles["Normal"])),
    ]
    story.append(ListFlowable(meal_items, bulletType="bullet"))
    story.append(Spacer(1, 10))

    # Workout
    story.append(Paragraph("Workout Recommendation", styles["SectionHeader"]))
    story.append(Paragraph(workout, styles["Normal"]))
    story.append(Spacer(1, 10))

    # Foods to avoid / alternatives
    story.append(Paragraph("Foods to Avoid", styles["SectionHeader"]))
    story.append(ListFlowable([ListItem(Paragraph(item, styles["Normal"])) for item in avoid_list],
                               bulletType="bullet"))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Healthy Alternatives", styles["SectionHeader"]))
    story.append(ListFlowable([ListItem(Paragraph(item, styles["Normal"])) for item in alternatives],
                               bulletType="bullet"))
    story.append(Spacer(1, 8))

    # Lifestyle tips
    story.append(Paragraph("Lifestyle Suggestions", styles["SectionHeader"]))
    story.append(ListFlowable([ListItem(Paragraph(item, styles["Normal"])) for item in tips],
                               bulletType="bullet"))

    # Weekly plan (optional, compact table)
    if weekly_plan:
        story.append(Spacer(1, 10))
        story.append(Paragraph("Weekly Meal Plan Overview", styles["SectionHeader"]))
        header = ["Day", "Breakfast", "Lunch", "Dinner"]
        rows = [header]
        for day, meal in weekly_plan.items():
            rows.append([day, meal.get("breakfast", "-"), meal.get("lunch", "-"), meal.get("dinner", "-")])
        story.append(_make_table(rows, header_row=True))

    story.append(Spacer(1, 16))
    story.append(Paragraph(
        "Disclaimer: This report is generated by an automated rule-based/ML system for "
        "educational purposes and does not replace professional medical or dietary advice.",
        styles["Italic"]
    ))

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes


def _make_table(data, header_row: bool = False) -> Table:
    """Build a styled ReportLab table from a list of rows."""
    table = Table(data, hAlign="LEFT", colWidths=None)
    style = [
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if header_row:
        style.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E8B57")))
        style.append(("TEXTCOLOR", (0, 0), (-1, 0), colors.white))
        style.append(("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"))
    else:
        style.append(("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F0F7F3")))
        style.append(("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"))
    table.setStyle(TableStyle(style))
    return table
