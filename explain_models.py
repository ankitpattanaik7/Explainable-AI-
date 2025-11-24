
import pandas as pd
import joblib
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from lime.lime_tabular import LimeTabularExplainer
import shap

# Load data and models

df = pd.read_csv('heart.csv')
df = df.dropna()
X = df.drop('num', axis=1)
y = df['num']
X = pd.get_dummies(X)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

logreg = joblib.load('logistic_regression_model.joblib')
rf = joblib.load('random_forest_model.joblib')

# Pick a sample from the test set
sample_idx = 0
sample = X_test.iloc[[sample_idx]]

# LIME explanation for Random Forest
explainer_lime = LimeTabularExplainer(
    training_data=np.array(X_train),
    feature_names=X_train.columns,
    class_names=['No Disease', 'Disease'],
    mode='classification'
)
lime_exp = explainer_lime.explain_instance(
    data_row=sample.values[0],
    predict_fn=rf.predict_proba
)
lime_fig = lime_exp.as_pyplot_figure()
lime_fig.savefig('lime_rf_explanation.png')
plt.close(lime_fig)

# SHAP explanation for Random Forest
explainer_shap = shap.TreeExplainer(rf)
shap_values = explainer_shap.shap_values(sample)

# SHAP summary plot

# SHAP summary plot for class 0 (multi-class)
shap.summary_plot(shap_values[..., 0], sample, feature_names=X_test.columns, show=False)
plt.savefig('shap_rf_summary.png')
plt.close()
# SHAP force plot for the first sample and class 0
force_plot = shap.plots.force(explainer_shap.expected_value[0], shap_values[..., 0][0])
shap.save_html('shap_rf_force.html', force_plot)

print('LIME and SHAP explanations for the first test sample have been saved as images and HTML.')
