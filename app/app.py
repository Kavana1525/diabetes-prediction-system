"""Streamlit web app for the Diabetes Prediction and Healthcare Support System."""
import sys
from pathlib import Path

import streamlit as st

# Let "from src..." work with "streamlit run app/app.py"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.predict import predict_risk  # noqa: E402

DISCLAIMER = ("This is a student project for preliminary risk screening, "
              "not a medical diagnosis.")

# Allowed (minimum, maximum) for each of the 8 features
LIMITS = {
    "Pregnancies": (0, 20),
    "Glucose": (40, 300),
    "BloodPressure": (30, 150),
    "SkinThickness": (5, 100),
    "Insulin": (10, 900),
    "BMI": (10, 70),
    "DiabetesPedigreeFunction": (0.05, 2.5),
    "Age": (21, 90),
}

# Advice shown under the result, one for each risk level
ADVICE = {
    "Low": "Keep up healthy habits and have regular check-ups.",
    "Moderate": "Consider consulting a healthcare professional for proper laboratory tests.",
    "High": "Please consult a healthcare professional soon for proper laboratory tests.",
}


def validate_inputs(inputs):
    """Return a list of error messages. An empty list means all values are fine."""
    errors = []
    for name, (low, high) in LIMITS.items():
        value = inputs.get(name)
        if value is None:
            errors.append(f"{name} is missing.")
        elif not low <= value <= high:
            errors.append(f"{name} must be between {low} and {high}.")
    return errors


def get_inputs():
    """Show the 8 input boxes and return the values as a dictionary."""
    # number_input order: label, minimum, maximum, default
    return {
        "Pregnancies": st.number_input("Pregnancies", 0, 20, 1),
        "Glucose": st.number_input("Glucose", 40, 300, 110),
        "BloodPressure": st.number_input("Blood pressure (diastolic, mm Hg)", 30, 150, 70),
        "SkinThickness": st.number_input("Skin thickness (mm)", 5, 100, 20),
        "Insulin": st.number_input("Insulin", 10, 900, 80),
        "BMI": st.number_input("BMI", 10.0, 70.0, 25.0),
        "DiabetesPedigreeFunction": st.number_input(
            "Diabetes pedigree function (family history score)", 0.05, 2.5, 0.4),
        "Age": st.number_input("Age (21 or above)", 21, 90, 30),
    }


def show_result(result):
    """Show the percentage, level and consultation message."""
    boxes = {"Low": st.success, "Moderate": st.warning, "High": st.error}
    level = result["risk_level"]
    boxes[level](f"{level} risk: {result['risk_percent']:.1f}%")
    st.write(ADVICE[level])


def register_patient():
    """Show the name box and keep the patient for the whole session."""
    name = st.text_input("Patient name (dummy names only)")
    if st.button("Register"):
        if name.strip():
            count = st.session_state.get("patient_count", 0) + 1
            st.session_state["patient_count"] = count
            st.session_state["patient"] = {
                "patient_id": f"P{count:03d}",
                "name": name.strip(),
            }
        else:
            st.error("Please enter a name.")
    return st.session_state.get("patient")


def main():
    """Build the page: disclaimer, registration, form, button and result."""
    st.title("Diabetes Risk Screening")
    st.info(DISCLAIMER)

    patient = register_patient()
    if patient is None:
        st.stop()
    st.write(f"Patient: **{patient['name']}** ({patient['patient_id']})")

    inputs = get_inputs()

    if st.button("Check risk"):
        errors = validate_inputs(inputs)
        if errors:
            for message in errors:
                st.error(message)
        else:
            show_result(predict_risk(inputs))


if __name__ == "__main__":
    main()
