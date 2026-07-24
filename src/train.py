from pathlib import Path

import joblib
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

# Project root
project_root = Path(__file__).resolve().parent.parent

# Load dataset
data_path = project_root / "data" / "raw" / "iris.csv"
df = pd.read_csv(data_path)

# Features and target
X = df.drop("target", axis=1)
y = df["target"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LogisticRegression(max_iter=200)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy : {accuracy:.4f}")

# Save model
model_path = project_root / "models" / "model.pkl"

joblib.dump(model, model_path)

print("Model saved successfully!")