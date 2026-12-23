# Diabetes Prediction and Healthcare Support System

A machine learning web app that estimates a person's diabetes risk (Low, Moderate or High) from 8 health values, explains the main contributing factors, saves assessment history, and creates a downloadable PDF report.

> **Disclaimer:** This is a student project for preliminary risk screening. It is not a medical diagnosis. Only a healthcare professional can diagnose diabetes. Only dummy patient data is used.

## Features
- Patient registration
- Diabetes risk prediction with percentage and Low / Moderate / High level
- Health insights (factors that contributed to the result)
- Downloadable PDF report
- Previous assessment history (SQLite)

## Dataset
Pima Indians Diabetes Database (Kaggle, by UCI Machine Learning): 768 rows, 8 health features and an Outcome column. It covers women aged 21 and above from one population.

## Tech stack
Python, Pandas, NumPy, Scikit-learn, XGBoost, LightGBM, MLflow, Streamlit, SQLite, ReportLab, Pytest, GitHub Actions

## Team
| Member | Role |
|---|---|
| Member 1 Kavana A | Team Leader + ML Model Training |
| Member 2 Inchara | Data Preprocessing + EDA |
| Member 3 Yashawini | Prediction Module |
| Member 4 Lahari G P  | Application Development |
| Member 5 Brund H N| Testing + CI/CD + Release |

## Setup
```bash
git clone <repo-url>
cd diabetes-prediction-system
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Mac/Linux
pip install -r requirements.txt
```

## Run
```bash
python src/train.py           # trains the models and saves models/model.pkl
streamlit run app/app.py      # starts the web app
pytest tests/ -v              # runs the tests
```

## Project status
Work in progress.
