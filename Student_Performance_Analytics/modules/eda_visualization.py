"""Module 2: exploratory summaries and Matplotlib visualizations."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

def create_visualizations(df: pd.DataFrame, output_dir: str | Path) -> list[str]:
    """Save the three core project charts and return their file paths."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    saved = []

    charts = [
        ("gpa_distribution.png", "Student GPA Distribution",
         lambda: plt.hist(df["GPA"], bins=20, edgecolor="black"),
         "GPA", "Number of Students"),
        ("study_time_vs_gpa.png", "Weekly Study Time vs GPA",
         lambda: plt.scatter(df["StudyTimeWeekly"], df["GPA"], alpha=0.6),
         "Weekly Study Hours", "GPA"),
        ("absences_vs_gpa.png", "Absences vs GPA",
         lambda: plt.scatter(df["Absences"], df["GPA"], alpha=0.6),
         "Number of Absences", "GPA"),
    ]

    for filename, title, draw, xlabel, ylabel in charts:
        plt.figure(figsize=(8, 5))
        draw()
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.tight_layout()
        path = out / filename
        plt.savefig(path, dpi=150)
        plt.close()
        saved.append(str(path))
    return saved
