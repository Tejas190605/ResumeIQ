"""
Focused Regression & Functional Test Suite for ResumeIQ V2.5 Bug Fixes.
"""

import unittest
import plotly.graph_objects as go
from components.charts import build_career_dna_radar
from core.linkedin import generate_linkedin_headline, generate_linkedin_about, generate_linkedin_optimization, _normalize_skills
from core.skills import extract_skills_from_text, normalize_skill_name
from core.matcher import analyze_skill_gap, extract_keyword_matrix
from core.ats import calculate_ats_score
from core.embeddings import compute_semantic_match
from core.parser import parse_resume
from core.llm import rewrite_bullet_point, enhance_summary
from core.roadmap import generate_career_roadmap


class TestResumeIQBugFixesAndRegressionSuite(unittest.TestCase):

    def test_bug1_career_dna_radar_plotly_rendering(self):
        """Bug 1: Verify Plotly AngularAxis rendering and edge-case handling."""
        valid_ats = {
            "overall_score": 85.5,
            "breakdown": {
                "Skill Match": 90.0,
                "Experience Relevance": 80.0,
                "Keyword Coverage": 85.0,
            }
        }
        valid_parsed = {
            "bullet_analysis": {
                "quantified_ratio": 35.0,
                "strong_verb_ratio": 60.0,
            }
        }

        # 1. Normal valid data
        fig1 = build_career_dna_radar(valid_ats, valid_parsed)
        self.assertIsInstance(fig1, go.Figure)

        # 2. Empty / Missing dicts
        fig2 = build_career_dna_radar({}, {})
        self.assertIsInstance(fig2, go.Figure)

        # 3. Edge cases: zero values, int values, float values, None in dicts
        edge_ats = {
            "overall_score": 0,
            "breakdown": {
                "Skill Match": 0.0,
                "Experience Relevance": None,
                "Keyword Coverage": 100,
            }
        }
        edge_parsed = {
            "bullet_analysis": {
                "quantified_ratio": 0,
                "strong_verb_ratio": None,
            }
        }
        fig3 = build_career_dna_radar(edge_ats, edge_parsed)
        self.assertIsInstance(fig3, go.Figure)

    def test_bug2_linkedin_input_normalization_and_type_resilience(self):
        """Bug 2: Verify LinkedIn engine defensively normalizes top_skills input types."""
        # 1. Test _normalize_skills helper directly
        self.assertEqual(_normalize_skills(["Python", "React", "Python"]), ["Python", "React"])
        self.assertEqual(_normalize_skills({"Python", "FastAPI"}), ["Python", "FastAPI"] if _normalize_skills({"Python", "FastAPI"})[0] == "Python" else ["FastAPI", "Python"])
        self.assertEqual(_normalize_skills(("Python", "SQL")), ["Python", "SQL"])
        self.assertEqual(_normalize_skills({"Python": 1, "React": 2}), ["Python", "React"])
        self.assertEqual(_normalize_skills(None), [])
        self.assertEqual(_normalize_skills([]), [])
        self.assertEqual(_normalize_skills([123, None, "Docker", "Docker"]), ["Docker"])

        # 2. Test generate_linkedin_headline and about with non-list inputs
        headline1 = generate_linkedin_headline("Senior Full-Stack Engineer", {"Python", "React", "Docker"})
        self.assertIsInstance(headline1, str)
        self.assertIn("Senior Full-Stack Engineer", headline1)

        about1 = generate_linkedin_about("Senior Full-Stack Engineer", None)
        self.assertIsInstance(about1, str)

        res_opt = generate_linkedin_optimization("Headline", "About", {"Python": 1, "AWS": 2}, "Lead Developer")
        self.assertIn("headlines", res_opt)
        self.assertIn("about", res_opt)
        self.assertIn("checklist", res_opt)

    def test_bug3_rest_api_keyword_normalization(self):
        """Bug 3: Verify REST API variations are recognized as canonical REST API."""
        # 1. Alias normalization
        self.assertEqual(normalize_skill_name("REST API"), "REST API")
        self.assertEqual(normalize_skill_name("REST APIs"), "REST API")
        self.assertEqual(normalize_skill_name("RESTful API"), "REST API")
        self.assertEqual(normalize_skill_name("RESTful APIs"), "REST API")

        # 2. Extraction from text
        extracted = extract_skills_from_text("Built web applications using RESTful APIs and Node.js.")["flat_skills"]
        self.assertIn("REST API", extracted)

        # 3. Keyword matrix representation count
        res_text = "Engineered microservices using REST APIs and RESTful APIs."
        jd_text = "Required Skills: REST API, Node.js, Docker."
        matrix = extract_keyword_matrix(res_text, jd_text)
        
        rest_entry = next((m for m in matrix if m["keyword"] == "REST API"), None)
        self.assertIsNotNone(rest_entry)
        self.assertIn(rest_entry["status"], ["Present", "Weakly Represented"])
        self.assertGreaterEqual(rest_entry["count"], 1)

        # 4. Ensure unrelated terms are NOT falsely merged
        self.assertEqual(normalize_skill_name("GraphQL"), "GraphQL")
        self.assertEqual(normalize_skill_name("WebSockets"), "WebSockets")

    def test_bug4_aws_lambda_missing_skill_classification(self):
        """Bug 4: Verify AWS Lambda is extracted and classified properly in skill gap analysis."""
        jd_text = """
        Full-Stack Engineer Requirements:
        Must have experience with React, Node.js, Docker, Kubernetes, Redis, GraphQL, AWS Lambda, Microservices.
        """
        resume_text = "Full-Stack Developer with experience in React, Node.js, Docker, Microservices."

        res_skills = extract_skills_from_text(resume_text)["flat_skills"]
        jd_skills = extract_skills_from_text(jd_text)["flat_skills"]

        self.assertIn("AWS Lambda", jd_skills)
        self.assertNotIn("AWS Lambda", res_skills)

        gap = analyze_skill_gap(res_skills, jd_text)
        self.assertIn("AWS Lambda", gap["missing_skills"]["all"])

    def test_optimizer_fallback_behavior(self):
        """Phase 3: Test optimizer bullet rewrite and summary enhancement."""
        weak_bullet = "Developed responsive web interfaces using React.js, JavaScript, HTML5, and CSS3."
        res = rewrite_bullet_point(weak_bullet)
        self.assertIn("original", res)
        self.assertIn("improved", res)
        self.assertGreater(len(res["improved"]), 10)

        summary = enhance_summary("Full-Stack developer with 5 years experience.")
        self.assertIsInstance(summary, str)
        self.assertGreater(len(summary), 15)

    def test_full_stack_end_to_end_pipeline(self):
        """Phase 5: Full end-to-end integration test across all 14 pipeline stages."""
        candidate_resume = """
        Alex Morgan
        Full-Stack Developer
        alex.morgan@email.com | Mumbai, India

        SUMMARY
        Full-Stack Developer with experience building scalable web applications using Python, React, and Node.js.

        TECHNICAL SKILLS
        Programming Languages: Python, JavaScript, TypeScript, HTML5, CSS3, SQL
        Frontend: React.js, HTML5, CSS3, Redux
        Backend: FastAPI, Node.js, Express.js, REST APIs
        Databases: PostgreSQL, MySQL, MongoDB
        Cloud & DevOps: AWS, Docker, Git, GitHub, CI/CD
        Testing: Pytest, Jest
        Methodologies: Agile, OOP, Data Structures, Algorithms

        EXPERIENCE
        Full-Stack Software Developer | Tech Solutions (2022 - Present)
        - Developed responsive web interfaces using React.js, JavaScript, HTML5, and CSS3.
        - Engineered RESTful APIs using FastAPI and PostgreSQL, serving 50,000 monthly active users.
        - Automated CI/CD deployment pipelines with Docker and GitHub Actions, reducing deployment time by 40%.
        """

        target_jd = """
        FULL-STACK SOFTWARE DEVELOPER

        Requirements:
        React.js, JavaScript, TypeScript, Python, Node.js, Express.js, FastAPI, REST APIs,
        PostgreSQL, MySQL, MongoDB, AWS, Docker, Git, GitHub, JWT, CI/CD, Jest, Pytest,
        Agile, OOP, Data Structures, Algorithms

        Preferred:
        Kubernetes, Redis, GraphQL, AWS Lambda, Microservices
        """

        # 1. Parse Resume
        parsed_resume = parse_resume(candidate_resume)
        self.assertEqual(parsed_resume["contact_info"]["name"], "Alex Morgan")

        # 2. Extract Skills
        res_skills = extract_skills_from_text(candidate_resume)["flat_skills"]
        self.assertIn("Python", res_skills)
        self.assertIn("React", res_skills)

        # 3. Semantic Match
        sem_match = compute_semantic_match(candidate_resume, target_jd, parsed_resume["sections"])
        self.assertIn("overall_similarity", sem_match)

        # 4. Skill Gap Analysis
        gap_analysis = analyze_skill_gap(res_skills, target_jd)
        self.assertIn("matched_skills", gap_analysis)
        self.assertIn("missing_skills", gap_analysis)

        # 5. ATS Score
        ats_result = calculate_ats_score(parsed_resume, res_skills, gap_analysis, sem_match, target_jd)
        self.assertGreater(ats_result["overall_score"], 60.0)

        # 6. Radar Chart
        radar_fig = build_career_dna_radar(ats_result, parsed_resume)
        self.assertIsInstance(radar_fig, go.Figure)

        # 7. Keyword Matrix
        matrix = extract_keyword_matrix(candidate_resume, target_jd)
        self.assertGreater(len(matrix), 5)

        # 8. Bullet Optimizer
        opt_bullet = rewrite_bullet_point("Developed responsive web interfaces using React.js.", target_jd)
        self.assertIn("improved", opt_bullet)

        # 9. Summary Enhancer
        enhanced_sum = enhance_summary("Full-stack developer with experience.", "Full-Stack Software Developer")
        self.assertIsInstance(enhanced_sum, str)

        # 10. LinkedIn Headline & About
        headline = generate_linkedin_headline("Full-Stack Software Developer", list(res_skills))
        about = generate_linkedin_about("Full-Stack Software Developer", list(res_skills))
        self.assertIsInstance(headline, str)
        self.assertIsInstance(about, str)

        # 11. Career Roadmap
        roadmap = generate_career_roadmap(res_skills, gap_analysis["missing_skills"], "Senior Full-Stack Architect")
        self.assertIsInstance(roadmap, list)


if __name__ == "__main__":
    unittest.main()
