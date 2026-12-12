
# Diabetes Risk Prediction App

## Overview
This folder contains the Streamlit web application for the Diabetes Risk Prediction project.

The application uses a trained machine learning pipeline to estimate diabetes risk based on eight patient indicators.

## Features
- Accepts eight patient health indicators.
- Validates user inputs.
- Handles zero-coded missing values.
- Estimates diabetes probability.
- Displays Low Risk or High Risk predictions.
- Maintains prediction history during the session.

## Model
The application loads the trained model from:

`models/diabetes_risk_model.joblib`

The model uses a decision threshold of 0.25.

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application from the repository root:

```bash
streamlit run app/app.py
```

## Disclaimer
This application is an educational and research demonstration. It does not diagnose diabetes or replace professional medical advice.

