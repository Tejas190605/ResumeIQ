"""
LinkedIn Profile Optimization Workspace & Realistic Profile Card Preview Page.
Uses pure native Streamlit components for 100% clean visual rendering with zero raw HTML leakage.
"""

import streamlit as st
from core.linkedin import generate_linkedin_optimization
from services.gemini_service import is_gemini_available, get_session_gemini_usage


def render_linkedin_optimizer_page():
    """Render LinkedIn Profile Optimizer & Live Profile Card Preview."""
    st.markdown("## LinkedIn Profile Optimizer & Live Preview")
    st.caption("Transform your professional headline, About section, and featured skills into an optimized LinkedIn presence.")
    st.markdown("---")

    results = st.session_state.get("analysis_results")
    gemini_ready = is_gemini_available()
    used, limit = get_session_gemini_usage()

    use_gemini = False
    if gemini_ready:
        use_gemini = st.checkbox(
            f"Optional: Use Gemini AI for non-personal/synthetic role & skills ({used}/{limit} session calls used)",
            value=False,
            key="linkedin_use_gemini",
            help="Leave unchecked to generate deterministically with no external API calls.",
        )

    # Candidate Name & Role Baseline
    candidate_name = "Alex Morgan"
    current_role = "Senior Full-Stack Engineer"

    if results and results.get("parsed") and results["parsed"].get("contact_info"):
        raw_name = results["parsed"]["contact_info"].get("name")
        if raw_name and raw_name != "Unknown Candidate":
            candidate_name = raw_name

    col_edit, col_prev = st.columns([1, 1.1], gap="large")

    with col_edit:
        st.markdown("### Profile Controls")
        
        target_role = st.text_input("Target Job Title:", value=current_role, max_chars=100)
        skills_list = results["resume_skills"]["flat_skills"] if results else ["Python", "FastAPI", "React", "Cloud Architecture"]
        
        if st.button("Generate Optimized Headline", use_container_width=True, type="primary"):
            with st.spinner("Generating headline..."):
                opt = generate_linkedin_optimization("", "", skills_list, target_role, use_gemini=use_gemini)
                st.session_state.linkedin_headline = opt["headlines"][0] if opt.get("headlines") else f"{target_role} | Software Development"
                st.session_state.linkedin_mode = opt.get("mode", "deterministic_fallback")

        if st.button("Generate About Section", use_container_width=True, type="secondary"):
            with st.spinner("Generating About section..."):
                opt = generate_linkedin_optimization("", "", skills_list, target_role, use_gemini=use_gemini)
                st.session_state.linkedin_about = opt.get("about", "")
                st.session_state.linkedin_mode = opt.get("mode", "deterministic_fallback")

        mode_val = st.session_state.get("linkedin_mode", "deterministic_fallback")
        mode_text = "Gemini AI" if mode_val == "ai_generated" else "Deterministic Generator"
        st.caption(f"Generation mode: **{mode_text}**")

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
            st.markdown(f"### 👤 {candidate_name}")
            st.markdown(f"**{headline_val}**")
            st.caption("San Francisco Bay Area • Contact info")
            st.markdown("---")
            st.markdown(f"**About:**  \n{about_val}")
            st.markdown("---")
            st.markdown("🟢 **✓ Featured Skills Aligned**")
