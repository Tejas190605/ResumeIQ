"""
Resume Analysis Focus Mode Upload & Visual Matching Laboratory Page.
Uses textwrap.dedent to guarantee zero raw HTML code block escaping.
"""

import textwrap
import html
import streamlit as st
from services.pdf_reader import extract_text_from_pdf
from services.docx_reader import extract_text_from_docx
from core.parser import parse_resume
from core.skills import extract_skills_from_text
from core.embeddings import compute_semantic_match
from core.matcher import analyze_skill_gap, extract_keyword_matrix
from core.ats import calculate_ats_score
from components.animations import render_analysis_animation
from components.cards import render_score_ring, render_metric_card
from utils.constants import SAMPLE_JOB_DESCRIPTIONS
from utils.demo_library import RESUME_SCENARIOS

SAMPLE_RESUME_TEXT = """
Alex Morgan
San Francisco, CA | alex.morgan@example.com | (555) 019-2831 | github.com/alexmorgan

SUMMARY
Senior Full-Stack Engineer with 6+ years of experience building scalable web applications, microservices, and distributed cloud systems. Specialized in Python (FastAPI, Django), React, TypeScript, PostgreSQL, Docker, and AWS.

EXPERIENCE
Senior Full-Stack Engineer | TechCorp Systems (2021 - Present)
- Architected and scaled microservices handling 10M+ daily requests using Python, FastAPI, and PostgreSQL.
- Developed real-time dashboard UI using React, Redux, and TailwindCSS, improving user engagement by 35%.
- Implemented CI/CD pipelines with GitHub Actions, Docker, and AWS ECS, reducing deployment latency by 50%.

Software Engineer | DataFlow Inc (2018 - 2021)
- Built RESTful APIs using Python, Flask, and MongoDB for real-time analytics engine.
- Designed responsive front-end interfaces using React and JavaScript (ES6+).

SKILLS
Languages & Frameworks: Python, JavaScript, TypeScript, React, FastAPI, Django, PostgreSQL, Docker, Kubernetes, AWS, Git
"""


def render_resume_analysis_page():
    """Render Focus Mode Resume Upload & Visual Matching Laboratory."""
    st.markdown(
        textwrap.dedent(
            """
            <div style="margin-bottom: 24px;">
                <h1 style="font-size: 32px; font-weight: 700; color: #F7F8FA; margin-bottom: 6px;">
                    Visual Matching Laboratory
                </h1>
                <p style="font-size: 14px; color: #9CA3AF; margin: 0;">
                    Focus Mode: Match synthetic resumes against target roles using TF-IDF lightweight similarity (internal score, not a universal employer ATS).
                </p>
            </div>
            """
        ).strip(),
        unsafe_allow_html=True,
    )

    with st.expander("Career Scenario Library (25 Synthetic Resume & Job Pairs) + Side-by-Side Comparison", expanded=True):
        sc_labels = [f"{s['id']} — {s['role']} ({s['tier']})" for s in RESUME_SCENARIOS]
        sc_col1, sc_col2 = st.columns([3, 1])
        with sc_col1:
            chosen_sc = st.selectbox("Select Career Scenario", sc_labels)
            sc_obj = RESUME_SCENARIOS[sc_labels.index(chosen_sc)]
            st.caption(f"Candidate: {sc_obj['candidate']} • Tier: {sc_obj['tier']}")
        with sc_col2:
            if st.button("Load Scenario Pair", type="primary", use_container_width=True):
                st.session_state.sample_resume_loaded = True
                st.session_state.resume_raw_text = sc_obj["resume"]
                st.session_state.job_description_text = sc_obj["jd"]
                st.rerun()

        cmp1, cmp2, cmp3 = st.columns([1.2, 1.2, 1])
        with cmp1:
            cand_a_lbl = st.selectbox("Compare Resume A", sc_labels, index=0, key="cmp_a")
        with cmp2:
            cand_b_lbl = st.selectbox("Compare Resume B", sc_labels, index=24, key="cmp_b")
        with cmp3:
            run_cmp = st.button("Compare Against Selected Role", use_container_width=True)

        if run_cmp:
            sa = RESUME_SCENARIOS[sc_labels.index(cand_a_lbl)]
            sb = RESUME_SCENARIOS[sc_labels.index(cand_b_lbl)]
            target_jd = sc_obj["jd"]
            for tag, cand in [("Resume A", sa), ("Resume B", sb)]:
                p_res = parse_resume(cand["resume"])
                sk = extract_skills_from_text(cand["resume"])["flat_skills"]
                sg = analyze_skill_gap(sk, target_jd)
                sem = compute_semantic_match(cand["resume"], target_jd, p_res["sections"])
                ats = calculate_ats_score(p_res, sk, sg, sem, target_jd)
                st.write(f"**{tag} ({cand['id']} — {cand['candidate']}):** Overall `{ats['overall_score']}%` • Semantic `{sem['overall_similarity']:.1f}%` • Matched `{len(sg['matched_skills'])}` • Missing `{len(sg['missing_skills']['all'])}`")

    col1, col2 = st.columns([1, 1], gap="large")

    resume_ready = False
    jd_ready = False

    with col1:
        st.markdown("### 1. Resume Upload Laboratory")
        
        c_btn, _ = st.columns([1, 1])
        with c_btn:
            if st.button("Load Sample Resume", use_container_width=True, type="secondary"):
                st.session_state.sample_resume_loaded = True
                st.session_state.resume_raw_text = SAMPLE_RESUME_TEXT

        MAX_UPLOAD_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB limit
        uploaded_file = st.file_uploader(
            "Upload Resume (PDF or DOCX, max 5 MB)",
            type=["pdf", "docx"],
            help="Processed in memory for your current browser session only.",
        )
        st.caption(
            "Privacy: Files are parsed in memory for this session only and are not saved to disk or shared across sessions. "
            "Core analysis runs locally on the app server. Do not upload sensitive personal data to optional external AI features."
        )

        if uploaded_file:
            if uploaded_file.size > MAX_UPLOAD_SIZE_BYTES:
                st.error("File exceeds the 5 MB limit. Please upload a smaller PDF or DOCX resume.")
                resume_ready = False
            elif uploaded_file.size == 0:
                st.error("Uploaded file is empty. Please choose a valid PDF or DOCX file.")
                resume_ready = False
            else:
                resume_ready = True
                size_kb = uploaded_file.size / 1024
                ext_upper = uploaded_file.name.split(".")[-1].upper()

                st.markdown(
                    textwrap.dedent(
                        f"""
                        <div style="background: rgba(45, 212, 168, 0.08); border: 1px solid rgba(45, 212, 168, 0.25); border-radius: 10px; padding: 12px 16px; margin-top: 10px; display: flex; align-items: center; justify-content: space-between;">
                            <div>
                                <span style="font-size: 14px; font-weight: 600; color: #F7F8FA;">{html.escape(uploaded_file.name)}</span><br>
                                <span style="font-size: 12px; color: #9CA3AF;">{html.escape(ext_upper)} • {size_kb:.1f} KB</span>
                            </div>
                            <span style="background: rgba(45, 212, 168, 0.2); color: #2DD4A8; padding: 2px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700;">
                                ✓ Ready to Analyze
                            </span>
                        </div>
                        """
                    ).strip(),
                    unsafe_allow_html=True,
                )
                st.session_state.uploaded_file_name = uploaded_file.name
                st.session_state.uploaded_file_type = uploaded_file.type
        elif st.session_state.get("sample_resume_loaded"):
            resume_ready = True
            st.markdown(
                textwrap.dedent(
                    """
                    <div style="background: rgba(45, 212, 168, 0.08); border: 1px solid rgba(45, 212, 168, 0.25); border-radius: 10px; padding: 12px 16px; margin-top: 10px; display: flex; align-items: center; justify-content: space-between;">
                        <div>
                            <span style="font-size: 14px; font-weight: 600; color: #F7F8FA;">Sample_FullStack_Resume.txt</span><br>
                            <span style="font-size: 12px; color: #9CA3AF;">TXT • 1.2 KB</span>
                        </div>
                        <span style="background: rgba(45, 212, 168, 0.2); color: #2DD4A8; padding: 2px 10px; border-radius: 9999px; font-size: 11px; font-weight: 700;">
                            ✓ Sample Resume Loaded
                        </span>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )

    with col2:
        st.markdown("### 2. Target Job Description")
        
        st.write("Load a sample role or paste custom text:")
        s1, s2, s3 = st.columns(3)
        with s1:
            if st.button("Full-Stack Engineer", use_container_width=True, type="secondary"):
                st.session_state.job_description_text = SAMPLE_JOB_DESCRIPTIONS["Senior Full-Stack Engineer"]
        with s2:
            if st.button("AI / ML Engineer", use_container_width=True, type="secondary"):
                st.session_state.job_description_text = SAMPLE_JOB_DESCRIPTIONS["AI / ML Engineer"]
        with s3:
            if st.button("Product Manager", use_container_width=True, type="secondary"):
                st.session_state.job_description_text = SAMPLE_JOB_DESCRIPTIONS["Product Manager (Tech)"]

        jd_input = st.text_area(
            "Job Description Text:",
            value=st.session_state.get("job_description_text", ""),
            height=180,
            max_chars=25000,
            placeholder="Paste role requirements, responsibilities, and technical stack here...",
        )
        st.session_state.job_description_text = jd_input
        if jd_input.strip():
            jd_ready = True
            st.markdown(
                textwrap.dedent(
                    """
                    <div style="text-align: right; margin-top: -10px;">
                        <span style="color: #2DD4A8; font-size: 12px; font-weight: 600;">✓ Job Requirements Loaded</span>
                    </div>
                    """
                ).strip(),
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    run_disabled = not resume_ready or not jd_ready

    if st.button("Run Laboratory Analysis ➔", use_container_width=True, disabled=run_disabled, type="primary"):
        try:
            render_analysis_animation()

            if uploaded_file:
                file_bytes = uploaded_file.getvalue()
                if uploaded_file.name.lower().endswith(".pdf"):
                    raw_text = extract_text_from_pdf(file_bytes)
                else:
                    raw_text = extract_text_from_docx(file_bytes)
            else:
                raw_text = st.session_state.get("resume_raw_text", SAMPLE_RESUME_TEXT)

            st.session_state.resume_raw_text = raw_text

            parsed = parse_resume(raw_text)
            st.session_state.parsed_resume = parsed

            resume_skills_data = extract_skills_from_text(raw_text)
            resume_skills_set = resume_skills_data["flat_skills"]

            skill_gap = analyze_skill_gap(resume_skills_set, jd_input)
            keyword_matrix = extract_keyword_matrix(raw_text, jd_input)
            semantic_results = compute_semantic_match(raw_text, jd_input, parsed["sections"])
            ats_results = calculate_ats_score(parsed, resume_skills_set, skill_gap, semantic_results, jd_input)

            st.session_state.analysis_results = {
                "parsed": parsed,
                "resume_skills": resume_skills_data,
                "skill_gap": skill_gap,
                "keyword_matrix": keyword_matrix,
                "semantic": semantic_results,
                "ats": ats_results,
            }

            st.success("Analysis complete! Explore detailed tab reports.")
            st.rerun()

        except Exception:
            st.error("Unable to analyze this resume and job description. Please verify the file format and try again.")

    results = st.session_state.get("analysis_results")
    if results:
        st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 32px 0;'>", unsafe_allow_html=True)
        st.markdown("### Visual Matching Laboratory Bridge")

        matched_list = results["skill_gap"]["matched_skills"][:5]
        bridge_html = "".join([f'<span style="background:rgba(45,212,168,0.12); color:#2DD4A8; border:1px solid rgba(45,212,168,0.3); padding:4px 12px; border-radius:6px; font-size:12px; font-weight:600; margin:4px;">{html.escape(str(s))} ➔ Matched</span>' for s in matched_list])

        st.markdown(
            textwrap.dedent(
                f"""
                <div style="background:#0E1015; border:1px solid rgba(79,128,255,0.25); border-radius:14px; padding:20px; text-align:center; margin-bottom:24px;">
                    <div style="font-size:11px; font-weight:700; color:#4F80FF; text-transform:uppercase; letter-spacing:0.05em; margin-bottom:12px;">ACTIVE MATCHING CONNECTIONS</div>
                    <div>{bridge_html}</div>
                </div>
                """
            ).strip(),
            unsafe_allow_html=True,
        )

        col_r1, col_r2 = st.columns([1, 2], gap="large")

        with col_r1:
            render_score_ring(results["ats"]["overall_score"], title="ATS Readiness Score")

        with col_r2:
            name_display = results["parsed"]["contact_info"]["name"]
            if name_display == "Unknown Candidate":
                name_display = "Candidate"

            r1, r2 = st.columns(2)
            with r1:
                render_metric_card("Candidate Name", name_display, "Parsed from document", icon_name="user", color="#F7F8FA")
                render_metric_card("Skills Match", f"{len(results['skill_gap']['matched_skills'])}", "Core skills matched", icon_name="node", color="#2DD4A8")
            with r2:
                render_metric_card("Semantic Fit", f"{results['semantic']['overall_similarity']:.0f}%", "Contextual similarity", icon_name="signal", color="#A78BFA")
                render_metric_card("Missing Skills", f"{len(results['skill_gap']['missing_skills']['all'])}", "Priority gaps", icon_name="target", color="#FF5C77")
