"""Module 1: load and validate the student-performance CSV."""
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"StudentID", "StudyTimeWeekly", "Absences", "GPA"}
NUMERIC_RANGES = {
    "StudyTimeWeekly": (0, 168),  # hours cannot exceed hours in a week
    "Absences": (0, None),
    "GPA": (0, 4),
}

def load_data(csv_path: str | Path) -> pd.DataFrame:
    """Load CSV, validate required columns and numeric ranges, and remove duplicate rows."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path.resolve()}")

    df = pd.read_csv(path)
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")

    df = df.drop_duplicates().copy()

    for column in REQUIRED_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    if df[list(REQUIRED_COLUMNS)].isna().any().any():
        bad = df[list(REQUIRED_COLUMNS)].isna().sum()
        bad = bad[bad > 0].to_dict()
        raise ValueError(f"Missing or non-numeric values in required columns: {bad}")

    for column, (minimum, maximum) in NUMERIC_RANGES.items():
        invalid = df[column] < minimum
        if maximum is not None:
            invalid |= df[column] > maximum
        if invalid.any():
            raise ValueError(
                f"{column} contains {int(invalid.sum())} value(s) outside "
                f"the accepted range [{minimum}, {maximum if maximum is not None else 'no upper limit'}]."
            )

    if df.empty:
        raise ValueError("The dataset contains no usable rows.")

    return df.reset_index(drop=True)
