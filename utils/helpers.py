"""
Helper functions for session management, formatting, text processing, and UI utility.
"""

import re
from datetime import datetime
import streamlit as st


def clean_html(html_str: str) -> str:
    """
    Strip leading/trailing whitespace from every line of HTML to guarantee
    zero lines have 4+ leading spaces. Prevents Python-Markdown from parsing
    HTML markup lines as text code blocks.
    """
    if not html_str:
        return ""
    lines = html_str.strip().splitlines()
    return "\n".join([line.strip() for line in lines])


def init_session_state():
    """
    Initialize all session state variables for ResumeIQ.
    Ensures state persists gracefully across widget reruns and tab changes.
    """
    defaults = {
        "nav_page": "Dashboard",
        "uploaded_file_name": None,
        "uploaded_file_type": None,
        "resume_raw_text": "",
        "job_description_text": "",
        "jd_input_text": "",
        "parsed_resume": None,
        "analysis_results": None,
        "is_analyzing": False,
        "sample_resume_loaded": False,
        "gemini_rewrites": {},
        "current_rewrite": None,
        "enhanced_summary": None,
        "linkedin_output": None,
        "linkedin_headline": None,
        "linkedin_about": None,
        "linkedin_mode": None,
        "career_roadmap": None,
        "selected_sample_jd": None,
        "gemini_request_count": 0,
        "gemini_last_status": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_analysis():
    """Reset uploaded file, job description, optimizer outputs, and analysis results for this session."""
    keys_to_clear = [
        "uploaded_file_name",
        "uploaded_file_type",
        "parsed_resume",
        "analysis_results",
        "linkedin_output",
        "career_roadmap",
        "selected_sample_jd",
        "current_rewrite",
        "enhanced_summary",
        "linkedin_headline",
        "linkedin_about",
        "linkedin_mode",
        "gemini_opt_in_resume",
        "gemini_opt_in_linkedin",
    ]
    for k in keys_to_clear:
        if k in st.session_state:
            st.session_state[k] = None
    st.session_state.resume_raw_text = ""
    st.session_state.job_description_text = ""
    st.session_state.jd_input_text = ""
    st.session_state.gemini_rewrites = {}
    st.session_state.sample_resume_loaded = False
    st.session_state.gemini_request_count = 0
    st.session_state.gemini_last_status = ""


def clean_text(text: str) -> str:
    """Clean and normalize raw text extracted from documents."""
    if not text:
        return ""
    text = re.sub(r"\r\n|\r", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_emails(text: str) -> list[str]:
    """Extract email addresses from text."""
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return list(set(re.findall(pattern, text)))


def extract_phones(text: str) -> list[str]:
    """Extract potential phone numbers from text."""
    pattern = r"\(?\+?\d{1,3}\)?[-.\s]?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}"
    matches = re.findall(pattern, text)
    return list(set([m.strip() for m in matches if len(re.sub(r"\D", "", m)) >= 10]))


def extract_urls(text: str) -> list[str]:
    """Extract LinkedIn, GitHub, portfolio, and other web links."""
    pattern = r"https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&//=]*)"
    urls = re.findall(pattern, text)
    short_pattern = r"(?:linkedin\.com/in/|github\.com/)[a-zA-Z0-9_-]+"
    short_matches = re.findall(short_pattern, text, re.IGNORECASE)
    for sm in short_matches:
        full_url = f"https://{sm}" if not sm.startswith("http") else sm
        if full_url not in urls:
            urls.append(full_url)
    return list(set(urls))


def get_score_color(score: float) -> str:
    """Return theme hex color based on score value."""
    if score >= 80:
        return "#22C55E"
    elif score >= 60:
        return "#3B82F6"
    elif score >= 40:
        return "#F59E0B"
    else:
        return "#EF4444"


def get_score_badge(score: float) -> str:
    """Return text status badge based on score value."""
    if score >= 85:
        return "Strong Match"
    elif score >= 70:
        return "Good Match"
    elif score >= 50:
        return "Moderate Match"
    else:
        return "Needs Work"


def format_timestamp() -> str:
    """Format current timestamp for export files."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")
