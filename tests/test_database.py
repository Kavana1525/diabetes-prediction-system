"""Tests for src/database.py."""
from src.database import INPUT_COLUMNS, get_history, save_assessment

PATIENT = {"patient_id": "P001", "name": "Test Patient"}
INPUTS = dict.fromkeys(INPUT_COLUMNS, 1)
RESULT = {"prediction": 0, "risk_percent": 12.0, "risk_level": "Low"}


def test_save_and_get_history(tmp_path):
    db = tmp_path / "test.db"  # temporary database, not the real one
    row_id = save_assessment(PATIENT, INPUTS, RESULT, db)
    history = get_history("P001", db)
    assert len(history) == 1
    assert history[0]["id"] == row_id
    assert history[0]["risk_level"] == "Low"



def test_unknown_patient_has_no_history(tmp_path):
    assert get_history("P999", tmp_path / "test.db") == []