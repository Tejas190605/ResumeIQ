"""
Resume text parser: Extracts contact info, candidate name, sections, and bullet quality signals.
"""

import re
from utils.helpers import clean_text, extract_emails, extract_phones, extract_urls
from utils.constants import ACTION_VERBS, WEAK_VERBS


NON_NAME_HEADERS = {
    "resume", "curriculum vitae", "cv", "profile", "contact", "summary",
    "software engineer", "senior software engineer", "full stack engineer",
    "full stack developer", "backend engineer", "frontend developer",
    "data scientist", "ai engineer", "machine learning engineer",
    "product manager", "project manager", "devops engineer", "page 1", "page 2"
}


def parse_resume(raw_text: str) -> dict:
    """
    Parse raw resume text into structured components.
    """
    cleaned = clean_text(raw_text)
    
    contact_info = {
        "emails": extract_emails(cleaned),
        "phones": extract_phones(cleaned),
        "urls": extract_urls(cleaned),
        "name": extract_candidate_name(cleaned),
    }

    sections = extract_sections(cleaned)
    bullets = extract_bullet_points(cleaned)
    bullet_analysis = analyze_bullets(bullets)

    return {
        "raw_text": cleaned,
        "contact_info": contact_info,
        "sections": sections,
        "bullets": bullets,
        "bullet_analysis": bullet_analysis,
        "word_count": len(cleaned.split()),
        "character_count": len(cleaned),
    }


def extract_candidate_name(text: str) -> str:
    """
    Detect candidate name from top lines of resume.
    Refrains from guessing if lines contain job titles or document headers.
    """
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    if not lines:
        return "Unknown Candidate"

    for line in lines[:5]:
        line_lower = line.lower().strip()
        # Skip if contains email, phone, web links, or blacklisted header/job title
        if re.search(r"@|\d{5,}|http|www\.", line_lower):
            continue
        if line_lower in NON_NAME_HEADERS or any(h in line_lower for h in ["curriculum", "resume", "engineer", "developer", "manager"]):
            continue

        words = line.split()
        if 1 <= len(words) <= 4 and all(w.isalpha() or "." in w for w in words):
            # Verify capitalized name candidate
            return line.title()

    return "Unknown Candidate"


def extract_sections(text: str) -> dict:
    """Partition text into standard resume sections using section header regex matching."""
    section_patterns = {
        "summary": r"(?:professional\s+summary|executive\s+summary|summary|profile|about\s+me)",
        "experience": r"(?:work\s+experience|professional\s+experience|employment\s+history|experience)",
        "education": r"(?:education|academic\s+background|qualifications)",
        "projects": r"(?:projects|personal\s+projects|key\s+projects|portfolio)",
        "skills": r"(?:skills|technical\s+skills|core\s+competencies|technologies)",
        "certifications": r"(?:certifications|licenses|courses|certificates)",
    }

    lines = text.split("\n")
    parsed_sections = {sec: "" for sec in section_patterns.keys()}
    current_sec = "summary"
    section_text_map = {sec: [] for sec in section_patterns.keys()}

    for line in lines:
        line_clean = line.strip().lower()
        matched_header = None

        for sec, pattern in section_patterns.items():
            if re.match(r"^#*\s*" + pattern + r"\s*:?$", line_clean, re.IGNORECASE):
                matched_header = sec
                break

        if matched_header:
            current_sec = matched_header
        else:
            section_text_map[current_sec].append(line)

    for sec in parsed_sections:
        parsed_sections[sec] = "\n".join(section_text_map[sec]).strip()

    return parsed_sections


def extract_bullet_points(text: str) -> list[str]:
    """Extract individual bullet point strings from resume text."""
    lines = text.split("\n")
    bullets = []

    for line in lines:
        line_str = line.strip()
        if re.match(r"^[\u2022\u2023\u25E6\u2043\u2219\-\*\>\➢]\s*", line_str) or re.match(r"^\d+[\.\)]\s+", line_str):
            clean_bullet = re.sub(r"^[\u2022\u2023\u25E6\u2043\u2219\-\*\>\➢\d\.\)]+\s*", "", line_str).strip()
            if len(clean_bullet) > 15:
                bullets.append(clean_bullet)
        elif len(line_str) > 40 and not line_str.endswith(":") and any(line_str.lower().startswith(v) for v in ACTION_VERBS):
            bullets.append(line_str)

    return bullets


def analyze_bullets(bullets: list[str]) -> dict:
    """Analyze bullet quality: strong verbs, quantification metrics, and weak verbs."""
    if not bullets:
        return {
            "total_bullets": 0,
            "quantified_bullets": 0,
            "strong_verb_bullets": 0,
            "weak_verb_bullets": 0,
            "quantified_ratio": 0.0,
            "strong_verb_ratio": 0.0,
            "weak_bullets": [],
        }

    total = len(bullets)
    quantified = 0
    strong_verbs = 0
    weak_verbs = 0
    weak_bullets_list = []

    metric_regex = r"\d+%\s*|\$\d+|\d+\+|\b\d+\b\s*(?:users|clients|projects|ms|sec|hours|percent|increase|reduction|growth|revenue)"

    for b in bullets:
        b_lower = b.lower()
        first_word = b_lower.split()[0] if b_lower.split() else ""

        if re.search(metric_regex, b_lower):
            quantified += 1

        if first_word in ACTION_VERBS:
            strong_verbs += 1
        elif any(b_lower.startswith(w) for w in WEAK_VERBS) or first_word in WEAK_VERBS:
            weak_verbs += 1
            weak_bullets_list.append(b)

    return {
        "total_bullets": total,
        "quantified_bullets": quantified,
        "strong_verb_bullets": strong_verbs,
        "weak_verb_bullets": weak_verbs,
        "quantified_ratio": round((quantified / total) * 100, 1),
        "strong_verb_ratio": round((strong_verbs / total) * 100, 1),
        "weak_bullets": weak_bullets_list,
    }
