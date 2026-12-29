"""Tests for the input handling in app/app.py."""
from app.app import LIMITS, get_inputs, next_patient_id, validate_inputs
from src.database import save_assessment


def valid_inputs():
    """A dummy patient with all values in range."""
    return {"Pregnancies": 2, "Glucose": 120, "BloodPressure": 70,
            "SkinThickness": 20, "Insulin": 80, "BMI": 25.5,
            "DiabetesPedigreeFunction": 0.4, "Age": 30}


def test_valid_values_are_accepted():
    assert validate_inputs(valid_inputs()) == []


def test_bmi_zero_is_rejected():
    inputs = valid_inputs()
    inputs["BMI"] = 0
    assert len(validate_inputs(inputs)) == 1


def test_age_15_is_rejected():
    inputs = valid_inputs()
    inputs["Age"] = 15
    assert len(validate_inputs(inputs)) == 1


def test_form_returns_the_8_feature_names():
    expected = set(valid_inputs())
    assert set(get_inputs()) == expected
    assert set(LIMITS) == expected


def test_patient_ids_do_not_repeat(tmp_path):
    db = tmp_path / "test.db"
    assert next_patient_id(db) == "P001"
    result = {"risk_percent": 10.0, "risk_level": "Low"}
    save_assessment({"patient_id": "P001", "name": "Test"}, valid_inputs(), result, db)
    assert next_patient_id(db) == "P002"
