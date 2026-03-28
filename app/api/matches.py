from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.models import Match
from app.queries.match_queries import get_match_analytics
from app.api.deps import get_current_user, get_db
from app.schemas.match import MatchListItem

router = APIRouter(prefix="/matches", tags=["matches"])

@router.get("/{match_id}")
def get_match(
    match_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    match = (
        db.query(Match)
        .filter(
            Match.id == match_id,
            Match.user_id == current_user.id
        )
        .one_or_none()
    )

    if match is None:
        raise HTTPException(status_code=404, detail="Match not found")

    analytics = get_match_analytics(db, match_id)

    if analytics is None:
        raise HTTPException(status_code=404, detail="Match not found")

    return analytics

@router.get("", response_model=List[MatchListItem])
def list_matches(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    matches = (
        db.query(Match)
        .filter(Match.user_id == current_user.id)
        .order_by(Match.created_at.desc())
        .all()
    )

    return [
        {
            "id": str(m.id),
            "map_name": m.map_name,
            "rounds_played": m.rounds_played,
            "created_at": m.created_at,
        }
        for m in matches
    ]

