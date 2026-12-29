"""End-to-end test: the whole flow, using temporary files only."""
from pathlib import Path

from src.database import get_history, save_assessment
from src.predict import get_insights, load_model, predict_risk
from src.preprocess import clean_data, load_data, split_data
from src.report import generate_pdf
from src.train import evaluate_models, save_best_model, train_models

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "diabetes.csv"


def test_full_flow(sample_input, tmp_path):
    # 1. Clean the data
    data = clean_data(load_data(DATA_PATH))
    X_train, X_test, y_train, y_test = split_data(data)

    # 2. Train, then save the best model in a temporary folder
    models = train_models(X_train, y_train)
    scores = evaluate_models(models, X_test, y_test)
    model_path = tmp_path / "model.pkl"
    save_best_model(models, scores, model_path)

    # 3. Predict with the model that was just saved
    model = load_model(model_path)
    result = predict_risk(sample_input, model)
    assert 0 <= result["risk_percent"] <= 100
    assert result["risk_level"] in ("Low", "Moderate", "High")

    # 4. Save to a temporary database and read it back
    patient = {"patient_id": "TEST01", "name": "Test Patient"}
    db_path = tmp_path / "test.db"
    save_assessment(patient, sample_input, result, db_path)
    history = get_history("TEST01", db_path)
    assert len(history) == 1
    assert history[0]["risk_level"] == result["risk_level"]

    # 5. Create the PDF report
    # get_insights needs feature importances, so use the app's saved model
    insights = get_insights(sample_input)
    pdf_path = tmp_path / "report.pdf"
    generate_pdf(patient, sample_input, result, insights, pdf_path)
    assert pdf_path.read_bytes().startswith(b"%PDF")
