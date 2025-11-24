# Heart Disease Detection using Explainable AI

A small end-to-end project that trains a classifier to predict heart disease from the UCI-style `heart.csv` dataset and exposes:

- A Flask backend (`app.py`) with a `/predict` endpoint that returns prediction, probability, and LIME/SHAP explanations.
- A Streamlit frontend (`app_streamlit.py`) for interactive input and visualization of model predictions and explanations.
- Model training and data preprocessing scripts (`load_and_split_data.py`, `train_models.py`) and saved model artifacts for inference (`random_forest_model.joblib`, `logistic_model.joblib`, `model_columns.pkl`).

This README explains how to set up the environment, run the backend and the Streamlit app (locally or on your LAN), and troubleshoot common issues.

## Repository files (key)

- `heart.csv` - raw dataset used for training (expected UCI heart disease format).
- `load_and_split_data.py` - preprocessing and train/test split helper.
- `train_models.py` - trains models and saves artifacts (`.joblib` and `model_columns.pkl`).
- `random_forest_model.joblib` - trained RandomForest model (inference-ready).
- `logistic_model.joblib` - trained LogisticRegression model (optional).
- `model_columns.pkl` - list of model input columns used to align new inputs.
- `app.py` - Flask backend exposing `/predict` for JSON input and returning prediction + explainability.
- `app_streamlit.py` - Streamlit UI to send requests to the backend and display results.
- `index.html` - (optional) a simple HTML + JS frontend (if present).

## Requirements

Recommended Python version: 3.8+ (use the project's virtual environment `.venv`).

Example minimal `requirements.txt` (the project may already have one):

- pandas
- numpy
- scikit-learn
- joblib
- flask
- streamlit
- lime
- shap
- requests

Install with:

```pwsh
& ".venv\Scripts\Activate.ps1"
python -m pip install -r requirements.txt
```

If you don't have a `requirements.txt`, you can install the packages individually:

```pwsh
& ".venv\Scripts\Activate.ps1"
python -m pip install pandas numpy scikit-learn joblib flask streamlit lime shap requests
```

Note: On Windows you may need to install `shap` dependencies or use a prebuilt wheel if compilation fails.

## Quickstart — run the backend (Flask)

1. Activate the virtual environment:

```pwsh
& ".venv\Scripts\Activate.ps1"
```

2. Start the Flask backend from the project root:

```pwsh
& ".venv\Scripts\python.exe" app.py
```

By default this runs Flask in debug mode on port 5000: http://localhost:5000

## Quickstart — run the Streamlit UI (local)

1. Ensure the backend is running (previous step).
2. Start Streamlit (local, single-machine):

```pwsh
& ".venv\Scripts\python.exe" -m streamlit run app_streamlit.py
```

Open: http://localhost:8501

## Run Streamlit and host on your LAN

To make the Streamlit UI accessible from other devices on the same network:

```pwsh
& ".venv\Scripts\python.exe" -m streamlit run app_streamlit.py --server.address 0.0.0.0 --server.port 8501
```

Find your machine IP (for example `192.168.1.10`) and open `http://192.168.1.10:8501` from another device on the same LAN.

Security note: Exposing the app to your network makes it reachable by other devices; do not expose sensitive data or production models without proper auth.

## API: /predict (Flask)

Endpoint: POST `/predict` (JSON body)

Example payload (fields depend on your dataset/one-hot encoding):

```json
{
  "age": 63,
  "sex": "Male",
  "cp": "typical angina",
  "trestbps": 145,
  "chol": 233,
  "fbs": "FALSE",
  "restecg": "normal",
  "thalch": 150,
  "exang": "FALSE",
  "oldpeak": 2.3,
  "slope": "flat",
  "ca": 0,
  "thal": "normal"
}
```

Response (successful):

```json
{
  "prediction": 1,
  "probability": 0.87,
  "lime": {"feature_name": contribution, ...},
  "shap": {"feature_name": impact, ...}
}
```

If the backend encounters an error it will return a 500 status and a response that includes `prediction: null` and an `error` + `traceback` fields to help debugging. The Streamlit app is already coded to show this message.

## Training the models

If you need to retrain the models (recommended if `heart.csv` has changed):

```pwsh
& ".venv\Scripts\Activate.ps1"
& ".venv\Scripts\python.exe" train_models.py
```

This script should save the model artifacts (`*.joblib`) and `model_columns.pkl`. Make sure `model_columns.pkl` is present before running the backend so features align correctly during inference.

## Common issues & troubleshooting

- Error: "'prediction'"
  - Cause: The frontend expected `prediction` but the backend returned an error JSON without it. Fixed by ensuring the backend always returns `prediction` (or `null`) and adding error details.

- Error: "unsupported format string passed to NoneType.format"
  - Cause: The Streamlit app formatted `probability` as `:.2f` while it was `None` (backend error). Fix: Streamlit now checks for nulls and shows backend error details.

- Error: "only length-1 arrays can be converted to Python scalars" (SHAP conversion)
  - Cause: SHAP returns arrays for some feature contributions when categorical variables are one-hot encoded. The backend now flattens single-element arrays safely before converting to float.

- JSON serialization errors (NumPy types)
  - Cause: NumPy floats/arrays are not JSON serializable by default. Backend converts NumPy types to Python scalars (float/int) before returning.

- If the Streamlit page shows backend error with tracebacks, copy the trace here (or open a new issue) and include the stacktrace. It helps diagnose missing model files or input shape mismatches.

## Development notes / contract

- Inputs: JSON object with feature names matching `model_columns.pkl` after get_dummies.
- Outputs: `prediction` (0/1), `probability` (float 0..1), `lime` dict, `shap` dict.
- Error modes: On error the backend returns `prediction: null` and an `error` string + `traceback` for debugging.

## How to extend

- Add authentication to the Flask API for production exposure.
- Add input validation and a schema (JSON Schema / Pydantic) to provide better errors to callers.
- Add unit tests for the API (pytest) and a CI pipeline.
- Provide Dockerfile + docker-compose for reproducible deployment.

## Convenience & deployment files (added)

I also added helper files to make running and deploying the project easier:

- `requirements.txt` — pinned Python packages for a reproducible environment.
- `run.ps1` — a Windows PowerShell helper that activates the venv (if present) and launches the Flask backend and Streamlit UI in separate windows.
- `Dockerfile` — builds an image that installs dependencies and starts both the backend and Streamlit (useful for quick testing).
- `docker-compose.yml` — compose file that builds the image and publishes ports 5000 and 8501.
- `.dockerignore` — ignores local artifacts when building the image.

Quick Docker steps (from project root):

```pwsh
# Build the image
docker-compose build

# Run the services
docker-compose up
```

Then open `http://localhost:8501` for Streamlit, and `http://localhost:5000` for the API.

Note: For production you'll usually want to run the backend and frontend in separate containers and add a proper process manager / web server for Flask (gunicorn) and reverse proxy (nginx).

## License & contact

This project is provided as-is for educational/demo purposes. If you want help deploying this publicly (e.g., Streamlit Cloud, Heroku, Docker + cloud VM), tell me which hosting provider you prefer and I can prepare a deployment plan.

---

File created: `README.md`

If you'd like, I can also:
- Generate a `requirements.txt` from the packages used in the scripts.
- Add a Dockerfile for local/container deployment.
- Create a short `run.sh` / `run.ps1` helper to start both backend and Streamlit concurrently.
