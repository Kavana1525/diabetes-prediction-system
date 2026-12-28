"""Tests for get_insights."""
import pytest

from src.predict import DATA_PATH, MODEL_PATH, get_insights

SAMPLE = {
    "Pregnancies": 2, "Glucose": 180, "BloodPressure": 70, "SkinThickness": 20,
    "Insulin": 80, "BMI": 35.0, "DiabetesPedigreeFunction": 0.4, "Age": 50,
}


@pytest.mark.skipif(not (MODEL_PATH.exists() and DATA_PATH.exists()), reason="files missing")
def test_three_sentences():
    result = get_insights(SAMPLE)
    assert len(result) == 3
    assert all(isinstance(sentence, str) for sentence in result)
