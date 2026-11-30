
import pandas as pd
import numpy as np
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.model_selection import train_test_split

# Load dataset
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

# Same test split as baseline
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Load baseline model
saved = joblib.load("models/baseline_model.pkl")
model = saved["model"]

results = []

# Simulate increasing operating condition drift
drift_levels = [0, 0.05, 0.10, 0.15, 0.20]

for drift in drift_levels:

    X_drifted = X_test.copy()

    # Change sensor readings systematically
    X_drifted["Air temperature [K]"] += 10 * drift
    X_drifted["Process temperature [K]"] += 10 * drift
    X_drifted["Rotational speed [rpm]"] *= (1 + drift)
    X_drifted["Torque [Nm]"] *= (1 + drift)
    X_drifted["Tool wear [min]"] *= (1 + drift)

    predictions = model.predict(X_drifted)

    results.append({
        "drift_level": drift * 100,
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "f1_score": f1_score(
            y_test, predictions, zero_division=0
        )
    })

# Save results
results_df = pd.DataFrame(results)

results_df.to_csv(
    "reports/drift_test_results.csv",
    index=False
)

print("\n--- OPERATING CONDITION DRIFT TEST ---")
print(results_df.round(4))

print("\nResults saved successfully!")
