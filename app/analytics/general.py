from collections import defaultdict
from awpy.demo import Demo

def aggregate_general(demo: Demo) -> dict:
    rounds_played = len(demo.rounds)

    stats = defaultdict(lambda: {
        "kills": 0,
        "deaths": 0,
        "assists": 0,
        "damage": 0,
        "headshots": 0,
        "team": None, 
    })

    # Extract team from kill events
    for k in demo.kills.iter_rows(named=True):
        attacker = k["attacker_steamid"]
        victim = k["victim_steamid"]
        assister = k["assister_steamid"]

        attacker_team = k.get("attacker_side")
        victim_team = k.get("victim_side")

        if attacker is not None:
            stats[attacker]["kills"] += 1
            stats[attacker]["team"] = attacker_team

            if k["headshot"]:
                stats[attacker]["headshots"] += 1

        if victim is not None:
            stats[victim]["deaths"] += 1
            stats[victim]["team"] = victim_team

        if assister is not None:
            stats[assister]["assists"] += 1
            # assister team usually same as attacker
            stats[assister]["team"] = attacker_team

    # Damage aggregation
    for d in demo.damages.iter_rows(named=True):
        attacker = d["attacker_steamid"]
        if attacker is not None:
            stats[attacker]["damage"] += d["dmg_health_real"]

    final = {}

    for steamid, s in stats.items():
        kills = s["kills"]
        deaths = s["deaths"]

        final[steamid] = {
            "kills": kills,
            "deaths": deaths,
            "assists": s["assists"],
            "adr": round(s["damage"] / rounds_played, 2) if rounds_played else 0.0,
            "hs": s["headshots"],
            "hs_percent": round((s["headshots"] / kills) * 100, 2) if kills else 0.0,
            "kd": round(kills / deaths, 2) if deaths > 0 else float(kills),
            "kr": round(kills / rounds_played, 2) if rounds_played else 0.0,
            "team": s["team"] or "UNKNOWN", 
        }

    return final