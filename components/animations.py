"""
Signature 1: Micro-Animated Resume Scanner Component for ResumeIQ.
"""

import time
import textwrap
import streamlit as st
from components.scanner_component import render_scanner_component as render_scanner_iframe


def render_scanner_component(is_demo: bool = False):
    """
    Render Signature 1: Micro-animated Resume Scanner with floating skill badges
    and vertical laser beam using components.v1.html iframe.
    """
    render_scanner_iframe(height=290)


def render_analysis_animation():
    """Render 7-stage staged loading analysis transition."""
    steps = [
        ("Reading resume document...", "Extracting text structure and metadata"),
        ("Section & contact parsing...", "Identifying experience, skills, and education"),
        ("Extracting skills & taxonomy...", "Matching against 300+ technical skill patterns"),
        ("Analyzing job description...", "Categorizing role requirements and keywords"),
        ("Computing semantic similarity...", "Encoding embeddings via SentenceTransformers"),
        ("Calculating ATS score...", "Evaluating keyword coverage & experience fit"),
        ("Generating actionable advice...", "Identifying gaps and score drivers"),
    ]

    container = st.empty()

    for step_idx, (title, subtext) in enumerate(steps):
        progress_pct = int(((step_idx + 1) / len(steps)) * 100)
        
        step_html = textwrap.dedent(
            f"""
            <div class="loading-box" style="background:#0E1015; border:1px solid rgba(255,255,255,0.08); border-radius:12px; padding:24px; text-align:center; margin:20px 0;">
                <div class="loading-step-text" style="font-size:16px; font-weight:700; color:#F7F8FA;">{title}</div>
                <div class="loading-subtext" style="font-size:13px; color:#9CA3AF; margin-top:4px;">{subtext} ({progress_pct}%)</div>
                <div style="background: #141720; border-radius: 9999px; height: 6px; width: 60%; margin: 16px auto 0 auto; overflow: hidden;">
                    <div style="background: linear-gradient(90deg, #4F80FF, #A78BFA); height: 100%; width: {progress_pct}%; transition: width 0.3s ease;"></div>
                </div>
            </div>
            """
        )
        container.markdown(step_html, unsafe_allow_html=True)
        time.sleep(0.1)

    container.empty()
