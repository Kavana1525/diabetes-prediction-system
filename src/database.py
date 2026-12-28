"""Patient history stored in a SQLite database."""
import sqlite3
from contextlib import closing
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
