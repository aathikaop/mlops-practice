from pathlib import Path

import joblib
import pandas as pd

project_root = Path(__file__).resolve().parent.parent

model_path = project_root / "models" / "model.pkl"

model = joblib.load(model_path)

sample = pd.DataFrame([
    [5.1, 3.5, 1.4, 0.2]
], columns=[
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)"
])

prediction = model.predict(sample)

species = {
    0: "Setosa",
    1: "Versicolor",
    2: "Virginica"
}

print("Predicted Flower :", species[prediction[0]])