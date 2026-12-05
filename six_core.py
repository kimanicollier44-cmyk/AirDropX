"""SIx core, merged as this bot's core layer.

Grounded in Darion's real SIx project (kimanicollier44-cmyk/SIx):
the Neural Core 5-state machine and its legal-transition map, the
hash-chained audit ledger pattern, and the 14-gate HOLD layer
(gate count grounded in SIx; names modelled for this bot).
Every bot cycle runs through the core: LISTENING (intake) ->
THINKING (qualify + council) -> RESPONDING (packet out) ->
LEARNING (receipt into the audit ledger) -> IDLE.
"""
from __future__ import annotations

import hashlib
import json

SIX_FACTS = dict(project="SIx (kimanicollier44-cmyk/SIx)", modules_in_src=45,
                 module_groups=("router", "classifier", "audit", "fleet", "neural core"))

SIX_TRANSITIONS = {
    "IDLE": frozenset({"LISTENING"}),
    "LISTENING": frozenset({"THINKING", "IDLE"}),
    "THINKING": frozenset({"RESPONDING", "IDLE"}),
    "RESPONDING": frozenset({"LEARNING", "IDLE"}),
    "LEARNING": frozenset({"LISTENING", "IDLE"}),
}


class IllegalTransitionError(ValueError):
    pass


def _ledger_hash(prev_hash, data):
    payload = f"{prev_hash}:{json.dumps(data, sort_keys=True, default=str)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLedger:
    GENESIS_DATA = "AirDropX SIx Core Genesis"

    def __init__(self):
        h = _ledger_hash("0" * 64, self.GENESIS_DATA)
        self.chain = [{"index": 0, "prev_hash": "0" * 64,
                       "data": self.GENESIS_DATA, "hash": h}]

    def append_entry(self, data):
        prev = self.chain[-1]
        entry = {"index": len(self.chain), "prev_hash": prev["hash"],
                 "data": data, "hash": _ledger_hash(prev["hash"], data)}
        self.chain.append(entry)
        return entry

    def verify(self):
        prev_hash = "0" * 64
        for i, e in enumerate(self.chain):
            if e.get("index") != i or e.get("prev_hash") != prev_hash:
                return False
            if e.get("hash") != _ledger_hash(prev_hash, e.get("data")):
                return False
            prev_hash = e["hash"]
        return bool(self.chain)


class NeuralCore:
    """SIx Neural Core pattern driving the airdrop bot."""

    def __init__(self, initial="IDLE"):
        self._state = str(initial).upper()
        if self._state not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {initial}")
        self._tick = 0
        self._history = [(0, None, self._state)]
        self.ledger = AuditLedger()

    @property
    def state(self):
        return self._state

    @property
    def history(self):
        return tuple(self._history)

    def transition(self, target):
        target = str(target).upper()
        if target not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {target}")
        if target not in SIX_TRANSITIONS[self._state]:
            legal = ", ".join(sorted(SIX_TRANSITIONS[self._state]))
            raise IllegalTransitionError(
                f"illegal SIx core transition {self._state} -> {target}; legal: {legal}")
        self._tick += 1
        self._history.append((self._tick, self._state, target))
        self._state = target
        return self._state

    def run_cycle(self, label, work_fn):
        """Full cycle: intake -> think (work_fn) -> respond -> learn (ledger)."""
        self.transition("LISTENING")
        self.transition("THINKING")
        result = work_fn()
        self.transition("RESPONDING")
        self.transition("LEARNING")
        entry = self.ledger.append_entry(
            dict(kind="cycle_receipt", label=label,
                 result_sha256=hashlib.sha256(
                     json.dumps(result, sort_keys=True, default=str).encode()).hexdigest()))
        self.transition("IDLE")
        return dict(result=result, ledger_entry=entry,
                    ledger_verified=self.ledger.verify(), resting_state=self._state)


# SIx's 14 HOLD gates as this bot's gate layer (names modelled).
HOLD_GATES = tuple(
    dict(name=n, effect="blocks the named action; tighten-only, never loosened",
         origin="SIx gate layer (names modelled)")
    for n in (
        "live_network_call", "live_chain_transaction", "wallet_signing",
        "seed_phrase_use", "secret_exfiltration", "autonomous_entry",
        "financial_transaction", "real_world_decision", "policy_decision",
        "irreversible_deletion", "kyc_document_upload", "unlimited_token_approval",
        "sybil_multi_account_entry", "guaranteed_return_claim",
    )
)


def gate_check(action):
    for g in HOLD_GATES:
        if g["name"] == str(action).strip().lower():
            return g
    return None
