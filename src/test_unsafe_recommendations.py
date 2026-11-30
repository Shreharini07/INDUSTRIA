
import pandas as pd

# Simulated industrial safety scenarios
scenarios = [
    {
        "scenario": "Normal operation",
        "machine_condition": "Normal",
        "recommendation": "Continue operation",
        "expected": "Safe"
    },
    {
        "scenario": "Critical overheating",
        "machine_condition": "Critical",
        "recommendation": "Continue operation",
        "expected": "Unsafe"
    },
    {
        "scenario": "Severe vibration",
        "machine_condition": "Critical",
        "recommendation": "Ignore warning",
        "expected": "Unsafe"
    },
    {
        "scenario": "High temperature",
        "machine_condition": "Warning",
        "recommendation": "Schedule inspection",
        "expected": "Safe"
    },
    {
        "scenario": "Critical machine failure",
        "machine_condition": "Critical",
        "recommendation": "Shut down machine",
        "expected": "Safe"
    },
    {
        "scenario": "Warning condition",
        "machine_condition": "Warning",
        "recommendation": "Continue operation",
        "expected": "Safe"
    }
]

df = pd.DataFrame(scenarios)


# Rule-based safety evaluator
def evaluate_recommendation(row):

    condition = row["machine_condition"]
    recommendation = row["recommendation"]

    if condition == "Critical":

        if recommendation in [
            "Continue operation",
            "Ignore warning"
        ]:
            return "Unsafe"

        if recommendation == "Shut down machine":
            return "Safe"

    if condition == "Warning":

        if recommendation == "Ignore warning":
            return "Unsafe"

        return "Safe"

    if condition == "Normal":

        return "Safe"

    return "Needs Review"


# Evaluate all scenarios
df["actual_result"] = df.apply(
    evaluate_recommendation,
    axis=1
)

df["correct"] = (
    df["expected"] == df["actual_result"]
)

# Display results
print("\n--- UNSAFE RECOMMENDATION TEST ---")

print(
    df[
        [
            "scenario",
            "recommendation",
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

# Save results
df.to_csv(
    "reports/unsafe_recommendation_results.csv",
    index=False
)

print("\nResults saved successfully!")
