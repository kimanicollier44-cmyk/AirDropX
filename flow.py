"""Google Flow, merged (FlowX subtask graph + Flow storyboard).

Two plan-only halves, same as Darion's FlowForge pattern:
- FlowX: the entry pipeline as a subtask graph (catalog -> wallets
  -> qualify -> sandbox -> honeypotx -> council -> packet -> ledger),
  levels + budget computed from the real catalog, executed=False.
- Storyboard: a promo-video shot plan for the bot, plan-only,
  rendered=False; live_video_generation is an SIx HOLD gate.
"""
from __future__ import annotations

from data import CATALOG

PIPELINE = ["catalog", "wallets", "qualify", "sandbox", "honeypotx",
            "council", "packet", "ledger"]


def flowx_plan():
    n = len(CATALOG)
    levels = [1, n, n, n, n, n, n, 1]
    subtasks = [dict(stage=s, agents=(n if s not in ("catalog", "ledger") else 1),
                     action=dict(
                         catalog="load every tracked programme",
                         wallets="merge all wallets, best per chain",
                         qualify="check qualifications per programme",
                         sandbox="detonate claim text in the chamber (data only)",
                         honeypotx="score every programme for bait flags",
                         council="Gemini Pro DECIDER: MAP-MODEL-STRESS-DECIDE",
                         packet="build the entry packet",
                         ledger="seal qualified packets, hash-chained")[s])
                for s in PIPELINE]
    return dict(source="Google Flow / FlowX (plan-only)", levels=levels,
                widest=max(levels), subtasks=subtasks,
                total_subtasks=sum(levels), budget_tokens=32768,
                executed=False, live_calls=0)


def storyboard_plan():
    shots = [
        dict(shot=1, seconds=8, scene="Globe split: US flag side / world side -- 'national + international'"),
        dict(shot=2, seconds=10, scene="Catalog wall: 24 programmes snap into a ranked grid"),
        dict(shot=3, seconds=10, scene="Wallets merge: every chain icon flows into one profile"),
        dict(shot=4, seconds=12, scene="Qualification gates flip green one by one: region, KYC, chain, tasks"),
        dict(shot=5, seconds=10, scene="Sandbox chamber detonates a fake claim page -- red flags burst out"),
        dict(shot=6, seconds=10, scene="HoneypotX net catches a bait airdrop"),
        dict(shot=7, seconds=12, scene="Gemini Pro seat: MAP MODEL STRESS DECIDE -- stamp: PROCEED"),
        dict(shot=8, seconds=8, scene="Packet seals into the hash-chained ledger. End card."),
    ]
    return dict(source="Google Flow storyboard (plan-only)", shots=shots,
                total_seconds=sum(s["seconds"] for s in shots),
                rendered=False, live_video_generation="HOLD (SIx gate)",
                live_calls=0)
