"""
AI Career GPS — Roadmap Models
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, Numeric, Text
from sqlalchemy.dialects.postgresql import UUID, ARRAY, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Roadmap(Base):
    __tablename__ = "roadmaps"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    career_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("careers.id"), nullable=True
    )
    title: Mapped[str | None] = mapped_column(String(255))
    duration_type: Mapped[str | None] = mapped_column(String(20))  # 30_day, 90_day, 6_month, 1_year
    status: Mapped[str] = mapped_column(String(20), default="active")
    progress_pct: Mapped[float] = mapped_column(Numeric(5, 2), default=0)
    generated_by: Mapped[str] = mapped_column(String(20), default="ai")
    roadmap_data: Mapped[dict | None] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    user = relationship("User", back_populates="roadmaps")
    career = relationship("Career")
    milestones = relationship("RoadmapMilestone", back_populates="roadmap", cascade="all, delete-orphan",
                              order_by="RoadmapMilestone.sort_order")


class RoadmapMilestone(Base):
    __tablename__ = "roadmap_milestones"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    roadmap_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("roadmaps.id", ondelete="CASCADE"), nullable=False, index=True
    )
    week_number: Mapped[int | None] = mapped_column(Integer)
    title: Mapped[str | None] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text)
    topics: Mapped[list | None] = mapped_column(ARRAY(Text))
    courses: Mapped[dict | None] = mapped_column(JSONB)
    projects: Mapped[dict | None] = mapped_column(JSONB)
    certifications: Mapped[dict | None] = mapped_column(JSONB)
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    sort_order: Mapped[int | None] = mapped_column(Integer)

    # Relationships
    roadmap = relationship("Roadmap", back_populates="milestones")
