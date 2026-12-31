"""
AI Resume Optimizer powered by optional Gemini AI with strict anti-hallucination guardrails
and deterministic offline fallback.
"""

from services.gemini_service import (
    is_gemini_available,
    generate_gemini_response,
    get_last_gemini_status,
)


SYSTEM_GUARDRAIL = """
You are an expert ATS Resume Optimizer and Career Coach.
CRITICAL RULES FOR RESUME CONTENT WRITING:
1. NEVER INVENT metrics, percentages, dollar figures, job titles, companies, dates, or certifications.
2. If the user bullet says "built a web app", DO NOT fabricate "increased traffic by 40%".
3. Use strong active verbs (e.g. Engineered, Architected, Designed, Spearheaded, Implemented).
4. Keep rewrites professional, truthful, and concise.
5. If measurable impact is missing, suggest: "[Add measurable metric if available, e.g., latency or users]".
"""


def _deterministic_bullet_rewrite(original_bullet: str) -> str:
    """Rewrite a bullet using deterministic strong action verbs without fabricating metrics."""
    words = original_bullet.strip().split()
    first_word = words[0].lower() if words else ""
    rest_text = " ".join(words[1:]) if len(words) > 1 else ""

    verb_upgrades = {
        "developed": "Architected and deployed",
        "built": "Engineered and shipped",
        "worked": "Collaborated on",
        "helped": "Spearheaded improvements in",
        "assisted": "Contributed to engineering of",
        "made": "Designed and implemented",
        "created": "Pioneered development of",
        "wrote": "Authored and optimized",
    }

    if first_word in verb_upgrades:
        improved = f"{verb_upgrades[first_word]} {rest_text}"
    elif not first_word.endswith("ed"):
        stripped = original_bullet.strip()
        improved = f"Engineered {stripped[0].lower()}{stripped[1:]}"
    else:
        improved = original_bullet.strip()

    if not any(char.isdigit() or char == "%" for char in improved):
        improved += " [Add quantitative impact, e.g., throughput, latency, or % efficiency]"

    return improved


def rewrite_bullet_point(original_bullet: str, jd_text: str = "", use_ai: bool = False) -> dict:
    """
    Rewrite a weak or unquantified resume bullet point.
    Defaults to deterministic mode; only calls external Gemini AI when `use_ai=True`
    (after user reviews eligible non-personal, non-confidential text) and API is available.
    """
    if not original_bullet or not original_bullet.strip():
        return {"original": "", "improved": "", "status": "empty", "rationale": ""}

    if not use_ai or not is_gemini_available():
        improved = _deterministic_bullet_rewrite(original_bullet)
        reason = (
            "Deterministic action-verb upgrade (external AI not requested for this text)."
            if not use_ai
            else "Deterministic action-verb upgrade (Gemini AI is not configured or unavailable)."
        )
        return {
            "original": original_bullet,
            "improved": improved,
            "status": "deterministic_fallback",
            "rationale": reason,
        }

    prompt = f"""
Original Resume Bullet Point:
"{original_bullet[:800]}"

Target Job Description Context (if relevant):
"{(jd_text or '')[:400]}"

Instruction:
Rewrite this bullet point to be ATS-optimized, concise, and impact-driven.
Maintain absolute truthfulness. Do not invent fake statistics or technologies.
Return ONLY the rewritten bullet point text.
"""

    improved_text = generate_gemini_response(prompt, system_instruction=SYSTEM_GUARDRAIL)
    if not improved_text:
        return {
            "original": original_bullet,
            "improved": _deterministic_bullet_rewrite(original_bullet),
            "status": "deterministic_fallback",
            "rationale": get_last_gemini_status() or "Gemini unavailable; applied deterministic action-verb upgrade.",
        }

    return {
        "original": original_bullet,
        "improved": improved_text,
        "status": "ai_generated",
        "rationale": "Generated via Gemini AI with anti-hallucination guardrails (review before using).",
    }


def enhance_summary(original_summary: str, target_role: str = "", use_ai: bool = False) -> str:
    """Enhance candidate summary statement for target job alignment."""
    cleaned = (original_summary or "").strip()
    if not cleaned:
        return "Results-oriented professional with technical experience in software development and system architecture."

    if not use_ai or not is_gemini_available():
        role_label = target_role.strip() if target_role else "software engineering"
        return f"Results-focused {role_label} professional. {cleaned}"

    prompt = f"""
Original Resume Summary:
"{cleaned[:1200]}"

Target Role: "{(target_role or 'Software Engineer / Technology Role')[:120]}"

Rewrite this summary in 2-3 compelling, professional sentences tailored for ATS readability.
Do NOT introduce fabricated experience.
"""
    result = generate_gemini_response(prompt, system_instruction=SYSTEM_GUARDRAIL)
    if not result:
        role_label = target_role.strip() if target_role else "software engineering"
        return f"Results-focused {role_label} professional. {cleaned}"
    return result
