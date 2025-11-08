from fastapi import APIRouter, HTTPException
from ..schemas import JDCreate, JDOut
from ..utils.keyword_extractor import extract_keywords
from ..crud import create_jd, list_jds, get_jd

router = APIRouter()

@router.post("/jd", response_model=JDOut)
async def create_jd_endpoint(payload: JDCreate):
    kws = extract_keywords(payload.text)
    doc = {"title": payload.title, "company": payload.company, "text": payload.text, "keywords": kws}
    created = await create_jd(doc)
    return created

@router.get("/jd", response_model=list[JDOut])
async def list_jds_endpoint():
    return await list_jds()

@router.get("/jd/{jd_id}", response_model=JDOut)
async def get_jd_endpoint(jd_id: str):
    d = await get_jd(jd_id)
    if not d:
        raise HTTPException(status_code=404, detail="JD not found")
    return d
