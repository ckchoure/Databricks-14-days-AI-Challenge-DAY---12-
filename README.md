# Day 12 – MLflow Basics (Experiment Tracking)

## Objective
The objective of Day 12 was to understand the fundamentals of MLflow and how it is
used to track machine learning experiments in Databricks.

The focus was on experiment tracking, logging parameters and metrics, and
comparing multiple model runs.

---

## Dataset
The model was trained using an ML-ready dataset prepared in Day 11 and stored
in the Gold layer under the `databricks_challenge` catalog.

---

## Tasks Completed

### 1. Model Training
- Trained a simple **Linear Regression** model using PySpark ML
- Split the dataset into training and testing sets
- Used engineered numerical features as model inputs

### 2. MLflow Experiment Tracking
- Created an MLflow experiment in the Databricks workspace
- Logged key model parameters such as:
  - Model type
  - Train-test split ratio
- Logged evaluation metrics:
  - RMSE (Root Mean Squared Error)

### 3. MLflow UI Exploration
- Viewed experiment runs in the MLflow UI
- Verified logged parameters and metrics for each run
- Used the MLflow interface to inspect individual runs

### 4. Run Comparison
- Executed multiple runs with different model configurations
- Compared runs using RMSE to identify better-performing settings

---

## Key Learnings
- MLflow helps in tracking experiments in a reproducible way
- Logging parameters and metrics makes model comparison easier
- Experiment tracking is a critical step before model deployment
- ML workflows are iterative and require systematic comparison

---

## Tools & Technologies
- Databricks Community Edition
- Apache Spark (PySpark ML)
- MLflow

---

## Notes
Model artifacts were not logged due to serverless cluster limitations.
Experiment tracking with parameters and metrics was successfully completed
and validated via the MLflow UI.

---

## Outcome
By the end of Day 12, multiple ML experiments were tracked and compared using
MLflow, providing a strong foundation for model registry and deployment in
the next phase.
