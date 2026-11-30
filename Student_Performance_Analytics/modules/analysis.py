"""Module 3: descriptive statistics, correlation, regression and screening flags."""
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def calculate_statistics(df: pd.DataFrame) -> dict:
    """Calculate project-level summary statistics and Pearson correlations."""
    n = int(len(df))
    gpa = df["GPA"]
    r_study, p_study = stats.pearsonr(df["StudyTimeWeekly"], gpa)
    r_abs, p_abs = stats.pearsonr(df["Absences"], gpa)

    return {
        "n_students": n,
        "mean_gpa": float(gpa.mean()),
        "gpa_sample_variance": float(gpa.var(ddof=1)),
        "mean_study_hours_weekly": float(df["StudyTimeWeekly"].mean()),
        "mean_absences": float(df["Absences"].mean()),
        "study_time_gpa_correlation": float(r_study),
        "study_time_gpa_p_value": float(p_study),
        "absences_gpa_correlation": float(r_abs),
        "absences_gpa_p_value": float(p_abs),
    }

def fit_study_time_regression(df: pd.DataFrame, random_state: int = 42) -> tuple[LinearRegression, dict]:
    """Fit GPA ~ weekly study time and evaluate on a held-out test set."""
    X = df[["StudyTimeWeekly"]]
    y = df["GPA"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=random_state
    )
    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {
        "slope": float(model.coef_[0]),
        "intercept": float(model.intercept_),
        "r2": float(r2_score(y_test, predictions)),
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(np.sqrt(mean_squared_error(y_test, predictions))),
        "test_records": int(len(y_test)),
    }
    return model, metrics

def add_screening_flags(
    df: pd.DataFrame, gpa_threshold: float = 1.5, absence_threshold: int = 10
) -> pd.DataFrame:
    """
    Add a transparent experimental screening category.

    High: GPA below threshold AND absences at/above threshold.
    Medium: exactly one condition is met.
    Lower: neither condition is met.

    These are configurable project thresholds, not validated institutional rules
    or a clinical/official determination of student risk.
    """
    if not 0 <= gpa_threshold <= 4:
        raise ValueError("gpa_threshold must be between 0 and 4.")
    if absence_threshold < 0:
        raise ValueError("absence_threshold cannot be negative.")

    result = df.copy()
    low_gpa = result["GPA"] < gpa_threshold
    high_absence = result["Absences"] >= absence_threshold
    result["RiskLevel"] = np.select(
        [low_gpa & high_absence, low_gpa | high_absence],
        ["High", "Medium"],
        default="Lower",
    )
    return result
