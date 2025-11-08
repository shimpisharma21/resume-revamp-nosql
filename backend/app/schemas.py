from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class JDCreate(BaseModel):
    title: str
    company: Optional[str] = None
    text: str

class JDOut(BaseModel):
    id: str
    title: str
    company: Optional[str]
    text: str
    keywords: List[str] = []
    created_at: datetime

class Skill(BaseModel):
    name: str
    category: Optional[str] = None
    synonyms: List[str] = []

class SkillUpsertRequest(BaseModel):
    skills: List[Skill]

class ResumeCreate(BaseModel):
    candidate: str
    base_text: str

class TailorRequest(BaseModel):
    jd_id: Optional[str] = None
    jd_text: Optional[str] = None
    resume_id: Optional[str] = None
    candidate: Optional[str] = None
    top_n_keywords: int = 12
    bullets: int = 5

class TailorOut(BaseModel):
    jd_id: Optional[str]
    summary: str
    bullets: List[str]
    keywords: List[str]

class ResumeOut(BaseModel):
    id: str
    candidate: str
    base_text: str
    tailored: Optional[Dict[str, Any]] = None
