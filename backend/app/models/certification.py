"""
AI Career GPS — Certification Models
"""
import uuid
from datetime import datetime, timezone, date
from sqlalchemy import String, Integer, Date, DateTime, ForeignKey, Numeric, Boolean, Text
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Certification(Base):
    """Certification catalog (Coursera, AWS, Google, etc.)."""
    __tablename__ = "certifications"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    provider: Mapped[str | None] = mapped_column(String(100))
    url: Mapped[str | None] = mapped_column(Text)
    cost: Mapped[float | None] = mapped_column(Numeric(10, 2))
    cost_currency: Mapped[str] = mapped_column(String(10), default="USD")
    difficulty: Mapped[str | None] = mapped_column(String(20))
    duration_hours: Mapped[int | None] = mapped_column(Integer)
    industry_value: Mapped[str | None] = mapped_column(String(20))
    demand_score: Mapped[int | None] = mapped_column(Integer)
    is_free: Mapped[bool] = mapped_column(Boolean, default=False)
    career_ids: Mapped[list | None] = mapped_column(ARRAY(UUID(as_uuid=True)))
    skill_ids: Mapped[list | None] = mapped_column(ARRAY(UUID(as_uuid=True)))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    user_certifications = relationship("UserCertification", back_populates="certification")

    def __repr__(self) -> str:
        return f"<Certification {self.title}>"


class UserCertification(Base):
    """Certifications earned by the user."""
    __tablename__ = "user_certifications"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    certification_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("certifications.id"), nullable=True
    )
    title: Mapped[str | None] = mapped_column(String(255))
    provider: Mapped[str | None] = mapped_column(String(100))
    obtained_date: Mapped[date | None] = mapped_column(Date)
    credential_url: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    user = relationship("User", back_populates="user_certifications")
    certification = relationship("Certification", back_populates="user_certifications")
