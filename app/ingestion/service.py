from pathlib import Path
from typing import Iterable

from awpy.demo import Demo

from app.analytics.general import aggregate_general
from app.analytics.advanced import aggregate_advanced
from app.analytics.entry import aggregate_entry
from app.analytics.trade import aggregate_trade

from app.ingestion.runner import ingest_batch

from app.db.session import SessionLocal

def _normalize_demo_paths(demo_paths: Path|Iterable[Path]) -> list[Path]:

    if isinstance(demo_paths, Path):
        return [demo_paths]
    
    return list(demo_paths)

def ingest_demos(
        user_id,
        demo_paths: Path|Iterable[Path]
) -> list[str]:
    
    demo_paths = _normalize_demo_paths(demo_paths)

    parsed_demos: list[dict] = []

    for demo_path in demo_paths:
        
        if not demo_path.exists():
            raise FileNotFoundError(f"File not found: {demo_path}")
        
        if demo_path.suffix != ".dem":
            raise ValueError(f"Not a .dem file:{demo_path}")

        demo = Demo(str(demo_path))
        demo.parse()

        match_meta = {
            "map_name": demo.header.get("map_name"),
            "rounds_played": len(demo.rounds),
            "demo_hash": demo.header.get("demo_sha1")
        }

        general = aggregate_general(demo)
        advanced = aggregate_advanced(demo)
        entry = aggregate_entry(demo)
        trade = aggregate_trade(demo, entry)

        parsed_demos.append(
            {
                "user_id": user_id,
                "meta": match_meta,
                "general": general,
                "advanced": advanced,
                "entry": entry,
                "trade": trade,
            }
        )
    
    match_ids = ingest_batch(
        db_factory = SessionLocal,
        parsed_demos = parsed_demos
    )

    return match_ids