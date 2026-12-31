"""
Settings & System Diagnostics Page.
"""

import os
import streamlit as st
from utils.helpers import reset_analysis
from services.gemini_service import is_gemini_available


def render_settings_page():
    """Render Settings & API Status page."""
    st.markdown(
        """
        <div style="margin-bottom: 24px;">
            <h1 style="font-size: 32px; font-weight: 800; color: #FAFAFA; margin-bottom: 6px;">
                Platform Settings & Environment
            </h1>
            <p style="font-size: 15px; color: #A1A1AA; margin: 0;">
                System configuration, ML engine diagnostics, and session management.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### 🔌 Service & API Diagnostics")

    gemini_status = "Configured (Opt-In Only)" if is_gemini_available() else "Offline / Not Configured"
    gemini_color = "#22C55E" if is_gemini_available() else "#F59E0B"

    st.markdown(
        f"""
        <div style="background: #111113; border: 1px solid #27272A; border-radius: 12px; padding: 18px; margin-bottom: 20px;">
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
                <span style="font-size: 15px; font-weight: 600; color: #FAFAFA;">Gemini Generative AI API</span>
                <span style="background: {gemini_color}20; color: {gemini_color}; padding: 4px 12px; border-radius: 9999px; font-size: 12px; font-weight: 700;">
                    {gemini_status}
                </span>
            </div>
            <p style="font-size: 13px; color: #A1A1AA; margin: 0;">
                Optional for non-personal/synthetic rewrites only. Core analysis and default optimizers run deterministically without transmitting resumes.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    from core.embeddings import load_embedding_model
    from utils.constants import SKILL_TAXONOMY, SKILL_ALIASES

    unique_skills = {s for skills in SKILL_TAXONOMY.values() for s in skills}
    embed_model = load_embedding_model()
    embed_status = "✓ SentenceTransformers Active" if embed_model is not None else "✓ TF-IDF Lightweight Mode"
    embed_color = "#22C55E" if embed_model is not None else "#4F80FF"
    embed_detail = "all-MiniLM-L6-v2 embeddings loaded" if embed_model is not None else "Fast local TF-IDF cosine similarity active"

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f"""
            <div style="background: #18181B; border: 1px solid #27272A; border-radius: 10px; padding: 14px;">
                <div style="font-size: 13px; color: #22C55E; font-weight: 700;">✓ Taxonomy Skill Engine</div>
                <div style="font-size: 12px; color: #A1A1AA; margin-top: 4px;">{len(unique_skills)} canonical skills across {len(SKILL_TAXONOMY)} domains ({len(SKILL_ALIASES)} aliases)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div style="background: #18181B; border: 1px solid #27272A; border-radius: 10px; padding: 14px;">
                <div style="font-size: 13px; color: {embed_color}; font-weight: 700;">{embed_status}</div>
                <div style="font-size: 12px; color: #A1A1AA; margin-top: 4px;">{embed_detail}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<hr style='border-color: #27272A; margin: 32px 0;'>", unsafe_allow_html=True)
    st.markdown("### 🗑️ Data & Session Management")

    st.write("Reset all current session data including uploaded resume, extracted skills, and analysis results.")

    if st.button("Clear Session & Reset Data", use_container_width=True):
        reset_analysis()
        st.success("Session state successfully reset.")
        st.rerun()
