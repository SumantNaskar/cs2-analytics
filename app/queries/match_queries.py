from sqlalchemy.orm import Session 

from app.models import (
    Match,
    Player,
    GeneralStats,
    AdvancedStats,
    EntryStats,
    TradeStats,
)


def get_match_analytics(db:Session, match_id):

    match = (
        db.query(Match)
        .filter(Match.id == match_id)
        .one_or_none()
    )

    if match is None:
        return None
    
    general = (
        db.query(GeneralStats)
        .filter(GeneralStats.match_id == match_id)
        .all()
    )

    advanced = (
    db.query(AdvancedStats)
    .filter(AdvancedStats.match_id == match_id)
    .all()
    )

    entry = (
        db.query(EntryStats)
        .filter(EntryStats.match_id == match_id)
        .all()
    )

    trade = (
        db.query(TradeStats)
        .filter(TradeStats.match_id == match_id)
        .all()
    )

    general_by_player = {g.player_id: g for g in general}
    advanced_by_player = {a.player_id: a for a in advanced}
    entry_by_player = {e.player_id: e for e in entry}
    trade_by_player = {t.player_id: t for t in trade}

    player_ids = (
        set(general_by_player.keys())
        | set(advanced_by_player.keys())
        | set(entry_by_player.keys())
        | set(trade_by_player.keys())
    )

    players = (
        db.query(Player)
        .filter(Player.id.in_(player_ids))
        .all()
    )

    players_payload = []

    for player in players:
        pid = player.id
        general = general_by_player.get(pid)

        players_payload.append(
            {
                "steamid": player.steamid,
                "name": player.last_known_name,
                "team": general.team if general else "UNKOWN",
                "general": _general_payload(general_by_player.get(pid)),
                "advanced": _advanced_payload(advanced_by_player.get(pid)),
                "entry": _entry_payload(entry_by_player.get(pid)),
                "trade": _trade_payload(trade_by_player.get(pid)),
            }
        )

    players_payload.sort(
        key=lambda p: p["general"]["kills"] if p["general"] else 0,
        reverse=True
    )

    return {
        "match": {
            "id": str(match.id),
            "map_name": match.map_name,
            "rounds_played": match.rounds_played,
            "created_at": match.created_at,
        },
        "players": players_payload,
    }

def _general_payload(g):
    if g is None:
        return None
    return {
        "kills": g.kills,
        "deaths": g.deaths,
        "assists": g.assists,
        "adr": g.adr,
        "hs": g.hs,
        "hs_percent": g.hs_percent,
        "kd": g.kd,
        "kr": g.kr,
    }


def _advanced_payload(a):
    if a is None:
        return None
    return {
        "shots": a.shots,
        "hits": a.hits,
        "accuracy": a.accuracy,
        "spotted_accuracy": a.spotted_accuracy,
        "multikills": a.multikills,
        "multikill_percent": a.multikill_percent,
        "rp": a.rp,
    }


def _entry_payload(e):
    if e is None:
        return None
    return {
        "entry_attempts": e.entry_attempts,
        "entry_kills": e.entry_kills,
        "entry_deaths": e.entry_deaths,
        "entry_diff": e.entry_diff,
        "entry_success": e.entry_success,
    }


def _trade_payload(t):
    if t is None:
        return None
    return {
        "trade_kills": t.trade_kills,
        "deaths_traded": t.deaths_traded,
        "traded_entry_kills": t.traded_entry_kills,
        "traded_entry_deaths": t.traded_entry_deaths,
    }