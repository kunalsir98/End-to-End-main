from pathlib import Path

import joblib
import pandas as pd

# Same column order as winequality-red.csv (without the target "quality")
FEATURE_COLUMNS = [
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol",
]


def field_key(column: str) -> str:
    """'fixed acidity' -> 'fixed_acidity' (safe for HTML names and JSON keys)."""
    return column.replace(" ", "_")


class PredictionPipeline:
    def __init__(self, model_path: str = "artifacts/model_trainer/model.joblib"):
        self.model = joblib.load(Path(model_path))

    def predict(self, data: dict) -> float:
        """Take a dict keyed by field_key(column) and return the predicted quality."""
        row = {}
        problems = []
        for column in FEATURE_COLUMNS:
            key = field_key(column)
            raw = data.get(key)
            if raw is None or str(raw).strip() == "":
                problems.append(f"{column} is missing")
                continue
            try:
                row[column] = float(raw)
            except (TypeError, ValueError):
                problems.append(f"{column} must be a number")

        if problems:
            raise ValueError("; ".join(problems))

        frame = pd.DataFrame([row], columns=FEATURE_COLUMNS)
        return float(self.model.predict(frame)[0])
