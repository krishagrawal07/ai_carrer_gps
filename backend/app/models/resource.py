"""
AI Career GPS — Learning Resource Model
"""
import uuid
from datetime import datetime, timezone
from sqlalchemy import String, Boolean, DateTime, Numeric, Text
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class LearningResource(Base):
    __tablename__ = "learning_resources"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[str | None] = mapped_column(String(50))  # youtube, course, book, documentation, platform
    url: Mapped[str | None] = mapped_column(Text)
    provider: Mapped[str | None] = mapped_column(String(100))
    skill_ids: Mapped[list | None] = mapped_column(ARRAY(UUID(as_uuid=True)))
    career_ids: Mapped[list | None] = mapped_column(ARRAY(UUID(as_uuid=True)))
    difficulty: Mapped[str | None] = mapped_column(String(20))
    rating: Mapped[float | None] = mapped_column(Numeric(3, 2))
    is_free: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
