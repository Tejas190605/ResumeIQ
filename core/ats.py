"""
Deterministic 100-Point Explainable ATS Readiness Engine & Quality Evaluator.
"""

from utils.constants import ATS_WEIGHTS


def calculate_ats_score(
    parsed_resume: dict,
    resume_skills: set,
    skill_gap_results: dict,
    semantic_results: dict,
    jd_text: str,
) -> dict:
    """
    Compute explainable ATS readiness score (0 to 100) using weighted deterministic signals.
    Guarantees 0 <= Score <= 100 and monotonic scaling across relevance tiers.
    """
    # 1. Keyword Coverage Score (25%)
    skill_coverage = skill_gap_results.get("skill_coverage_pct", 0.0)
    keyword_score = max(0.0, min(100.0, float(skill_coverage)))

    # 2. Skill Match Score (25%)
    matched_count = len(skill_gap_results.get("matched_skills", []))
    missing_high = len(skill_gap_results.get("missing_skills", {}).get("high", []))
    total_jd = skill_gap_results.get("jd_total_skills", 0)
    
    if total_jd > 0:
        skill_match_score = max(0.0, min(100.0, ((matched_count - (missing_high * 0.4)) / total_jd) * 100.0))
    else:
        skill_match_score = 50.0

    # 3. Semantic Relevance Score (20%)
    semantic_score = max(0.0, min(100.0, float(semantic_results.get("overall_similarity", 50.0))))

    # 4. Section Completeness Score (10%)
    sections = parsed_resume.get("sections", {})
    contact = parsed_resume.get("contact_info", {})
    word_count = parsed_resume.get("word_count", 0)

    section_points = 0
    total_sections = 6

    if sections.get("summary"): section_points += 1
    if sections.get("experience"): section_points += 2
    if sections.get("education"): section_points += 1
    if sections.get("skills"): section_points += 1
    if contact.get("emails") or contact.get("phones"): section_points += 1

    section_completeness_score = max(0.0, min(100.0, (section_points / total_sections) * 100.0))

    # 5. Experience Relevance Score (10%)
    exp_matches = semantic_results.get("section_matches", {}).get("experience_vs_jd", semantic_score)
    experience_score = max(0.0, min(100.0, float(exp_matches)))

    # 6. Formatting & Bullet Quality Score (10%)
    b_analysis = parsed_resume.get("bullet_analysis", {})
    quant_ratio = b_analysis.get("quantified_ratio", 0.0)
    verb_ratio = b_analysis.get("strong_verb_ratio", 0.0)

    formatting_score = 30.0
    if 250 <= word_count <= 800:
        formatting_score += 30.0
    elif word_count > 100:
        formatting_score += 15.0

    if quant_ratio >= 25.0:
        formatting_score += 20.0
    if verb_ratio >= 40.0:
        formatting_score += 20.0

    formatting_score = max(0.0, min(100.0, float(formatting_score)))

    # Handle edge case: empty resume or empty JD
    if word_count < 20 or not jd_text.strip():
        overall_ats = 15.0
    else:
        weights = ATS_WEIGHTS
        overall_ats = (
            keyword_score * weights["keyword_coverage"] +
            skill_match_score * weights["skill_match"] +
            semantic_score * weights["semantic_relevance"] +
            section_completeness_score * weights["section_completeness"] +
            experience_score * weights["experience_relevance"] +
            formatting_score * weights["formatting_quality"]
        )

    overall_ats = round(max(0.0, min(100.0, overall_ats)), 1)

    breakdown = {
        "Keyword Coverage": round(keyword_score, 1),
        "Skill Match": round(skill_match_score, 1),
        "Semantic Relevance": round(semantic_score, 1),
        "Section Completeness": round(section_completeness_score, 1),
        "Experience Relevance": round(experience_score, 1),
        "Formatting Quality": round(formatting_score, 1),
    }

    positive_drivers, negative_drivers, next_steps = generate_score_explanations(
        overall_ats, breakdown, skill_gap_results, b_analysis
    )

    return {
        "overall_score": overall_ats,
        "breakdown": breakdown,
        "positive_drivers": positive_drivers,
        "negative_drivers": negative_drivers,
        "recommendations": next_steps,
    }


def generate_score_explanations(overall: float, breakdown: dict, skill_gap: dict, b_analysis: dict) -> tuple:
    """Generate positive boost factors, negative factors, and action items."""
    pos = []
    neg = []
    steps = []

    matched = skill_gap.get("matched_skills", [])
    high_missing = skill_gap.get("missing_skills", {}).get("high", [])

    if len(matched) >= 5:
        pos.append(f"Strong skill alignment with {len(matched)} key technologies matched.")
    elif len(matched) > 0:
        pos.append(f"Matched {len(matched)} core skills from the job description.")
    else:
        neg.append("Low direct skill overlap detected with target job requirements.")

    if high_missing:
        neg.append(f"Missing {len(high_missing)} high-priority required skills (e.g. {', '.join(high_missing[:3])}).")
        steps.append({
            "priority": "High",
            "text": f"Incorporate missing core skills: {', '.join(high_missing[:3])}",
            "reason": "These skills appear prominently in the target job requirements.",
        })

    if breakdown["Semantic Relevance"] >= 75:
        pos.append("High contextual & semantic relevance between experience descriptions and role responsibilities.")
    elif breakdown["Semantic Relevance"] < 55:
        neg.append("Semantic similarity is moderate; bullet points could better mirror target role terminology.")
        steps.append({
            "priority": "Medium",
            "text": "Tailor action verbs and domain terminology to match the job post description.",
            "reason": "Contextual alignment boosts semantic ATS matching.",
        })

    quant_ratio = b_analysis.get("quantified_ratio", 0.0)
    if quant_ratio >= 25.0:
        pos.append(f"Strong quantification of impact ({quant_ratio}% of bullet points contain metrics/data).")
    else:
        neg.append(f"Only {quant_ratio}% of bullet points contain quantified metrics or numbers.")
        steps.append({
            "priority": "High",
            "text": "Add measurable achievements (percentages, revenue growth, user scale, latency reductions).",
            "reason": "Quantified bullets significantly increase recruiter callback rates.",
        })

    if not steps:
        steps.append({
            "priority": "Low",
            "text": "Maintain current high alignment and keep contact info up to date.",
            "reason": "Your resume shows strong baseline ATS readiness.",
        })

    return pos, neg, steps
