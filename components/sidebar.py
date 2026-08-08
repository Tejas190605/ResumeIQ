"""
Career Intelligence OS Application Shell Sidebar for ResumeIQ.
Ensures 100% bi-directional synchronization with st.session_state.nav_page.
Uses clean_html to guarantee zero raw HTML code block escaping.
"""

import streamlit as st
from streamlit_option_menu import option_menu
from components.logo import render_logo
from utils.helpers import clean_html


def render_sidebar():
    """Render main sidebar shell navigation."""
    with st.sidebar:
        st.markdown("<div style='padding-top: 8px;'></div>", unsafe_allow_html=True)
        render_logo(size="medium", show_tagline=True)

        st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 16px 0 12px 0;'>", unsafe_allow_html=True)

        pages = [
            "Overview",
            "Analyze",
            "ATS",
            "Skills",
            "Optimize",
            "LinkedIn",
            "Roadmap",
            "Settings",
        ]

        icons = [
            "grid-fill",
            "file-earmark-text-fill",
            "speedometer",
            "diagram-3-fill",
            "magic",
            "linkedin",
            "compass-fill",
            "gear-fill",
        ]

        page_mapping = {
            "Dashboard": "Overview",
            "Resume Analysis": "Analyze",
            "ATS Score": "ATS",
            "Skill Gap": "Skills",
            "Resume Rewrite": "Optimize",
            "LinkedIn Optimizer": "LinkedIn",
            "Career Roadmap": "Roadmap",
            "Settings": "Settings",
        }

        reverse_mapping = {v: k for k, v in page_mapping.items()}

        current_internal = st.session_state.get("nav_page", "Dashboard")
        current_display = page_mapping.get(current_internal, "Overview")
        default_index = pages.index(current_display) if current_display in pages else 0

        selected_display = option_menu(
            menu_title=None,
            options=pages,
            icons=icons,
            default_index=default_index,
            key="selected_sidebar_display",
            styles={
                "container": {
                    "padding": "0!important",
                    "background-color": "transparent",
                },
                "icon": {
                    "color": "#4F80FF",
                    "font-size": "14px",
                },
                "nav-link": {
                    "font-size": "13px",
                    "font-weight": "500",
                    "padding": "9px 12px",
                    "border-radius": "8px",
                    "margin": "2px 0",
                    "color": "#9CA3AF",
                    "--hover-color": "#141720",
                },
                "nav-link-selected": {
                    "background-color": "#4F80FF",
                    "color": "#FFFFFF",
                    "font-weight": "600",
                },
            },
        )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 12px 0;'>", unsafe_allow_html=True)

        analyzed = st.session_state.get("analysis_results") is not None
        status_text = "Analysis Ready" if analyzed else "Telemetry Ready"
        status_color = "#2DD4A8" if analyzed else "#667085"

        st.markdown(
            clean_html(
                f"""
                <div style="background: #141720; border: 1px solid rgba(255,255,255,0.08); border-radius: 8px; padding: 10px; font-size: 11px;">
                    <div style="display: flex; align-items: center; gap: 6px; margin-bottom: 2px;">
                        <span style="height: 6px; width: 6px; border-radius: 50%; background: {status_color}; display: inline-block;"></span>
                        <span style="font-weight: 600; color: #F7F8FA;">{status_text}</span>
                    </div>
                    <div style="color: #9CA3AF; font-size: 10px;">
                        {"Target match calculated" if analyzed else "Upload resume to decode"}
                    </div>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

    internal_page = reverse_mapping.get(selected_display, "Dashboard")
    st.session_state.nav_page = internal_page
    return internal_page