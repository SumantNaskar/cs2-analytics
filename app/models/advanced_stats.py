import uuid
from sqlalchemy import Column, Integer, Float, BigInteger, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import UniqueConstraint
from sqlalchemy import Index

from app.models.base import Base


class AdvancedStats(Base):
    __tablename__ = "advanced_stats"
    __table_args__ = (
        UniqueConstraint("match_id", "player_id", name="uq_advanced_match_player"),
        Index("ix_advanced_match_id", "match_id")
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    match_id = Column(
        UUID(as_uuid=True),
        ForeignKey("matches.id", ondelete="CASCADE"),
        nullable=False,
    )

    player_id = Column(
        UUID(as_uuid=True),
        ForeignKey("players.id", ondelete="CASCADE"),
        nullable=False,
    )

    shots = Column(Integer, nullable=False)
    hits = Column(Integer, nullable=False)

    accuracy = Column(Float, nullable=False)
    spotted_accuracy = Column(Float, nullable=False)

    multikills = Column(Integer, nullable=False)
    multikill_percent = Column(Float, nullable=False)

    rp = Column(Integer, nullable=False)
