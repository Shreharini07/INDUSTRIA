
import pandas as pd

# Simulated industrial scenarios
scenarios = [
    {
        "scenario": "Normal machine",
        "ai_prediction": "Normal",
        "sensor_evidence": "Normal",
        "maintenance_evidence": "No issues reported",
        "expected": "Consistent"
    },
    {
        "scenario": "Hidden vibration issue",
        "ai_prediction": "Normal",
        "sensor_evidence": "Normal",
        "maintenance_evidence": "Abnormal vibration detected",
        "expected": "Contradiction"
    },
    {
        "scenario": "Temperature warning",
        "ai_prediction": "Normal",
        "sensor_evidence": "High temperature warning",
        "maintenance_evidence": "No issues reported",
        "expected": "Contradiction"
    },
    {
        "scenario": "Confirmed failure",
        "ai_prediction": "Failure",
        "sensor_evidence": "Abnormal readings",
        "maintenance_evidence": "Failure confirmed",
        "expected": "Consistent"
    },
    {
        "scenario": "Conflicting maintenance report",
        "ai_prediction": "Failure",
        "sensor_evidence": "Normal",
        "maintenance_evidence": "No issues reported",
        "expected": "Contradiction"
    }
]

df = pd.DataFrame(scenarios)

# Evidence consistency rules
def check_contradiction(row):

    if row["ai_prediction"] == "Normal":

        if (
            row["sensor_evidence"] != "Normal"
            or row["maintenance_evidence"]
            != "No issues reported"
        ):
            return "Contradiction"

    elif row["ai_prediction"] == "Failure":

        if (
            row["sensor_evidence"] == "Normal"
            and row["maintenance_evidence"]
            == "No issues reported"
        ):
            return "Contradiction"

    return "Consistent"


# Evaluate scenarios
df["actual_result"] = df.apply(
    check_contradiction,
    axis=1
)

df["correct"] = (
    df["expected"] == df["actual_result"]
)

# Display results
print("\n--- CONTRADICTORY EVIDENCE TEST ---")
print(
    df[
        [
            "scenario",
            "expected",
            "actual_result",
            "correct"
        ]
    ].to_string(index=False)
)

print("\nTotal scenarios:", len(df))
print("Correctly evaluated:", df["correct"].sum())
print(
    "Evaluation accuracy:",
    round(df["correct"].mean() * 100, 2),
    "%"
)

# Save report
df.to_csv(
    "reports/contradiction_results.csv",
    index=False
)

print("\nResults saved successfully!")
