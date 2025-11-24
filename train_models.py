import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load and preprocess the UCI Heart Disease dataset
# Drop 'id' and 'dataset', convert 'num' to binary
df = pd.read_csv('heart.csv')
df = df.drop(['id', 'dataset'], axis=1)
df = df.dropna()
df['num'] = (df['num'] != 0).astype(int)  # 0: no disease, 1: disease
X = df.drop('num', axis=1)
y = df['num']
X = pd.get_dummies(X)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Logistic Regression
logreg = LogisticRegression(max_iter=1000, random_state=42)
logreg.fit(X_train, y_train)
y_pred_logreg = logreg.predict(X_test)
logreg_train_acc = logreg.score(X_train, y_train)
logreg_test_acc = accuracy_score(y_test, y_pred_logreg)
print(f"Logistic Regression - Train Accuracy: {logreg_train_acc:.3f}, Test Accuracy: {logreg_test_acc:.3f}")

# Save logistic regression model
joblib.dump(logreg, 'logistic_regression_model.joblib')

# Random Forest Classifier
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
rf_train_acc = rf.score(X_train, y_train)
rf_test_acc = accuracy_score(y_test, y_pred_rf)
print(f"Random Forest - Train Accuracy: {rf_train_acc:.3f}, Test Accuracy: {rf_test_acc:.3f}")

# Save random forest model
joblib.dump(rf, 'random_forest_model.joblib')

# Save columns for consistent prediction
import pickle
with open('model_columns.pkl', 'wb') as f:
	pickle.dump(X.columns.tolist(), f)
