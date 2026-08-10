"""
Personalized Career Learning Roadmap Generator.
"""


def generate_career_roadmap(current_skills: set, missing_skills_dict: dict, target_role: str = "Software Engineer") -> list[dict]:
    """
    Generate structured multi-stage career learning path to bridge skill gaps.
    """
    if isinstance(missing_skills_dict, list):
        high_missing = missing_skills_dict[:3]
        med_missing = missing_skills_dict[3:6]
        low_missing = missing_skills_dict[6:]
    elif isinstance(missing_skills_dict, dict):
        high_missing = missing_skills_dict.get("high", [])
        med_missing = missing_skills_dict.get("medium", [])
        low_missing = missing_skills_dict.get("low", [])
    else:
        high_missing, med_missing, low_missing = [], [], []

    stages = []

    # Stage 1: High Priority Core Skill Gaps
    s1_skills = high_missing[:3] if high_missing else ["Data Structures", "API Design"]
    stages.append({
        "stage": "Phase 1: High-Priority Core Skills",
        "title": "Bridge Essential Requirements",
        "skills": s1_skills,
        "why_it_matters": "These skills are directly required by target job postings and will immediately boost your ATS eligibility.",
        "project_idea": "Build a mini project incorporating " + ", ".join(s1_skills),
        "estimated_time": "2-3 Weeks",
    })

    # Stage 2: Secondary Technical Skills & Frameworks
    s2_skills = med_missing[:3] if med_missing else ["Docker", "PostgreSQL", "CI/CD"]
    stages.append({
        "stage": "Phase 2: Frameworks & System Architecture",
        "title": "Expand Production Readiness",
        "skills": s2_skills,
        "why_it_matters": "Mastering production tooling and databases distinguishes competitive candidates.",
        "project_idea": "Containerize your existing web app using Docker and setup a GitHub Actions CI/CD pipeline.",
        "estimated_time": "3-4 Weeks",
    })

    # Stage 3: Advanced Domain & Infrastructure
    s3_skills = low_missing[:3] if low_missing else ["AWS / Cloud", "Microservices", "System Performance"]
    stages.append({
        "stage": "Phase 3: Advanced Cloud & Specialization",
        "title": "Master Scale & Deployment",
        "skills": s3_skills,
        "why_it_matters": "Demonstrates senior-level engineering capabilities and operational competency.",
        "project_idea": "Deploy a microservice application to AWS/GCP with automated monitoring.",
        "estimated_time": "4-5 Weeks",
    })

    return stages
