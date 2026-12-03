"""
AI Resume Optimizer powered by Gemini with strict anti-hallucination guardrails.
"""

from services.gemini_service import is_gemini_available, generate_gemini_response


SYSTEM_GUARDRAIL = """
You are an expert ATS Resume Optimizer and Career Coach.
CRITICAL RULES FOR RESUME CONTENT WRITING:
1. NEVER INVENT metrics, percentages, dollar figures, job titles, companies, dates, or certifications.
2. If the user bullet says "built a web app", DO NOT fabricate "increased traffic by 40%".
3. Use strong active verbs (e.g. Engineered, Architected, Designed, Spearheaded, Implemented).
4. Keep rewrites professional, truthful, and concise.
5. If measurable impact is missing, suggest: "[Add measurable metric if available, e.g., latency or users]".
"""


def rewrite_bullet_point(original_bullet: str, jd_text: str = "") -> dict:
    """
    Rewrite a weak or unquantified resume bullet point using Gemini AI.
    Falls back gracefully if API is offline.
    """
    if not original_bullet or not original_bullet.strip():
        return {"original": "", "improved": "", "status": "empty"}

    if not is_gemini_available():
        # Fallback rewrite logic using deterministic strong action verbs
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

        return {
            "original": original_bullet,
            "improved": improved,
            "status": "deterministic_fallback",
        }

    prompt = f"""
Original Resume Bullet Point:
"{original_bullet}"

Target Job Description Context (if relevant):
"{jd_text[:400]}"

Instruction:
Rewrite this bullet point to be ATS-optimized, concise, and impact-driven.
Maintain absolute truthfulness. Do not invent fake statistics or technologies.
Return ONLY the rewritten bullet point text.
"""

    improved_text = generate_gemini_response(prompt, system_instruction=SYSTEM_GUARDRAIL)
    if not improved_text:
        improved_text = original_bullet

    return {
        "original": original_bullet,
        "improved": improved_text,
        "status": "ai_generated",
    }


def enhance_summary(original_summary: str, target_role: str = "") -> str:
    """Enhance candidate summary statement for target job alignment."""
    if not original_summary:
        return "Results-oriented professional with technical experience in software development and system architecture."

    if not is_gemini_available():
        return f"Accomplished professional specializing in technical solutions. {original_summary}"

    prompt = f"""
Original Resume Summary:
"{original_summary}"

Target Role: "{target_role if target_role else 'Software Engineer / Technology Role'}"

Rewrite this summary in 2-3 compelling, professional sentences tailored for ATS readability.
Do NOT introduce fabricated experience.
"""
    result = generate_gemini_response(prompt, system_instruction=SYSTEM_GUARDRAIL)
    return result if result else original_summary
