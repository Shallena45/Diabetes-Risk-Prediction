# Diabetes Risk Prediction Using Machine Learning

A Research and Development project exploring machine learning techniques for predicting diabetes risk using patient health measurements.

## 1. Project Overview

Diabetes is a chronic health condition that can sometimes remain undetected until complications develop. Early identification of individuals who may be at risk can help determine who should undergo further medical testing.

This project aims to develop and evaluate machine learning models that predict whether a patient is diabetic or non-diabetic based on eight health-related measurements.

In addition to developing a prediction model, this research investigates how data preprocessing, algorithm selection, hyperparameter tuning, feature scaling, feature selection, class imbalance handling, and decision threshold selection affect model performance.

**Project Track:** Track A – Research and Development (R&D)

## 2. Problem Statement

The objective is to explore whether machine learning can identify patterns in basic patient health measurements that are associated with diabetes.

The research focuses on understanding how different machine learning techniques and experimental configurations influence diabetes prediction performance.

### Research Question

How do missing-value handling, algorithm choice, regularization and tuning, feature scaling, feature selection, class imbalance handling, and decision threshold selection affect the performance of a diabetes prediction model?

### Hypothesis

- Lowering the decision threshold below 0.5 will increase recall for diabetic patients but may reduce precision.
- Replacing impossible zero values with appropriately imputed values will improve the model's ROC-AUC compared with leaving those values unchanged.

## 3. Dataset Description

This project uses the **Pima Indians Diabetes Dataset**, a publicly available research dataset.

**Dataset source:** [OpenML – Pima Indians Diabetes Dataset](https://www.openml.org/d/37)

Dataset information:

| Attribute | Description |
|---|---|
| Total records | 768 patients |
| Input features | 8 numerical features |
| Negative cases | 500 |
| Positive cases | 268 |
| Target variable | Diabetes (0 or 1) |

### Input Features

1. Pregnancies
2. Glucose
3. Blood Pressure
4. Skin Thickness
5. Insulin
6. BMI
7. Diabetes Pedigree Function
8. Age

**Target Variable:**
- 0 – Non-diabetic
- 1 – Diabetic

### Data Preprocessing

The dataset will be examined for:
- Missing values represented by impossible zero values.
- Duplicate records.
- Potential outliers.
- Feature distributions and correlations.

Missing values will be handled using appropriate imputation techniques during the experiments.

## 4. Project Objectives

The main objectives are:

- Clean and explore the Pima Indians Diabetes Dataset.
- Develop baseline machine learning models.
- Train and tune a Random Forest classifier.
- Compare multiple classification algorithms.
- Conduct seven controlled experiments.
- Evaluate model performance using appropriate classification metrics.
- Identify the best-performing experimental configuration.
- Save the selected model.
- Develop a simple interactive prediction application.

## 5. Methodology

The project follows a structured machine learning workflow:

1. Data collection and understanding.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis (EDA).
4. Stratified train-test splitting.
5. Baseline model development.
6. Machine learning model training.
7. Repeated stratified cross-validation.
8. Hyperparameter tuning and regularization.
9. Seven controlled experiments.
10. Model evaluation and comparison.
11. Model saving and application development.

### Machine Learning Algorithms

The following algorithms will be investigated:

- Logistic Regression
- Decision Tree
- Random Forest
- Naive Bayes
- Support Vector Machine (SVM)
- Voting Ensemble

Random Forest will be the main model used for the planned experiments.

## 6. Research Experiments

The research consists of seven experiments, each conducted using three random seeds.

| Experiment | Description |
|---|---|
| E1 – Missing Values | Investigating the effect of missing-value handling and imputation. |
| E2 – Algorithms | Comparing different machine learning classification algorithms. |
| E3 – Tuning and Regularization | Investigating hyperparameter tuning, regularization, and overfitting. |
| E4 – Feature Scaling | Evaluating the effect of feature scaling. |
| E5 – Feature Selection, PCA and Ablation | Investigating feature importance, dimensionality reduction, and the contribution of individual features. |
| E6 – Class Imbalance | Evaluating techniques for handling imbalanced classes. |
| E7 – Decision Threshold | Investigating how different decision thresholds affect precision and recall. |

## 7. Model Evaluation

The models will be evaluated using the following metrics:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC
- Confusion Matrix

Recall for the diabetic class is particularly important because failing to identify a diabetic patient is a significant concern.

### Experimental Setup

- Training and testing split: Stratified 80/20.
- Cross-validation: Repeated stratified 5-fold cross-validation on the training data.
- Random seeds: 3.
- Testing: The held-out test set will be used only for final evaluation.
- Preprocessing: Imputation, scaling, and feature selection will be fitted using training data only.
- Threshold selection: The decision threshold will be selected using validation data.

### Proposed Success Targets

| Evaluation Metric | Target |
|---|---:|
| ROC-AUC | ≥ 0.80 |
| Diabetic-class Recall | ≥ 0.70 |
| F1-score | ≥ 0.65 |

These are research targets, not guaranteed results. Experimental findings will determine whether they are achieved.

## 8. Technologies and Tools

The project uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Model development and experimentation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning and evaluation |
| Imbalanced-learn | Class imbalance experiments |
| Streamlit / Gradio | Interactive prediction application |
| GitHub | Version control and project collaboration |

## 9. Planned Application

A small interactive application will be developed using Streamlit or Gradio.

The application will:

- Accept eight health-related measurements.
- Load the saved machine learning model.
- Generate a diabetes prediction.
- Display the predicted risk probability.
- Clearly explain that predictions are not medical diagnoses.

The application is planned for deployment through Streamlit Community Cloud or Hugging Face Spaces.

## 10. Repository Structure

```text
Diabetes-Risk-Prediction/
│
├── app/
│   └── Streamlit application
│
├── data/
│   └── Dataset documentation and download instructions
│
├── models/
│   └── Saved machine learning models
│
├── notebooks/
│   └── Google Colab / Jupyter notebooks
│
├── src/
│   └── Reusable Python modules
│
├── reports/
│   └── Project proposal and research documentation
│
├── README.md
├── requirements.txt
└── .gitignore
```

Additional folders and files will be added as the research experiments and application development progress.

## 11. Team Members and Responsibilities

**Ilma Shahzad – 4638 (Team Lead)**

- Data cleaning and Exploratory Data Analysis.
- Model training and tuning.
- Experiments E1–E4.
- Coordination of project submissions.

**Shallena – 4661**

- Model evaluation and error analysis.
- Train-test split and evaluation metrics.
- Experiments E5–E7.
- Saved model and application development.

Both team members will review each other's code and maintain an understanding of the complete project.

## 12. Project Limitations

- The dataset contains only 768 patient records.
- The dataset represents adult women from one population.
- Results may not generalize to other populations.
- The relatively small test set may cause performance variation.
- Predictions depend on the quality and characteristics of the available data.

## 13. Privacy and Medical Disclaimer

The project uses a publicly available, anonymized research dataset.

This application is developed for educational and research purposes only. It is not a medical diagnostic system and must not be used as a substitute for professional medical advice, diagnosis, or treatment.

## 14. References

1. Smith et al. (1988). *Using the ADAP Learning Algorithm to Forecast the Onset of Diabetes Mellitus.*
2. Battineni et al. (2019). *Comparative Machine-Learning Approach: A Follow-Up Study on Type 2 Diabetes Predictions by Cross-Validation Methods.*
3. Isnan, Elwirehardja and Pardamean (2024). Research on data preprocessing techniques for diabetes prediction.
4. Pima Indians Diabetes Dataset – [OpenML](https://www.openml.org/d/37).


Diabetes-Risk-Prediction/
│
├── app/
│   ├── app.py
│   └── README.md
│
├── data/
│   └── README.md
│
├── models/
│   ├── diabetes_risk_model.joblib
│   └── README.md
│
├── notebooks/
│   ├── Diabetes_Risk_Prediction_Complete_Updated.ipynb
│   └── README.md
│
├── reports/
│   ├── Diabetes_Risk_Prediction_Proposal.pdf
│   └── README.md
│
├── src/
│   ├── preprocessing.py
│   └── README.md
│
├── .gitignore
├── requirements.txt
└── README.md



## Web Application

The project includes a Streamlit web application that allows users to enter patient health indicators and receive a machine-learning-based diabetes risk estimate.

### Application Features
- Eight patient input indicators.
- Input validation.
- Missing-value handling.
- Diabetes probability estimation.
- Low Risk and High Risk classification.
- Prediction history.

### Running the Application

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app/app.py
```

### Model Details
- Model: Scikit-learn Pipeline
- Scikit-learn version: 1.6.1
- Prediction threshold: 0.25
- Dataset: Pima Indians Diabetes Dataset

### Disclaimer
This project is intended for academic research and educational purposes only. It is not a medical diagnostic tool.
