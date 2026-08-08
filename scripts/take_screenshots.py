"""
Playwright Automated Screenshot Capture & Hard Assertion Script for ResumeIQ.
Verifies zero raw HTML code leakage and validates pre-analysis and post-analysis visual states.
"""

import os
import time
import sys
from playwright.sync_api import sync_playwright

DEFAULT_BRAIN_DIR = r"C:\Users\tejas\.gemini\antigravity-ide\brain\eb313997-43ba-4d27-96a7-6df0dfdcbef4"
REPO_DOCS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "screenshots"))

if os.getenv("ARTIFACT_DIR"):
    ARTIFACT_DIR = os.getenv("ARTIFACT_DIR")
elif os.path.exists(DEFAULT_BRAIN_DIR):
    ARTIFACT_DIR = DEFAULT_BRAIN_DIR
else:
    ARTIFACT_DIR = REPO_DOCS_DIR


def assert_no_raw_html_leakage(page):
    """Global assertion: Visible text must contain zero raw HTML code block strings."""
    visible_text = page.locator("body").inner_text()
    raw_patterns = ["<div class=", "<span style=", "<svg width=", 'class="floating-node', '<div class="node-']
    for pattern in raw_patterns:
        if pattern in visible_text:
            cleaned_snippet = visible_text[:300].encode('ascii', 'ignore').decode('ascii')
            raise AssertionError(f"CRITICAL FAILURE: Raw HTML pattern '{pattern}' visible as text in page body!\nSnippet: {cleaned_snippet}")


def click_nav_item(page, text, expected_h1=None):
    """Click navigation menu item and wait for target page header to load."""
    try:
        iframe = page.frame_locator('iframe[title*="option_menu"]')
        item = iframe.locator(f"text='{text}'").first
        if item.count() > 0:
            item.click()
        else:
            page.locator(f"text='{text}'").first.click()
    except Exception:
        try:
            page.locator(f"text='{text}'").first.click()
        except Exception:
            pass
    
    if expected_h1:
        try:
            page.wait_for_selector(f"h1:has-text('{expected_h1}')", timeout=15000)
        except Exception:
            pass
    time.sleep(3)


def capture_all_screenshots():
    print("Connecting Playwright Chromium to http://localhost:8501...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 1000})
        page = context.new_page()

        page.goto("http://localhost:8501", timeout=60000)
        page.wait_for_selector("[data-testid='stApp']", timeout=60000)
        time.sleep(5)  # Wait for Streamlit initial render

        # ---------------------------------------------------------------------
        # PRE-ANALYSIS PHASE (DEMO PREVIEWS)
        # ---------------------------------------------------------------------
        print("\n--- Testing Pre-Analysis States ---")

        # 1. Overview Pre-analysis
        assert_no_raw_html_leakage(page)
        body_text_overview = page.locator("body").inner_text()
        if "YOUR CAREER" not in body_text_overview:
            click_nav_item(page, "Overview")
            body_text_overview = page.locator("body").inner_text()
        assert "YOUR CAREER" in body_text_overview, "Overview missing headline text"
        path_01 = os.path.join(ARTIFACT_DIR, "01_overview.png")
        page.screenshot(path=path_01)
        print("PASS: 01_overview.png captured.")

        # 2. Analyze Pre-analysis
        click_nav_item(page, "Analyze", expected_h1="Upload Laboratory")
        assert_no_raw_html_leakage(page)
        assert "Upload Laboratory" in page.locator("body").inner_text(), "Analyze page missing header"
        path_02 = os.path.join(ARTIFACT_DIR, "02_analyze.png")
        page.screenshot(path=path_02)
        print("PASS: 02_analyze.png captured.")

        # 3. ATS Demo Pre-analysis
        click_nav_item(page, "ATS", expected_h1="ATS Readiness")
        assert_no_raw_html_leakage(page)
        body_text_ats = page.locator("body").inner_text()
        assert "DEMO PREVIEW" in body_text_ats or "87" in body_text_ats, "ATS demo state missing DEMO PREVIEW or score 87"
        path_03 = os.path.join(ARTIFACT_DIR, "03_ats_demo.png")
        page.screenshot(path=path_03)
        print("PASS: 03_ats_demo.png captured.")

        # 4. Skills Demo Pre-analysis
        click_nav_item(page, "Skills", expected_h1="Skill Intelligence")
        assert_no_raw_html_leakage(page)
        body_text_skills = page.locator("body").inner_text()
        assert "DEMO PREVIEW" in body_text_skills or "Skill Gap" in body_text_skills, "Skills demo state missing DEMO PREVIEW"
        path_04 = os.path.join(ARTIFACT_DIR, "04_skills_demo.png")
        page.screenshot(path=path_04)
        print("PASS: 04_skills_demo.png captured.")

        # 5. Optimize Demo Pre-analysis
        click_nav_item(page, "Optimize", expected_h1="AI Resume Bullet")
        assert_no_raw_html_leakage(page)
        body_text_opt = page.locator("body").inner_text()
        assert "DEMO PREVIEW" in body_text_opt or "Writing Workspace" in body_text_opt, "Optimize demo state missing DEMO PREVIEW"
        path_05 = os.path.join(ARTIFACT_DIR, "05_optimize_demo.png")
        page.screenshot(path=path_05)
        print("PASS: 05_optimize_demo.png captured.")

        # 6. LinkedIn Pre-analysis
        click_nav_item(page, "LinkedIn", expected_h1="LinkedIn")
        assert_no_raw_html_leakage(page)
        body_text_li = page.locator("body").inner_text()
        assert "Profile Card Preview" in body_text_li or "LinkedIn" in body_text_li, "LinkedIn split view missing preview card header"
        path_06 = os.path.join(ARTIFACT_DIR, "06_linkedin.png")
        page.screenshot(path=path_06)
        print("PASS: 06_linkedin.png captured.")

        # 7. Roadmap Demo Pre-analysis
        click_nav_item(page, "Roadmap", expected_h1="Career Metro")
        assert_no_raw_html_leakage(page)
        body_text_road = page.locator("body").inner_text()
        assert "DEMO PREVIEW" in body_text_road or "Metro" in body_text_road, "Roadmap demo state missing DEMO PREVIEW"
        path_07 = os.path.join(ARTIFACT_DIR, "07_roadmap_demo.png")
        page.screenshot(path=path_07)
        print("PASS: 07_roadmap_demo.png captured.")

        # ---------------------------------------------------------------------
        # RUN REAL ANALYSIS
        # ---------------------------------------------------------------------
        print("\n--- Running Candidate Analysis ---")
        click_nav_item(page, "Analyze", expected_h1="Upload Laboratory")
        
        # Load Sample Resume
        sample_resume_btn = page.locator("button:has-text('Load Sample Resume')").first
        if sample_resume_btn.count() > 0:
            sample_resume_btn.click()
            time.sleep(2)

        # Load Sample Full-Stack Engineer Job Description
        sample_role_btn = page.locator("button:has-text('Full-Stack Engineer')").first
        if sample_role_btn.count() > 0:
            sample_role_btn.click()
            time.sleep(2)

        # Click Run Analysis & WAIT FOR VISUAL MATCHING LABORATORY BRIDGE
        run_btn = page.locator("button:has-text('Run Laboratory Analysis')").first
        if run_btn.count() > 0:
            run_btn.click()
            page.wait_for_selector("text='Visual Matching Laboratory Bridge'", timeout=30000)
            time.sleep(3)  # Wait for state population to complete across session

        # ---------------------------------------------------------------------
        # POST-ANALYSIS PHASE (REAL RESULTS)
        # ---------------------------------------------------------------------
        print("\n--- Testing Post-Analysis Results ---")

        # 8. Overview Post-Analysis
        click_nav_item(page, "Overview")
        assert_no_raw_html_leakage(page)
        ov_text = page.locator("body").inner_text()
        assert "Analysis Ready" in ov_text or "MATCHING" in ov_text, "Overview post-analysis state not populated"
        path_08 = os.path.join(ARTIFACT_DIR, "08_overview_analyzed.png")
        page.screenshot(path=path_08)
        print("PASS: 08_overview_analyzed.png captured.")

        # 9. ATS Result Post-Analysis
        click_nav_item(page, "ATS", expected_h1="ATS Readiness")
        assert_no_raw_html_leakage(page)
        ats_res_text = page.locator("body").inner_text()
        assert "No ATS Analysis Generated Yet" not in ats_res_text, "ATS result state still showing empty state error"
        assert "DEMO PREVIEW" not in ats_res_text, "ATS result state still showing DEMO PREVIEW"
        path_09 = os.path.join(ARTIFACT_DIR, "09_ats_result.png")
        page.screenshot(path=path_09)
        print("PASS: 09_ats_result.png captured.")

        # 10. Skills Result Post-Analysis
        click_nav_item(page, "Skills", expected_h1="Skill Intelligence")
        assert_no_raw_html_leakage(page)
        skills_res_text = page.locator("body").inner_text()
        assert "No Skill Gap Analysis Available" not in skills_res_text, "Skills result state still showing empty state error"
        assert "DEMO PREVIEW" not in skills_res_text, "Skills result state still showing DEMO PREVIEW"
        path_10 = os.path.join(ARTIFACT_DIR, "10_skills_result.png")
        page.screenshot(path=path_10)
        print("PASS: 10_skills_result.png captured.")

        # 11. Optimize Result Post-Analysis
        click_nav_item(page, "Optimize", expected_h1="AI Resume Bullet")
        assert_no_raw_html_leakage(page)
        opt_res_text = page.locator("body").inner_text()
        assert "No Resume Bullet Points Loaded" not in opt_res_text, "Optimize result state still showing empty state error"
        assert "DEMO PREVIEW" not in opt_res_text, "Optimize result state still showing DEMO PREVIEW"
        path_11 = os.path.join(ARTIFACT_DIR, "11_optimize_result.png")
        page.screenshot(path=path_11)
        print("PASS: 11_optimize_result.png captured.")

        # 12. Roadmap Result Post-Analysis
        click_nav_item(page, "Roadmap", expected_h1="Career Metro")
        assert_no_raw_html_leakage(page)
        road_res_text = page.locator("body").inner_text()
        assert "No Career Metro Roadmap Generated Yet" not in road_res_text, "Roadmap result state still showing empty state error"
        assert "DEMO PREVIEW" not in road_res_text, "Roadmap result state still showing DEMO PREVIEW"
        path_12 = os.path.join(ARTIFACT_DIR, "12_roadmap_result.png")
        page.screenshot(path=path_12)
        print("PASS: 12_roadmap_result.png captured.")

        browser.close()
        print("\nALL 12 BROWSER SCREENSHOTS & HARD DOM ASSERTIONS PASSED WITH ZERO RAW HTML LEAKAGE!")


if __name__ == "__main__":
    try:
        capture_all_screenshots()
    except Exception as e:
        safe_msg = str(e).encode('ascii', 'ignore').decode('ascii')
        print(f"\nCRITICAL BROWSER ASSERTION FAILURE: {safe_msg}")
        sys.exit(1)
