"""HoneypotX, merged (Darion's honeyroot-x engine shape).

Here it hunts the other direction from a server honeypot: FAKE
AIRDROP BAIT. Scam programmes lure wallets with huge rewards, zero
effort, urgency and drainer language. The classifier scores every
catalog entry (and any candidate Darion pastes in) with class
weights + a burst bonus for stacked red flags; anything scoring
>= 60 is flagged BAIT and the council HOLDs it automatically.
"""
from __future__ import annotations

import re
from collections import Counter

WEIGHTS = {"drainer_language": 90, "seed_or_key_bait": 100,
           "impossible_reward": 60, "urgency_bait": 35, "scanner": 20}

_DRAINER = re.compile(r"(drain|sweep all|transfer all|approve all|unlimited approval)", re.I)
_SEED = re.compile(r"(seed phrase|recovery phrase|private key)", re.I)
_URGENCY = re.compile(r"(claim now or lose|only \d+ spots|expires in \d+ minutes|act fast)", re.I)


def classify_text(text, reward_usd=0, effort=1):
    flags = []
    if _SEED.search(text):
        flags.append("seed_or_key_bait")
    if _DRAINER.search(text):
        flags.append("drainer_language")
    if _URGENCY.search(text):
        flags.append("urgency_bait")
    if reward_usd and effort and reward_usd / max(1, effort) > 20000:
        flags.append("impossible_reward")
    if not flags:
        flags.append("scanner")
    score = sum(WEIGHTS[f] for f in flags)
    if len([f for f in flags if f != "scanner"]) >= 2:
        score += 10  # burst bonus: stacked red flags
    return dict(flags=flags, threat_score=min(100, score),
                bait=min(100, score) >= 60)


def classify_entry(entry):
    text = f"{entry['name']} {entry['token']} {entry['region']}"
    return classify_text(text, entry.get("reward_usd", 0), entry.get("effort", 1))


def honeypotx_report(entries):
    rows = []
    for e in entries:
        c = classify_entry(e)
        rows.append(dict(id=e["id"], name=e["name"], **c))
    return dict(source="HoneypotX (honeyroot-x engine shape, airdrop-bait aim)",
                scanned=len(rows),
                by_flag=dict(Counter(f for r in rows for f in r["flags"])),
                bait=[r["id"] for r in rows if r["bait"]],
                top_threat_score=max((r["threat_score"] for r in rows), default=0),
                entries=rows)
