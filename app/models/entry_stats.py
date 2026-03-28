import uuid
from sqlalchemy import Column, Integer, Float, BigInteger, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import UniqueConstraint
from sqlalchemy import Index

from app.models.base import Base


class EntryStats(Base):
    __tablename__ = "entry_stats"
    __table_args__ = (
        UniqueConstraint("match_id", "player_id", name="uq_entry_match_player"),
        Index("ix_entry_match_id", "match_id")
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

    entry_attempts = Column(Integer, nullable=False)
    entry_kills = Column(Integer, nullable=False)
    entry_deaths = Column(Integer, nullable=False)

    entry_diff = Column(Integer, nullable=False)
    entry_success = Column(Float, nullable=False)