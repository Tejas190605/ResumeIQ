"""
ResumeIQ Brand Logo Component — Geometric SVG Mark & Wordmark.
Uses st.html to guarantee zero raw HTML code block escaping.
"""

import streamlit as st
from utils.helpers import clean_html


def render_logo(size: str = "medium", show_tagline: bool = True):
    """
    Render clean geometric ResumeIQ SVG brand mark and wordmark.
    Size options: 'small', 'medium', 'large'
    """
    font_size = "22px" if size == "medium" else ("28px" if size == "large" else "18px")
    mark_size = "26px" if size == "medium" else ("32px" if size == "large" else "22px")

    st.html(
        clean_html(
            f"""
            <div style="display: flex; align-items: center; gap: 10px;">
                <svg width="{mark_size}" height="{mark_size}" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <rect width="32" height="32" rx="8" fill="url(#logo_grad)" />
                    <path d="M9 22V10H15C17.2091 10 19 11.7909 19 14C19 16.2091 17.2091 18 15 18H9M15 18L21 22" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
                    <circle cx="22" cy="10" r="2.5" fill="#2DD4A8" />
                    <defs>
                        <linearGradient id="logo_grad" x1="0" y1="0" x2="32" y2="32" gradientUnits="userSpaceOnUse">
                            <stop stop-color="#5B8CFF"/>
                            <stop offset="1" stop-color="#8B5CF6"/>
                        </linearGradient>
                    </defs>
                </svg>
                <div>
                    <span style="font-family: 'Manrope', sans-serif; font-size: {font_size}; font-weight: 800; color: #F7F8FA; letter-spacing: -0.02em;">
                        Resume<span style="color: #5B8CFF;">IQ</span>
                    </span>
                    {"<div style='font-size: 11px; color: #9CA3AF; font-weight: 500; letter-spacing: 0.05em; text-transform: uppercase; margin-top: -2px;'>Career Intelligence System</div>" if show_tagline else ""}
                </div>
            </div>
            """
        )
    )
