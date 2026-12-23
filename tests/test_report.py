"""Tests for src/report.py (dummy data only)."""
from src.report import generate_pdf


def test_generate_pdf_creates_file(tmp_path):
    patient = {"patient_id": "P001", "name": "Test Patient"}
    inputs = {
        "Pregnancies": 2, "Glucose": 120, "BloodPressure": 70,
        "SkinThickness": 20, "Insulin": 80, "BMI": 25.5,
        "DiabetesPedigreeFunction": 0.4, "Age": 30,
    }
    result = {"prediction": 0, "risk_percent": 42.0, "risk_level": "Moderate"}
    insights = ["Glucose is close to the dataset average."]
    path = tmp_path / "report.pdf"

    generate_pdf(patient, inputs, result, insights, path)

    assert path.exists()
    assert path.stat().st_size > 0
