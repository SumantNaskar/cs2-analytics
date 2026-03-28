from pydantic import BaseModel
from datetime import datetime


class MatchListItem(BaseModel):
    id: str
    map_name: str
    rounds_played: int
    created_at: datetime


class DashboardStats(BaseModel):
    total_kills: int
    total_deaths: int
    total_assists: int
    avg_adr: float
    kd: float