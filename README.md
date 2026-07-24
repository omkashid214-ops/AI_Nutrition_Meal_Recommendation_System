# 🥗 AI Nutrition & Meal Recommendation System

A complete, production-ready Streamlit application that calculates personalized
health metrics (BMI, BMR, TDEE, macros, body fat %, health score, and more) and
recommends meals, workouts, and lifestyle changes — powered by rule-based
nutrition science **and** machine learning regression models.

![Python](https://img.shields.io/badge/python-3.11-blue)
![Streamlit](https://img.shields.io/badge/streamlit-1.37-red)
![License](https://img.shields.io/badge/license-MIT-green)

---

## ✨ Features

- 📊 **Health Dashboard** — BMI, BMI category, body fat %, BMR, TDEE, daily
  calories, macro targets (protein/carbs/fat/fiber), water intake, healthy
  weight range, metabolic age, and a composite Health Score (0-100).
- 🤖 **Machine Learning Predictions** — Compares Linear Regression, Random
  Forest, Gradient Boosting, and Decision Tree regressors; automatically
  selects the best model (by RMSE) to predict calorie needs and health score.
  Displays MAE, RMSE, R², prediction scatter plots, and feature importance.
- 🍽️ **Meal & Workout Recommendations** — Breakfast, lunch, dinner, snacks,
  workout type, foods to avoid, healthy alternatives, and a full 7-day
  weekly meal plan.
- 📈 **Interactive Visualizations** — Plotly pie charts, radar charts, bar
  charts, histograms, scatter plots, correlation heatmaps, and box plots.
- 📄 **Downloadable Reports** — Professional PDF report (ReportLab) and CSV
  export of your personalized metrics.
- 🗂️ **Dataset Explorer** — Explore the underlying 15,000-row synthetic
  training dataset used for the ML models.
- 🎨 **Professional UI** — Custom CSS theme, light/dark toggle, responsive
  layout, animated metric cards, sidebar navigation, and robust error
  handling (no crashes on invalid input).

---

## 📁 Folder Structure

```
Nutrition-Recommendation-System/
│
├── app.py                     # Main entry point / Home page
├── requirements.txt
├── runtime.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── assets/
│   ├── logo.png
│   ├── banner.png
│   └── styles.css
│
├── config/
│   └── config.py
│
├── data/
│   └── nutrition_dataset.csv   # auto-generated on first run
│
├── models/
│   ├── train_model.py
│   ├── predictor.py
│   ├── preprocessing.py
│   └── *.pkl                   # auto-generated trained models
│
├── pages/
│   ├── Home.py
│   ├── Dashboard.py
│   ├── Prediction.py
│   ├── Visualizations.py
│   ├── Meal Planner.py
│   ├── Reports.py
│   ├── Dataset Explorer.py
│   └── About.py
│
├── utils/
│   ├── calculations.py
│   ├── charts.py
│   ├── helpers.py
│   ├── recommendations.py
│   ├── report_generator.py
│   ├── validation.py
│   └── dataset_generator.py
│
└── notebooks/                  # (empty, reserved for exploratory analysis)
```

---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/Nutrition-Recommendation-System.git
   cd Nutrition-Recommendation-System
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.
On first run, the synthetic dataset (`data/nutrition_dataset.csv`) and the
trained ML models (`models/*.pkl`) are generated automatically — no manual
setup required.

---

## 🌐 Deployment to Streamlit Cloud

1. Push this repository to GitHub (see Git commands below).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in.
3. Click **"New app"**, select your repository, branch, and set the main
   file path to `app.py`.
4. Click **Deploy**. Streamlit Cloud will install `requirements.txt`
   automatically and use the Python version pinned in `runtime.txt`.

---

## 🔧 Git Commands

```bash
git init
git add .
git commit -m "Initial commit: AI Nutrition & Meal Recommendation System"
git branch -M main
git remote add origin https://github.com/<your-username>/Nutrition-Recommendation-System.git
git push -u origin main
```

---

## 🖼️ Screenshots

> _Add your own screenshots here after running the app locally, e.g.:_
>
> `assets/screenshot-dashboard.png`
> `assets/screenshot-prediction.png`
> `assets/screenshot-reports.png`

---

## 🚀 Future Improvements

- Add user authentication and persistent profile history.
- Support barcode/food-image based calorie logging.
- Add multilingual support for meal recommendations.
- Integrate wearable device data (steps, heart rate) for richer health scores.
- Add more granular regional/cultural meal databases.

---

## ⚠️ Disclaimer

This project is for **educational and portfolio purposes only**. It is not a
substitute for professional medical, dietary, or fitness advice.

---

## 📜 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.
