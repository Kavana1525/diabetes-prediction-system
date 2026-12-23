"""Tests for src/predict.py."""
import pytest

from src.predict import MODEL_PATH, get_risk_level, predict_risk

SAMPLE = {
    "Pregnancies": 2, "Glucose": 120, "BloodPressure": 70, "SkinThickness": 20,
    "Insulin": 80, "BMI": 25.5, "DiabetesPedigreeFunction": 0.4, "Age": 30,
}

needs_model = pytest.mark.skipif(not MODEL_PATH.exists(), reason="model.pkl missing")


@pytest.mark.parametrize("percent, level", [
    (29, "Low"), (30, "Moderate"), (45, "Moderate"), (60, "Moderate"), (61, "High"),
])
def test_risk_level(percent, level):
    assert get_risk_level(percent) == level


@needs_model
def test_predict_risk_result():
    result = predict_risk(SAMPLE)
    assert set(result) == {"prediction", "risk_percent", "risk_level"}
    assert 0 <= result["risk_percent"] <= 100


@needs_model
def test_missing_key():
    data = SAMPLE.copy()
    del data["Glucose"]
    with pytest.raises(ValueError, match="Missing input: Glucose"):
        predict_risk(data)


@needs_model
def test_not_a_number():
    data = dict(SAMPLE, Glucose="abc")
    with pytest.raises(ValueError, match="Glucose must be a number"):
        predict_risk(data)
