"""
LinkedIn Profile Optimization Workspace & Realistic Profile Card Preview Page.
Uses pure native Streamlit components for 100% clean visual rendering with zero raw HTML leakage.
"""

import streamlit as st
from core.linkedin import generate_linkedin_headline, generate_linkedin_about
from services.gemini_service import is_gemini_available


def render_linkedin_optimizer_page():
    """Render LinkedIn Profile Optimizer & Live Profile Card Preview."""
    st.markdown("## LinkedIn Profile Optimizer & Live Preview")
    st.caption("Transform your professional headline, About section, and featured skills into an optimized LinkedIn presence.")
    st.markdown("---")

    results = st.session_state.get("analysis_results")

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
        
        target_role = st.text_input("Target Job Title:", value=current_role)
        
        if st.button("Generate Optimized Headline", use_container_width=True, type="primary"):
            with st.spinner("Generating headline..."):
                skills_list = results["resume_skills"]["flat_skills"] if results else ["Python", "FastAPI", "React", "Cloud Architecture"]
                headline = generate_linkedin_headline(target_role, skills_list)
                st.session_state.linkedin_headline = headline

        if st.button("Generate About Section", use_container_width=True, type="secondary"):
            with st.spinner("Generating About section..."):
                skills_list = results["resume_skills"]["flat_skills"] if results else ["Python", "FastAPI", "React", "Cloud Architecture"]
                parsed_data = results["parsed"] if results else {"sections": {}}
                about = generate_linkedin_about(target_role, skills_list, parsed_data)
                st.session_state.linkedin_about = about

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
