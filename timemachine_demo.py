"""Land Record Time Machine - minimal replay demo on SYNTHETIC data.

Each parcel's history is an append-only list of dated events.
The state on any date = replay of events with effective_date <= that date.
Dag renumbering (resurvey) is a lineage edge old_dag -> [new_dags].
"""
import hashlib, json
from datetime import date

# ---- synthetic events for one village (all names/orders invented) ----
EVENTS = [
    # id, effective, entered, type, dag(s), payload, source, grade
    dict(id="E1", eff=date(1996, 3, 12), ent=date(1996, 3, 12), type="SETTLEMENT",
         dag="45", holders=["Ram Bora"], area_bigha=6.0, order="SO/112/1996",
         source="Chitha vol.3 p.41 (scan)", grade="AMBER"),
    dict(id="E2", eff=date(2004, 8, 2), ent=date(2009, 1, 20), type="MUTATION_INHERITANCE",
         dag="45", holders=["Mina Bora", "Jiten Bora"], area_bigha=6.0, order="MUT/88/2004",
         source="Mutation order scan", grade="AMBER"),
    dict(id="E3", eff=date(2011, 5, 17), ent=date(2011, 5, 17), type="PARTITION",
         dag="45", holders=None, area_bigha=None, order="PART/21/2011",
         source="Partition order (no scan found)", grade="RED",
         note="Partition order referenced in register but source missing"),
    dict(id="E4", eff=date(2015, 11, 1), ent=date(2016, 2, 3), type="RESURVEY",
         dag="45", new_dags={"112": dict(holders=["Mina Bora"], area_bigha=3.1),
                             "113": dict(holders=["Jiten Bora"], area_bigha=2.8)},
         order="RS/2015/V12", source="Resurvey map v2 overlay", grade="AMBER",
         note="Areas sum to 5.9 vs 6.0 bigha (tolerance flag)"),
    dict(id="E5", eff=date(2021, 10, 7), ent=date(2021, 10, 7), type="SALE_MUTATION",
         dag="113", holders=["Anil Das"], area_bigha=2.8, order="MUT/301/2021",
         source="Dharitree digital entry", grade="GREEN"),
]

# tamper-evident chain: each event hash includes previous hash
prev = "0" * 16
for e in EVENTS:
    body = json.dumps({k: str(v) for k, v in e.items()}, sort_keys=True)
    e["hash"] = hashlib.sha256((prev + body).encode()).hexdigest()[:16]
    prev = e["hash"]

RANK = {"GREEN": 0, "AMBER": 1, "RED": 2}


def lineage(dag):
    """All ancestor/descendant dags linked to `dag` via resurvey edges."""
    linked = {dag}
    changed = True
    while changed:
        changed = False
        for e in EVENTS:
            if e["type"] == "RESURVEY":
                fam = {e["dag"], *e["new_dags"]}
                if fam & linked and not fam <= linked:
                    linked |= fam
                    changed = True
    return linked


def state_on(dag, on):
    """Replay events up to date `on` for the lineage of `dag`."""
    state, chain, worst = {}, [], "GREEN"
    for e in sorted(EVENTS, key=lambda x: x["eff"]):
        if e["eff"] > on or e["dag"] not in lineage(dag):
            continue
        chain.append(e)
        worst = max(worst, e["grade"], key=RANK.get)
        if e["type"] == "RESURVEY":
            old = state.pop(e["dag"], {})
            for nd, v in e["new_dags"].items():
                state[nd] = dict(v)
        elif e["holders"] is not None:
            state[e["dag"]] = dict(holders=e["holders"], area_bigha=e["area_bigha"])
    return state, chain, worst


if __name__ == "__main__":
    for q in [("113", date(2008, 1, 1)), ("113", date(2026, 1, 1))]:
        s, c, g = state_on(*q)
        print(f"\nQuery dag {q[0]} as on {q[1]} -> grade {g}")
        for d, v in s.items():
            print("  dag", d, v)
        for e in c:
            print("  ", e["eff"], e["type"], e["order"], e["grade"], e["hash"], e.get("note", ""))
