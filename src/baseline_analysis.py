
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/raw/ai4i2020.csv")

features = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

X = pd.get_dummies(
    df[features],
    columns=["Type"],
    dtype=int
)

y = df["Machine failure"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

saved = joblib.load("models/baseline_model.pkl")
model = saved["model"]

predictions = model.predict(X_test)

results = pd.DataFrame([{
    "accuracy": accuracy_score(y_test, predictions),
    "precision": precision_score(y_test, predictions),
    "recall": recall_score(y_test, predictions),
    "f1_score": f1_score(y_test, predictions)
}])

results.to_csv("reports/baseline_metrics.csv", index=False)

print("Baseline metrics saved!")
print(results.round(4))
