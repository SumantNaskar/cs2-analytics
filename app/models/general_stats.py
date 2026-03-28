import uuid 
from sqlalchemy import Column, Integer, Float, BigInteger, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import UniqueConstraint
from sqlalchemy import String
from sqlalchemy import Index

from app.models.base import Base

class GeneralStats(Base):
    __tablename__ = "general_stats"
    __table_args__ = (
        UniqueConstraint("match_id", "player_id", name="uq_general_match_player"),
        Index("ix_general_match_id", "match_id"),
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
    team = Column(String, nullable=False)

    kills = Column(Integer, nullable=False)
    deaths = Column(Integer, nullable=False)
    assists = Column(Integer, nullable=False)

    adr = Column(Float, nullable=False)

    hs = Column(Integer, nullable=False)
    hs_percent = Column(Float, nullable=False)

    kd = Column(Float, nullable=False)
    kr = Column(Float, nullable=False)