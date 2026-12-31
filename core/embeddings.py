"""
Semantic similarity engine using SentenceTransformers (all-MiniLM-L6-v2)
with automatic lightweight TF-IDF fallback for constrained environments.
"""

import os
import numpy as np
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def is_lightweight_mode() -> bool:
    return os.getenv("RESUMEIQ_LIGHTWEIGHT_MODE", "false").strip().lower() in ("1", "true", "yes")


@st.cache_resource
def load_embedding_model():
    """Load and cache sentence-transformers all-MiniLM-L6-v2 model unless lightweight mode is active."""
    if is_lightweight_mode():
        return None
    try:
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer("all-MiniLM-L6-v2")
        return model
    except Exception:
        st.warning("SentenceTransformers model unavailable in this environment. Using TF-IDF similarity fallback.")
        return None


def _tfidf_similarity(text_a: str, text_b: str) -> float:
    if not text_a.strip() or not text_b.strip():
        return 0.0
    try:
        vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        mat = vec.fit_transform([text_a, text_b])
        return float(cosine_similarity(mat[0:1], mat[1:2])[0][0])
    except Exception:
        return 0.0


def calculate_cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """Calculate cosine similarity between two 1D vector embeddings."""
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return float(np.dot(vec1, vec2) / (norm1 * norm2))


def compute_semantic_match(resume_text: str, jd_text: str, parsed_sections: dict = None) -> dict:
    """
    Compute semantic similarity scores between resume and job description.
    Returns:
      - 'overall_similarity': float (0.0 to 100.0)
      - 'section_matches': dict mapping section pair -> similarity score
    """
    model = load_embedding_model()

    if not resume_text.strip() or not jd_text.strip():
        return {
            "overall_similarity": 0.0,
            "section_matches": {},
            "engine": "tfidf_lightweight" if is_lightweight_mode() else "sentence_transformers",
        }

    if not model:
        overall_sim = _tfidf_similarity(resume_text, jd_text)
        overall_score = round(max(0.0, min(100.0, overall_sim * 100.0)), 1)
        section_matches = {}
        if parsed_sections:
            skills_text = parsed_sections.get("skills", "")
            exp_text = parsed_sections.get("experience", "")
            if skills_text:
                section_matches["skills_vs_jd"] = round(_tfidf_similarity(skills_text, jd_text) * 100.0, 1)
            if exp_text:
                section_matches["experience_vs_jd"] = round(_tfidf_similarity(exp_text, jd_text) * 100.0, 1)
        return {
            "overall_similarity": overall_score,
            "section_matches": section_matches,
            "engine": "tfidf_lightweight",
        }

    # Encode full texts
    embeddings = model.encode([resume_text, jd_text], convert_to_numpy=True)
    overall_sim = calculate_cosine_similarity(embeddings[0], embeddings[1])
    overall_score = round(max(0.0, min(100.0, overall_sim * 100.0)), 1)

    # Section-aware similarity if sections provided
    section_matches = {}
    if parsed_sections:
        skills_text = parsed_sections.get("skills", "")
        exp_text = parsed_sections.get("experience", "")

        if skills_text:
            s_emb = model.encode([skills_text, jd_text], convert_to_numpy=True)
            section_matches["skills_vs_jd"] = round(calculate_cosine_similarity(s_emb[0], s_emb[1]) * 100.0, 1)

        if exp_text:
            e_emb = model.encode([exp_text, jd_text], convert_to_numpy=True)
            section_matches["experience_vs_jd"] = round(calculate_cosine_similarity(e_emb[0], e_emb[1]) * 100.0, 1)

    return {
        "overall_similarity": overall_score,
        "section_matches": section_matches,
    }
