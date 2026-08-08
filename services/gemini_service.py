"""
Gemini API Service Wrapper with dotenv loading, non-hallucination prompts, and offline fallback.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load secrets from .env if present
load_dotenv()


def get_gemini_api_key() -> str:
    """Retrieve Gemini API key from environment variables or Streamlit secrets."""
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        try:
            import streamlit as st
            key = st.secrets.get("GEMINI_API_KEY") or st.secrets.get("gemini", {}).get("api_key")
        except Exception:
            pass
    return key.strip() if key else ""


def is_gemini_available() -> bool:
    """Check if GEMINI_API_KEY is configured."""
    key = get_gemini_api_key()
    return bool(key and not key.startswith("your_") and not key.startswith("YOUR_"))


def generate_gemini_response(prompt: str, system_instruction: str = "") -> str:
    """
    Call Gemini API with safe error handling and fallback.
    Never exposes API key in logs, UI, or tracebacks.
    """
    if not is_gemini_available():
        return ""

    try:
        api_key = get_gemini_api_key()
        genai.configure(api_key=api_key)

        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=system_instruction if system_instruction else None,
        )

        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.3,  # Low temperature for strict factual grounding
                max_output_tokens=1024,
            ),
        )

        if response and response.text:
            return response.text.strip()
        return ""
    except Exception as e:
        # Graceful fallback without crashing
        return ""
