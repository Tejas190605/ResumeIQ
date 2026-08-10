"""
Constants, skill taxonomy, ATS scoring weights, and sample data for ResumeIQ.
"""

# Theme Color Palette
COLORS = {
    "background": "#09090B",
    "surface": "#111113",
    "card_bg": "#18181B",
    "border": "#27272A",
    "border_hover": "#3F3F46",
    "primary": "#3B82F6",
    "primary_hover": "#2563EB",
    "accent": "#8B5CF6",
    "success": "#22C55E",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "text_primary": "#FAFAFA",
    "text_secondary": "#A1A1AA",
    "text_muted": "#71717A",
}

# ATS Scoring Weights (Total = 100%)
ATS_WEIGHTS = {
    "keyword_coverage": 0.25,
    "skill_match": 0.25,
    "semantic_relevance": 0.20,
    "section_completeness": 0.10,
    "experience_relevance": 0.10,
    "formatting_quality": 0.10,
}

# Skill Normalization Alias Mapping
SKILL_ALIASES = {
    "golang": "Go",
    "go": "Go",
    "c++": "C++",
    "c#": "C#",
    "js": "JavaScript",
    "ts": "TypeScript",
    "py": "Python",
    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",
    "mongo": "MongoDB",
    "mongodb": "MongoDB",
    "react.js": "React",
    "reactjs": "React",
    "vue.js": "Vue.js",
    "vuejs": "Vue.js",
    "node.js": "Node.js",
    "nodejs": "Node.js",
    "express.js": "Express.js",
    "expressjs": "Express.js",
    "next.js": "Next.js",
    "nextjs": "Next.js",
    "aws": "Amazon Web Services (AWS)",
    "amazon web services": "Amazon Web Services (AWS)",
    "gcp": "Google Cloud Platform (GCP)",
    "google cloud": "Google Cloud Platform (GCP)",
    "azure": "Microsoft Azure",
    "k8s": "Kubernetes",
    "docker": "Docker",
    "ml": "Machine Learning",
    "ai": "Artificial Intelligence",
    "dl": "Deep Learning",
    "nlp": "Natural Language Processing",
    "cv": "Computer Vision",
    "llm": "Large Language Models",
    "llms": "Large Language Models",
    "tf": "TensorFlow",
    "tensorflow": "TensorFlow",
    "pytorch": "PyTorch",
    "scikit-learn": "scikit-learn",
    "sklearn": "scikit-learn",
    "rest": "REST API",
    "restful": "REST API",
    "rest api": "REST API",
    "rest apis": "REST API",
    "restful api": "REST API",
    "restful apis": "REST API",
    "aws lambda": "AWS Lambda",
    "lambda": "AWS Lambda",
    "graphql": "GraphQL",
    "ci/cd": "CI/CD",
    "cicd": "CI/CD",
    "git": "Git",
    "github": "GitHub",
    "gitlab": "GitLab",
}

# Comprehensive Skill Taxonomy across 14 Domains
SKILL_TAXONOMY = {
    "Programming Languages": [
        "Python", "JavaScript", "TypeScript", "C++", "Java", "C#", "Go", "Rust", "Ruby",
        "PHP", "Swift", "Kotlin", "SQL", "HTML", "CSS", "R", "Scala", "Dart", "Shell", "Bash"
    ],
    "Frontend": [
        "React", "Next.js", "Vue.js", "Angular", "Svelte", "Redux", "Tailwind CSS",
        "Bootstrap", "HTML5", "CSS3", "Webpack", "Vite", "GraphQL", "REST API", "Responsive Design"
    ],
    "Backend": [
        "Node.js", "Express.js", "FastAPI", "Django", "Flask", "Spring Boot", "ASP.NET",
        "Ruby on Rails", "NestJS", "Microservices", "REST API", "GraphQL", "gRPC", "WebSockets", "AWS Lambda"
    ],
    "Databases": [
        "PostgreSQL", "MySQL", "MongoDB", "Redis", "SQLite", "DynamoDB", "Cassandra",
        "Elasticsearch", "Firebase", "Supabase", "Neo4j", "MariaDB", "Snowflake"
    ],
    "Cloud Platforms": [
        "Amazon Web Services (AWS)", "AWS Lambda", "Google Cloud Platform (GCP)", "Microsoft Azure",
        "DigitalOcean", "Heroku", "Vercel", "Netlify", "Cloudflare"
    ],
    "DevOps & Infrastructure": [
        "Docker", "Kubernetes", "CI/CD", "Terraform", "Ansible", "Jenkins", "GitHub Actions",
        "Nginx", "Linux", "Unix", "Helm", "Prometheus", "Grafana"
    ],
    "Artificial Intelligence & ML": [
        "Machine Learning", "Deep Learning", "Natural Language Processing", "Computer Vision",
        "Large Language Models", "PyTorch", "TensorFlow", "scikit-learn", "Hugging Face",
        "OpenAI API", "Gemini API", "LangChain", "LlamaIndex", "Vector Databases", "ChromaDB"
    ],
    "Data Science & Analytics": [
        "Pandas", "NumPy", "Matplotlib", "Seaborn", "Plotly", "SciPy", "Apache Spark",
        "Data Analysis", "Data Visualization", "ETL", "Data Pipelines", "Power BI", "Tableau"
    ],
    "Testing & Quality Assurance": [
        "Jest", "PyTest", "Cypress", "Playwright", "Selenium", "Mocha", "JUnit",
        "Unit Testing", "Integration Testing", "End-to-End Testing", "TDD"
    ],
    "Mobile Development": [
        "React Native", "Flutter", "iOS", "Android", "Swift", "Kotlin", "Expo"
    ],
    "Cybersecurity": [
        "Network Security", "Penetration Testing", "Cryptography", "OAuth", "JWT",
        "OWASP", "Vulnerability Assessment", "IAM"
    ],
    "Tools & Platforms": [
        "Git", "GitHub", "GitLab", "Bitbucket", "Jira", "Confluence", "Postman",
        "VS Code", "Figma", "Docker Desktop"
    ],
    "Methodologies": [
        "Agile", "Scrum", "Kanban", "DevOps", "CI/CD", "TDD", "System Design",
        "Object-Oriented Programming", "Functional Programming"
    ],
    "Soft Skills & Leadership": [
        "Problem Solving", "Communication", "Team Leadership", "Collaboration",
        "Critical Thinking", "Project Management", "Time Management", "Adaptability",
        "Mentorship", "Cross-Functional Collaboration"
    ],
}

# Strong Action Verbs for Resume Quality Evaluation
ACTION_VERBS = [
    "accelerated", "achieved", "architected", "automated", "built", "engineered", "championed",
    "coached", "created", "decreased", "delivered", "designed", "developed", "directed",
    "drove", "eliminated", "established", "expanded", "expedited", "generated", "implemented",
    "improved", "increased", "initiated", "innovated", "installed", "integrated", "launched",
    "led", "leveraged", "managed", "maximized", "mentored", "migrated", "modernized",
    "negotiated", "optimized", "orchestrated", "overhauled", "pioneered", "reduced",
    "refactored", "remodeled", "restructured", "scaled", "spearheaded", "standardized",
    "streamlined", "strengthened", "transformed", "upgraded", "validated"
]

# Weak or Vague Verbs to Flag
WEAK_VERBS = [
    "helped", "assisted", "worked on", "responsible for", "participated in", "handled",
    "did", "made", "tried", "attempted", "involved in", "looked after", "talked with"
]

# Sample Job Descriptions for Quick 1-Click UI Testing
SAMPLE_JOB_DESCRIPTIONS = {
    "Senior Full-Stack Engineer": """
Role: Senior Full-Stack Engineer
Location: Remote / San Francisco, CA

About the Role:
We are looking for a Senior Full-Stack Engineer to build resilient web applications. You will design, develop, and deploy scalable front-end and back-end systems using modern web frameworks and cloud infrastructure.

Key Responsibilities:
• Architect, build, and maintain high-performance web applications using React, TypeScript, and Node.js.
• Design and optimize RESTful APIs and GraphQL endpoints backed by PostgreSQL and Redis.
• Deploy microservices to AWS using Docker, Kubernetes, and CI/CD pipelines.
• Collaborate with cross-functional product and UX design teams to create intuitive user experiences.
• Write clean, testable code with comprehensive unit testing using Jest and Cypress.
• Mentor junior software engineers and lead technical architecture reviews.

Requirements:
• 4+ years of professional full-stack software development experience.
• Strong proficiency in JavaScript, TypeScript, React, Node.js, and Python.
• Solid understanding of relational databases (PostgreSQL, MySQL) and caching (Redis).
• Hands-on experience with cloud infrastructure (AWS or GCP), Docker, and CI/CD.
• Strong knowledge of web security best practices (OAuth, JWT, OWASP).
• Excellent problem-solving, communication, and team leadership skills.
""",
    "AI / ML Engineer": """
Role: AI / Machine Learning Engineer
Location: Hybrid / New York, NY

About the Role:
We are seeking an AI/ML Engineer to develop state-of-the-art machine learning models and LLM-powered applications. You will be working at the intersection of NLP, deep learning, vector search, and scalable MLOps infrastructure.

Key Responsibilities:
• Design and fine-tune NLP models, transformers, and Large Language Models (LLMs) using PyTorch and Hugging Face.
• Build scalable AI backend services with Python, FastAPI, Docker, and LangChain / Gemini API.
• Implement RAG (Retrieval-Augmented Generation) systems utilizing vector databases such as ChromaDB or Pinecone.
• Train, evaluate, and optimize machine learning models with PyTorch, scikit-learn, and Pandas.
• Set up automated MLOps data pipelines, model monitoring, and deployment on AWS/GCP.
• Partner with software engineering teams to integrate AI models into production applications.

Requirements:
• BS/MS in Computer Science, Data Science, Artificial Intelligence, or related quantitative field.
• 3+ years experience building ML/NLP applications in Python.
• Strong experience with PyTorch, Transformers, scikit-learn, and NLP libraries (spaCy, NLTK).
• Proficiency with vector databases, embeddings, and modern LLM frameworks.
• Experience with Docker, REST APIs, FastAPI, Git, and Linux environments.
• Solid background in data analysis, model evaluation metrics, and feature engineering.
""",
    "Product Manager (Tech)": """
Role: Technical Product Manager
Location: San Francisco, CA

About the Role:
We are looking for a Technical Product Manager to drive product strategy, roadmap execution, and user experience for our core SaaS platform.

Key Responsibilities:
• Define product vision, quarterly roadmaps, and detailed feature specifications.
• Analyze user analytics, engagement metrics, and market research to prioritize product backlog.
• Work closely with engineering, design, and QA teams in an Agile/Scrum environment.
• Conduct user interviews, qualitative feedback synthesis, and A/B testing hypotheses.
• Translate complex technical capabilities into strategic product requirements.

Requirements:
• 3+ years experience in software product management for B2B/B2C SaaS products.
• Strong understanding of Agile methodology, Jira, user analytics (PostHog, Mixpanel), and wireframing (Figma).
• Proven track record of shipping technical products on time with measurable impact.
• Exceptional communication, stakeholder management, and cross-functional leadership skills.
"""
}
