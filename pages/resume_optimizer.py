"""
AI Resume Optimizer & Editorial Writing Workspace.
Uses textwrap.dedent to guarantee zero raw HTML code block escaping.
"""

import textwrap
import streamlit as st
from core.llm import rewrite_bullet_point, enhance_summary
from components.diff_editor import render_diff_editor
from services.gemini_service import is_gemini_available


def render_resume_optimizer_page():
    """Render AI Resume Rewriter & Editorial Diff Workspace."""
    st.markdown(
        textwrap.dedent(
            """
            <div style="margin-bottom: 24px;">
                <h1 style="font-size: 32px; font-weight: 700; color: #F7F8FA; margin-bottom: 6px;">
                    Editorial Writing Workspace & Diff Tool
                </h1>
                <p style="font-size: 14px; color: #9CA3AF; margin: 0;">
                    Make every bullet earn its place. Transform weak or unquantified statements into ATS-optimized impact language.
                </p>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    results = st.session_state.get("analysis_results")

    if not is_gemini_available():
        st.info("ℹ️ Running in Deterministic Mode: Gemini API key is not configured in .env. AI rewrites are providing action-verb enhancements.")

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
        render_diff_editor(is_preview=True)
        return

    parsed = results["parsed"]
    bullets = parsed.get("bullets", [])
    jd_text = st.session_state.get("job_description_text", "")

    st.markdown("### Select Bullet Point to Rewrite")

    if not bullets:
        st.write("No bullet points detected in resume. Enter a custom bullet point below:")
        selected_bullet = st.text_input("Custom Bullet Point:", "Responsible for developing web applications using Python and React.")
    else:
        selected_bullet = st.selectbox("Choose bullet point from your resume:", bullets)

    if st.button("Rewrite & Optimize Bullet Point", use_container_width=True, type="primary"):
        with st.spinner("Optimizing bullet statement..."):
            rewrite_res = rewrite_bullet_point(selected_bullet, jd_text)
            st.session_state.current_rewrite = rewrite_res

    current_rewrite = st.session_state.get("current_rewrite")
    if current_rewrite:
        render_diff_editor(
            original_text=current_rewrite["original"],
            improved_text=current_rewrite["improved"],
            rationale=current_rewrite.get("rationale", "Enhanced active leadership verbs and quantitative impact signals."),
            is_preview=False,
        )

        st.markdown("#### Copy Optimized Statement:")
        st.code(current_rewrite['improved'], language=None)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>", unsafe_allow_html=True)
    st.markdown("### Summary Statement Enhancer")

    orig_summary = parsed.get("sections", {}).get("summary", "")
    summary_input = st.text_area("Current Summary Statement:", value=orig_summary, height=100)

    if st.button("Enhance Summary Statement", use_container_width=True, type="secondary"):
        with st.spinner("Polishing summary statement..."):
            enhanced = enhance_summary(summary_input, target_role="Software Engineer")
            st.session_state.enhanced_summary = enhanced

    if st.session_state.get("enhanced_summary"):
        st.markdown("#### Enhanced Summary:")
        st.info(st.session_state.enhanced_summary)
        st.code(st.session_state.enhanced_summary, language=None)
