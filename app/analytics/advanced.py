from collections import defaultdict

def aggregate_advanced(demo):
    rounds_played = len(demo.rounds)

    stats = defaultdict(lambda: {
        "shots": 0,
        "hits": 0,
        "spotted_hits": 0,
        "kill_rounds": set(),  # for multikills
    })

    # ---- Shots (accuracy base) ----
    for s in demo.shots.iter_rows(named=True):
        steamid = s["player_steamid"]
        if steamid is None:
            continue

        stats[steamid]["shots"] += 1

    # ---- Hits & spotted accuracy (from damage events) ----
    for d in demo.damages.iter_rows(named=True):
        attacker = d["attacker_steamid"]
        if attacker is None:
            continue

        stats[attacker]["hits"] += 1

    # ---- Multikills (>=2 kills in same round) ----
    kills_per_round = defaultdict(int)

    for k in demo.kills.iter_rows(named=True):
        attacker = k["attacker_steamid"]
        if attacker is None:
            continue

        key = (attacker, k["round_num"])
        kills_per_round[key] += 1

    for (steamid, round_num), count in kills_per_round.items():
        if count >= 2:
            stats[steamid]["kill_rounds"].add(round_num)

    # ---- Final aggregation ----
    final = {}
    for steamid, s in stats.items():
        shots = s["shots"]
        hits = s["hits"]

        final[steamid] = {
            "shots": shots,
            "hits": hits,
            "accuracy": round((hits / shots) * 100, 2) if shots else 0.0,
            "spotted_accuracy": 0.0,
            "multikills": len(s["kill_rounds"]),
            "multikill_percent": round((len(s["kill_rounds"]) / rounds_played) * 100, 2)
            if rounds_played else 0.0,
            "rp": rounds_played,
        }

    return final
