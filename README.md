# Red Wine Quality Prediction

An end-to-end machine learning project that predicts the quality score of red wine from its lab measurements. It has a modular training pipeline, experiment tracking with MLflow on DagsHub, and a Flask app for serving predictions through a web form and a JSON API.

## Overview

- **Task:** regression on the red wine quality dataset (1,599 samples, 11 input features, target `quality`)
- **Model:** ElasticNet (scikit-learn), saved with joblib
- **Tracking:** parameters, metrics (RMSE, MAE, R²) and the model are logged to MLflow, hosted on DagsHub
- **Serving:** Flask web UI and `/api/predict` endpoint

## Input features

`fixed acidity`, `volatile acidity`, `citric acid`, `residual sugar`, `chlorides`, `free sulfur dioxide`, `total sulfur dioxide`, `density`, `pH`, `sulphates`, `alcohol`

## Pipeline stages

| Stage | What it does | Output |
|---|---|---|
| Data ingestion | Downloads and unzips the dataset | `artifacts/data_ingestion/` |
| Data validation | Checks the columns against `schema.yaml` | `artifacts/data_validation/status.txt` |
| Data transformation | Splits the data into train and test sets | `artifacts/data_transformation/train.csv`, `test.csv` |
| Model trainer | Trains ElasticNet using `params.yaml` | `artifacts/model_trainer/model.joblib` |
| Model evaluation | Computes RMSE, MAE and R², logs the run to MLflow | `artifacts/model_evaluation/metrics.json` |

Each stage follows the same pattern: a config dataclass in `entity`, a `ConfigurationManager` method that reads the YAML files, a component class with the logic, and a pipeline script that runs it.

## Project structure

```
.
├── app.py                      # Flask app
├── main.py                     # runs all pipeline stages
├── config/config.yaml          # paths for each stage
├── params.yaml                 # model hyperparameters
├── schema.yaml                 # expected columns and target
├── templates/index.html        # web form
├── research/                   # notebooks for each stage
├── artifacts/                  # generated data, model, metrics
└── src/datascience/
    ├── components/             # stage logic
    ├── config/                 # ConfigurationManager
    ├── constants/
    ├── entity/                 # config dataclasses
    ├── pipeline/               # stage pipelines and prediction pipeline
    └── utils/                  # read_yaml, create_directories, save_json
```

## Getting started

### 1. Clone and install

```bash
git clone https://github.com/kunalsir98/End-to-End-main.git
cd End-to-End-main

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Set MLflow credentials

Create a `.env` file in the project root (it is listed in `.gitignore`, so never commit it):

```
MLFLOW_TRACKING_URI=https://dagshub.com/kunalsir98/End-to-End-main.mlflow
MLFLOW_TRACKING_USERNAME=<your DagsHub username>
MLFLOW_TRACKING_PASSWORD=<your DagsHub token>
```

### 3. Run the training pipeline

```bash
python main.py
```

This runs all five stages and writes the model to `artifacts/model_trainer/model.joblib`.

### 4. Start the web app

```bash
python app.py
```

Open http://127.0.0.1:5000, adjust the measurements and click **Predict quality**.

## API

**`POST /api/predict`**

```bash
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "fixed_acidity": 7.4,
    "volatile_acidity": 0.7,
    "citric_acid": 0,
    "residual_sugar": 1.9,
    "chlorides": 0.076,
    "free_sulfur_dioxide": 11,
    "total_sulfur_dioxide": 34,
    "density": 0.9978,
    "pH": 3.51,
    "sulphates": 0.56,
    "alcohol": 9.4
  }'
```

Response:

```json
{"score": 5.3, "verdict": "Average"}
```

A missing or non-numeric field returns HTTP 400 with an error message naming the field. `GET /health` returns `{"status": "ok"}`.

## Experiment tracking

Runs are logged to MLflow on DagsHub, including the ElasticNet parameters, RMSE, MAE, R² and the trained model.

## Tech stack

Python, pandas, NumPy, scikit-learn, MLflow, DagsHub, Flask, joblib

## Notes

- The model is a regression, so predictions are decimals (for example 5.3), not whole-number classes.
- Predictions are most reliable for inputs inside the range of the training data.

## License

Add a license of your choice (MIT is a common default).

## Author

**Kunal Chopde**, [@kunalsir98](https://github.com/kunalsir98)