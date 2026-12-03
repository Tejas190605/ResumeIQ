"""
Comprehensive Unit & Integration Tests for ResumeIQ Core Engines.
"""

import os
import unittest
from core.parser import parse_resume, extract_candidate_name
from core.skills import extract_skills_from_text, normalize_skill_name, is_valid_short_skill_match
from core.embeddings import compute_semantic_match
from core.matcher import analyze_skill_gap, extract_keyword_matrix
from core.ats import calculate_ats_score
from core.llm import rewrite_bullet_point
from services.gemini_service import is_gemini_available


class TestResumeIQComprehensiveSuite(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        fixtures_dir = os.path.join(os.path.dirname(__file__), "fixtures")
        
        with open(os.path.join(fixtures_dir, "software_engineer_resume.txt"), "r", encoding="utf-8") as f:
            cls.se_resume = f.read()

        with open(os.path.join(fixtures_dir, "data_science_resume.txt"), "r", encoding="utf-8") as f:
            cls.ds_resume = f.read()

        with open(os.path.join(fixtures_dir, "weak_resume.txt"), "r", encoding="utf-8") as f:
            cls.weak_resume = f.read()

        with open(os.path.join(fixtures_dir, "minimal_resume.txt"), "r", encoding="utf-8") as f:
            cls.minimal_resume = f.read()

        with open(os.path.join(fixtures_dir, "backend_jd.txt"), "r", encoding="utf-8") as f:
            cls.backend_jd = f.read()

        with open(os.path.join(fixtures_dir, "ai_ml_jd.txt"), "r", encoding="utf-8") as f:
            cls.ai_ml_jd = f.read()

    def test_01_candidate_name_accuracy(self):
        name1 = extract_candidate_name(self.se_resume)
        self.assertEqual(name1, "Alex Morgan")

        name2 = extract_candidate_name(self.ds_resume)
        self.assertIn("Chen", name2)

        # Non-name headers should return Unknown Candidate
        header_text = "SENIOR SOFTWARE ENGINEER\nEmail: test@example.com"
        self.assertEqual(extract_candidate_name(header_text), "Unknown Candidate")

    def test_02_short_skill_boundary_matching(self):
        # 'Go' in 'go to work' should NOT match Go language skill
        text_with_go_verb = "I had to go to work and help out."
        skills_verb = extract_skills_from_text(text_with_go_verb)["flat_skills"]
        self.assertNotIn("Go", skills_verb)

        # 'Go' in technical context should match
        text_with_go_tech = "Proficient in Python, Golang, and PostgreSQL."
        skills_tech = extract_skills_from_text(text_with_go_tech)["flat_skills"]
        self.assertIn("Go", skills_tech)

    def test_03_alias_normalization(self):
        self.assertEqual(normalize_skill_name("js"), "JavaScript")
        self.assertEqual(normalize_skill_name("ts"), "TypeScript")
        self.assertEqual(normalize_skill_name("postgres"), "PostgreSQL")
        self.assertEqual(normalize_skill_name("k8s"), "Kubernetes")
        self.assertEqual(normalize_skill_name("sklearn"), "scikit-learn")

    def test_04_section_and_bullet_parsing(self):
        parsed = parse_resume(self.se_resume)
        self.assertIn("summary", parsed["sections"])
        self.assertIn("experience", parsed["sections"])
        self.assertGreater(len(parsed["bullets"]), 3)
        self.assertGreater(parsed["bullet_analysis"]["quantified_bullets"], 0)

    def test_05_semantic_embedding_match(self):
        semantic = compute_semantic_match(self.se_resume, self.backend_jd)
        self.assertIn("overall_similarity", semantic)
        self.assertGreaterEqual(semantic["overall_similarity"], 0.0)
        self.assertLessEqual(semantic["overall_similarity"], 100.0)

    def test_06_skill_gap_priority_categorization(self):
        skills_data = extract_skills_from_text(self.se_resume)
        gap = analyze_skill_gap(skills_data["flat_skills"], self.backend_jd)
        self.assertIn("matched_skills", gap)
        self.assertIn("missing_skills", gap)
        self.assertIn("high", gap["missing_skills"])

    def test_07_ats_score_bounds_and_monotonicity(self):
        # 1. Highly relevant resume + JD
        parsed_se = parse_resume(self.se_resume)
        skills_se = extract_skills_from_text(self.se_resume)["flat_skills"]
        gap_se = analyze_skill_gap(skills_se, self.backend_jd)
        sem_se = compute_semantic_match(self.se_resume, self.backend_jd, parsed_se["sections"])
        ats_se = calculate_ats_score(parsed_se, skills_se, gap_se, sem_se, self.backend_jd)

        # 2. Weak resume + JD
        parsed_weak = parse_resume(self.weak_resume)
        skills_weak = extract_skills_from_text(self.weak_resume)["flat_skills"]
        gap_weak = analyze_skill_gap(skills_weak, self.backend_jd)
        sem_weak = compute_semantic_match(self.weak_resume, self.backend_jd, parsed_weak["sections"])
        ats_weak = calculate_ats_score(parsed_weak, skills_weak, gap_weak, sem_weak, self.backend_jd)

        # Verify score bounds
        self.assertGreaterEqual(ats_se["overall_score"], 0.0)
        self.assertLessEqual(ats_se["overall_score"], 100.0)
        self.assertGreaterEqual(ats_weak["overall_score"], 0.0)

        # Monotonicity check: High relevant score > Weak score
        self.assertGreater(ats_se["overall_score"], ats_weak["overall_score"])

    def test_08_empty_and_malformed_input_resilience(self):
        parsed = parse_resume("")
        self.assertEqual(parsed["word_count"], 0)
        skills = extract_skills_from_text("")
        self.assertEqual(len(skills["flat_skills"]), 0)
        gap = analyze_skill_gap(set(), "")
        self.assertEqual(len(gap["matched_skills"]), 0)
        ats = calculate_ats_score(parsed, set(), gap, {}, "")
        self.assertLessEqual(ats["overall_score"], 20.0)

    def test_09_keyword_matrix_stop_word_filtering(self):
        matrix = extract_keyword_matrix(self.se_resume, self.backend_jd)
        keywords = [m["keyword"].lower() for m in matrix]
        self.assertNotIn("the", keywords)
        self.assertNotIn("and", keywords)
        self.assertNotIn("candidate", keywords)

    def test_10_llm_bullet_rewrite_non_crash(self):
        res = rewrite_bullet_point("Built web application using Python.", self.backend_jd)
        self.assertIn("improved", res)
        self.assertIn("original", res)

    def test_11_leading_whitespace_bullet_rewrite(self):
        res = rewrite_bullet_point("   improve api latency", self.backend_jd)
        self.assertIn("improved", res)
        self.assertNotIn("Spearheaded the improve", res["improved"])

    def test_12_skills_extract_without_spacy(self):
        from core.skills import extract_skills_from_text

        result = extract_skills_from_text("Built REST APIs with Python, FastAPI, PostgreSQL, and Docker.")
        lowered = {s.lower() for s in result.get("flat_skills", set())}
        self.assertTrue({"python", "fastapi", "postgresql", "docker"}.issubset(lowered))


if __name__ == "__main__":
    unittest.main()
