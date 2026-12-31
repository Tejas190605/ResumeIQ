"""
AI Resume Optimizer & Editorial Writing Workspace.
Includes safe opt-in Gemini control, truthful mode badges, and in-memory DOCX/TXT export.
"""

import io
import textwrap
import docx
import streamlit as st
from core.llm import rewrite_bullet_point, enhance_summary_with_meta
from components.diff_editor import render_diff_editor
from services.gemini_service import is_gemini_available, get_session_gemini_usage


def _build_export_docx(parsed: dict, enhanced_summary: str, rewritten_bullet: dict | None, results: dict) -> bytes:
    """Build an in-memory DOCX resume optimization report."""
    doc = docx.Document()
    contact = parsed.get("contact_info", {})
    name = contact.get("name", "Candidate")
    if name == "Unknown Candidate":
        name = "Optimized Resume"

    doc.add_heading(name, level=0)
    contact_parts = []
    if contact.get("emails"):
        contact_parts.append(contact["emails"][0])
    if contact.get("phones"):
        contact_parts.append(contact["phones"][0])
    if contact_parts:
        doc.add_paragraph(" | ".join(contact_parts))

    sections = parsed.get("sections", {})
    summary_text = (enhanced_summary or sections.get("summary", "")).strip()
    if summary_text:
        doc.add_heading("Professional Summary", level=1)
        doc.add_paragraph(summary_text)

    if rewritten_bullet and rewritten_bullet.get("improved"):
        doc.add_heading("Optimized Experience Bullet", level=1)
        doc.add_paragraph(f"Improved: {rewritten_bullet['improved']}")
        if rewritten_bullet.get("original"):
            doc.add_paragraph(f"Original: {rewritten_bullet['original']}")

    exp_text = sections.get("experience", "").strip()
    if exp_text:
        doc.add_heading("Experience", level=1)
        for line in exp_text.splitlines():
            if line.strip():
                doc.add_paragraph(line.strip())

    edu_text = sections.get("education", "").strip()
    if edu_text:
        doc.add_heading("Education", level=1)
        for line in edu_text.splitlines():
            if line.strip():
                doc.add_paragraph(line.strip())

    skills = sorted(list(results.get("resume_skills", {}).get("flat_skills", set())))
    if skills:
        doc.add_heading("Skills", level=1)
        doc.add_paragraph(", ".join(skills))

    recs = results.get("ats", {}).get("recommendations", [])
    if recs:
        doc.add_heading("ATS Improvement Recommendations", level=1)
        for rec in recs[:5]:
            doc.add_paragraph(f"[{rec.get('priority', 'Info')}] {rec.get('text', '')}", style="List Bullet")

    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()


def _build_export_txt(parsed: dict, enhanced_summary: str, rewritten_bullet: dict | None, results: dict) -> str:
    """Build a plain-text optimized resume export."""
    lines = ["RESUMEIQ — OPTIMIZED RESUME EXPORT", "=" * 40]
    sections = parsed.get("sections", {})
    summary_text = (enhanced_summary or sections.get("summary", "")).strip()
    if summary_text:
        lines.extend(["", "PROFESSIONAL SUMMARY", summary_text])
    if rewritten_bullet and rewritten_bullet.get("improved"):
        lines.extend(["", "OPTIMIZED BULLET", rewritten_bullet["improved"]])
    if sections.get("experience", "").strip():
        lines.extend(["", "EXPERIENCE", sections["experience"].strip()])
    if sections.get("education", "").strip():
        lines.extend(["", "EDUCATION", sections["education"].strip()])
    skills = sorted(list(results.get("resume_skills", {}).get("flat_skills", set())))
    if skills:
        lines.extend(["", "SKILLS", ", ".join(skills)])
    return "\n".join(lines).strip()


def render_resume_optimizer_page():
    """Render AI Resume Rewriter, Editorial Diff Workspace & Export."""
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
    used, limit = get_session_gemini_usage()

    use_gemini = False
    if gemini_ready:
        use_gemini = st.checkbox(
            f"Optional: Send reviewed non-personal/synthetic text to Gemini AI ({used}/{limit} session calls used)",
            value=False,
            help="Unpaid Gemini API tiers must not receive personal, confidential, or sensitive resume data. Leave unchecked to use the deterministic optimizer.",
        )
        if not use_gemini:
            st.caption("Deterministic Optimizer active by default — no resume text leaves the app server.")
    else:
        st.info("Deterministic Mode active: Gemini API key is not configured. Rewrites use rule-based action-verb enhancements with zero external data transfer.")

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
        selected_bullet = st.text_input("Custom Bullet Point:", "Responsible for developing web applications using Python and React.")
    else:
        selected_bullet = st.selectbox("Choose bullet point from your resume:", bullets)

    if st.button("Rewrite & Optimize Bullet Point", use_container_width=True, type="primary"):
        with st.spinner("Optimizing bullet statement..."):
            rewrite_res = rewrite_bullet_point(selected_bullet, jd_text, use_gemini=use_gemini)
            st.session_state.current_rewrite = rewrite_res

    current_rewrite = st.session_state.get("current_rewrite")
    if current_rewrite:
        mode_label = "Gemini AI" if current_rewrite.get("status") == "ai_generated" else "Deterministic Fallback"
        st.caption(f"Engine used: **{mode_label}** — {current_rewrite.get('note', '')}")
        render_diff_editor(
            original_text=current_rewrite["original"],
            improved_text=current_rewrite["improved"],
            rationale=current_rewrite.get("note", "Enhanced active leadership verbs and quantitative impact signals."),
            is_preview=False,
        )

        st.markdown("#### Copy Optimized Statement:")
        st.code(current_rewrite["improved"], language=None)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>", unsafe_allow_html=True)
    st.markdown("### Summary Statement Enhancer")

    orig_summary = parsed.get("sections", {}).get("summary", "")
    summary_input = st.text_area("Current Summary Statement:", value=orig_summary, height=100, max_chars=1500)

    if st.button("Enhance Summary Statement", use_container_width=True, type="secondary"):
        with st.spinner("Polishing summary statement..."):
            enhanced, status = enhance_summary_with_meta(summary_input, target_role="Software Engineer", use_gemini=use_gemini)
            st.session_state.enhanced_summary = enhanced
            st.session_state.enhanced_summary_mode = status

    if st.session_state.get("enhanced_summary"):
        s_mode = "Gemini AI" if st.session_state.get("enhanced_summary_mode") == "ai_generated" else "Deterministic Fallback"
        st.markdown("#### Enhanced Summary:")
        st.caption(f"Engine used: **{s_mode}**")
        st.info(st.session_state.enhanced_summary)
        st.code(st.session_state.enhanced_summary, language=None)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>", unsafe_allow_html=True)
    st.markdown("### Export Improved Resume")
    st.caption("Generated entirely in memory for your current session. No files are saved on the server.")

    exp_c1, exp_c2 = st.columns(2)
    with exp_c1:
        docx_bytes = _build_export_docx(
            parsed,
            st.session_state.get("enhanced_summary", ""),
            current_rewrite,
            results,
        )
        st.download_button(
            "Download Improved Resume (.docx)",
            data=docx_bytes,
            file_name="ResumeIQ_Optimized_Resume.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True,
        )
    with exp_c2:
        txt_data = _build_export_txt(
            parsed,
            st.session_state.get("enhanced_summary", ""),
            current_rewrite,
            results,
        )
        st.download_button(
            "Download Plain Text (.txt)",
            data=txt_data,
            file_name="ResumeIQ_Optimized_Resume.txt",
            mime="text/plain",
            use_container_width=True,
        )
