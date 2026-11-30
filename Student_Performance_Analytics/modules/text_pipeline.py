"""Module 4: prepare computed results and a plain-text prompt for the LLM."""

def build_insight_payload(statistics: dict, regression_metrics: dict, risk_counts: dict) -> dict:
    """Build factual input; raw student-level records are not sent to the LLM."""
    return {
        "project": "AI-Powered Student Performance Analytics",
        "dataset_summary": statistics,
        "regression_evaluation": regression_metrics,
        "experimental_screening_counts": risk_counts,
        "interpretation_constraints": [
            "Correlation describes association and does not establish causation.",
            "The regression uses weekly study time as the only predictor of GPA.",
            "The dataset has no repeated assessment dates, so this is not a longitudinal trend.",
            "Screening thresholds are experimental parameters, not official institutional rules.",
            "Use only the numeric results supplied; do not invent statistics."
        ],
    }

def payload_to_prompt(payload: dict) -> str:
    """Create a readable prompt that requests a normal text response."""
    lines = [
        "You are an academic data-analysis assistant.",
        "Explain the results in clear, simple language.",
        "Do not invent numbers or claim causation.",
        "Treat risk counts as experimental screening only.",
        "Use headings and bullet points. Return ordinary text, not JSON.",
        "",
        "COMPUTED RESULTS:"
    ]
    for section, values in payload.items():
        lines.append(f"\n{section.replace('_', ' ').title()}:")
        if isinstance(values, dict):
            for key, value in values.items():
                lines.append(f"- {key.replace('_', ' ')}: {value}")
        elif isinstance(values, list):
            lines.extend(f"- {value}" for value in values)
        else:
            lines.append(str(values))
    return "\n".join(lines)
