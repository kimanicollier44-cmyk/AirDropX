"""Track analysis + metrics (v2).

Pure aggregation over the catalog and a qualification run: reward
pools by scope / kind / chain, deadline pressure, trust and
participant metrics, concentration, and a written analysis digest.
No estimates are invented at runtime -- everything derives from
data.py (CATALOG + TRACK_METRICS).
"""
from __future__ import annotations

from collections import Counter, defaultdict


def _bucket(days):
    return "urgent<=7" if days <= 7 else ("soon<=14" if days <= 14 else
           ("month<=30" if days <= 30 else "later>30"))


def compute_metrics(catalog):
    by_scope, by_kind, by_chain = defaultdict(int), defaultdict(int), defaultdict(int)
    pool_scope, pool_kind = defaultdict(int), defaultdict(int)
    for e in catalog:
        by_scope[e["scope"]] += 1
        by_kind[e["kind"]] += 1
        by_chain[e["chain"]] += 1
        pool_scope[e["scope"]] += e["reward_usd"]
        pool_kind[e["kind"]] += e["reward_usd"]
    rewards = sorted(e["reward_usd"] for e in catalog)
    n = len(catalog)
    return dict(
        programmes=n,
        total_reward_pool_usd=sum(rewards),
        median_reward_usd=rewards[n // 2] if n else 0,
        avg_effort=round(sum(e["effort"] for e in catalog) / n, 2) if n else 0,
        by_scope=dict(by_scope), by_kind=dict(by_kind), by_chain=dict(by_chain),
        pool_by_scope=dict(pool_scope), pool_by_kind=dict(pool_kind),
        deadline_buckets=dict(Counter(_bucket(e["days_left"]) for e in catalog)),
        total_participants=sum(e.get("participants", 0) for e in catalog),
        avg_trust=round(sum(e.get("trust", 0) for e in catalog) / n, 1) if n else 0,
        high_trust=sum(1 for e in catalog if e.get("trust", 0) >= 85),
        most_hunted=max(catalog, key=lambda e: e.get("participants", 0))["id"] if n else None,
        chains_covered=len(by_chain), kinds_covered=len(by_kind),
    )


def qualification_metrics(rows):
    q = [r for r in rows if r["qualified"]]
    blockers = Counter()
    for r in rows:
        for reason in r["reasons"]:
            blockers[reason.split(":")[0]] += 1
    return dict(qualified=len(q), not_qualified=len(rows) - len(q),
                qualification_rate=round(len(q) / len(rows), 3) if rows else 0,
                qualified_ev_usd=round(sum(r["ev"] for r in q), 2),
                top_blocker_kinds=dict(blockers))


def track_analysis(catalog, rows):
    """Written digest lines, all derived from the metrics above."""
    m = compute_metrics(catalog)
    qm = qualification_metrics(rows)
    top_chain = max(m["by_chain"], key=m["by_chain"].get)
    top_kind = max(m["pool_by_kind"], key=m["pool_by_kind"].get)
    lines = [
        f"Pool: ${m['total_reward_pool_usd']:,} across {m['programmes']} programmes "
        f"({m['by_scope'].get('national', 0)} national / {m['by_scope'].get('international', 0)} international).",
        f"Biggest pool by kind: {top_kind} (${m['pool_by_kind'][top_kind]:,}); "
        f"most programmes on chain: {top_chain} ({m['by_chain'][top_chain]}).",
        f"Deadline pressure: {m['deadline_buckets']} -- urgent first, EV decays as windows close.",
        f"Competition: {m['total_participants']:,} tracked participants; most hunted = {m['most_hunted']}.",
        f"Trust: average {m['avg_trust']}/100; {m['high_trust']} programmes at 85+.",
        f"Your position: {qm['qualified']}/{len(rows)} qualified "
        f"({qm['qualification_rate']:.0%}), qualified EV ${qm['qualified_ev_usd']:,.2f}; "
        f"top blocker kinds: {qm['top_blocker_kinds'] or 'none'}.",
    ]
    return dict(metrics=m, qualification=qm, digest=lines)
