from sqlalchemy.orm import Session
from app.ingestion.persists import persist_match_stats
from app.models import Match
from sqlalchemy.exc import IntegrityError

def already_ingested(db: Session, demo_hash: str) -> bool:
    return (
        db.query(Match.id)
        .filter(Match.demo_hash == demo_hash)
        .first()
        is not None
    )

def ingest_batch(db_factory, parsed_demos: list[dict]):
    match_ids: list[str] = []

    with db_factory() as db:
        for demo in parsed_demos:

            if demo["meta"].get("demo_hash") and already_ingested(
                db, demo["meta"]["demo_hash"]
            ):
                continue

            try:
                match_id = persist_match_stats(
                    db=db,
                    user_id=demo["user_id"],
                    match_meta=demo["meta"],
                    general=demo["general"],
                    advanced=demo["advanced"],
                    entry=demo["entry"],
                    trade=demo["trade"],
                )

                match_ids.append(str(match_id))

            except IntegrityError:
                db.rollback()
                continue

            except Exception:
                db.rollback()
                raise

        db.commit()

    return match_ids