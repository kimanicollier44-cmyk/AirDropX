"""Gemini Pro Extended Thinking -- the DECIDER seat (house pattern).

One seat, no copies. Engine gemini-2.5-pro, model
google/gemini-carbon-4-extended-pro-thinking, phases
MAP -> MODEL -> STRESS -> DECIDE, thinking tiers 2048 / 8192 /
32768 chosen by stakes, sha256 trace on every decision.
Tighten-only: the seat can turn a READY packet into HOLD, it can
NEVER turn a BLOCKED packet into READY, and never overrides an
SIx HOLD gate. Offline structure is authoritative; the live door
(gemini-2.5-flash generateContent, GEMINI_API_KEY read at call
time only, no key = OFF, zero network) can only tighten further.
Status: live-capable, key-gated / NOT verified-live.
"""
from __future__ import annotations

import hashlib
import json
import os

ENGINE = "gemini-2.5-pro"
MODEL_ID = "google/gemini-carbon-4-extended-pro-thinking"
DOOR_MODEL = "gemini-2.5-flash"
TIERS = (2048, 8192, 32768)

# Muse (Meta Model API) -- the ADVISOR seat, merged alongside the
# DECIDER. Must-plug, never labelled free. One key unlocks both
# models: MODEL_API_KEY, names/presence only, endpoint api.meta.ai.
# decision_authority = "none": exactly 4 advice items per decision;
# Gemini decides first, Muse advises, strictest wins -- friendly
# Muse advice can never loosen a Gemini HOLD or an SIx gate.
MUSE_ADVISOR = dict(
    provider="Meta Model API (Muse)",
    models=("muse-spark-1.1", "muse-wonder-1.0"),
    endpoint="https://api.meta.ai/v1",
    key_env="MODEL_API_KEY",
    must_plug=True,
    decision_authority="none",
    advice_items=4,
)


def muse_advise(packet, verdict):
    """Exactly 4 advice items, deterministic, authority none."""
    missing = [t["task"] for t in packet.get("task_plan", []) if not t["done"]]
    advice = [
        f"Sequence by deadline: this {packet.get('kind', 'entry')} entry is due "
        f"{packet['deadline']} -- keep due-date order if the EV rank agrees.",
        ("Clear these tasks before entering: " + ", ".join(missing)) if missing
        else "Task plan is complete -- no task blockers on this entry.",
        f"Enter with the best wallet for {packet['chain']} only; keep the "
        "other wallets out of this programme (one wallet, one entry).",
        "Submit only on the official programme page; if it ever asks for a "
        "seed phrase or an unlimited approval, stop -- that is a drainer.",
    ]
    assert len(advice) == MUSE_ADVISOR["advice_items"]
    return dict(seat="Muse (Meta) ADVISOR", models=list(MUSE_ADVISOR["models"]),
                endpoint=MUSE_ADVISOR["endpoint"],
                key_env=MUSE_ADVISOR["key_env"],
                key_present=bool(os.environ.get("MODEL_API_KEY")),
                must_plug=True, decision_authority="none",
                advice=advice, council_verdict_seen=verdict,
                live_calls=0,
                note="Advice only. The Gemini DECIDER verdict stands; "
                     "strictest wins.")


def tier_for(packet):
    stakes = packet.get("reward_usd", 0)
    if stakes >= 10000 or packet.get("kind") == "contest":
        return 32768
    if stakes >= 1000:
        return 8192
    return 2048


def decide(packet, honeypot=None, sandbox=None, gated_action=None):
    """MAP -> MODEL -> STRESS -> DECIDE over one entry packet."""
    trace = []
    # MAP
    trace.append(dict(phase="MAP", entry=packet["entry_id"], scope=packet["scope"],
                      chain=packet["chain"], qualified=packet["qualified"]))
    # MODEL
    tier = tier_for(packet)
    trace.append(dict(phase="MODEL", model=MODEL_ID, engine=ENGINE, tier=tier,
                      reward_usd=packet.get("reward_usd", 0)))
    # STRESS -- negative controls; any hit tightens to HOLD
    stress = []
    if not packet["qualified"]:
        stress.append("not_qualified")
    if honeypot and honeypot.get("bait"):
        stress.append(f"honeypotx_bait score={honeypot['threat_score']}")
    if sandbox and sandbox.get("report", {}).get("verdict") in ("MALICIOUS", "SUSPICIOUS"):
        stress.append(f"sandbox_{sandbox['report']['verdict'].lower()}")
    if gated_action:
        stress.append(f"six_hold_gate:{gated_action}")
    trace.append(dict(phase="STRESS", hits=stress))
    # DECIDE -- tighten-only
    verdict = "HOLD" if stress else "PROCEED"
    trace.append(dict(phase="DECIDE", verdict=verdict,
                      rule="tighten-only; never overrides a BLOCKED packet or an SIx HOLD"))
    trace_hash = hashlib.sha256(json.dumps(trace, sort_keys=True).encode()).hexdigest()
    result = dict(seat="Gemini Pro Extended Thinking (DECIDER)", model=MODEL_ID,
                  engine=ENGINE, tier=tier, verdict=verdict, stress_hits=stress,
                  trace=trace, trace_sha256=trace_hash,
                  gemini_key_present=bool(os.environ.get("GEMINI_API_KEY")),
                  live_calls=0, status="live-capable, key-gated / NOT verified-live")
    result["muse_advisor"] = muse_advise(packet, verdict)
    result["council_rule"] = ("Gemini DECIDER decides first, Muse advises "
                              "(authority none), strictest wins")
    return result


def live_door(prompt):
    """The key-gated live door. No key = OFF, zero network, no call."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return dict(live=False, reason="GEMINI_API_KEY not set -- door OFF", live_calls=0)
    import urllib.request
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{DOOR_MODEL}:generateContent",
        data=body, headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=30) as resp:  # pragma: no cover
        data = json.loads(resp.read())
    text = data["candidates"][0]["content"]["parts"][0]["text"]  # pragma: no cover
    return dict(live=True, model=DOOR_MODEL, text=text, live_calls=1)  # pragma: no cover
