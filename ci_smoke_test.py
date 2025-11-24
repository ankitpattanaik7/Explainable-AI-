"""
CI-friendly smoke test:
- If `random_forest_model.joblib` and `model_columns.pkl` exist, run the test_inference steps and exit non-zero on error.
- If model artifacts are missing (common in CI for code-only repos), print a message and exit 0 so CI stays green.
"""
import os
import sys

MODEL_FILE = 'random_forest_model.joblib'
MODEL_COLS = 'model_columns.pkl'

print('CI smoke test: checking for model artifacts...')
if not (os.path.exists(MODEL_FILE) and os.path.exists(MODEL_COLS)):
    print('Model artifacts not found (this is expected for code-only CI). Skipping inference test.')
    sys.exit(0)

# If files exist, run the same steps as test_inference.py
try:
    import joblib, pickle, pandas as pd
    from pathlib import Path
    print('Artifacts found — running inference test...')
    model = joblib.load(MODEL_FILE)
    with open(MODEL_COLS, 'rb') as f:
        model_columns = pickle.load(f)
    sample = {col: 0 for col in model_columns}
    df = pd.DataFrame([sample])
    pred = model.predict(df)[0]
    proba = model.predict_proba(df)[0][1] if hasattr(model, 'predict_proba') else None
    print('Prediction OK. prediction=', pred, 'probability=', proba)
    sys.exit(0)
except Exception as e:
    print('CI smoke test failed:', e)
    raise
