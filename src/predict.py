"""Prediction logic: turns the 8 health values into a risk percentage and level."""
from pathlib import Path

import joblib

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