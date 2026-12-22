"""Streamlit web app for the Diabetes Prediction and Healthcare Support System."""
import streamlit as st

DISCLAIMER = ("This is a student project for preliminary risk screening, "
              "not a medical diagnosis.")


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


def main():
    st.title("Diabetes Risk Screening")
    st.info(DISCLAIMER)
    inputs = get_inputs()
    st.write(inputs)  # temporary check, we remove this in Step 4


if __name__ == "__main__":
    main()