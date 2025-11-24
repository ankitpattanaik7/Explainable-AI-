import joblib
import pickle
import pandas as pd
import numpy as np
import traceback

print('Running quick inference smoke test...')
try:
    model = joblib.load('random_forest_model.joblib')
    print('Loaded random_forest_model.joblib')
except Exception as e:
    print('Failed to load random_forest_model.joblib:', e)
    traceback.print_exc()
    raise SystemExit(1)

try:
    with open('model_columns.pkl', 'rb') as f:
        model_columns = pickle.load(f)
    print('Loaded model_columns.pkl (len={})'.format(len(model_columns)))
except Exception as e:
    print('Failed to load model_columns.pkl:', e)
    traceback.print_exc()
    raise SystemExit(1)

try:
    # Build a dummy input with zeros/typical values
    sample = {col: 0 for col in model_columns}
    df = pd.DataFrame([sample])
    print('Input shape:', df.shape)
    pred = model.predict(df)[0]
    proba = None
    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba(df)[0][1]
    print('Prediction:', pred)
    print('Probability:', proba)
    print('Smoke test completed successfully.')
except Exception as e:
    print('Error during prediction:', e)
    traceback.print_exc()
    raise SystemExit(1)
