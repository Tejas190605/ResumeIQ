"""
Footer component for ResumeIQ.
Uses st.html to guarantee zero raw HTML code block escaping.
"""

import streamlit as st
from utils.helpers import clean_html


def render_footer():
    """Render subtle dark-themed footer."""
    st.html(
        clean_html(
            """
            <div style="padding: 36px 0 20px 0; border-top: 1px solid #27272A; margin-top: 48px; text-align: center; color: #71717A; font-size: 13px;">
                <p style="margin-bottom: 6px;">
                    <strong style="color: #A1A1AA;">ResumeIQ</strong> — Intelligent Resume & Career Optimization Platform
                </p>
                <p style="font-size: 12px; margin: 0;">
                    Combining Taxonomy Skill NLP, SentenceTransformers, Deterministic ATS Scoring, and Optional Gemini AI.
                </p>
            </div>
            """
        )
    )