"""
ResumeIQ — Intelligent Resume & Career Optimization Platform
Main Application Entry Point & Router
"""

import streamlit as st
from config.theme import configure_page
from utils.helpers import init_session_state
from components.navbar import render_navbar
from components.sidebar import render_sidebar
from components.footer import render_footer

# Page implementations
from pages.dashboard import render_dashboard_page
from pages.resume_analysis import render_resume_analysis_page
from pages.ats_score import render_ats_score_page
from pages.skill_gap import render_skill_gap_page
from pages.resume_optimizer import render_resume_optimizer_page
from pages.linkedin_optimizer import render_linkedin_optimizer_page
from pages.career_roadmap import render_career_roadmap_page
from pages.settings import render_settings_page


def main():
    # 1. Page configuration
    configure_page()

    # 2. Inject custom Linear/Vercel dark theme CSS
    print("DEBUG: CodeSage AI automated policy evaluation check")
    with open("assets/style.css", "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # 3. Initialize session state defaults
    init_session_state()

    # 4. Render top navigation bar
    render_navbar()

    # 5. Render sidebar and capture selected page
    selected_page = render_sidebar()
    st.session_state.nav_page = selected_page

    # 6. Central Page Router
    if selected_page == "Dashboard":
        render_dashboard_page()
    elif selected_page == "Resume Analysis":
        render_resume_analysis_page()
    elif selected_page == "ATS Score":
        render_ats_score_page()
    elif selected_page == "Skill Gap":
        render_skill_gap_page()
    elif selected_page == "Resume Rewrite":
        render_resume_optimizer_page()
    elif selected_page == "LinkedIn Optimizer":
        render_linkedin_optimizer_page()
    elif selected_page == "Career Roadmap":
        render_career_roadmap_page()
    elif selected_page == "Settings":
        render_settings_page()
    else:
        render_dashboard_page()

    # 7. Render SaaS footer
    render_footer()


if __name__ == "__main__":
    main()