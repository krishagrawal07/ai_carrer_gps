"""
AI Career GPS — Career & Analysis Schemas
"""
from datetime import datetime
from uuid import UUID
from typing import Optional, List, Dict, Any
from pydantic import BaseModel


# ── Career ─────────────────────────────────────────────────
class CareerResponse(BaseModel):
    id: UUID
    title: str
    slug: str
    description: Optional[str] = None
    category: Optional[str] = None
    avg_salary_min: Optional[int] = None
    avg_salary_max: Optional[int] = None
    salary_currency: str = "INR"
    growth_rate: Optional[str] = None
    demand_level: Optional[str] = None
    future_outlook: Optional[str] = None
    work_environment: Optional[List[str]] = None
    education_required: Optional[str] = None

    model_config = {"from_attributes": True}


class CareerMatchResponse(BaseModel):
    career: CareerResponse
    match_percentage: float
    ranking: int
    match_reasons: Optional[List[Dict[str, Any]]] = None
    skill_overlap: Optional[float] = None
    required_skills: Optional[List[str]] = None

    model_config = {"from_attributes": True}


class CareerAnalyzeRequest(BaseModel):
    """Optional overrides; otherwise uses saved profile."""
    skills: Optional[List[str]] = None
    interests: Optional[List[str]] = None
    career_goals: Optional[List[str]] = None


# ── Skill Gap ──────────────────────────────────────────────
class SkillGapRequest(BaseModel):
    target_career_slug: str


class SkillGapItemResponse(BaseModel):
    skill_name: str
    current_level: Optional[str] = None
    required_level: Optional[str] = None
    priority_score: Optional[int] = None
    difficulty: Optional[str] = None
    estimated_hours: Optional[int] = None
    resources: Optional[List[Dict[str, Any]]] = None

    model_config = {"from_attributes": True}


class SkillGapAnalysisResponse(BaseModel):
    id: UUID
    target_career: CareerResponse
    overall_gap_score: Optional[float] = None
    gaps: List[SkillGapItemResponse]
    created_at: datetime

    model_config = {"from_attributes": True}


# ── Roadmap ────────────────────────────────────────────────
class RoadmapGenerateRequest(BaseModel):
    career_slug: str
    duration_type: str = "90_day"  # 30_day, 90_day, 6_month, 1_year


class RoadmapMilestoneResponse(BaseModel):
    id: UUID
    week_number: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    topics: Optional[List[str]] = None
    courses: Optional[List[Dict[str, Any]]] = None
    projects: Optional[List[Dict[str, Any]]] = None
    certifications: Optional[List[Dict[str, Any]]] = None
    is_completed: bool = False

    model_config = {"from_attributes": True}


class RoadmapResponse(BaseModel):
    id: UUID
    title: Optional[str] = None
    duration_type: Optional[str] = None
    status: str
    progress_pct: float
    career: Optional[CareerResponse] = None
    milestones: List[RoadmapMilestoneResponse] = []
    created_at: datetime

    model_config = {"from_attributes": True}


# ── Job Readiness ──────────────────────────────────────────
class ReadinessAssessRequest(BaseModel):
    career_slug: Optional[str] = None


class ReadinessResponse(BaseModel):
    id: UUID
    overall_score: Optional[float] = None
    level: Optional[str] = None
    breakdown: Optional[Dict[str, float]] = None
    recommendations: Optional[List[str]] = None
    career: Optional[CareerResponse] = None
    created_at: datetime

    model_config = {"from_attributes": True}


# ── Resume ─────────────────────────────────────────────────
class ResumeAnalysisResponse(BaseModel):
    id: UUID
    file_name: Optional[str] = None
    ats_score: Optional[float] = None
    analysis_result: Optional[Dict[str, Any]] = None
    extracted_skills: Optional[List[str]] = None
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


# ── Chat ───────────────────────────────────────────────────
class ChatMessageRequest(BaseModel):
    message: str


class ChatMessageResponse(BaseModel):
    id: UUID
    role: str
    content: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ChatSessionResponse(BaseModel):
    id: UUID
    title: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    messages: List[ChatMessageResponse] = []

    model_config = {"from_attributes": True}


# ── Common ─────────────────────────────────────────────────
class APIResponse(BaseModel):
    success: bool = True
    data: Optional[Any] = None
    meta: Optional[Dict[str, Any]] = None
    error: Optional[Dict[str, Any]] = None
