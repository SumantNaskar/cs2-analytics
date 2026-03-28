import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column, Text, Integer, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.models.base import Base

class Match(Base):
    __tablename__ = "matches"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    map_name = Column(Text, nullable=False)
    rounds_played = Column(Integer, nullable=False)
    demo_hash = Column(Text, nullable=True, unique=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
