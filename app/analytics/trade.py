from collections import defaultdict

TRADE_TICK_WINDOW = 400

def aggregate_trade(demo, entry_stats):
    stats = defaultdict(lambda: {
        "trade_kills": 0,
        "deaths_traded": 0,
        "traded_entry_kills": 0,
        "traded_entry_deaths": 0,
    })

    kills_by_round = defaultdict(list)
    for k in demo.kills.iter_rows(named=True):
        kills_by_round[k["round_num"]].append(k)

    for kills in kills_by_round.values():
        kills.sort(key=lambda x: x["tick"])

        for i in range(len(kills) - 1):
            first = kills[i]
            second = kills[i + 1]

            if (
                first["attacker_steamid"] == second["victim_steamid"]
                and first["victim_side"] == second["attacker_side"]
                and first["attacker_side"] != first["victim_side"]
                and (second["tick"] - first["tick"]) <= TRADE_TICK_WINDOW
            ):
                trader = second["attacker_steamid"]
                traded = second["victim_steamid"]

                if trader is not None:
                    stats[trader]["trade_kills"] += 1
                    if trader in entry_stats and entry_stats[trader]["entry_kills"] > 0:
                        stats[trader]["traded_entry_kills"] += 1

                if traded is not None:
                    stats[traded]["deaths_traded"] += 1
                    if traded in entry_stats and entry_stats[traded]["entry_deaths"] > 0:
                        stats[traded]["traded_entry_deaths"] += 1

    return stats
