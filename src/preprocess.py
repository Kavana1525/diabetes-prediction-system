"""Data preprocessing for the diabetes project."""
import pandas as pd

ZERO_AS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def clean_data(df):
    """Replace fake zeros with the median of each column. Return a new DataFrame."""
    df = df.copy()  # work on a copy, so the original is not changed
    for col in ZERO_AS_MISSING:
        # middle value of the real (non-zero) readings only
        median = df.loc[df[col] != 0, col].median()
        df[col] = df[col].replace(0, median)
    return df