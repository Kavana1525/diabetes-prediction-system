# Diabetes Prediction and Healthcare Support System

Live app: https://diabetes-prediction-cicd.streamlit.app

A machine learning web app that estimates a person's diabetes risk (Low, Moderate or High) from 8 health values.

> **Disclaimer:** This is a student project for preliminary risk screening. It is not a medical diagnosis. Only a healthcare professional can diagnose diabetes. Only dummy patient data is used.

![App input form](screenshots/app_form.png)

## What it does
- Predicts diabetes risk with a percentage and a Low / Moderate / High level (in the app)
- Shows health insights, creates PDF reports and keeps assessment history (SQLite)

## Dataset
[Pima Indians Diabetes Database](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database) (Kaggle, by UCI Machine Learning): 768 rows, 8 health features and an Outcome column. It covers women aged 21 and above from one population, so the model is not a general predictor.

## Model
Four models were compared. LightGBM had the best F1 score (0.648), with accuracy 0.760. See `notebooks/02_model_comparison.ipynb`.

## Technologies
Python, Pandas, NumPy, Scikit-learn, XGBoost, LightGBM, MLflow, Streamlit, SQLite, ReportLab, Pytest, flake8, Jenkins

## Install
```bash
git clone https://github.com/Kavana1525/diabetes-prediction-system.git
cd diabetes-prediction-system
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python src/train.py
python -m streamlit run app/app.py
python -m pytest tests/ -v
```

## Jenkins pipeline
The `Jenkinsfile` runs these stages:
1. Checkout the code
2. Install dependencies
3. Code style check (flake8)
4. Train the model
5. Run automated tests (pytest)
6. Package the build as `build.zip`

![Jenkins pipeline stages](screenshots/jenkins-main-stages.png)

## Team
| Member | Role |
|---|---|
| Kavana A | Team Leader, Model Training |
| Inchara | Data Preparation and Reporting |
| Yashaswini B | Prediction Module |
| Lahari G P | Application Development |
| Brunda H N | Testing, CI/CD, Release |
