"""
LinkedIn Profile Optimization Engine.
"""

from services.gemini_service import is_gemini_available, generate_gemini_response


def _normalize_skills(raw_skills) -> list[str]:
    """
    Defensively normalize any input into a clean list[str] of unique skills.
    Handles list, tuple, set, dict keys, None, empty, strings, and non-string items safely.
    """
    if not raw_skills:
        return []

    cleaned = []
    seen = set()

    if isinstance(raw_skills, (list, tuple, set)):
        items = list(raw_skills)
    elif isinstance(raw_skills, dict):
        items = [k for k in raw_skills.keys() if isinstance(k, str)]
    elif isinstance(raw_skills, str):
        items = [s.strip() for s in raw_skills.split(",") if s.strip()]
    else:
        return []

    for item in items:
        if isinstance(item, str) and item.strip():
            s = item.strip()
            if s.lower() not in seen:
                seen.add(s.lower())
                cleaned.append(s)

    return cleaned


def generate_linkedin_optimization(
    current_headline: str,
    about_text: str,
    top_skills: list[str],
    target_role: str = "Software Engineer",
    use_ai: bool = False,
) -> dict:
    """
    Generate tailored LinkedIn profile optimizations including headlines, About section, and checklist.
    Defaults to deterministic templates unless `use_ai=True` and Gemini is available.
    """
    top_skills = _normalize_skills(top_skills)
    skills_str = ", ".join(top_skills[:8]) if top_skills else "Python, React, System Design, SQL"

    # Default rule-based headline options
    default_headlines = [
        f"{target_role} | {skills_str} | Building Scalable Systems",
        f"Software Engineer & Developer | Specializing in {top_skills[0] if top_skills else 'Python'} & Modern Web Tech",
        f"Passionate {target_role} | Focused on Performance, Quality Code & Problem Solving",
    ]

    default_about = (
        f"I am a {target_role} dedicated to designing and building robust software applications. "
        f"Core technical expertise includes {skills_str}. "
        f"Always eager to collaborate on complex technical challenges and continuous learning."
    )

    if use_ai and is_gemini_available():
        prompt = f"""
Current LinkedIn Headline: "{(current_headline or '')[:200]}"
Current About Section: "{(about_text or '')[:800]}"
Top Candidate Skills: {skills_str}
Target Role: "{(target_role or 'Software Engineer')[:120]}"

Generate:
1. Three catchy, keyword-optimized LinkedIn Headlines (separated by lines). Avoid generic buzzwords like "passionate visionary".
2. An engaging 3-paragraph LinkedIn About section written in first-person ("I").

Format output as JSON:
{{
  "headlines": ["...", "...", "..."],
  "about": "..."
}}
"""
        res = generate_gemini_response(prompt)
        if res and "headlines" in res:
            try:
                import json, re
                match = re.search(r"\{.*\}", res, re.DOTALL)
                if match:
                    parsed = json.loads(match.group(0))
                    return {
                        "headlines": parsed.get("headlines", default_headlines),
                        "about": parsed.get("about", default_about),
                        "top_skills_to_add": top_skills[:10],
                        "checklist": get_linkedin_checklist(),
                        "mode": "ai_generated",
                    }
            except Exception:
                pass

    return {
        "headlines": default_headlines,
        "about": default_about,
        "top_skills_to_add": top_skills[:10],
        "checklist": get_linkedin_checklist(),
        "mode": "deterministic_fallback",
    }


def generate_linkedin_headline(target_role: str, top_skills: list[str], use_ai: bool = False) -> str:
    """Generate a single optimized headline string."""
    top_skills = _normalize_skills(top_skills)
    res = generate_linkedin_optimization("", "", top_skills, target_role, use_ai=use_ai)
    headlines = res.get("headlines", [])
    return headlines[0] if headlines else f"{target_role} | Software Development & Cloud Systems"


def generate_linkedin_about(target_role: str, top_skills: list[str], parsed_data: dict = None, use_ai: bool = False) -> str:
    """Generate an optimized About section string."""
    top_skills = _normalize_skills(top_skills)
    res = generate_linkedin_optimization("", "", top_skills, target_role, use_ai=use_ai)
    return res.get("about", f"Dedicated {target_role} specializing in modern software development and cloud architecture.")


def get_linkedin_checklist() -> list[dict]:
    """Return standard LinkedIn profile optimization checklist."""
    return [
        {"item": "Professional Headshot & Custom Banner", "status": "Recommended"},
        {"item": "Keyword-Rich Headline (Include target job title & key skills)", "status": "Essential"},
        {"item": "First-Person About Section (Highlight impact & tech stack)", "status": "Essential"},
        {"item": "Add 5+ Featured Skills matching job posting", "status": "Essential"},
        {"item": "Custom LinkedIn URL (e.g., linkedin.com/in/first-last)", "status": "Recommended"},
        {"item": "Attach Github & Project Links in Featured section", "status": "Recommended"},
    ]
