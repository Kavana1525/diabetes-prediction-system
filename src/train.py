"""Train the diabetes risk model and save the best one.

Run from the project root folder:
    python src/train.py
    python src/train.py --data C:\\Users\\kavan\\Downloads\\diabetes.csv

Trains 4 models, compares them, logs each run to MLflow and saves the best one.
To view the runs: mlflow ui   (then open http://127.0.0.1:5000)
"""
import argparse
import sys
from pathlib import Path

import joblib
import mlflow
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier

# Let "from src.xxx import ..." work when running "python src/train.py".
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

DEFAULT_DATA = ROOT / "data" / "diabetes.csv"
DEFAULT_MODEL = ROOT / "models" / "model.pkl"

try:
    from src.preprocess import clean_data, load_data, split_data
except ImportError:
    # TEMPORARY: used only until Member 2's preprocess.py is merged.
    # After that merge, this whole block is skipped and can be deleted.
    from sklearn.model_selection import train_test_split

    ZERO_AS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]

    def load_data(path):
        return pd.read_csv(path)

    def clean_data(df):
        df = df.copy()
        for col in ZERO_AS_MISSING:
            df[col] = df[col].replace(0, df[col].median())
        return df

    def split_data(df):
        X = df.drop(columns="Outcome")
        y = df["Outcome"]
        return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


def train_models(X_train, y_train):
    """Train every model and return them in a dict: {name: fitted model}."""
    models = {
        # Scaling puts all columns on a similar range, which logistic regression needs.
        "logistic_regression": make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=1000)
        ),
        # Tree models split on thresholds, so they do not need scaling.
        "random_forest": RandomForestClassifier(n_estimators=200, random_state=42),
        "xgboost": XGBClassifier(
            n_estimators=200, max_depth=3, learning_rate=0.1,
            eval_metric="logloss", random_state=42,
        ),
        "lightgbm": LGBMClassifier(
            n_estimators=200, learning_rate=0.05, random_state=42, verbose=-1
        ),
    }
    for model in models.values():
        model.fit(X_train, y_train)
    return models


def evaluate_models(models, X_test, y_test):
    """Return {name: {accuracy, precision, recall, f1}} for every model."""
    scores = {}
    for name, model in models.items():
        predictions = model.predict(X_test)
        scores[name] = {
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(y_test, predictions),
            "recall": recall_score(y_test, predictions),
            "f1": f1_score(y_test, predictions),
        }
    return scores


def save_best_model(models, scores, path=DEFAULT_MODEL):
    """Save the model with the best F1 score (recall matters in screening)."""
    best_name = max(scores, key=lambda name: scores[name]["f1"])
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(models[best_name], path)
    return best_name


def log_to_mlflow(models, scores):
    """Record one MLflow run per model: its settings and its test scores."""
    mlflow.set_experiment("diabetes-risk")
    for name, model in models.items():
        # For the pipeline, log the settings of the last step (the classifier).
        classifier = model.steps[-1][1] if hasattr(model, "steps") else model
        with mlflow.start_run(run_name=name):
            mlflow.log_param("model", name)
            mlflow.log_params(
                {k: v for k, v in classifier.get_params().items() if k != "model"}
            )
            mlflow.log_metrics(scores[name])


def print_table(scores):
    print(f"{'model':<22}{'accuracy':>10}{'precision':>11}{'recall':>9}{'f1':>8}")
    for name, s in scores.items():
        print(
            f"{name:<22}{s['accuracy']:>10.3f}{s['precision']:>11.3f}"
            f"{s['recall']:>9.3f}{s['f1']:>8.3f}"
        )


def main():
    parser = argparse.ArgumentParser(description="Train diabetes risk models")
    parser.add_argument("--data", default=str(DEFAULT_DATA), help="path to diabetes.csv")
    parser.add_argument("--out", default=str(DEFAULT_MODEL), help="where to save the model")
    args = parser.parse_args()

    df = clean_data(load_data(args.data))
    X_train, X_test, y_train, y_test = split_data(df)

    models = train_models(X_train, y_train)
    scores = evaluate_models(models, X_test, y_test)
    print_table(scores)
    log_to_mlflow(models, scores)

    best_name = save_best_model(models, scores, args.out)
    print(f"\nBest model: {best_name}. Saved to {args.out}")


if __name__ == "__main__":
    main()
