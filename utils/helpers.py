"""
Helper functions for session management, formatting, text processing, and UI utility.
"""

import re
import json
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
        "parsed_resume": None,
        "analysis_results": None,
        "is_analyzing": False,
        "gemini_rewrites": {},
        "linkedin_output": None,
        "career_roadmap": None,
        "selected_sample_jd": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_analysis():
    """Reset uploaded file, job description, and analysis results."""
    st.session_state.uploaded_file_name = None
    st.session_state.uploaded_file_type = None
    st.session_state.resume_raw_text = ""
    st.session_state.job_description_text = ""
    st.session_state.parsed_resume = None
    st.session_state.analysis_results = None
    st.session_state.gemini_rewrites = {}
    st.session_state.linkedin_output = None
    st.session_state.career_roadmap = None
    st.session_state.selected_sample_jd = None


def clean_text(text: str) -> str:
    """Clean and normalize raw text extracted from documents."""
    if not text:
        return ""
    # Normalize unicode whitespace & newlines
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
    # Also catch github.com/xxx or linkedin.com/in/xxx without https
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
        return "#22C55E"  # Success green
    elif score >= 60:
        return "#3B82F6"  # Primary blue
    elif score >= 40:
        return "#F59E0B"  # Warning orange
    else:
        return "#EF4444"  # Danger red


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
