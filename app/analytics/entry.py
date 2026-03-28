from collections import defaultdict

def aggregate_entry(demo):
    stats = defaultdict(lambda: {
        "entry_attempts": 0,
        "entry_kills": 0,
        "entry_deaths": 0,
    })

    kills_by_round = defaultdict(list)

    for k in demo.kills.iter_rows(named=True):
        round_num = k["round_num"]

        if round_num is None:
            continue

        kills_by_round[round_num].append(k)

    for kills in kills_by_round.values():
        if not kills:
            continue

        kills.sort(key=lambda x: x["tick"])
        first = kills[0]

        attacker = first["attacker_steamid"]
        victim = first["victim_steamid"]

        if attacker is not None:
            stats[attacker]["entry_attempts"] += 1
            stats[attacker]["entry_kills"] += 1

        if victim is not None:
            stats[victim]["entry_attempts"] += 1
            stats[victim]["entry_deaths"] += 1

    final = {}
    for steamid, s in stats.items():
        attempts = s["entry_attempts"]
        final[steamid] = {
            "entry_attempts": attempts,
            "entry_kills": s["entry_kills"],
            "entry_deaths": s["entry_deaths"],
            "entry_diff": s["entry_kills"] - s["entry_deaths"],
            "entry_success": round((s["entry_kills"] / attempts) * 100, 2)
            if attempts else 0.0,
        }

    return final
