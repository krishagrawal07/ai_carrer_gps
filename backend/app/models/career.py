"""
AI Career GPS — Career Models
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import String, Integer, Text, DateTime, ForeignKey, UniqueConstraint, Numeric
from sqlalchemy.dialects.postgresql import UUID, ARRAY, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from pgvector.sqlalchemy import Vector

from app.db.database import Base


class Career(Base):
    __tablename__ = "careers"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    slug: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    category: Mapped[str | None] = mapped_column(String(100))
    avg_salary_min: Mapped[int | None] = mapped_column(Integer)
    avg_salary_max: Mapped[int | None] = mapped_column(Integer)
    salary_currency: Mapped[str] = mapped_column(String(10), default="INR")
    growth_rate: Mapped[str | None] = mapped_column(String(50))
    demand_level: Mapped[str | None] = mapped_column(String(50))
    future_outlook: Mapped[str | None] = mapped_column(Text)
    work_environment: Mapped[list | None] = mapped_column(ARRAY(Text))
    education_required: Mapped[str | None] = mapped_column(Text)
    career_embedding = mapped_column(Vector(384), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    career_skills = relationship("CareerSkill", back_populates="career", cascade="all, delete-orphan")
    recommendations = relationship("CareerRecommendation", back_populates="career")

    def __repr__(self) -> str:
        return f"<Career {self.title}>"


class CareerSkill(Base):
    __tablename__ = "career_skills"
    __table_args__ = (UniqueConstraint("career_id", "skill_id"),)

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    career_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("careers.id"), nullable=False, index=True
    )
    skill_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("skills.id"), nullable=False
    )
    importance: Mapped[str | None] = mapped_column(String(20))  # essential, recommended, nice_to_have
    proficiency_needed: Mapped[str | None] = mapped_column(String(20))

    # Relationships
    career = relationship("Career", back_populates="career_skills")
    skill = relationship("Skill", back_populates="career_skills")


class CareerRecommendation(Base):
    __tablename__ = "career_recommendations"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    career_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("careers.id"), nullable=False
    )
    match_percentage: Mapped[float | None] = mapped_column(Numeric(5, 2))
    match_reasons: Mapped[dict | None] = mapped_column(JSONB)
    skill_overlap: Mapped[float | None] = mapped_column(Numeric(5, 2))
    ranking: Mapped[int | None] = mapped_column(Integer)
    model_version: Mapped[str | None] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    user = relationship("User", back_populates="career_recommendations")
    career = relationship("Career", back_populates="recommendations")
