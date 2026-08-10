"""
Skill gap analysis & keyword intelligence engine.
"""

import re
from core.skills import extract_skills_from_text, normalize_skill_name
from utils.constants import SKILL_TAXONOMY, SKILL_ALIASES


STOP_KEYWORDS = {
    "the", "and", "or", "for", "with", "candidate", "work", "team", "experience",
    "job", "role", "company", "opportunity", "ability", "skill", "skills", "year", "years"
}


def safe_skill_pattern(skill: str) -> str:
    """Build a regex pattern with boundary checks that safely handles parenthetical & non-alphanumeric skill names."""
    escaped = re.escape(skill.lower())
    prefix = r"\b" if (skill and re.match(r"\w", skill[0])) else ""
    suffix = r"\b" if (skill and re.match(r"\w", skill[-1])) else ""
    return prefix + escaped + suffix


def analyze_skill_gap(resume_skills: set, jd_text: str) -> dict:
    """
    Compare resume skills against target Job Description skills.
    Categorizes missing skills into High, Medium, and Low priorities based on JD frequency and context.
    """
    jd_skill_data = extract_skills_from_text(jd_text)
    jd_skills = jd_skill_data["flat_skills"]

    matched_skills = sorted(list(resume_skills.intersection(jd_skills)))
    missing_skills_set = jd_skills - resume_skills
    additional_skills = sorted(list(resume_skills - jd_skills))

    jd_text_lower = jd_text.lower()
    high_priority = []
    med_priority = []
    low_priority = []

    for skill in missing_skills_set:
        pattern = safe_skill_pattern(skill)
        occurrences = len(re.findall(pattern, jd_text_lower))
        is_in_reqs = bool(re.search(r"(?:requirements|qualifications|must have|essential).*" + pattern, jd_text_lower, re.DOTALL))

        if occurrences >= 2 or is_in_reqs:
            high_priority.append((skill, occurrences))
        elif occurrences == 1:
            med_priority.append((skill, occurrences))
        else:
            low_priority.append((skill, occurrences))

    high_priority = [s[0] for s in sorted(high_priority, key=lambda x: x[1], reverse=True)]
    med_priority = [s[0] for s in sorted(med_priority, key=lambda x: x[1], reverse=True)]
    low_priority = [s[0] for s in sorted(low_priority, key=lambda x: x[1], reverse=True)]

    skill_coverage = round((len(matched_skills) / len(jd_skills) * 100.0), 1) if jd_skills else 100.0

    return {
        "matched_skills": matched_skills,
        "missing_skills": {
            "high": high_priority,
            "medium": med_priority,
            "low": low_priority,
            "all": sorted(list(missing_skills_set)),
        },
        "additional_skills": additional_skills,
        "jd_total_skills": len(jd_skills),
        "skill_coverage_pct": skill_coverage,
        "by_category": jd_skill_data["by_category"],
    }


def get_skill_alias_patterns(skill: str) -> list[str]:
    """
    Get all alias variations for a canonical skill name to ensure keyword matrix
    matches variations like 'REST API', 'REST APIs', 'RESTful API', 'RESTful APIs'.
    """
    skill_clean = skill.strip().lower()
    aliases = [skill_clean]
    for alias, canonical in SKILL_ALIASES.items():
        if canonical.lower() == skill_clean and alias.lower() not in ("go", "c", "r", "rest"):
            aliases.append(alias.lower())
    return list(set(aliases))


def extract_keyword_matrix(resume_text: str, jd_text: str) -> list[dict]:
    """
    Extract key terms from JD and check presence/representation in resume text.
    Filters out generic stop words and returns formatted matrix list.
    """
    jd_skills_data = extract_skills_from_text(jd_text)
    resume_skills_set = extract_skills_from_text(resume_text)["flat_skills"]
    matrix = []
    resume_lower = resume_text.lower()

    for category, skills in jd_skills_data["by_category"].items():
        for skill in skills:
            if skill.lower() in STOP_KEYWORDS:
                continue

            alias_list = get_skill_alias_patterns(skill)
            count = 0
            for alias in alias_list:
                pattern = safe_skill_pattern(alias)
                count += len(re.findall(pattern, resume_lower))
            
            if count >= 2 or (count >= 1 and skill in resume_skills_set):
                status = "Present"
            elif count == 1 or skill in resume_skills_set:
                status = "Weakly Represented"
            else:
                status = "Missing"

            matrix.append({
                "keyword": skill,
                "category": category,
                "status": status,
                "count": count,
            })

    return matrix
