"""
Top navigation bar & status component for ResumeIQ.
Uses st.html to guarantee zero raw HTML code block escaping.
"""

import os
import streamlit as st
from utils.helpers import clean_html
from services.gemini_service import is_gemini_available


def render_navbar():
    """Render top header bar with active status indicators."""
    has_api_key = is_gemini_available()
    key_badge = "Gemini Opt-In Ready" if has_api_key else "Deterministic Engine"
    key_color = "#2DD4A8" if has_api_key else "#F6B84A"

    st.html(
        clean_html(
            f"""
            <div style="display: flex; align-items: center; justify-content: space-between; padding: 12px 0 20px 0; border-bottom: 1px solid rgba(255,255,255,0.08); margin-bottom: 24px;">
                <div style="display: flex; align-items: center; gap: 12px;">
                    <span style="background: #171A22; color: #9CA3AF; border: 1px solid rgba(255,255,255,0.08); padding: 2px 10px; border-radius: 6px; font-size: 11px; font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase;">
                        ResumeIQ v2.5
                    </span>
                </div>
                <div style="display: flex; align-items: center; gap: 16px;">
                    <span style="background: {key_color}15; color: {key_color}; border: 1px solid {key_color}30; padding: 4px 12px; border-radius: 9999px; font-size: 12px; font-weight: 600;">
                        ● {key_badge}
                    </span>
                </div>
            </div>
            """
        )
    )