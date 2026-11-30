"""Module 5: Gemini integration using a plain-text response."""
import os

def generate_insights(payload: dict, api_key: str | None = None,
                      model_name: str = "gemini-2.5-flash") -> str:
    """Call Gemini and return its explanation as ordinary text."""
    from modules.text_pipeline import payload_to_prompt

    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("Gemini API key not found. Set GEMINI_API_KEY or provide it at runtime.")

    try:
        from google import genai
        client = genai.Client(api_key=key)
        response = client.models.generate_content(
            model=model_name,
            contents=payload_to_prompt(payload),
        )
    except Exception as exc:
        raise RuntimeError(f"Gemini API request failed: {exc}") from exc

    response_text = getattr(response, "text", None)
    if not response_text or not response_text.strip():
        raise ValueError("Gemini returned an empty response.")
    return response_text.strip()
