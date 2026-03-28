import uuid
from sqlalchemy.orm import Session

from app.models import (
    Match,
    Player,
    GeneralStats,
    AdvancedStats,
    EntryStats,
    TradeStats,
)


def persist_match_stats(
    db: Session,
    user_id,
    match_meta: dict,
    general: dict,
    advanced: dict,
    entry: dict,
    trade: dict,
):
    """
    Persist one parsed demo into DB.
    One call = one match + players + all stats tables.
    """

    match = Match(
        id=uuid.uuid4(),
        user_id=user_id,
        map_name=match_meta["map_name"],
        rounds_played=match_meta["rounds_played"],
        demo_hash=match_meta.get("demo_hash"),
    )

    db.add(match)
    db.flush()

    player_cache: dict[int | str, Player] = {}

    def get_or_create_player(steamid: int, name: str | None = None) -> Player:
        if steamid in player_cache:
            return player_cache[steamid]

        player = (
            db.query(Player)
            .filter(Player.steamid == steamid)
            .one_or_none()
        )

        if not player:
            player = Player(
                id=uuid.uuid4(),
                steamid=steamid,
                last_known_name=name if name else f"player_{steamid}",
            )
            db.add(player)
            db.flush()
        else:
            if name:
                player.last_known_name = name
            elif not player.last_known_name:
                player.last_known_name = f"player_{steamid}"

        player_cache[steamid] = player
        return player

    # -------- GENERAL --------
    for steamid, data in general.items():
        player = get_or_create_player(steamid, data.get("name"))

        db.add(
            GeneralStats(
                id=uuid.uuid4(),
                match_id=match.id,
                player_id=player.id,
                team=data["team"],
                kills=data["kills"],
                deaths=data["deaths"],
                assists=data["assists"],
                adr=data["adr"],
                hs=data["hs"],
                hs_percent=data["hs_percent"],
                kd=data["kd"],
                kr=data["kr"],
            )
        )

    # -------- ADVANCED --------
    for steamid, data in advanced.items():
        player = get_or_create_player(steamid, data.get("name"))

        db.add(
            AdvancedStats(
                id=uuid.uuid4(),
                match_id=match.id,
                player_id=player.id,
                shots=data["shots"],
                hits=data["hits"],
                accuracy=data["accuracy"],
                spotted_accuracy=data["spotted_accuracy"],
                multikills=data["multikills"],
                multikill_percent=data["multikill_percent"],
                rp=data["rp"],
            )
        )

    # -------- ENTRY --------
    for steamid, data in entry.items():
        player = get_or_create_player(steamid, data.get("name"))

        db.add(
            EntryStats(
                id=uuid.uuid4(),
                match_id=match.id,
                player_id=player.id,
                entry_attempts=data["entry_attempts"],
                entry_kills=data["entry_kills"],
                entry_deaths=data["entry_deaths"],
                entry_diff=data["entry_diff"],
                entry_success=data["entry_success"],
            )
        )

    # -------- TRADE --------
    for steamid, data in trade.items():
        player = get_or_create_player(steamid, data.get("name"))

        db.add(
            TradeStats(
                id=uuid.uuid4(),
                match_id=match.id,
                player_id=player.id,
                trade_kills=data["trade_kills"],
                deaths_traded=data["deaths_traded"],
                traded_entry_kills=data["traded_entry_kills"],
                traded_entry_deaths=data["traded_entry_deaths"],
            )
        )

    db.flush()

    return match.id