"""
Modern hero header component for ResumeIQ.
Uses st.html to guarantee zero raw HTML code block escaping.
"""

import streamlit as st
from utils.helpers import clean_html


def render_hero():
    """Render hero header banner with concise product tagline."""
    st.html(
        clean_html(
            """
            <div class="hero-container">
                <div class="badge-tag">
                    <span>⚡</span> Intelligent Resume & Career Optimization Platform
                </div>
                <h1 class="main-title">
                    Smarter <span>Resumes.</span><br>Better Careers.
                </h1>
                <p class="subtitle-text">
                    See how well your resume matches the role — and what to improve. 
                    ResumeIQ combines spaCy NLP, SentenceTransformers, explainable ATS scoring, 
                    and generative AI optimization.
                </p>
            </div>
            """
        )
    )