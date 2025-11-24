import traceback
from flask import Flask, request, jsonify, send_from_directory
import pandas as pd
import numpy as np
import joblib
import shap
from lime.lime_tabular import LimeTabularExplainer
import os

app = Flask(__name__)

# Load models and training data for explainers
import pickle
model = joblib.load('random_forest_model.joblib')
df = pd.read_csv('heart.csv')
df = df.drop(['id', 'dataset'], axis=1)
df = df.dropna()
df['num'] = (df['num'] != 0).astype(int)
X = df.drop('num', axis=1)
y = df['num']
X = pd.get_dummies(X)
# Load model columns for consistent prediction
with open('model_columns.pkl', 'rb') as f:
    model_columns = pickle.load(f)

# Prepare LIME explainer
lime_explainer = LimeTabularExplainer(
    training_data=np.array(X),
    feature_names=X.columns,
    class_names=['No Disease', 'Disease'],
    mode='classification'
)

# Prepare SHAP explainer
shap_explainer = shap.TreeExplainer(model)
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        input_df = pd.DataFrame([data])
        input_df = pd.get_dummies(input_df)
        input_df = input_df.reindex(columns=model_columns, fill_value=0)
        pred = int(model.predict(input_df)[0])
        proba = float(model.predict_proba(input_df)[0][1])
        # LIME explanation
        lime_exp = lime_explainer.explain_instance(
            data_row=input_df.values[0],
            predict_fn=model.predict_proba
        )
        lime_dict = {k: float(v) for k, v in lime_exp.as_list()}
        # SHAP explanation
        shap_values = shap_explainer.shap_values(input_df)
        def to_scalar(val):
            if isinstance(val, (np.ndarray, list)):
                return float(val[0]) if len(val) == 1 else float(np.array(val).flatten()[0])
            return float(val)
        if isinstance(shap_values, list):
            shap_imp = {k: to_scalar(v) for k, v in zip(model_columns, shap_values[0][0])}
        else:
            shap_imp = {k: to_scalar(v) for k, v in zip(model_columns, shap_values[0])}
        return jsonify({
            'prediction': pred,
            'probability': proba,
            'lime': lime_dict,
            'shap': shap_imp
        })
    except Exception as e:
        print('ERROR in /predict:', e)
        traceback.print_exc()
        # Always return a 'prediction' key, even on error
        return jsonify({
            'prediction': None,
            'probability': None,
            'lime': None,
            'shap': None,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500
if __name__ == "__main__":
    app.run(debug=True)