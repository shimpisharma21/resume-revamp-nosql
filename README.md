# Resume Revamp (NoSQL Edition) – FastAPI + MongoDB + Streamlit

A small full-stack project to store **Job Descriptions (JD)** and **skills** in **MongoDB** (NoSQL),
and to generate **JD-aligned resume snippets** using a clean REST API plus a tiny Streamlit UI.

## Highlights (talking points for interview)
- **NoSQL (MongoDB + Motor)**: JDs and skills are stored as JSON docs (`jds`, `skills`, `resumes` collections).
- **FastAPI**: Typed Pydantic models, modular routers, and async I/O with Motor.
- **REST Endpoints**: CRUD for JDs/skills/resumes and `POST /tailor` to produce JD-aware bullets/summary.
- **Streamlit Frontend**: Upload JD text, auto-extract keywords, generate and save tailored snippets.
- **Dockerized**: One-command spin-up with `docker-compose up -d`.
- **Testing**: Minimal smoke test included.
- **Extensible**: Swap keyword rules with TF‑IDF or embeddings later.

---

## Quick Start (Docker)

1) Ensure Docker is installed.
2) From project root:
```bash
docker-compose up --build -d
```
3) Open FastAPI docs: http://localhost:8000/docs  
4) Open Streamlit UI: http://localhost:8501  (optional)

Stop:
```bash
docker-compose down
```

## Quick Start (Local Dev)

Create and activate a virtual environment, then:
```bash
cd backend
pip install -r requirements.txt
export MONGO_URL="mongodb://localhost:27017"
export MONGO_DB="resume_revamp"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

In another terminal (for Streamlit UI):
```bash
cd ../frontend
pip install -r requirements.txt
export API_URL="http://localhost:8000"
streamlit run streamlit_app.py --server.port 8501
```

MongoDB locally (if not using Docker):
- Install and start `mongod` on default port 27017.

## Collections

- `jds`: `{ _id, title, company, text, keywords: [..], created_at }`
- `skills`: `{ _id, name, category, synonyms: [..] }`
- `resumes`: `{ _id, candidate, base_text, tailored: { jd_id, summary, bullets, keywords } }`

## Endpoints (selected)

- `POST /api/jd` – create JD (auto keyword extraction)
- `GET /api/jd` – list JDs
- `GET /api/jd/{jd_id}` – get JD
- `POST /api/skills` – bulk upsert skills
- `GET /api/skills` – list skills
- `POST /api/resume` – create base resume doc
- `POST /api/tailor` – generate JD-aligned summary + bullets
- `GET /healthz` – health check

OpenAPI docs at `/docs`.

## Postman

Import `postman_collection.json` and try the example sequence:
1. Create JD
2. Upsert skills
3. Create base resume
4. Tailor resume for the JD

## Notes

- Tailoring uses simple keyword frequency + rules (no external APIs). Replace `utils/resume_tailor.py`
  with ML/embeddings later as a follow-up.
- For SQLite alternative (document store mock), adapt `db.py` to use `sqlite3` + a JSON column
  or a tiny local JSON DB (e.g., TinyDB). This build uses MongoDB for clear NoSQL exposure.

## License
MIT
