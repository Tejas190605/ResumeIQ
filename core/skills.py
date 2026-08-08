"""
NLP Skill Extraction Engine using spaCy and domain taxonomy.
Handles boundary checking and case constraints for short skills (Go, C, R, C++, C#).
"""

import re
import spacy
import streamlit as st
from utils.constants import SKILL_TAXONOMY, SKILL_ALIASES


@st.cache_resource
def load_spacy_nlp():
    """Load and cache spaCy model with automatic download fallback."""
    try:
        nlp = spacy.load("en_core_web_sm")
    except Exception:
        try:
            spacy.cli.download("en_core_web_sm")
            nlp = spacy.load("en_core_web_sm")
        except Exception:
            nlp = spacy.blank("en")
    return nlp


# Skills requiring strict case or contextual boundary constraints
SENSITIVE_SHORT_SKILLS = {"Go", "C", "R", "C++", "C#"}


def is_valid_short_skill_match(skill: str, text: str) -> bool:
    """
    Check if a short/sensitive skill match (e.g. 'Go', 'C', 'R') is a genuine tech skill
    rather than a common English word like 'go to work' or single letter 'c'.
    """
    if skill == "Go":
        # Golang is unambiguous
        if re.search(r"\bGolang\b", text, re.IGNORECASE):
            return True
        # Explicit Go programming/developer context
        if re.search(r"\bGo\s+(?:language|programming|developer|code|backend)\b", text, re.IGNORECASE):
            return True
        # Go in technical language lists (strict case sensitive)
        if re.search(r"\b(?:Python|Java|C\+\+|Rust|Go)\b", text):
            return True
        # Capitalized 'Go' when not part of 'Go to' or common verb
        if re.search(r"\bGo\b", text) and not re.search(r"\bgo\s+to\b", text, re.IGNORECASE):
            return True
        return False

    elif skill == "C":
        # Strict C language context
        if re.search(r"\bC\s+(?:language|programming|developer)\b|\bC/C\+\+\b|\b(?:C,\s*C\+\+|Python,\s*C)\b", text):
            return True
        return False

    elif skill == "R":
        # Strict R language context
        if re.search(r"\bR\s+(?:language|programming|statistical|studio)\b|\b(?:Python,\s*R|SQL,\s*R)\b", text):
            return True
        return False

    elif skill in ("C++", "C#"):
        pattern = r"\b" + re.escape(skill) + r"\b"
        return bool(re.search(pattern, text, re.IGNORECASE))

    return True


def extract_skills_from_text(text: str) -> dict:
    """
    Extract skills from text using spaCy and domain taxonomy regex matching.
    Returns:
      - 'by_category': dict mapping category -> list of skills found
      - 'flat_skills': set of unique normalized skill strings
    """
    if not text or not text.strip():
        return {"by_category": {}, "flat_skills": set()}

    nlp = load_spacy_nlp()
    text_lower = text.lower()

    found_by_category = {cat: set() for cat in SKILL_TAXONOMY.keys()}
    flat_normalized = set()

    # 1. Alias matching
    for alias, canonical in SKILL_ALIASES.items():
        # Skip raw single word 'go' alias to avoid matching general verb 'go'
        if alias.lower() == "go":
            continue

        pattern = r"\b" + re.escape(alias.lower()) + r"\b"
        if re.search(pattern, text_lower):
            if alias.lower() in ("golang", "reactjs", "vuejs", "nodejs", "expressjs", "nextjs", "postgresql", "mongodb", "k8s"):
                flat_normalized.add(canonical)
                for cat, skills in SKILL_TAXONOMY.items():
                    if canonical in skills:
                        found_by_category[cat].add(canonical)
            else:
                if canonical in SENSITIVE_SHORT_SKILLS and not is_valid_short_skill_match(canonical, text):
                    continue
                flat_normalized.add(canonical)
                for cat, skills in SKILL_TAXONOMY.items():
                    if canonical in skills:
                        found_by_category[cat].add(canonical)

    # 2. Taxonomy matching
    for cat, skills in SKILL_TAXONOMY.items():
        for skill in skills:
            skill_lower = skill.lower()
            pattern = r"\b" + re.escape(skill_lower) + r"\b"
            
            if re.search(pattern, text_lower):
                if skill in SENSITIVE_SHORT_SKILLS and not is_valid_short_skill_match(skill, text):
                    continue
                found_by_category[cat].add(skill)
                flat_normalized.add(skill)

    by_category_formatted = {
        cat: sorted(list(skills_set))
        for cat, skills_set in found_by_category.items()
        if skills_set
    }

    return {
        "by_category": by_category_formatted,
        "flat_skills": flat_normalized,
    }


def normalize_skill_name(skill: str) -> str:
    """Normalize a skill alias to its canonical taxonomy name."""
    skill_clean = skill.strip().lower()
    return SKILL_ALIASES.get(skill_clean, skill.strip())
