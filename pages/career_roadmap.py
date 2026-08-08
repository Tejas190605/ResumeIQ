"""
Signature 3: Career Metro Roadmap Page for ResumeIQ — Career Intelligence OS.
Uses textwrap.dedent to guarantee zero raw HTML code block escaping.
"""

import textwrap
import streamlit as st
from core.roadmap import generate_career_roadmap
from components.metro_roadmap import render_metro_roadmap


def render_career_roadmap_page():
    """Render Signature 3: Career Metro Subway Map Visual Roadmap."""
    st.markdown(
        textwrap.dedent(
            """
            <div style="margin-bottom: 24px;">
                <h1 style="font-size: 32px; font-weight: 700; color: #F7F8FA; margin-bottom: 6px;">
                    Career Metro Subway Line
                </h1>
                <p style="font-size: 14px; color: #9CA3AF; margin: 0;">
                    Know what to learn next. Structured subway line roadmap from current candidate profile to target role mastery.
                </p>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    results = st.session_state.get("analysis_results")

    if not results:
        # Pre-analysis Ghost Preview
        st.markdown(
            textwrap.dedent(
                """
                <div class="demo-preview-badge">
                    ● DEMO PREVIEW — SAMPLE DATA
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )
        render_metro_roadmap(is_preview=True)
        return

    current_skills = results["resume_skills"]["flat_skills"]
    missing_skills = results["skill_gap"]["missing_skills"]

    roadmap_stages = generate_career_roadmap(current_skills, missing_skills, target_role="Software Engineer")

    # Render Signature Career Metro Subway Line
    render_metro_roadmap(stages=roadmap_stages, is_preview=False)
