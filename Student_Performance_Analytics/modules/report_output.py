"""Module 6: save a readable text report and student screening CSV."""
from pathlib import Path
import pandas as pd

def save_outputs(
    output_dir: str | Path,
    statistics: dict,
    regression_metrics: dict,
    risk_df: pd.DataFrame,
    ai_insights: str | None = None,
    chart_paths: list[str] | None = None,
) -> dict:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    report_path = out / "report.txt"
    risk_counts = risk_df["RiskLevel"].value_counts().to_dict()
    with report_path.open("w", encoding="utf-8") as f:
        f.write("AI-POWERED STUDENT PERFORMANCE ANALYTICS\n")
        f.write("=" * 44 + "\n\n")
        f.write("DATASET SUMMARY\n")
        for key, value in statistics.items():
            f.write(f"{key}: {value}\n")
        f.write("\nREGRESSION EVALUATION\n")
        for key, value in regression_metrics.items():
            f.write(f"{key}: {value}\n")
        f.write("\nEXPERIMENTAL SCREENING COUNTS\n")
        for key, value in risk_counts.items():
            f.write(f"{key}: {value}\n")
        f.write("\nGENERATED CHARTS\n")
        for path in (chart_paths or []):
            f.write(f"{path}\n")
        f.write("\nAI ANALYSIS\n")
        f.write((ai_insights or "AI analysis was not run.") + "\n")

    csv_path = out / "student_screening_results.csv"
    columns = [c for c in ["StudentID", "GPA", "StudyTimeWeekly", "Absences", "RiskLevel"]
               if c in risk_df.columns]
    risk_df[columns].to_csv(csv_path, index=False)

    return {"report_text": str(report_path), "screening_csv": str(csv_path)}
