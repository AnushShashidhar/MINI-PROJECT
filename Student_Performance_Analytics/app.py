"""Run the modular PS2 student-performance analytics workflow."""
from pathlib import Path
import argparse
import getpass
import os

from modules.data_loader import load_data
from modules.analysis import calculate_statistics, fit_study_time_regression, add_screening_flags
from modules.eda_visualization import create_visualizations
from modules.text_pipeline import build_insight_payload
from modules.llm_analysis import generate_insights
from modules.report_output import save_outputs

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description="PS2 Student Performance Analytics")
    parser.add_argument("--csv", default=str(ROOT / "dataset" / "Student_performance_data.csv"))
    parser.add_argument("--output", default=str(ROOT / "output"))
    parser.add_argument("--gpa-threshold", type=float, default=1.5)
    parser.add_argument("--absence-threshold", type=int, default=10)
    parser.add_argument("--skip-ai", action="store_true", help="Run analysis without Gemini.")
    args = parser.parse_args()

    df = load_data(args.csv)
    statistics = calculate_statistics(df)
    _, regression_metrics = fit_study_time_regression(df)
    screened = add_screening_flags(df, args.gpa_threshold, args.absence_threshold)
    chart_paths = create_visualizations(df, args.output)
    risk_counts = {str(k): int(v) for k, v in screened["RiskLevel"].value_counts().items()}
    payload = build_insight_payload(statistics, regression_metrics, risk_counts)

    ai_insights = None
    if not args.skip_ai:
        api_key = os.getenv("GEMINI_API_KEY") or getpass.getpass("Enter Gemini API key (input hidden): ")
        try:
            ai_insights = generate_insights(payload, api_key=api_key)
            print("\nAI insights:\n")
            print(ai_insights)
        except (RuntimeError, ValueError) as exc:
            print(f"\nAI stage skipped/failed: {exc}")
            print("The statistical analysis and files will still be saved.")

    paths = save_outputs(args.output, statistics, regression_metrics, screened, ai_insights, chart_paths)
    print("\n=== Dataset summary ===")
    for key, value in statistics.items():
        print(f"{key}: {value:.4f}" if isinstance(value, float) else f"{key}: {value}")
    print("\n=== Regression evaluation ===")
    for key, value in regression_metrics.items():
        print(f"{key}: {value:.4f}" if isinstance(value, float) else f"{key}: {value}")
    print("\nSaved files:")
    for name, path in paths.items():
        print(f"{name}: {path}")
    print("Charts:")
    for path in chart_paths:
        print(path)

if __name__ == "__main__":
    main()
