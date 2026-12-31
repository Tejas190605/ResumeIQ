"""
LinkedIn Profile Optimization Workspace & Realistic Profile Card Preview Page.
Uses pure native Streamlit components for 100% clean visual rendering with zero raw HTML leakage.
"""

import streamlit as st
from core.linkedin import generate_linkedin_optimization
from services.gemini_service import is_gemini_available


def render_linkedin_optimizer_page():
    """Render LinkedIn Profile Optimizer & Live Profile Card Preview."""
    st.markdown("## LinkedIn Profile Optimizer & Live Preview")
    st.caption("Transform your professional headline, About section, and featured skills into an optimized LinkedIn presence.")
    st.markdown("---")

    results = st.session_state.get("analysis_results")

    candidate_name = "Alex Morgan"
    current_role = "Senior Full-Stack Engineer"

    if results and results.get("parsed") and results["parsed"].get("contact_info"):
        raw_name = results["parsed"]["contact_info"].get("name")
        if raw_name and raw_name != "Unknown Candidate":
            candidate_name = raw_name

    use_gemini = False
    if is_gemini_available():
        with st.expander("Optional External AI (Gemini) — Review Before Sending", expanded=False):
            st.caption(
                "By default, LinkedIn headline and About text are generated deterministically on this server. "
                "Only enable Gemini if the target role and skills list contain no personal or confidential data."
            )
            use_gemini = st.checkbox(
                "Allow Gemini AI for non-personal role/skill keywords",
                value=False,
                key="gemini_opt_in_linkedin",
            )
    else:
        st.info("Running in Deterministic Mode: Headlines and About sections are generated locally using your extracted skills.")

    col_edit, col_prev = st.columns([1, 1.1], gap="large")

    with col_edit:
        st.markdown("### Profile Controls")

        target_role = st.text_input("Target Job Title:", value=current_role, max_chars=120)
        skills_list = results["resume_skills"]["flat_skills"] if results else ["Python", "FastAPI", "React", "Cloud Architecture"]

        if st.button("Generate Optimized Headline", use_container_width=True, type="primary"):
            with st.spinner("Generating headline..."):
                opt = generate_linkedin_optimization("", "", skills_list, target_role, allow_external_ai=use_gemini)
                headlines = opt.get("headlines", [])
                st.session_state.linkedin_headline = headlines[0] if headlines else f"{target_role} | Software Development"
                st.session_state.linkedin_mode = opt.get("mode", "deterministic_fallback")

        if st.button("Generate About Section", use_container_width=True, type="secondary"):
            with st.spinner("Generating About section..."):
                opt = generate_linkedin_optimization("", "", skills_list, target_role, allow_external_ai=use_gemini)
                st.session_state.linkedin_about = opt.get("about", "")
                st.session_state.linkedin_mode = opt.get("mode", "deterministic_fallback")

        if st.session_state.get("linkedin_mode"):
            mode_text = "Gemini AI" if st.session_state.linkedin_mode == "ai_generated" else "Deterministic Generator"
            st.caption(f"Last generation mode: **{mode_text}**")

    headline_val = st.session_state.get(
        "linkedin_headline",
        f"{target_role} | Python, FastAPI, React, PostgreSQL | Building Scalable Cloud Systems"
    )
    about_val = st.session_state.get(
        "linkedin_about",
        "Full-Stack Engineer specialized in Python microservices, modern frontend frameworks, and cloud architecture. Passionate about clean code, system performance, and data-driven products."
    )

    with col_prev:
        st.markdown("### Realistic Profile Card Preview")

        with st.container(border=True):
            st.markdown(f"### {candidate_name}")
            st.markdown(f"**{headline_val}**")
            st.caption("Target Role Profile Preview")
            st.markdown("---")
            st.markdown(f"**About:**  \n{about_val}")
            st.markdown("---")
            st.markdown("**Featured Skills Aligned**")

        st.markdown("#### Copy Headline")
        st.code(headline_val, language=None)
        st.markdown("#### Copy About Section")
        st.code(about_val, language=None)
