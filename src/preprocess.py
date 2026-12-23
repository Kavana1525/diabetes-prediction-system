"""Data preprocessing for the diabetes project."""
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

ZERO_AS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def load_data(path):
    """Read the CSV file and return a DataFrame."""
    if not Path(path).exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path)


def clean_data(df):
    """Replace fake zeros with the median of each column. Return a new DataFrame."""
    df = df.copy()  # work on a copy, so the original is not changed
    for col in ZERO_AS_MISSING:
        # middle value of the real (non-zero) readings only
        median = df.loc[df[col] != 0, col].median()
        df[col] = df[col].replace(0, median)
    return df


def split_data(df):
    """Split into 80 percent train and 20 percent test."""
    X = df.drop(columns="Outcome")  # the 8 health values
    y = df["Outcome"]  # the answer
    # stratify=y keeps the same share of diabetics in both parts
    return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
