from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api.deps import get_db, get_current_user
from app.models import Match, GeneralStats
from app.schemas.match import DashboardStats

router = APIRouter(prefix="/me", tags=["me"])


@router.get("/stats", response_model=DashboardStats)
def get_my_stats(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    # Subquery: all match IDs for this user
    match_ids_subquery = (
        db.query(Match.id)
        .filter(Match.user_id == current_user.id)
        .subquery()
    )

    totals = (
        db.query(
            func.coalesce(func.sum(GeneralStats.kills), 0),
            func.coalesce(func.sum(GeneralStats.deaths), 0),
            func.coalesce(func.sum(GeneralStats.assists), 0),
            func.coalesce(func.avg(GeneralStats.adr), 0),
        )
        .filter(GeneralStats.match_id.in_(db.query(Match.id).filter(Match.user_id == current_user.id)))
        .one()
    )

    total_kills = totals[0]
    total_deaths = totals[1]
    total_assists = totals[2]
    avg_adr = round(totals[3], 2)

    kd = round(total_kills / total_deaths, 2) if total_deaths else float(total_kills)

    return {
        "total_kills": total_kills,
        "total_deaths": total_deaths,
        "total_assists": total_assists,
        "avg_adr": avg_adr,
        "kd": kd,
    }