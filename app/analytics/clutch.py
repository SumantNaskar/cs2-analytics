# from collections import defaultdict


# def aggregate_clutch(demo):
#     stats = defaultdict(lambda: {
#         "attempts": 0,
#         "wins": 0,
#         "1v1": 0,
#         "1v2": 0,
#         "1v3": 0,
#         "1v4": 0,
#         "1v5": 0,
#     })

#     # --- Build round winner map from survivors ---
#     round_winner = {}
#     for row in demo.player_round_totals.iter_rows(named=True):
#         if row["survived"]:
#             round_winner[row["round_num"]] = row["side"]

#     # --- Group kills by round ---
#     kills_by_round = defaultdict(list)
#     for k in demo.kills.iter_rows(named=True):
#         kills_by_round[k["round_num"]].append(k)

#     # --- Process each round ---
#     for round_num, kills in kills_by_round.items():
#         kills.sort(key=lambda x: x["tick"])

#         alive_ct = set()
#         alive_t = set()

#         # Initialize alive players at round start
#         for p in demo.player_round_totals.iter_rows(named=True):
#             if p["round_num"] != round_num:
#                 continue

#             if p["side"] == "ct":
#                 alive_ct.add(p["steamid"])
#             elif p["side"] == "t":
#                 alive_t.add(p["steamid"])

#         clutch_player = None
#         clutch_side = None
#         enemies_alive = None

#         for k in kills:
#             victim = k["victim_steamid"]
#             side = k["victim_side"]

#             if side == "ct" and victim in alive_ct:
#                 alive_ct.remove(victim)
#             elif side == "t" and victim in alive_t:
#                 alive_t.remove(victim)

#             # Detect clutch moment
#             if len(alive_ct) == 1 and len(alive_t) >= 1:
#                 clutch_player = next(iter(alive_ct))
#                 clutch_side = "ct"
#                 enemies_alive = len(alive_t)
#                 break

#             if len(alive_t) == 1 and len(alive_ct) >= 1:
#                 clutch_player = next(iter(alive_t))
#                 clutch_side = "t"
#                 enemies_alive = len(alive_ct)
#                 break

#         if clutch_player is None:
#             continue

#         stats[clutch_player]["attempts"] += 1

#         # Check if clutch was won
#         if round_winner.get(round_num) == clutch_side:
#             stats[clutch_player]["wins"] += 1
#             if 1 <= enemies_alive <= 5:
#                 stats[clutch_player][f"1v{enemies_alive}"] += 1

#     return stats
