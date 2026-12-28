"""Patient history stored in a SQLite database."""
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "patients.db"


def init_db(path=DB_PATH):
    """Create the assessments table if it is missing."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as connection:
        with connection:  # saves the change
            connection.execute("""
                CREATE TABLE IF NOT EXISTS assessments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    patient_id TEXT, name TEXT, date TEXT,
                    Pregnancies REAL, Glucose REAL, BloodPressure REAL,
                    SkinThickness REAL, Insulin REAL, BMI REAL,
                    DiabetesPedigreeFunction REAL, Age REAL,
                    risk_percent REAL, risk_level TEXT
                )
            """)


INPUT_COLUMNS = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age",
]


def save_assessment(patient, inputs, result, db_path=DB_PATH):
    """Save one assessment and return its row id."""
    init_db(db_path)
    columns = ["patient_id", "name", "date"] + INPUT_COLUMNS + ["risk_percent", "risk_level"]
    values = [patient["patient_id"], patient["name"], datetime.now().isoformat()]
    values += [inputs[column] for column in INPUT_COLUMNS]
    values += [result["risk_percent"], result["risk_level"]]

    # One ? per value, so user text is never read as SQL
    marks = ", ".join("?" for _ in values)
    sql = f"INSERT INTO assessments ({', '.join(columns)}) VALUES ({marks})"

    with closing(sqlite3.connect(db_path)) as connection:
        with connection:
            return connection.execute(sql, values).lastrowid


def get_history(patient_id, db_path=DB_PATH):
    """Return this patient's assessments, newest first, as a list of dicts."""
    init_db(db_path)
    with closing(sqlite3.connect(db_path)) as connection:
        connection.row_factory = sqlite3.Row  # lets each row become a dict
        rows = connection.execute(
            "SELECT * FROM assessments WHERE patient_id = ? ORDER BY date DESC, id DESC",
            (patient_id,),
        ).fetchall()
    return [dict(row) for row in rows]
