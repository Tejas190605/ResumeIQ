"""
ATS Readiness & Score Breakdown Page for ResumeIQ — Career Intelligence OS.
Uses textwrap.dedent to guarantee zero raw HTML code block escaping.
"""

import textwrap
import streamlit as st
from components.cards import render_score_ring, render_action_priority_card, render_metric_card
from components.charts import build_score_breakdown_bar, build_career_dna_radar


def render_ats_score_page():
    """Render detailed ATS readiness & score breakdown report with Pre-Analysis Demo Preview."""
    st.markdown(
        textwrap.dedent(
            """
            <div style="margin-bottom: 24px;">
                <h1 style="font-size: 32px; font-weight: 700; color: #F7F8FA; margin-bottom: 6px;">
                    ATS Readiness & Score Breakdown
                </h1>
                <p style="font-size: 14px; color: #9CA3AF; margin: 0;">
                    Deterministic 100-point ATS readiness estimate based on keyword coverage, skill fit, semantic similarity, and formatting signals.
                </p>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    results = st.session_state.get("analysis_results")

    if not results:
        # Pre-Analysis Demo Preview State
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

        col1, col2 = st.columns([1, 1.2], gap="large")

        with col1:
            render_score_ring(87.0, title="ATS Readiness Score")
            st.markdown("### Sample ATS Category Scores")
            sample_breakdown = {
                "Skill Match": 90.0,
                "Keyword Coverage": 84.0,
                "Semantic Relevance": 88.0,
                "Section Completeness": 90.0,
                "Experience Relevance": 82.0,
                "Formatting Quality": 92.0,
            }
            st.plotly_chart(build_score_breakdown_bar(sample_breakdown), use_container_width=True)

        with col2:
            st.markdown("### Sample Signal Telemetry")
            m1, m2 = st.columns(2)
            with m1:
                render_metric_card("Keyword Coverage", "84%", "25% weight factor", icon_name="signal", color="#4F80FF")
                render_metric_card("Semantic Relevance", "88%", "20% weight factor", icon_name="spark", color="#A78BFA")
            with m2:
                render_metric_card("Skill Match", "90%", "25% weight factor", icon_name="node", color="#2DD4A8")
                render_metric_card("Formatting & Structure", "91%", "30% combined (10/10/10)", icon_name="document", color="#F7F8FA")

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("### Sample Score Drivers")
            st.markdown("- Verified Core Match: Python, FastAPI, and PostgreSQL found in experience bullets.")
            st.markdown("- Clean Resume Structure: Identified standard Experience, Education, and Skills headers.")
            st.markdown("- Missing Cloud Keywords: Role mentions AWS S3 and Kubernetes multiple times.")

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("### Sample Action Items")
            render_action_priority_card(1, "High", "Add Docker & Kubernetes containerization bullets", "Appears 4 times in job description requirements.")
            render_action_priority_card(2, "Medium", "Specify cloud deployment experience", "Add explicit AWS or GCP infrastructure bullet points.")

        return

    # Real Analysis Results View
    ats_data = results["ats"]
    score = ats_data["overall_score"]

    col1, col2 = st.columns([1, 1.2], gap="large")

    with col1:
        render_score_ring(score, title="ATS Readiness Score")
        st.markdown("### ATS Category Scores")
        st.plotly_chart(build_score_breakdown_bar(ats_data["breakdown"]), use_container_width=True)

    with col2:
        st.markdown("### Career DNA Summary")
        st.plotly_chart(build_career_dna_radar(ats_data, results["parsed"]), use_container_width=True)

        st.markdown("### Score Drivers & Rationale")
        
        st.markdown("#### Positive Drivers")
        for pos in ats_data["positive_drivers"]:
            st.markdown(f"- **{pos}**")

        st.markdown("<br>", unsafe_allow_html=True)

        if ats_data["negative_drivers"]:
            st.markdown("#### Score Reduction Factors")
            for neg in ats_data["negative_drivers"]:
                st.markdown(f"- **{neg}**")

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("#### Priority Action Items")
        for idx, rec in enumerate(ats_data["recommendations"], 1):
            render_action_priority_card(idx, rec["priority"], rec["text"], rec["reason"])
