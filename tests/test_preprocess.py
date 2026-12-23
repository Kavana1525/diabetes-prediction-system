"""Tests for src/preprocess.py."""
import pytest

from src.preprocess import ZERO_AS_MISSING, clean_data, load_data, split_data

DATA_PATH = "data/diabetes.csv"


def test_clean_data_removes_fake_zeros():
    df = clean_data(load_data(DATA_PATH))
    assert (df[ZERO_AS_MISSING] == 0).sum().sum() == 0


def test_split_data_returns_all_rows():
    parts = split_data(clean_data(load_data(DATA_PATH)))
    assert len(parts) == 4
    X_train, X_test, y_train, y_test = parts
    assert len(X_train) + len(X_test) == 768
    assert len(y_train) + len(y_test) == 768


def test_load_data_missing_file():
    with pytest.raises(FileNotFoundError):
        load_data("data/no_such_file.csv")
