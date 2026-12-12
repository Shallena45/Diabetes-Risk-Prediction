
# Source Code

This folder contains the Python source code used for data preparation and preprocessing in the Diabetes Risk Prediction project.

## Files

### preprocessing.py

This module handles the initial dataset preparation.

Its main functions include:

- Loading the Pima Indians Diabetes Dataset.
- Separating input features and target labels.
- Identifying zero values that represent missing medical measurements.
- Replacing those zero values with missing-value indicators (NaN).

## Missing Value Handling

In the dataset, zero values in the following columns are treated as missing:

- Glucose
- BloodPressure
- SkinThickness
- Insulin
- BMI

These values are handled during preprocessing rather than treated as actual medical measurements.

## Dataset

The module uses the Pima Indians Diabetes Dataset, containing 768 records and 8 input features.

## Purpose

The preprocessing module provides reusable data preparation functionality for the machine learning experiments.

