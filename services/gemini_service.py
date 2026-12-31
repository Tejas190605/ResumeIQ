"""
Gemini API Service Wrapper with lazy SDK import, input/quota guardrails, and offline fallback.
"""

import os
from dotenv import load_dotenv

# Load secrets from .env if present
load_dotenv()

DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"
MAX_PROMPT_CHARS = 4000
MAX_SESSION_REQUESTS = 10


def _get_genai_module():
    """Lazily import google.generativeai so missing SDK never crashes the app."""
    try:
        import google.generativeai as genai
        return genai
    except Exception:
        return None


def get_gemini_model_name() -> str:
    """Return configured Gemini model name, defaulting to a currently supported model."""
    return (os.getenv("GEMINI_MODEL") or DEFAULT_GEMINI_MODEL).strip()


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
    """Check if GEMINI_API_KEY is configured and the Gemini SDK is importable."""
    key = get_gemini_api_key()
    has_key = bool(key and not key.startswith("your_") and not key.startswith("YOUR_"))
    return has_key and (_get_genai_module() is not None)


def _check_and_increment_session_quota() -> bool:
    """Lightweight per-session rate guard to protect API quota."""
    try:
        import streamlit as st
        count = int(st.session_state.get("gemini_request_count", 0))
        if count >= MAX_SESSION_REQUESTS:
            return False
        st.session_state.gemini_request_count = count + 1
        return True
    except Exception:
        # Outside Streamlit runtime (e.g., unit tests), allow request
        return True


def _set_last_error(reason: str) -> None:
    try:
        import streamlit as st
        st.session_state.gemini_last_status = reason
    except Exception:
        pass


def get_last_gemini_status() -> str:
    """Return short non-sensitive status message from the most recent Gemini call."""
    try:
        import streamlit as st
        return str(st.session_state.get("gemini_last_status", ""))
    except Exception:
        return ""


def generate_gemini_response(prompt: str, system_instruction: str = "") -> str:
    """
    Call Gemini API with safe error handling, input limits, session quota cap, and fallback.
    Never exposes API key or user text in logs, UI, or tracebacks.
    """
    if not is_gemini_available():
        _set_last_error("Gemini unavailable; using deterministic fallback.")
        return ""

    if not _check_and_increment_session_quota():
        _set_last_error(f"Session AI request limit ({MAX_SESSION_REQUESTS}) reached; using deterministic fallback.")
        return ""

    genai = _get_genai_module()
    if genai is None:
        _set_last_error("Gemini SDK unavailable; using deterministic fallback.")
        return ""

    safe_prompt = (prompt or "").strip()[:MAX_PROMPT_CHARS]
    if not safe_prompt:
        return ""

    try:
        api_key = get_gemini_api_key()
        genai.configure(api_key=api_key)

        model = genai.GenerativeModel(
            model_name=get_gemini_model_name(),
            system_instruction=system_instruction if system_instruction else None,
        )

        response = model.generate_content(
            safe_prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.3,  # Low temperature for strict factual grounding
                max_output_tokens=1024,
            ),
        )

        if response and response.text:
            _set_last_error("Generated with Gemini AI.")
            return response.text.strip()
        _set_last_error("Gemini returned no text; using deterministic fallback.")
        return ""
    except Exception as e:
        err_name = type(e).__name__
        if "429" in str(e) or "quota" in str(e).lower() or "exhausted" in str(e).lower():
            _set_last_error("Gemini quota temporarily exhausted; using deterministic fallback.")
        else:
            _set_last_error(f"Gemini request failed ({err_name}); using deterministic fallback.")
        return ""
