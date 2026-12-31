"""
AI Resume Optimizer, Editorial Writing Workspace & In-Memory Resume Export (PDF/DOCX).
Uses textwrap.dedent to guarantee zero raw HTML code block escaping.
"""

import textwrap
import streamlit as st
from core.llm import rewrite_bullet_point, enhance_summary
from components.diff_editor import render_diff_editor
from services.gemini_service import is_gemini_available
from services.export_service import build_resume_docx, build_resume_pdf
from utils.helpers import format_timestamp


def render_resume_optimizer_page():
    """Render AI Resume Rewriter, Editorial Diff Workspace & Export Tools."""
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
    gemini_ready = is_gemini_available()

    use_gemini = False
    if not gemini_ready:
        st.info("Running in Deterministic Mode: Gemini API is not configured. Rewrites use local action-verb optimization.")
    else:
        with st.expander("Optional External AI (Gemini) — Review Before Sending", expanded=False):
            st.caption(
                "Unpaid Gemini API services must not receive personal, confidential, or sensitive information. "
                "Leave unchecked to use the local deterministic optimizer. Only opt in if the exact text below "
                "is synthetic or non-personal/non-confidential."
            )
            use_gemini = st.checkbox(
                "I reviewed this text and confirm it contains NO personal or confidential data — allow Gemini AI",
                value=False,
                key="gemini_opt_in_resume",
            )

    if not results:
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
        selected_bullet = st.text_input(
            "Custom Bullet Point:",
            "Responsible for developing web applications using Python and React.",
            max_chars=1200,
        )
    else:
        selected_bullet = st.selectbox("Choose bullet point from your resume:", bullets)

    if st.button("Rewrite & Optimize Bullet Point", use_container_width=True, type="primary"):
        with st.spinner("Optimizing bullet statement..."):
            rewrite_res = rewrite_bullet_point(selected_bullet, jd_text, allow_external_ai=use_gemini)
            st.session_state.current_rewrite = rewrite_res
            if rewrite_res.get("status") == "ai_generated":
                rewrites = st.session_state.get("gemini_rewrites") or {}
                rewrites[selected_bullet] = rewrite_res["improved"]
                st.session_state.gemini_rewrites = rewrites
            elif rewrite_res.get("improved"):
                rewrites = st.session_state.get("gemini_rewrites") or {}
                rewrites[selected_bullet] = rewrite_res["improved"]
                st.session_state.gemini_rewrites = rewrites

    current_rewrite = st.session_state.get("current_rewrite")
    if current_rewrite:
        mode_label = "Gemini AI" if current_rewrite.get("status") == "ai_generated" else "Deterministic Fallback"
        reason = current_rewrite.get("reason", "")
        if reason:
            st.caption(f"Mode: **{mode_label}** — {reason}")
        else:
            st.caption(f"Mode: **{mode_label}**")

        render_diff_editor(
            original_text=current_rewrite["original"],
            improved_text=current_rewrite["improved"],
            rationale=current_rewrite.get("rationale", "Enhanced active leadership verbs and quantitative impact signals."),
            is_preview=False,
        )

        st.markdown("#### Copy Optimized Statement:")
        st.code(current_rewrite["improved"], language=None)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>", unsafe_allow_html=True)
    st.markdown("### Summary Statement Enhancer")

    orig_summary = parsed.get("sections", {}).get("summary", "")
    summary_input = st.text_area("Current Summary Statement:", value=orig_summary, height=100, max_chars=2000)

    if st.button("Enhance Summary Statement", use_container_width=True, type="secondary"):
        with st.spinner("Polishing summary statement..."):
            enhanced = enhance_summary(summary_input, target_role="Software Engineer", allow_external_ai=use_gemini)
            st.session_state.enhanced_summary = enhanced

    if st.session_state.get("enhanced_summary"):
        st.markdown("#### Enhanced Summary:")
        st.info(st.session_state.enhanced_summary)
        st.code(st.session_state.enhanced_summary, language=None)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>", unsafe_allow_html=True)
    st.markdown("### Export Improved Resume (In-Memory)")
    st.caption("Generates an ATS-friendly document directly in memory incorporating any enhanced summary or rewritten bullet points from this session.")

    optimized_bullets = st.session_state.get("gemini_rewrites") or {}
    enhanced_summary_val = st.session_state.get("enhanced_summary") or ""
    stamp = format_timestamp()

    exp_col1, exp_col2 = st.columns(2)
    with exp_col1:
        docx_bytes = build_resume_docx(parsed, enhanced_summary=enhanced_summary_val, optimized_bullets=optimized_bullets)
        st.download_button(
            label="Download Improved Resume (DOCX)",
            data=docx_bytes,
            file_name=f"ResumeIQ_Optimized_{stamp}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True,
        )
    with exp_col2:
        pdf_bytes = build_resume_pdf(parsed, enhanced_summary=enhanced_summary_val, optimized_bullets=optimized_bullets)
        st.download_button(
            label="Download Improved Resume (PDF)",
            data=pdf_bytes,
            file_name=f"ResumeIQ_Optimized_{stamp}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
