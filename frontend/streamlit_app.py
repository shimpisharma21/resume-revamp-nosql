import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Resume Revamp (NoSQL)", layout="wide")

st.title("Resume Revamp – JD-aware Tailoring (MongoDB)")
st.caption("FastAPI + MongoDB + Streamlit demo")

st.header("1) Create JD")
jd_title = st.text_input("JD Title", "Full-Stack Intern")
jd_company = st.text_input("Company", "Acme Inc.")
jd_text = st.text_area("Paste JD here", height=240, value="""Currently pursuing or recently completed degree in CS/Engg.
Full-stack development experience with web/mobile.
JS/TS, Python, Java, Go.
React/Next.js; React Native/Flutter; SQL/NoSQL; REST; cloud.
Fast-paced team player; problem-solving; eagerness to learn.
""")
if st.button("Create JD"):
    r = requests.post(f"{API_URL}/api/jd", json={"title": jd_title, "company": jd_company, "text": jd_text})
    st.write(r.json())

st.header("2) Upsert Skills (optional)")
default_skills = [
    {"name": "python", "category": "lang", "synonyms": ["py"]},
    {"name": "fastapi", "category": "framework", "synonyms": []},
    {"name": "mongodb", "category": "db", "synonyms": ["mongo", "nosql"]},
    {"name": "react", "category": "web", "synonyms": ["reactjs"]},
    {"name": "docker", "category": "devops", "synonyms": []},
]
skills_json = st.text_area("Skills JSON", value=str(default_skills), height=180)
if st.button("Upsert Skills"):
    try:
        payload = {"skills": eval(skills_json)}
        r = requests.post(f"{API_URL}/api/skills", json=payload)
        st.write(r.json())
    except Exception as e:
        st.error(str(e))

st.header("3) Create Base Resume")
candidate = st.text_input("Your Name", "Shimpi Sharma")
base_text = st.text_area("Base Resume Text", height=180, value="""Built RESTful APIs with FastAPI; implemented small frontends and CI/CD pipelines.
Comfortable with Python and JavaScript; learning React.
""")
if st.button("Create Resume Doc"):
    r = requests.post(f"{API_URL}/api/resume", json={"candidate": candidate, "base_text": base_text})
    st.write(r.json())

st.header("4) Tailor for a JD")
jd_id = st.text_input("JD ID (from step 1)", "")
resume_id = st.text_input("Resume ID (from step 3) – optional", "")
top_n = st.slider("Top N Keywords", 6, 30, 12)
bullets = st.slider("Bullet Points", 3, 8, 5)

if st.button("Tailor Now"):
    payload = {"jd_id": jd_id if jd_id else None, "jd_text": None, "resume_id": resume_id if resume_id else None, "top_n_keywords": top_n, "bullets": bullets}
    r = requests.post(f"{API_URL}/api/tailor", json=payload)
    if r.status_code == 200:
        data = r.json()
        st.subheader("Summary")
        st.write(data.get("summary"))
        st.subheader("Bullets")
        for b in data.get("bullets", []):
            st.markdown(f"- {b}")
        st.subheader("Keywords") 
        st.write(", ".join(data.get("keywords", [])))
    else:
        st.error(r.text)
