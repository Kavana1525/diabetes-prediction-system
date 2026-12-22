"""Tests for src/train.py (Module 1)."""
import numpy as np
import pandas as pd
import pytest

from src.train import (
    DEFAULT_DATA,
    clean_data,
    evaluate_models,
    load_data,
    save_best_model,
    split_data,
    train_models,
)

COLUMNS = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age",
]


@pytest.fixture(scope="module")
def dummy_data():
    """Small made-up dataset, so these tests run without diabetes.csv."""
    rng = np.random.default_rng(42)
    X = pd.DataFrame(rng.uniform(1, 100, size=(200, 8)), columns=COLUMNS)
    y = (X["Glucose"] > 50).astype(int)
    return X, y


@pytest.fixture(scope="module")
def models(dummy_data):
    X, y = dummy_data
    return train_models(X, y)


def test_train_models_returns_four_models(models):
    assert set(models) == {"logistic_regression", "random_forest", "xgboost", "lightgbm"}


def test_models_remember_feature_names(models):
    # Member 3's prediction code relies on the column order stored in the model.
    for model in models.values():
        assert list(model.feature_names_in_) == COLUMNS


def test_save_best_model_creates_file(models, dummy_data, tmp_path):
    X, y = dummy_data
    scores = evaluate_models(models, X, y)
    path = tmp_path / "model.pkl"
    best_name = save_best_model(models, scores, path)
    assert path.exists()
    assert scores[best_name]["f1"] == max(s["f1"] for s in scores.values())


@pytest.mark.skipif(not DEFAULT_DATA.exists(), reason="data/diabetes.csv not added yet")
def test_best_model_accuracy_above_70_percent():
    X_train, X_test, y_train, y_test = split_data(clean_data(load_data(DEFAULT_DATA)))
    scores = evaluate_models(train_models(X_train, y_train), X_test, y_test)
    best = max(scores.values(), key=lambda s: s["f1"])
    assert best["accuracy"] > 0.70
