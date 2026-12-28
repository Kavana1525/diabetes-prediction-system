"""Prediction logic: turns the 8 health values into a risk percentage and level."""
from pathlib import Path
import math
from numbers import Real

import joblib
import pandas as pd

# The project's main folder (one level above src)
ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "model.pkl"

# Risk thresholds chosen by the team
LOW_MAX = 30    # below this = Low
HIGH_MIN = 60   # above this = High


def load_model(path=MODEL_PATH):
    """Load the saved model."""
    return joblib.load(path)


def get_risk_level(risk_percent):
    """Return "Low", "Moderate" or "High"."""
    if risk_percent < LOW_MAX:
        return "Low"
    if risk_percent > HIGH_MIN:
        return "High"
    return "Moderate"  # 30 to 60, including both ends


def predict_risk(input_dict, model=None):
    """Return {"prediction": 0/1, "risk_percent": float, "risk_level": str}."""
    if model is None:
        model = load_model()
    columns = list(model.feature_names_in_)

    # Check every value before using it
    for name in columns:
        if name not in input_dict:
            raise ValueError(f"Missing input: {name}")
        value = input_dict[name]
        if not isinstance(value, Real) or isinstance(value, bool) or math.isnan(value):
            raise ValueError(f"{name} must be a number")

    # One-row table, columns in the order the model learned them
    row = pd.DataFrame([input_dict], columns=columns)

    # predict_proba gives [[chance of no diabetes, chance of diabetes]]
    probability = model.predict_proba(row)[0][1]
    risk_percent = round(float(probability) * 100, 1)

    return {
        "prediction": int(model.predict(row)[0]),
        "risk_percent": risk_percent,
        "risk_level": get_risk_level(risk_percent),
    }


DATA_PATH = ROOT / "data" / "diabetes.csv"
# In these columns, 0 really means "missing"
ZERO_MEANS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def get_insights(input_dict, model=None):
    """Return 3 short sentences about the main factors for this person."""
    if model is None:
        model = load_model()
    predict_risk(input_dict, model)  # reuses the input checks

    data = pd.read_csv(DATA_PATH)
    data[ZERO_MEANS_MISSING] = data[ZERO_MEANS_MISSING].replace(0, float("nan"))

    scores = {}
    for name, importance in zip(model.feature_names_in_, model.feature_importances_):
        if name in ZERO_MEANS_MISSING and input_dict[name] == 0:
            continue  # value not provided
        # How far from average, on the same scale for every column
        distance = (input_dict[name] - data[name].mean()) / data[name].std()
        scores[str(name)] = distance * importance

    top_three = sorted(scores, key=scores.get, reverse=True)[:3]

    sentences = []
    for name in top_three:
        if scores[name] > 0:
            sentences.append(f"{name} is higher than average and contributed to this result.")
        else:
            sentences.append(f"{name} is not above average and was considered in this result.")
    return sentences
