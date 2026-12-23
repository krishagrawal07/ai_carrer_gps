"""
AI Career GPS — SQLAlchemy ORM Models
Re-exports all models so Alembic and Base.metadata can discover them.
"""
from app.models.user import User
from app.models.profile import UserProfile
from app.models.skill import Skill, UserSkill
from app.models.career import Career, CareerSkill, CareerRecommendation
from app.models.skill_gap import SkillGapAnalysis, SkillGap
from app.models.roadmap import Roadmap, RoadmapMilestone
from app.models.readiness import JobReadinessScore
from app.models.resume import ResumeAnalysis
from app.models.project import Project, UserProject
from app.models.certification import Certification, UserCertification
from app.models.resource import LearningResource
from app.models.chat import ChatSession, ChatMessage
from app.models.knowledge import KnowledgeDocument

__all__ = [
    "User",
    "UserProfile",
    "Skill",
    "UserSkill",
    "Career",
    "CareerSkill",
    "CareerRecommendation",
    "SkillGapAnalysis",
    "SkillGap",
    "Roadmap",
    "RoadmapMilestone",
    "JobReadinessScore",
    "ResumeAnalysis",
    "Project",
    "UserProject",
    "Certification",
    "UserCertification",
    "LearningResource",
    "ChatSession",
    "ChatMessage",
    "KnowledgeDocument",
]
