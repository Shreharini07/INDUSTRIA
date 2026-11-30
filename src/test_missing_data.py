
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
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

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
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Load trained model
saved = joblib.load("models/baseline_model.pkl")
model = saved["model"]

sensor_columns = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

results = []

# Test different missing-data levels
for missing_rate in [0.10, 0.20, 0.30, 0.40]:

    X_damaged = X_test.copy()

    rng = np.random.default_rng(42)

    mask = rng.random(
        (len(X_damaged), len(sensor_columns))
    ) < missing_rate

    X_damaged[sensor_columns] = (
    X_damaged[sensor_columns]
    .astype(float)
    .mask(mask)
)

    # Impute missing values using training data only
    imputer = SimpleImputer(strategy="median")
    imputer.fit(X_train[sensor_columns])

    X_damaged.loc[:, sensor_columns] = imputer.transform(
        X_damaged[sensor_columns]
    )

    predictions = model.predict(X_damaged)

    results.append({
        "missing_rate": missing_rate * 100,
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
    "reports/missing_data_results.csv",
    index=False
)

print("\n--- MISSING SENSOR DATA STRESS TEST ---")
print(results_df.round(4))

print("\nResults saved successfully!")
