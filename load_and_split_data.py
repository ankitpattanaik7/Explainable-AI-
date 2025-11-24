import pandas as pd
from sklearn.model_selection import train_test_split

# Load the UCI Heart Disease dataset (assume file is named 'heart.csv' in the same directory)
df = pd.read_csv('heart.csv')

# Handle missing values (drop rows with missing values)
df = df.dropna()

# Split the data into features and target (assuming 'target' is the label column)
X = df.drop('target', axis=1)
y = df['target']

# Split into train and test sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Show the first 5 rows of the processed data
print(df.head())
