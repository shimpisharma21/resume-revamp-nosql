from .keyword_extractor import extract_keywords

TEMPLATES = {
    "python": "Built RESTful services in Python using FastAPI; wrote typed models and modular routers.",
    "fastapi": "Designed scalable APIs with FastAPI; added OpenAPI docs (/docs) and health checks.",
    "react": "Implemented responsive UI components (hooks/state) and REST integration.",
    "javascript": "Wrote clean async/await fetch logic; structured reusable JS utilities.",
    "typescript": "Added light type safety to API models and client code for reliability.",
    "sql": "Modeled relational schemas and authored JOIN-heavy queries to serve dashboards.",
    "nosql": "Stored unstructured JD/resume documents in MongoDB; applied keyword queries.",
    "mongodb": "Built collections for JDs, skills, resumes; enforced simple indexes and filters.",
    "docker": "Containerized services; reproducible dev via Docker Compose.",
    "ci/cd": "Automated lint/tests and deployment pipelines using GitHub Actions.",
    "aws": "Deployed services to AWS-like environments; configured environment variables and ports.",
    "gcp": "Explored GCP deployment targets and managed service configs.",
    "flutter": "Prototyped a mobile screen; state, navigation, and API calls.",
    "reactnative": "Built a minimal RN screen consuming the API; Expo quick preview.",
}

SUMMARY_SNIPPET = (
    "Full‑stack developer comfortable with Python/FastAPI, JavaScript/React, and MongoDB. Built a JD‑aware resume tool: REST API (FastAPI), NoSQL storage (MongoDB), and a small Streamlit UI. Dockerized and documented for quick spin‑up."
)

async def tailor_text(jd_text: str, resume_base: str, top_n: int = 12, bullets: int = 5):
    jd_keywords = extract_keywords(jd_text, top_n=top_n)
    chosen = []
    for k, line in TEMPLATES.items():
        if any(k in kw for kw in jd_keywords):
            chosen.append(line)
    if not chosen:
        chosen = [
            "Implemented REST endpoints and data persistence; wrote unit tests and docs.",
            "Collaborated with peers in fast-paced sprints; clarified scope and shipped MVPs."
        ]
    chosen = chosen[:max(3, bullets)]
    return {
        "summary": SUMMARY_SNIPPET,
        "bullets": chosen,
        "keywords": jd_keywords[:top_n]
    }
