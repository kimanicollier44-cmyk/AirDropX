"""Qualification checker, earner ranking and entry submission ledger.

Submission is honest by design: this bot performs ZERO live network
calls (live_calls = 0). 'submit' validates qualifications, builds the
complete entry packet (every field + task proof the programme asks
for) and seals it into a sha256 hash-chained ledger. The packet is
what gets pasted / sent on the official page -- no fake 'submitted
to X' claims, ever.
"""
from __future__ import annotations

import hashlib
import json
import os
from datetime import date, timedelta

from data import CATALOG, TASK_CATALOG

LIVE_CALLS = 0


def get(entry_id):
    for e in CATALOG:
        if e["id"] == entry_id:
            return e
    return None


def check_qualification(entry, profile):
    """Return (qualified: bool, reasons: list[str], missing_tasks: list[str])."""
    reasons, missing = [], []
    country = profile.get("country", "")
    if entry.get("countries_in") and country not in entry["countries_in"]:
        reasons.append(f"region: needs country in {entry['countries_in']}, profile is {country or 'unset'}")
    if country and country in entry.get("countries_not_in", []):
        reasons.append(f"region: {country} is excluded from this programme")
    if entry.get("kyc") and not profile.get("kyc"):
        reasons.append("kyc: programme requires KYC, profile has none")
    rules = entry.get("rules", {})
    chains = rules.get("chains", [])
    tx = profile.get("chains", {})
    if chains:
        best = max((tx.get(c, 0) for c in chains), default=0)
        if best == 0 and rules.get("min_tx", 0) > 0:
            reasons.append(f"chain: no activity on any of {chains}")
        elif best < rules.get("min_tx", 0):
            reasons.append(f"chain: needs {rules['min_tx']}+ tx on one of {chains}, best is {best}")
    done = set(profile.get("tasks_done", []))
    for t in rules.get("tasks", []):
        if t not in done:
            missing.append(t)
    if missing:
        reasons.append("tasks missing: " + ", ".join(missing))
    return (not reasons), reasons, missing


def expected_value(entry, profile):
    """Crude EV: reward weighted by qualification and deadline pressure, per effort."""
    qualified, _, _ = check_qualification(entry, profile)
    base = entry["reward_usd"] * (1.0 if qualified else 0.35)
    urgency = 1.0 + max(0.0, (30 - entry["days_left"])) / 60.0
    return round(base * urgency / max(1, entry["effort"]), 2)


def rank(catalog, profile, scope=None, kind=None):
    rows = []
    for e in catalog:
        if scope and e["scope"] != scope:
            continue
        if kind and e["kind"] != kind:
            continue
        q, reasons, missing = check_qualification(e, profile)
        rows.append(dict(entry=e, qualified=q, reasons=reasons, missing=missing,
                         ev=expected_value(e, profile),
                         deadline=(date.today() + timedelta(days=e["days_left"])).isoformat()))
    return sorted(rows, key=lambda r: (-r["qualified"], -r["ev"]))


def build_entry_packet(entry, profile):
    q, reasons, missing = check_qualification(entry, profile)
    packet = dict(
        entry_id=entry["id"], name=entry["name"], scope=entry["scope"],
        region=entry["region"], chain=entry["chain"], kind=entry["kind"],
        token=entry["token"], reward_usd=entry["reward_usd"],
        deadline=(date.today() + timedelta(days=entry["days_left"])).isoformat(),
        applicant=profile.get("name", "unnamed"), country=profile.get("country", ""),
        qualified=q, blockers=reasons,
        task_plan=[dict(task=t, label=TASK_CATALOG.get(t, t),
                        done=t in set(profile.get("tasks_done", [])))
                   for t in entry.get("rules", {}).get("tasks", [])],
        status="READY_TO_SUBMIT" if q else "BLOCKED_NOT_QUALIFIED",
        live_calls=LIVE_CALLS,
        note="Packet sealed locally. Submit it on the official programme page; "
             "this bot made no live submission and no network call.",
    )
    packet["packet_sha256"] = hashlib.sha256(
        json.dumps(packet, sort_keys=True).encode()).hexdigest()
    return packet


class Ledger:
    """Append-only sha256 hash-chained entry ledger (ProofClaim-style)."""

    def __init__(self, path):
        self.path = path

    def _last_hash(self):
        if not os.path.exists(self.path):
            return "GENESIS"
        last = "GENESIS"
        with open(self.path) as f:
            for line in f:
                if line.strip():
                    last = json.loads(line)["record_sha256"]
        return last

    def submit(self, packet):
        if not packet["qualified"]:
            return dict(ok=False, error="not qualified", blockers=packet["blockers"])
        rec = dict(seq=self.count() + 1, entry_id=packet["entry_id"],
                   packet_sha256=packet["packet_sha256"], prev=self._last_hash(),
                   status="ENTERED_PACKET_SEALED")
        rec["record_sha256"] = hashlib.sha256(
            json.dumps(rec, sort_keys=True).encode()).hexdigest()
        with open(self.path, "a") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
        return dict(ok=True, record=rec)

    def count(self):
        if not os.path.exists(self.path):
            return 0
        with open(self.path) as f:
            return sum(1 for line in f if line.strip())

    def verify(self):
        prev, n = "GENESIS", 0
        if not os.path.exists(self.path):
            return dict(ok=True, records=0)
        with open(self.path) as f:
            for line in f:
                if not line.strip():
                    continue
                rec = json.loads(line)
                body = dict(rec)
                h = body.pop("record_sha256")
                if rec["prev"] != prev or hashlib.sha256(
                        json.dumps(body, sort_keys=True).encode()).hexdigest() != h:
                    return dict(ok=False, records=n, broken_at=rec.get("seq"))
                prev, n = h, n + 1
        return dict(ok=True, records=n)
