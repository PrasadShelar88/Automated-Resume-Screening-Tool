from pydantic import BaseModel, Field
from typing import List, Optional

class ScreeningRequest(BaseModel):
    job_title: str = Field(default="Python Data Analyst")
    job_description: str
    required_skills: List[str] = Field(default_factory=list)
    threshold: float = Field(default=60, ge=0, le=100)

class CandidateResult(BaseModel):
    rank: int
    file_name: str
    candidate_name: str
    email: Optional[str]
    phone: Optional[str]
    score: float
    similarity_score: float
    skill_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    status: str
