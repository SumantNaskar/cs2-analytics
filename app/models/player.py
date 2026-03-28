import uuid 
from sqlalchemy import Column, BigInteger, String
from sqlalchemy.dialects.postgresql import UUID

from app.models.base import Base

class Player(Base):
    __tablename__ = "players"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    steamid = Column(BigInteger, unique=True, index=True, nullable=True)
    faceitid = Column(String, unique=True, index=True, nullable=True)

    last_known_name = Column(String, nullable=True)


