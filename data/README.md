# Dataset Information

## Dataset Name
Pima Indians Diabetes Dataset

## Overview
This project uses the Pima Indians Diabetes Dataset for diabetes risk prediction using machine learning algorithms.

The dataset contains 768 records and 8 input features.

## Dataset Features

1. Pregnancies
2. Glucose
3. BloodPressure
4. SkinThickness
5. Insulin
6. BMI
7. DiabetesPedigreeFunction
8. Age

## Target Variable
The target variable is `class`:

- 0 = Negative
- 1 = Positive

## Dataset Distribution

- Total records: 768
- Negative cases: 500
- Positive cases: 268

## Data Preprocessing

The following steps are performed in the project notebook:

- Dataset inspection and statistical analysis.
- Duplicate record checking.
- Identification of zero-coded missing values.
- Conversion of selected zero values into missing values (NaN).
- Median imputation through a machine learning pipeline.
- Stratified 80/20 training and testing split.

Zero values in the following features are treated as missing:

- Glucose
- BloodPressure
- SkinThickness
- Insulin
- BMI

## Dataset Source

The dataset is loaded from:

https://github.com/jbrownlee/Datasets/blob/master/pima-indians-diabetes.data.csv

## Important Note

This dataset is used for academic research and educational purposes. The model is not intended for medical diagnosis or clinical decision-making.
