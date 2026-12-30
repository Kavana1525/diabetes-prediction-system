"""Streamlit web app for the Diabetes Prediction and Healthcare Support System."""
import sqlite3
import sys
import tempfile
from contextlib import closing
from pathlib import Path

import streamlit as st

# Let "from src..." work with "streamlit run app/app.py"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.database import DB_PATH, get_history, init_db, save_assessment  # noqa: E402
from src.predict import get_insights, predict_risk  # noqa: E402
from src.report import generate_pdf  # noqa: E402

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


def next_patient_id(db_path=DB_PATH):
    """Return the ID after the highest one saved in the database."""
    init_db(db_path)
    with closing(sqlite3.connect(db_path)) as connection:
        highest = connection.execute(
            "SELECT MAX(CAST(SUBSTR(patient_id, 2) AS INTEGER)) FROM assessments"
        ).fetchone()[0]
    return f"P{(highest or 0) + 1:03d}"


def patient_id_for(name, db_path=DB_PATH):
    """Reuse the ID saved for this name, otherwise give the next new one."""
    init_db(db_path)
    with closing(sqlite3.connect(db_path)) as connection:
        row = connection.execute(
            "SELECT patient_id FROM assessments WHERE LOWER(name) = LOWER(?) ORDER BY id",
            (name,),
        ).fetchone()
    return row[0] if row else next_patient_id(db_path)


def register_patient():
    """Show the name box and keep the patient for the whole session."""
    name = st.text_input("Patient name (dummy names only)")
    if st.button("Register"):
        if name.strip():
            st.session_state["patient"] = {
                "patient_id": patient_id_for(name.strip()),
                "name": name.strip(),
            }
            st.session_state.pop("last", None)  # forget the previous patient's result
        else:
            st.error("Please enter a name.")
    return st.session_state.get("patient")


def make_pdf(patient, inputs, result, insights):
    """Build the PDF report and return its contents for downloading."""
    with tempfile.TemporaryDirectory() as folder:
        path = generate_pdf(patient, inputs, result, insights, str(Path(folder) / "report.pdf"))
        return Path(path).read_bytes()


def assessment_page(patient):
    """Show the health form, the result, the insights and the PDF button."""
    inputs = get_inputs()

    if st.button("Check risk"):
        errors = validate_inputs(inputs)
        if errors:
            for message in errors:
                st.error(message)
        else:
            result = predict_risk(inputs)
            insights = get_insights(inputs)
            save_assessment(patient, inputs, result)
            # Kept in session_state so it stays after clicking Download
            st.session_state["last"] = {
                "inputs": inputs,
                "result": result,
                "insights": insights,
                "pdf": make_pdf(patient, inputs, result, insights),
            }

    last = st.session_state.get("last")
    if last and last["inputs"] == inputs:  # hide the result if a value was changed
        show_result(last["result"])
        st.subheader("Health insights")
        for sentence in last["insights"]:
            st.write(f"- {sentence}")
        st.download_button("Download PDF report", last["pdf"],
                           file_name=f"{patient['patient_id']}_report.pdf",
                           mime="application/pdf")


def history_page(patient):
    """Show this patient's earlier assessments, newest first."""
    st.subheader("History")
    rows = get_history(patient["patient_id"])
    if not rows:
        st.write("No assessments saved yet.")
        return
    columns = ["date", "Glucose", "BMI", "Age", "risk_percent", "risk_level"]
    st.dataframe([{column: row[column] for column in columns} for row in rows])


def main():
    """Build the page: disclaimer, registration, then the chosen page."""
    st.title("Diabetes Risk Screening")
    st.info(DISCLAIMER)
    st.caption("This screening is only for women aged 21 and above.")
    page = st.sidebar.radio("Page", ["Assessment", "History"])

    patient = register_patient()
    if patient is None:
        st.stop()
    st.write(f"Patient: **{patient['name']}** ({patient['patient_id']})")

    if page == "Assessment":
        assessment_page(patient)
    else:
        history_page(patient)


if __name__ == "__main__":
    main()
