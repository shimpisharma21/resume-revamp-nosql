from fastapi import APIRouter
from ..schemas import SkillUpsertRequest, Skill
from ..crud import upsert_skills, list_skills

router = APIRouter()

@router.post("/skills", response_model=list[Skill])
async def upsert_skills_endpoint(payload: SkillUpsertRequest):
    skills = [s.model_dump() for s in payload.skills]
    arr = await upsert_skills(skills)
    return [Skill(**s) for s in arr]

@router.get("/skills", response_model=list[Skill])
async def list_skills_endpoint():
    arr = await list_skills()
    return [Skill(**s) for s in arr]
