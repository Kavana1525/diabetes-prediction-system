# Chapter 4: System Design and Architecture

## 4.1 Architecture
The system has separate modules for data preparation, model training,
prediction, storage, reporting and the web app.

## 4.2 Flow Diagram
```mermaid
flowchart TD
    A[diabetes.csv] --> B[Clean and split data]
    B --> C[Train and compare 4 models]
    C --> D[model.pkl]
    E[User enters details] --> F[Predict risk]
    D --> F
    F --> G[Health insights]
    G --> H[Save to SQLite]
    G --> I[PDF report]
```

## 4.3 Function Contract

| File | Function | Returns |
|---|---|---|
| preprocess.py | load_data(path) | DataFrame |
| preprocess.py | clean_data(df) | Cleaned DataFrame |
| preprocess.py | split_data(df) | X_train, X_test, y_train, y_test |
| train.py | train_models(X_train, y_train) | Trained models |
| train.py | evaluate_models(models, X_test, y_test) | Scores per model |
| predict.py | predict_risk(input_dict) | Prediction, percentage, level |
| predict.py | get_insights(input_dict) | Three sentences |
| database.py | save_assessment(patient, inputs, result) | Row id |
| database.py | get_history(patient_id) | List of records |
| report.py | generate_pdf(patient, inputs, result, insights, path) | PDF file path |

## 4.4 Database Table: assessments

| Column | Type |
|---|---|
| id | INTEGER, primary key |
| patient_id, name, date | TEXT |
| Pregnancies, Glucose, BloodPressure, SkinThickness | REAL |
| Insulin, BMI, DiabetesPedigreeFunction, Age | REAL |
| risk_percent | REAL |
| risk_level | TEXT |
