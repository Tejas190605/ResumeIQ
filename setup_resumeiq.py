from pathlib import Path

PROJECT = "ResumeIQ"

folders = [
    "",
    ".streamlit",

    "assets",
    "assets/images",
    "assets/icons",
    "assets/lottie",
    "assets/fonts",

    "components",
    "config",
    "core",
    "data",
    "exports",
    "models",
    "pages",
    "services",
    "uploads",
    "utils",
]

files = [

    # Root
    "app.py",
    ".env",
    ".gitignore",
    "README.md",
    "requirements.txt",

    # Streamlit
    ".streamlit/config.toml",

    # Config
    "config/theme.py",
    "config/settings.py",

    # Components
    "components/navbar.py",
    "components/sidebar.py",
    "components/footer.py",
    "components/hero.py",
    "components/cards.py",
    "components/upload.py",
    "components/charts.py",
    "components/animations.py",

    # Pages
    "pages/dashboard.py",
    "pages/ats_score.py",
    "pages/resume_optimizer.py",
    "pages/linkedin_optimizer.py",
    "pages/career_roadmap.py",
    "pages/settings.py",

    # Core
    "core/parser.py",
    "core/ats.py",
    "core/matcher.py",
    "core/skills.py",
    "core/embeddings.py",
    "core/linkedin.py",
    "core/roadmap.py",
    "core/llm.py",

    # Services
    "services/pdf_reader.py",
    "services/docx_reader.py",
    "services/gemini_service.py",

    # Utils
    "utils/helpers.py",
    "utils/constants.py",

    # Assets
    "assets/style.css",
    "assets/custom.js",

    # Placeholder files
    "assets/images/.gitkeep",
    "assets/icons/.gitkeep",
    "assets/lottie/.gitkeep",
    "assets/fonts/.gitkeep",

    "uploads/.gitkeep",
    "exports/.gitkeep",
    "models/.gitkeep",
    "data/.gitkeep",
]

base = Path(PROJECT)

for folder in folders:
    (base / folder).mkdir(parents=True, exist_ok=True)

for file in files:
    path = base / file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch(exist_ok=True)

print("=" * 60)
print(" ResumeIQ project created successfully")
print("=" * 60)

print("\nFolder Structure\n")

for path in sorted(base.rglob("*")):
    print(path.relative_to(base))