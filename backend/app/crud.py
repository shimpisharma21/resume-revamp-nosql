from .db import db
from bson import ObjectId
from datetime import datetime

def oid_str(oid):
    return str(oid)

async def create_jd(doc: dict):
    doc["created_at"] = datetime.utcnow()
    res = await db["jds"].insert_one(doc)
    doc["_id"] = res.inserted_id
    return {"id": oid_str(doc["_id"]), **{k:v for k,v in doc.items() if k != "_id"}}

async def list_jds():
    out = []
    async for d in db["jds"].find({}).sort("created_at", -1):
        out.append({"id": oid_str(d["_id"]), "title": d.get("title"), "company": d.get("company"), "text": d.get("text"), "keywords": d.get("keywords", []), "created_at": d.get("created_at")})
    return out

async def get_jd(jd_id: str):
    d = await db["jds"].find_one({"_id": ObjectId(jd_id)})
    if not d: return None
    return {"id": oid_str(d["_id"]), "title": d.get("title"), "company": d.get("company"), "text": d.get("text"), "keywords": d.get("keywords", []), "created_at": d.get("created_at")}

async def upsert_skills(skills: list[dict]):
    ops = []
    for s in skills:
        ops.append({"updateOne": {"filter": {"name": s["name"].lower()}, "update": {"$set": {"name": s["name"].lower(), "category": s.get("category"), "synonyms": s.get("synonyms", [])}}, "upsert": True}})
    if ops:
        await db["skills"].bulk_write(ops)
    arr = []
    async for d in db["skills"].find({}).sort("name", 1):
        arr.append({"name": d.get("name"), "category": d.get("category"), "synonyms": d.get("synonyms", [])})
    return arr

async def list_skills():
    arr = []
    async for d in db["skills"].find({}).sort("name", 1):
        arr.append({"name": d.get("name"), "category": d.get("category"), "synonyms": d.get("synonyms", [])})
    return arr

async def create_resume(doc: dict):
    res = await db["resumes"].insert_one(doc)
    doc["_id"] = res.inserted_id
    return {"id": oid_str(doc["_id"]), **{k:v for k,v in doc.items() if k != "_id"}}

async def get_resume(resume_id: str):
    d = await db["resumes"].find_one({"_id": ObjectId(resume_id)})
    if not d: return None
    d["id"] = oid_str(d["_id"])
    del d["_id"]
    return d

async def update_resume_tailored(resume_id: str, tailored: dict):
    await db["resumes"].update_one({"_id": ObjectId(resume_id)}, {"$set": {"tailored": tailored}})
    return await get_resume(resume_id)
