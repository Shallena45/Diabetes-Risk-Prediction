
import pandas as pd
import numpy as np

# Dataset source
DATASET_URL = (
    "https://raw.githubusercontent.com/"
    "jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
)

# Dataset column names
COLUMNS = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
    "class"
]

# Columns where zero represents missing information
ZERO_COLS = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]


def load_dataset():
    """
    Load the Pima Indians Diabetes dataset.

    Returns:
        X: Input features
        y: Target labels
    """

    df = pd.read_csv(
        DATASET_URL,
        header=None,
        names=COLUMNS
    )

    # Separate input features and target
    X = df.drop(columns=["class"]).apply(
        pd.to_numeric,
        errors="coerce"
    ).copy()

    # Convert target labels into 0 and 1
    yraw = df["class"].astype(str).str.lower().str.strip()

    y = yraw.map(
        lambda v: 1 if (
            v in [
                "1", "yes", "true",
                "tested_positive", "positive", "diabetic"
            ]
            or "positive" in v
            or "diabet" in v
        ) else 0
    ).astype(int)

    return X, y


def clean_zeros(data):
    """
    Replace zero values in selected columns with NaN.

    These values will later be handled by median imputation.
    """

    data = data.copy()

    data[ZERO_COLS] = data[ZERO_COLS].replace(
        0,
        np.nan
    )

    return data
