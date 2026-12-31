# ResumeIQ — Intelligent Resume & Career Optimization Platform

> **AI-Powered Resume Analysis, ATS Scoring, Skill Gap Intelligence, and Career Roadmap Optimization.**

**Live Public App (No Login Required):** https://resumeiq-web-vin4.onrender.com  
**Alternative Cloud Mirror:** https://resumeiq-38westsir6kbqm3ver6qvk.streamlit.app  

ResumeIQ analyzes PDF and DOCX resumes against target job descriptions using boundary-guarded skill taxonomy matching, `SentenceTransformers` (`all-MiniLM-L6-v2`) semantic similarity (with fast TF-IDF fallback in lightweight cloud deployments), a transparent weighted ATS readiness formula, and optional opt-in Google Gemini rewriting with deterministic offline fallbacks.

---

## 📸 Portfolio Showcase

| Career Intelligence Console | ATS Readiness & Breakdown |
| :---: | :---: |
| ![Overview](docs/screenshots/01_overview.png) | ![ATS Score](docs/screenshots/02_ats_score.png) |
| *Visual Matching Laboratory & Telemetry* | *Explainable 100-Point ATS Readiness Breakdown* |

| Skill Gap Constellation | AI Bullet Optimizer |
| :---: | :---: |
| ![Skill Gap](docs/screenshots/03_skill_constellation.png) | ![Bullet Optimizer](docs/screenshots/04_bullet_optimizer.png) |
| *Verified Matched Skills & Topological Priority Gaps* | *Side-by-Side Editorial Diff & Metric Rewriter* |

| LinkedIn Profile Optimizer | Career Metro Subway Line |
| :---: | :---: |
| ![LinkedIn Optimizer](docs/screenshots/05_linkedin_optimizer.png) | ![Career Roadmap](docs/screenshots/06_career_roadmap.png) |
| *Headline, About Section & Profile Card Preview* | *3-Phase Career Metro Learning Path* |

---

## ⚡ Core Features

- **📄 Document Parsing**: Parses PDF (`pdfplumber`) and Word DOCX (`python-docx`, `docx2txt`) resumes in memory, extracting contact details, experience, education, skills, and bullet point metrics.
- **🔍 Taxonomy & Alias Skill Engine**: Extracts and normalizes aliases (`JS` → `JavaScript`, `Postgres` → `PostgreSQL`, `K8s` → `Kubernetes`) across **161 unique canonical skills** in **14 domains** (with **54 aliases** and boundary guards for short names like `Go`, `C`, `R`).
- **🧠 SentenceTransformers Semantic Matching**: Employs `all-MiniLM-L6-v2` embeddings to measure contextual similarity between candidate text/sections and job description requirements (with a `50.0` baseline fallback when offline).
- **🎯 Explainable 100-Point ATS Engine**: Computes a project-defined readiness estimate across Keyword Coverage (25%), Skill Match (25%), Semantic Relevance (20%), Section Completeness (10%), Experience Relevance (10%), and Formatting Quality (10%).
- **✨ AI Bullet & Summary Optimizer**: Enhances bullet points with anti-hallucination prompt guardrails, interactive diff preview, and truthful mode badges. Runs deterministically by default and only calls Gemini when explicitly opted in for reviewed non-personal/synthetic text.
- **📄 In-Memory Resume Export**: Exports the optimized resume summary, rewritten bullet points, sections, skills, and ATS recommendations as `.docx` or `.txt` without writing files to server disk.
- **💼 LinkedIn Profile Console**: Generates targeted headlines, About sections, and featured skill recommendations with live profile card preview.
- **🗺️ Career Metro Roadmap**: Visualizes a 3-phase learning roadmap framed by start and target role milestones.

---

## 🧠 System Architecture & Pipeline

```text
Target Resume (PDF/DOCX)  +  Target Job Description (Text)
         │                           │
         ▼                           ▼
 ┌────────────────────────────────────────────────────────┐
 │            1. Document & Text Parsing                  │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │    2. Taxonomy Regex Extraction & Alias Normalization   │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │   3. SentenceTransformers Semantic Vector Embeddings   │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │     4. Deterministic 100-Point ATS Scoring Engine      │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │ 5. Gemini AI Intelligence Layer (Optional / Fallback) │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │         6. Career Intelligence OS UI (Streamlit)       │
 └────────────────────────────────────────────────────────┘
```

---

## 🔬 ATS Scoring Methodology

> [!NOTE]
> **Scoring Disclaimer**: The ResumeIQ ATS Readiness Score is an **explainable project-defined estimate** calculated via a transparent weighted formula. It is designed to provide directional feedback on resume alignment and is not an official score generated by commercial ATS platforms (e.g. Workday, Greenhouse, Lever).

### Weighted Formula Breakdown:

- **Keyword Coverage (25%)**: Uses `skill_coverage_pct` (percentage of target JD taxonomy skills detected in the resume).
- **Skill Match (25%)**: Ratio of matched JD skills adjusted by a penalty (`0.4` per missing high-priority skill).
- **Semantic Relevance (20%)**: Cosine similarity of full resume vs. JD embeddings via `all-MiniLM-L6-v2`.
- **Section Completeness (10%)**: Weighted check across Summary, Experience, Education, Skills, and Contact info.
- **Experience Relevance (10%)**: Semantic similarity between extracted Experience section and JD (falls back to overall similarity).
- **Formatting Quality (10%)**: Base score plus bonuses for target length (`250–800` words), quantified bullets (`>= 25%`), and strong action verbs (`>= 40%`).

---

## 🛠️ Technology Stack

- **Frontend & App Framework**: Streamlit, Custom HTML/CSS design system
- **Skill & Keyword NLP**: Boundary-guarded regex taxonomy (`161` canonical skills, `54` aliases)
- **Vector Embeddings & ML**: `sentence-transformers` (`all-MiniLM-L6-v2`), NumPy, Scikit-Learn, Pandas
- **Generative AI Layer**: Google Gemini (`google-generativeai`), `python-dotenv`
- **Document Extractors**: `pdfplumber`, `python-docx`, `docx2txt`
- **Visualization**: Plotly
- **Quality Assurance**: Python `unittest`, Playwright Chromium test automation

---

## 💻 Local Installation & Setup

### 1. Prerequisites
- Python 3.10+ (Python 3.12 recommended)
- Git

### 2. Installation (Windows PowerShell)
```powershell
# Clone the repository
git clone https://github.com/Tejas190605/ResumeIQ.git
cd ResumeIQ

# Create and activate virtual environment
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

*(Linux/macOS: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`)*

### 3. Environment Setup
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Edit `.env` to add your optional Gemini API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```
> *If `GEMINI_API_KEY` is not set, ResumeIQ automatically runs in **Deterministic Engine** mode with zero feature degradation.*

### 4. Launch Application
```bash
streamlit run app.py
```
Open `http://localhost:8501` in your browser.

---

## 🧪 Running Automated Tests

```bash
# Run backend unit test suite
python -m unittest discover -s tests -p "test_*.py"

# Run Playwright browser UI acceptance tests (requires requirements-dev.txt)
pip install -r requirements-dev.txt
playwright install chromium
python scripts/take_screenshots.py
```

---

## 📁 Project Structure

```text
ResumeIQ/
├── app.py                     # Router & multi-page navigation
├── requirements.txt           # Production Python dependencies
├── requirements-dev.txt       # Development & test automation dependencies
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── assets/                    # Styling & CSS tokens
│   └── style.css
├── components/                # Streamlit UI components
│   ├── navbar.py
│   ├── sidebar.py
│   ├── hero.py
│   ├── cards.py
│   ├── charts.py
│   ├── animations.py
│   ├── diff_editor.py
│   ├── skill_constellation.py
│   └── scanner_component.py
├── core/                      # NLP, ML & ATS core logic
│   ├── parser.py              # Resume text & section extractor
│   ├── skills.py              # Taxonomy & alias skill extractor
│   ├── embeddings.py          # SentenceTransformers semantic engine
│   ├── matcher.py             # Skill gap & priority matrix
│   ├── ats.py                 # 100-point ATS scoring engine
│   ├── llm.py                 # Gemini bullet rewriter
│   ├── linkedin.py            # LinkedIn profile optimizer
│   └── roadmap.py             # Career Metro roadmap generator
├── services/                  # Readers & external API services
│   ├── pdf_reader.py
│   ├── docx_reader.py
│   └── gemini_service.py
├── utils/                     # Constants & helpers
│   ├── constants.py
│   └── helpers.py
├── docs/                      # Screenshots & media assets
│   └── screenshots/
└── tests/                     # Unit test suite
    ├── test_app.py
    └── test_analysis.py
```

---

## ⚠️ Limitations & Transparency

- **Privacy & Session Isolation**: Uploaded resumes (max 5 MB) are parsed in memory within each user's isolated Streamlit browser session and are not saved to disk or shared across users. Session reset clears all uploaded text and generated results. Core analysis runs locally on the application server. External Gemini AI calls are disabled by default and require explicit opt-in for non-personal/synthetic text only (unpaid Gemini API tiers must not receive personal or confidential resume content).
- **Local SentenceTransformer vs. Lightweight Mode**: On initial startup in full mode, `sentence-transformers` downloads `all-MiniLM-L6-v2` (~90MB). In memory-constrained cloud deployments (`RESUMEIQ_LIGHTWEIGHT_MODE=true`), ResumeIQ automatically uses local TF-IDF cosine similarity.
- **LLM Rate Limits & Compliance**: Gemini AI optimizations are optional, capped per session, and depend on Google Gemini API availability and quotas. When disabled, unconfigured, or unavailable, deterministic rule-based optimizers are used.
- **ATS Score Disclaimer**: The ATS Readiness Score is a project-defined weighted estimate for portfolio/educational guidance—not an official score from commercial ATS vendors.
- **Document Formatting**: Highly styled multi-column PDF layouts may parse text out of natural reading order; standard single-column resumes yield the most accurate results.

---

## 🚀 Future Enhancements

- Multi-resume side-by-side comparison matrix.
- Cover letter generator aligned with target job postings.
- Interactive ATS parsing simulator demonstrating how different ATS vendors view candidate text.
