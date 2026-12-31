"""
Skill Gap Analysis & Topological Skill Constellation Page.
Uses textwrap.dedent to guarantee zero raw HTML code block escaping.
"""

import html
import textwrap
import streamlit as st
import pandas as pd
from components.skill_constellation import render_skill_constellation
from components.charts import build_skill_coverage_donut


def render_skill_gap_page():
    """Render Skill Gap Analysis & Topological Skill Constellation."""
    st.markdown(
        textwrap.dedent(
            """
            <div style="margin-bottom: 24px;">
                <h1 style="font-size: 32px; font-weight: 700; color: #F7F8FA; margin-bottom: 6px;">
                    Skill Gap & Topological Constellation
                </h1>
                <p style="font-size: 14px; color: #9CA3AF; margin: 0;">
                    Connect extracted resume skills directly to target role requirements with topological category nodes.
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
        render_skill_constellation(is_preview=True)
        return

    skill_gap = results["skill_gap"]
    matched = skill_gap["matched_skills"]
    missing = skill_gap["missing_skills"]
    additional = skill_gap["additional_skills"]
    kw_matrix = results["keyword_matrix"]

    # Topological Skill Constellation Component
    render_skill_constellation(
        matched=matched,
        missing_high=missing["high"],
        missing_med=missing["medium"],
        additional=additional,
        is_preview=False,
    )

    col1, col2 = st.columns([1, 1.2], gap="large")

    with col1:
        st.markdown("### Skill Match Coverage Ratio")
        st.plotly_chart(
            build_skill_coverage_donut(len(matched), len(missing["all"]), len(additional)),
            use_container_width=True,
        )

    with col2:
        st.markdown("### Skill Category Breakdown")
        
        if missing["high"]:
            st.markdown("#### High Priority Gaps [Required]")
            h_html = "".join([f'<span class="skill-chip skill-chip-missing-high">! {html.escape(str(s))}</span>' for s in missing["high"]])
            st.markdown(f'<div style="margin-bottom: 12px;">{h_html}</div>', unsafe_allow_html=True)

        if missing["medium"]:
            st.markdown("#### Medium Priority Gaps [Secondary]")
            m_html = "".join([f'<span class="skill-chip skill-chip-missing-med">? {html.escape(str(s))}</span>' for s in missing["medium"]])
            st.markdown(f'<div style="margin-bottom: 12px;">{m_html}</div>', unsafe_allow_html=True)

        if matched:
            st.markdown("#### Verified Matched Skills")
            m_chips = "".join([f'<span class="skill-chip skill-chip-matched">✓ {html.escape(str(s))}</span>' for s in matched[:10]])
            st.markdown(f'<div style="margin-bottom: 12px;">{m_chips}</div>', unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>", unsafe_allow_html=True)
    st.markdown("### Keyword Intelligence Matrix")

    if kw_matrix:
        df = pd.DataFrame(kw_matrix)
        st.dataframe(
            df[["keyword", "category", "status", "count"]],
            use_container_width=True,
            hide_index=True,
        )
