"""
Personalized Command Center Dashboard Page for ResumeIQ — Career Intelligence OS.
Uses st.html to guarantee zero raw HTML markdown code block escaping.
"""

import html
import html
import streamlit as st
from components.cards import (
    render_metric_card,
    render_score_ring,
    render_action_priority_card,
    render_feature_card,
)
from components.charts import build_career_dna_radar, build_score_breakdown_bar
from components.scanner_component import render_scanner_component
from utils.constants import SAMPLE_JOB_DESCRIPTIONS
from utils.helpers import clean_html


def render_dashboard_page():
    """Render Command Center candidate dashboard with Asymmetric Editorial Hero."""
    results = st.session_state.get("analysis_results")

    # Candidate Name Personalization
    candidate_name = None
    if results and results.get("parsed") and results["parsed"].get("contact_info"):
        raw_name = results["parsed"]["contact_info"].get("name")
        if raw_name and raw_name != "Unknown Candidate":
            candidate_name = raw_name.split()[0]

    greeting_title = f"Good evening, {candidate_name}" if candidate_name else "ResumeIQ Command Console"

    if not results:
        # Asymmetric Editorial Hero Experience
        col_hero_left, col_hero_right = st.columns([1.1, 1], gap="large")

        with col_hero_left:
            st.html(
                clean_html(
                    """
                    <div style="padding: 10px 0;">
                        <span style="background: rgba(79, 128, 255, 0.1); color: #4F80FF; border: 1px solid rgba(79, 128, 255, 0.25); padding: 4px 12px; border-radius: 9999px; font-size: 11px; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase;">
                            CAREER INTELLIGENCE OS
                        </span>
                        <h1 style="font-size: 42px; font-weight: 700; color: #F7F8FA; margin: 16px 0 12px 0; letter-spacing: -0.03em; line-height: 1.1;">
                            YOUR CAREER,<br><span style="color: #4F80FF;">DECODED.</span>
                        </h1>
                        <p style="font-size: 16px; color: #9CA3AF; margin-bottom: 24px; line-height: 1.6;">
                            Intelligent resume parsing, explainable ATS readiness scoring, topological skill gap analysis, and AI bullet point optimization.
                        </p>
                    </div>
                    """
                )
            )

            if st.button("Analyze Resume Match ➔", use_container_width=True, type="primary"):
                st.session_state.nav_page = "Resume Analysis"
                st.rerun()

            st.html("<div style='height: 12px;'></div>")
            if st.button("Load Sample Software Role", use_container_width=True, type="secondary"):
                st.session_state.job_description_text = SAMPLE_JOB_DESCRIPTIONS["Senior Full-Stack Engineer"]
                st.session_state.nav_page = "Resume Analysis"
                st.rerun()

        with col_hero_right:
            # Signature 1: Micro-Animated Paper Scanner Component
            render_scanner_component(height=290)

        st.html("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>")
        st.markdown("### Core Platform Capabilities")

        f1, f2, f3, f4 = st.columns(4)
        with f1:
            render_feature_card("ATS Readiness", "Deterministic 100-point compatibility score with explainable drivers.", icon_name="signal")
        with f2:
            render_feature_card("Skill Intelligence", "Identifies matched vs missing skills categorized by JD evidence.", icon_name="node")
        with f3:
            render_feature_card("AI Rewriter", "Enhances bullet points without inventing false metrics.", icon_name="diff")
        with f4:
            render_feature_card("Career Roadmap", "Generates multi-phase learning paths to bridge skill gaps.", icon_name="path")

        return

    # Post-Analysis Command Center Results
    ats_data = results["ats"]
    skill_gap = results["skill_gap"]
    score = ats_data["overall_score"]
    matched_count = len(skill_gap["matched_skills"])
    missing_count = len(skill_gap["missing_skills"]["all"])
    coverage_pct = skill_gap["skill_coverage_pct"]

    st.html(
        clean_html(
            f"""
            <div style="margin-bottom: 24px;">
                <h1 style="font-size: 32px; font-weight: 700; color: #F7F8FA; margin-bottom: 6px;">
                    {html.escape(greeting_title)}
                </h1>
                <p style="font-size: 14px; color: #9CA3AF; margin: 0;">
                    Your candidate profile demonstrates strong readiness for target role requirements.
                </p>
            </div>
            """
        )
    )

    col_dominant, col_support = st.columns([1, 2], gap="large")

    with col_dominant:
        # Dominant Score Ring
        render_score_ring(score, title="ATS Readiness Score")

    with col_support:
        st.markdown("### Key Performance Telemetry")
        m1, m2, m3 = st.columns(3)
        with m1:
            render_metric_card("Job Match", f"{results['semantic']['overall_similarity']:.0f}%", "Semantic context fit", icon_name="signal", color="#A78BFA")
        with m2:
            render_metric_card("Skill Coverage", f"{coverage_pct:.0f}%", f"{matched_count} skills matched", icon_name="node", color="#2DD4A8")
        with m3:
            render_metric_card("Missing Skills", f"{missing_count}", "Priority gaps", icon_name="target", color="#FF5C77")

        st.html("<br>")
        st.markdown("### Top Improvement Priorities")
        for idx, rec in enumerate(ats_data["recommendations"][:3], 1):
            render_action_priority_card(idx, rec["priority"], rec["text"], rec["reason"])

    st.html("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>")

    col_dna, col_break = st.columns([1.2, 1], gap="large")

    with col_dna:
        st.markdown("### Signature: Career DNA Profile")
        st.plotly_chart(build_career_dna_radar(ats_data, results["parsed"]), use_container_width=True)

    with col_break:
        st.markdown("### ATS Category Score Breakdown")
        st.plotly_chart(build_score_breakdown_bar(ats_data["breakdown"]), use_container_width=True)
