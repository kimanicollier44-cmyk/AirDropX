"""20 recommended features (v2), all implemented, all offline.

 1 watchlist pins            11 weekly effort-budget planner
 2 deadline alert tiers      12 region eligibility matrix
 3 per-chain portfolio       13 chain cost tiers
 4 qualification gap plan    14 duplicate programme detector
 5 task unlock planner       15 diversity index
 6 wallet coverage report    16 entry history report
 7 per-entry risk score      17 batch dry-run (no sealing)
 8 catalog snapshot hash     18 smart filters
 9 export JSON / CSV         19 one-screen stats dashboard
10 deadline calendar (.ics)  20 backup bundle manifest
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
from collections import Counter, defaultdict
from datetime import date, timedelta

from data import TASK_CATALOG
from engine import check_qualification, rank

WATCHLIST = ["us-monad-testnet", "intl-layerzero-ecosystem",
             "intl-scroll-sessions", "us-solana-hackathon"]


def f01_watchlist(catalog, profile, ids=None):
    rows = {r["entry"]["id"]: r for r in rank(catalog, profile)}
    return [rows[i] for i in (ids or WATCHLIST) if i in rows]


def f02_deadline_alerts(catalog):
    tiers = {"URGENT": [], "SOON": [], "OPEN": []}
    for e in catalog:
        tiers["URGENT" if e["days_left"] <= 7 else
              "SOON" if e["days_left"] <= 14 else "OPEN"].append(e["id"])
    return tiers


def f03_chain_portfolio(rows):
    out = defaultdict(lambda: dict(programmes=0, qualified=0, pool_usd=0, ev_usd=0.0))
    for r in rows:
        c = out[r["entry"]["chain"]]
        c["programmes"] += 1
        c["qualified"] += int(r["qualified"])
        c["pool_usd"] += r["entry"]["reward_usd"]
        c["ev_usd"] = round(c["ev_usd"] + r["ev"], 2)
    return dict(sorted(out.items(), key=lambda kv: -kv[1]["ev_usd"]))


def f04_gap_plan(entry, profile):
    q, reasons, missing = check_qualification(entry, profile)
    actions, hard = [], []
    for t in missing:
        actions.append(dict(action="task", task=t, label=TASK_CATALOG.get(t, t)))
    rules = entry.get("rules", {})
    chains = rules.get("chains", [])
    if chains and rules.get("min_tx", 0):
        best = max((profile.get("chains", {}).get(c, 0) for c in chains), default=0)
        if best < rules["min_tx"]:
            actions.append(dict(action="chain_tx", need=rules["min_tx"] - best,
                                on=chains, label=f"make {rules['min_tx'] - best} more tx on one of {chains}"))
    for r in reasons:
        if r.startswith(("region", "kyc")):
            hard.append(r)
    return dict(entry=entry["id"], qualified=q, actions=actions, hard_blockers=hard,
                closable=not hard and bool(actions) or q)


def f05_task_unlock_plan(catalog, profile):
    unlocks = defaultdict(lambda: dict(entries=[], ev_usd=0.0))
    for r in rank(catalog, profile):
        for t in r["missing"]:
            u = unlocks[t]
            u["entries"].append(r["entry"]["id"])
            u["ev_usd"] = round(u["ev_usd"] + r["ev"], 2)
    return [dict(task=t, label=TASK_CATALOG.get(t, t), unlocks=len(u["entries"]),
                 entries=u["entries"], ev_usd=u["ev_usd"])
            for t, u in sorted(unlocks.items(), key=lambda kv: -kv[1]["ev_usd"])]


def f06_wallet_coverage(wallets, catalog):
    out = []
    for w in wallets:
        fits = [e for e in catalog
                if w["chain"] in (e.get("rules", {}).get("chains", []) or [e["chain"]])
                and w["tx"] >= e.get("rules", {}).get("min_tx", 0)]
        out.append(dict(wallet=w["label"], chain=w["chain"], masked=w["address_masked"],
                        covers=len(fits), entry_ids=[e["id"] for e in fits]))
    return sorted(out, key=lambda r: -r["covers"])


def f07_risk_score(entry, honeypot_score=20, sandbox_verdict="CLEAN"):
    score = honeypot_score
    if sandbox_verdict == "SUSPICIOUS":
        score += 25
    if sandbox_verdict == "MALICIOUS":
        score += 60
    score += max(0, 50 - entry.get("trust", 50)) // 2
    score += 10 if entry["days_left"] <= 7 else 0
    return min(100, score)


def f08_snapshot(catalog):
    canon = json.dumps([{k: e[k] for k in sorted(e) if k != "days_left"}
                        for e in sorted(catalog, key=lambda x: x["id"])],
                       sort_keys=True, default=str)
    return dict(sha256=hashlib.sha256(canon.encode()).hexdigest(),
                programmes=len(catalog))


def f09_export(rows, fmt="json"):
    flat = [dict(id=r["entry"]["id"], name=r["entry"]["name"], scope=r["entry"]["scope"],
                 chain=r["entry"]["chain"], kind=r["entry"]["kind"],
                 reward_usd=r["entry"]["reward_usd"], ev=r["ev"],
                 qualified=r["qualified"], deadline=r["deadline"]) for r in rows]
    if fmt == "csv":
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=list(flat[0].keys()))
        w.writeheader(); w.writerows(flat)
        return buf.getvalue()
    return json.dumps(flat, indent=2)


def f10_calendar(rows):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//AirDropX//EN"]
    for r in rows:
        d = r["deadline"].replace("-", "")
        lines += ["BEGIN:VEVENT", f"UID:{r['entry']['id']}@airdropx",
                  f"DTSTART;VALUE=DATE:{d}",
                  f"SUMMARY:AirDropX deadline: {r['entry']['name']}", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


def f11_budget_plan(rows, hours=6):
    plan, spent = [], 0.0
    for r in sorted((r for r in rows if r["qualified"]), key=lambda r: -r["ev"]):
        cost = r["entry"]["effort"] * 2  # 1 effort point ~ 2 hours
        if spent + cost <= hours:
            plan.append(dict(id=r["entry"]["id"], ev=r["ev"], hours=cost))
            spent += cost
    return dict(hours_budget=hours, hours_used=spent, plan=plan,
                total_ev=round(sum(p["ev"] for p in plan), 2))


def f12_region_matrix(catalog, country):
    ok, no = [], []
    for e in catalog:
        if e.get("countries_in") and country not in e["countries_in"]:
            no.append(e["id"])
        elif country in e.get("countries_not_in", []):
            no.append(e["id"])
        else:
            ok.append(e["id"])
    return dict(country=country, eligible=ok, excluded=no,
                eligible_count=len(ok), excluded_count=len(no))


CHAIN_COSTS = {"Solana": "low", "Base": "low", "Polygon": "low", "TON": "low",
               "BNB Chain": "low", "Ethereum": "high", "Bitcoin Taproot": "medium",
               "Arbitrum": "low", "Linea": "low", "Scroll": "low", "zkSync": "low",
               "Sui": "low", "Aptos": "low", "Cosmos": "low", "Monad": "low",
               "HyperEVM": "medium", "Multi": "varies"}


def f13_chain_costs(catalog):
    return dict((c, CHAIN_COSTS.get(c, "varies"))
                for c in sorted({e["chain"] for e in catalog}))


def f14_dupes(catalog):
    pairs = []
    for i, a in enumerate(catalog):
        for b in catalog[i + 1:]:
            ta = set(a["name"].lower().replace("-", " ").split())
            tb = set(b["name"].lower().replace("-", " ").split())
            sim = len(ta & tb) / max(1, len(ta | tb))
            if sim >= 0.5 or (a["chain"] == b["chain"] and a["token"] == b["token"] and a["kind"] == b["kind"]):
                pairs.append(dict(a=a["id"], b=b["id"], similarity=round(sim, 2)))
    return pairs


def f15_diversity(catalog):
    tokens = Counter(e["token"] for e in catalog)
    top_share = tokens.most_common(1)[0][1] / len(catalog) if catalog else 0
    return dict(unique_tokens=len(tokens), chains=len({e["chain"] for e in catalog}),
                kinds=len({e["kind"] for e in catalog}),
                top_token_share=round(top_share, 3),
                diversified=top_share <= 0.25)


def f16_history(ledger_path):
    if not os.path.exists(ledger_path):
        return dict(sealed=0, entries=[])
    entries = [json.loads(l) for l in open(ledger_path) if l.strip()]
    return dict(sealed=len(entries), entries=entries)


def f17_dry_run(catalog, profile):
    from council import decide
    from engine import build_entry_packet
    from honeypotx import classify_entry
    from sandbox_api import scan_entry
    out = []
    for r in rank(catalog, profile):
        e = r["entry"]
        v = decide(build_entry_packet(e, profile), honeypot=classify_entry(e),
                   sandbox=scan_entry(e))
        out.append(dict(id=e["id"], qualified=r["qualified"], verdict=v["verdict"],
                        sealed=False))
    return dict(dry_run=True, would_proceed=sum(1 for o in out if o["verdict"] == "PROCEED"),
                would_hold=sum(1 for o in out if o["verdict"] == "HOLD"), results=out)


def f18_filter(rows, min_reward=0, max_effort=5, kind=None, scope=None):
    return [r for r in rows if r["entry"]["reward_usd"] >= min_reward
            and r["entry"]["effort"] <= max_effort
            and (not kind or r["entry"]["kind"] == kind)
            and (not scope or r["entry"]["scope"] == scope)]


def f19_stats(catalog, profile, wallets):
    from analytics import track_analysis
    rows = rank(catalog, profile)
    a = track_analysis(catalog, rows)
    return dict(analysis=a, alerts=f02_deadline_alerts(catalog),
                chain_portfolio=f03_chain_portfolio(rows),
                diversity=f15_diversity(catalog),
                snapshot=f08_snapshot(catalog),
                wallets=len(wallets), budget6h=f11_budget_plan(rows, 6))


def f20_bundle(catalog, ledger_path):
    from engine import Ledger
    return dict(manifest="AirDropX backup bundle",
                snapshot=f08_snapshot(catalog),
                ledger_verify=Ledger(ledger_path).verify(),
                history=f16_history(ledger_path),
                exported_at=date.today().isoformat(),
                note="wallets.json is NEVER in the bundle -- it stays local.")


FEATURES = [
    "watchlist pins", "deadline alert tiers", "per-chain portfolio",
    "qualification gap plan", "task unlock planner", "wallet coverage report",
    "per-entry risk score", "catalog snapshot hash", "export JSON/CSV",
    "deadline calendar (.ics)", "weekly effort-budget planner",
    "region eligibility matrix", "chain cost tiers", "duplicate detector",
    "diversity index", "entry history report", "batch dry-run",
    "smart filters", "one-screen stats dashboard", "backup bundle manifest",
]
