
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("data/raw/ai4i2020.csv")

# Failure mode columns
fault_columns = ["TWF", "HDF", "PWF", "OSF", "RNF"]

# Keep records containing exactly one failure mode
fault_data = df[df[fault_columns].sum(axis=1) == 1].copy()

# Assign failure type as target
fault_data["Fault_Type"] = (
    fault_data[fault_columns]
    .idxmax(axis=1)
)

# Sensor features
features = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

X = fault_data[features]
y = fault_data["Fault_Type"]

# Select one fault type to exclude
unseen_fault = "TWF"

# Split known and unseen fault records
known_data = fault_data[
    fault_data["Fault_Type"] != unseen_fault
]

unseen_data = fault_data[
    fault_data["Fault_Type"] == unseen_fault
]

X_known = known_data[features]
y_known = known_data["Fault_Type"]

X_train, X_test, y_train, y_test = train_test_split(
    X_known,
    y_known,
    test_size=0.2,
    random_state=42,
    stratify=y_known
)

# Train only on known fault types
model = RandomForestClassifier(
    n_estimators=200,
    class_weight="balanced",
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate on known fault types
known_predictions = model.predict(X_test)

print("\n--- KNOWN FAULT PERFORMANCE ---")
print(classification_report(
    y_test,
    known_predictions,
    zero_division=0
))

# Test on completely unseen fault type
X_unseen = unseen_data[features]
unseen_predictions = model.predict(X_unseen)

print("\n--- UNSEEN FAULT TEST ---")
print("Unseen fault type:", unseen_fault)
print("Number of unseen fault records:", len(X_unseen))

print("\nPredicted fault distribution:")
print(pd.Series(unseen_predictions).value_counts())

# Save unseen fault results
results = pd.DataFrame({
    "actual_fault": unseen_fault,
    "predicted_fault": unseen_predictions
})

results.to_csv(
    "reports/unseen_fault_results.csv",
    index=False
)

print("\nResults saved successfully!")
