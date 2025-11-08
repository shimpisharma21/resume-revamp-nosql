from fastapi import APIRouter, HTTPException
from ..schemas import ResumeCreate, ResumeOut, TailorRequest, TailorOut
from ..crud import create_resume, get_resume, update_resume_tailored, get_jd
from ..utils.resume_tailor import tailor_text

router = APIRouter()

@router.post("/resume", response_model=ResumeOut)
async def create_resume_endpoint(payload: ResumeCreate):
    created = await create_resume({"candidate": payload.candidate, "base_text": payload.base_text, "tailored": None})
    return created

@router.post("/tailor", response_model=TailorOut)
async def tailor_endpoint(payload: TailorRequest):
    jd_text = payload.jd_text
    jd_id = payload.jd_id
    if jd_id and not jd_text:
        jd = await get_jd(jd_id)
        if not jd:
            raise HTTPException(status_code=404, detail="JD not found")
        jd_text = jd["text"]
    if not jd_text:
        raise HTTPException(status_code=400, detail="Provide jd_id or jd_text")

    resume_base = ""
    if payload.resume_id:
        r = await get_resume(payload.resume_id)
        if not r:
            raise HTTPException(status_code=404, detail="Resume not found")
        resume_base = r["base_text"]

    result = await tailor_text(jd_text, resume_base, top_n=payload.top_n_keywords, bullets=payload.bullets)
    if payload.resume_id:
        await update_resume_tailored(payload.resume_id, {"jd_id": jd_id, **result})
    return {"jd_id": jd_id, **result}
from fastapi import Body
from ..db import db
from bson import ObjectId

@router.get("/resume/{resume_id}/full")
async def get_resume_full(resume_id: str):
    d = await db["resumes"].find_one({"_id": ObjectId(resume_id)})
    if not d:
        raise HTTPException(status_code=404, detail="Resume not found")
    d["id"] = str(d["_id"]); del d["_id"]
    return d

@router.patch("/resume/{resume_id}")
async def patch_resume(resume_id: str, payload: dict = Body(...)):
    await db["resumes"].update_one(
        {"_id": ObjectId(resume_id)},
        {"$set": payload}
    )
    d = await db["resumes"].find_one({"_id": ObjectId(resume_id)})
    d["id"] = str(d["_id"]); del d["_id"]
    return d

