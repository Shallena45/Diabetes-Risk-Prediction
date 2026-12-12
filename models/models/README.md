
# Trained Machine Learning Model

This folder contains the trained machine learning model used by the Diabetes Risk Prediction application.

## Model File

`diabetes_risk_model.joblib`

The file stores a serialized model bundle containing:

- Trained machine learning pipeline
- Prediction threshold
- Input feature names
- Zero-coded missing-value columns
- Valid input ranges
- Model name
- Test evaluation metrics
- Confidence intervals
- Scikit-learn version

## Model Information

| Property | Value |
|---|---|
| Model Type | Scikit-learn Pipeline |
| Scikit-learn Version | 1.6.1 |
| Prediction Threshold | 0.25 |
| Input Features | 8 |

## Input Features

1. Pregnancies
2. Glucose
3. BloodPressure
4. SkinThickness
5. Insulin
6. BMI
7. DiabetesPedigreeFunction
8. Age

## Usage

The Streamlit application loads this model automatically from:

`models/diabetes_risk_model.joblib`

## Important Note

This model is intended for academic research and educational demonstration only. Its predictions should not be used as a medical diagnosis.

