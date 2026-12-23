"""
AI Career GPS — Profile Schemas
"""
from datetime import datetime
from uuid import UUID
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class ProfileCreate(BaseModel):
    degree: Optional[str] = None
    branch: Optional[str] = None
    university: Optional[str] = None
    graduation_year: Optional[int] = None
    cgpa: Optional[float] = Field(None, ge=0, le=10)
    interests: Optional[List[str]] = None
    strengths: Optional[List[str]] = None
    weaknesses: Optional[List[str]] = None
    career_goals: Optional[List[str]] = None
    internship_experience: Optional[List[Dict[str, Any]]] = None
    coding_profiles: Optional[Dict[str, Any]] = None
    linkedin_url: Optional[str] = None
    github_url: Optional[str] = None
    portfolio_url: Optional[str] = None
    bio: Optional[str] = None


class ProfileUpdate(ProfileCreate):
    pass


class ProfileResponse(BaseModel):
    id: UUID
    user_id: UUID
    degree: Optional[str] = None
    branch: Optional[str] = None
    university: Optional[str] = None
    graduation_year: Optional[int] = None
    cgpa: Optional[float] = None
    interests: Optional[List[str]] = None
    strengths: Optional[List[str]] = None
    weaknesses: Optional[List[str]] = None
    career_goals: Optional[List[str]] = None
    internship_experience: Optional[List[Dict[str, Any]]] = None
    coding_profiles: Optional[Dict[str, Any]] = None
    linkedin_url: Optional[str] = None
    github_url: Optional[str] = None
    portfolio_url: Optional[str] = None
    bio: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class SkillAdd(BaseModel):
    skill_name: str
    proficiency: str = "beginner"  # beginner, intermediate, advanced, expert
    years_experience: Optional[float] = 0


class SkillResponse(BaseModel):
    id: UUID
    skill_name: str
    category: Optional[str] = None
    proficiency: str
    years_experience: Optional[float] = None

    model_config = {"from_attributes": True}
