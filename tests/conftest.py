import pytest


@pytest.fixture
def sample_input():
    """Dummy patient values shared by all tests."""
    return {"Pregnancies": 2, "Glucose": 120, "BloodPressure": 70,
            "SkinThickness": 20, "Insulin": 80, "BMI": 25.5,
            "DiabetesPedigreeFunction": 0.4, "Age": 30}
