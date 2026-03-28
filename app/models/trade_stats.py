import uuid
from sqlalchemy import Column, Integer, BigInteger, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import UniqueConstraint
from sqlalchemy import Index

from app.models.base import Base


class TradeStats(Base):
    __tablename__ = "trade_stats"
    __table_args__ = (
        UniqueConstraint("match_id", "player_id", name="uq_trade_match_player"),
        Index("ix_trade_match_id", "match_id")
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

    trade_kills = Column(Integer, nullable=False)
    deaths_traded = Column(Integer, nullable=False)

    traded_entry_kills = Column(Integer, nullable=False)
    traded_entry_deaths = Column(Integer, nullable=False)
