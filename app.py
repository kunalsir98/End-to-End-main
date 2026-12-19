from flask import Flask, jsonify, render_template, request

from src.datascience.pipeline.prediction_pipeline import PredictionPipeline

app = Flask(__name__)
pipeline = PredictionPipeline()  # loads artifacts/model_trainer/model.joblib once

# Defaults are the red wine dataset averages, so the form opens with a valid sample.
FORM_GROUPS = [
    {
        "title": "Acidity",
        "fields": [
            {"key": "fixed_acidity", "label": "Fixed acidity (g/dm³)", "value": 8.3, "step": 0.1},
            {"key": "volatile_acidity", "label": "Volatile acidity (g/dm³)", "value": 0.53, "step": 0.01},
            {"key": "citric_acid", "label": "Citric acid (g/dm³)", "value": 0.27, "step": 0.01},
            {"key": "pH", "label": "pH", "value": 3.31, "step": 0.01},
        ],
    },
    {
        "title": "Sweetness and body",
        "fields": [
            {"key": "residual_sugar", "label": "Residual sugar (g/dm³)", "value": 2.5, "step": 0.1},
            {"key": "density", "label": "Density (g/cm³)", "value": 0.9967, "step": 0.0001},
            {"key": "alcohol", "label": "Alcohol (% vol)", "value": 10.4, "step": 0.1},
        ],
    },
    {
        "title": "Salts and preservatives",
        "fields": [
            {"key": "chlorides", "label": "Chlorides (g/dm³)", "value": 0.087, "step": 0.001},
            {"key": "free_sulfur_dioxide", "label": "Free sulfur dioxide (mg/dm³)", "value": 16, "step": 1},
            {"key": "total_sulfur_dioxide", "label": "Total sulfur dioxide (mg/dm³)", "value": 46, "step": 1},
            {"key": "sulphates", "label": "Sulphates (g/dm³)", "value": 0.66, "step": 0.01},
        ],
    },
]


def describe(score: float) -> str:
    if score < 5:
        return "Below average"
    if score < 6.5:
        return "Average"
    return "Above average"


@app.get("/")
def home():
    return render_template("index.html", groups=FORM_GROUPS)


@app.post("/api/predict")
def api_predict():
    payload = request.get_json(silent=True) or request.form.to_dict()
    try:
        score = pipeline.predict(payload)
    except ValueError as err:
        return jsonify(error=str(err)), 400
    return jsonify(score=round(score, 2), verdict=describe(score))


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
