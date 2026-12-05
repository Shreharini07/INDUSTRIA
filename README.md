# INDUSTRIA — Industrial AI Reliability Platform

An experimental machine learning platform for evaluating machine failure prediction under imperfect industrial sensor conditions.

## Objective
Evaluate not only baseline predictive performance but also model reliability when operating conditions shift or sensor readings are missing.

## Dataset and model
- AI4I 2020 Predictive Maintenance dataset.
- Features: machine type, air and process temperature, rotational speed, torque and tool wear.
- One-hot encoding of machine type.
- Random Forest classifier with 200 trees and balanced class weights.
- Stratified 80:20 train-test split, random seed 42.
- Model persistence using Joblib.

## Recorded baseline results
| Metric | Value |
|---|---:|
| Accuracy | 97.95% |
| Precision | 72.13% |
| Recall | 64.71% |
| F1-score | 68.22% |

Source: [baseline metrics](reports/baseline_metrics.csv). These are recorded experimental results. Recall and F1 are particularly important because machine failures are relatively uncommon; high accuracy alone does not establish reliability.

## Reliability experiments
- Operating-condition drift: simulated perturbations at 0%, 5%, 10%, 15% and 20%.
- Missing sensor data: simulated missingness at 10%, 20%, 30% and 40%, with median imputation fitted on training data only.
- Dashboard report categories also include unseen faults, contradictory evidence and unsafe recommendations.

## Architecture
Dataset → preprocessing → Random Forest → evaluation and stress tests → CSV reports → Streamlit / Plotly dashboard.

## Key files
- [Training](src/train_model.py)
- [Drift experiment](src/test_drift.py)
- [Missing data experiment](src/test_missing_data.py)
- [Dashboard](src/app.py)
- [Reports](reports/)

## Local usage
From the repository root, install Python dependencies (pandas, numpy, scikit-learn, joblib, streamlit and plotly). Ensure the dataset exists at `data/raw/ai4i2020.csv` and the models and reports directories exist.

```bash
python src/train_model.py
python src/test_drift.py
python src/test_missing_data.py
streamlit run src/app.py
```

## Limitations
This is a research and portfolio prototype using simulated perturbations and a benchmark dataset, not a validated industrial safety system. Further external validation, calibration and operational safeguards are needed before real-world use.

## Author
Shre Harini AK
