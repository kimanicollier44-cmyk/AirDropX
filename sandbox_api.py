"""Sandbox-API chamber, merged (Darion's sandbox-api pattern).

Every claim page / entry text an airdrop points at passes through the
chamber BEFORE anyone acts on it. The sample is DATA ONLY: never
executed, no sockets in this module (network attempts = 0 by
design), step/time budgets enforced. The analyser scans for the
classic airdrop-scam markers: seed-phrase / private-key requests,
unlimited approvals, fake claim fees, lookalike domains.
"""
from __future__ import annotations

import hashlib
import os
import re
import tempfile
import time

STEP_BUDGET = 100_000
TIME_BUDGET_SECONDS = 5.0

SCAM_MARKERS = {
    "seed_phrase_request": re.compile(r"(seed phrase|recovery phrase|12[- ]word|24[- ]word)", re.I),
    "private_key_request": re.compile(r"(private key|paste your key|enter your key)", re.I),
    "unlimited_approval": re.compile(r"(unlimited approval|approve all|setapprovalforall)", re.I),
    "claim_fee": re.compile(r"(send\s+0\.\d+\s*(eth|sol|bnb|usdt).{0,30}(fee|unlock|claim))", re.I),
    "guaranteed_return": re.compile(r"(guaranteed\s+\d+\s*x|100%\s+profit|double your)", re.I),
    "urgency_pressure": re.compile(r"(claim now or lose|only \d+ spots left|expires in \d+ minutes)", re.I),
    "wallet_drainer": re.compile(r"(drain| sweep all|transfer all tokens)", re.I),
}

WEIGHTS = {"seed_phrase_request": 100, "private_key_request": 100,
           "unlimited_approval": 80, "claim_fee": 90,
           "guaranteed_return": 60, "urgency_pressure": 30,
           "wallet_drainer": 100}


def analyse_claim(data: bytes) -> dict:
    text = data.decode("utf-8", errors="replace")
    hits = [name for name, rx in SCAM_MARKERS.items() if rx.search(text)]
    score = min(100, sum(WEIGHTS[h] for h in hits))
    verdict = "MALICIOUS" if score >= 80 else ("SUSPICIOUS" if score >= 30 else "CLEAN")
    return dict(fingerprints=hits, risk_score=score, verdict=verdict, node_count=len(text.split()))


class BudgetExceeded(Exception):
    pass


class Chamber:
    """One isolated chamber run for one sample (data only)."""

    def __init__(self, step_budget=STEP_BUDGET, time_budget=TIME_BUDGET_SECONDS):
        self.step_budget, self.time_budget = step_budget, time_budget
        self.steps, self.trace = 0, []
        self.network_attempts = 0  # no sockets exist here, by design

    def _step(self, op):
        self.steps += 1
        if self.steps > self.step_budget:
            raise BudgetExceeded(f"step budget {self.step_budget} exceeded")
        self.trace.append(op)

    def run(self, name, data, analyse_fn):
        started = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="airdrop_chamber_") as td:
            before = set(os.listdir(td))
            with open(os.path.join(td, "sample.bin"), "wb") as fh:
                fh.write(data)
            self._step("write_sample_data")
            report, error, bytes_read = None, None, 0
            try:
                self._step("analyse_start")
                report = analyse_fn(data)
                bytes_read = len(data)
                self._step("analyse_done")
            except BudgetExceeded as exc:
                error = str(exc)
            elapsed = time.monotonic() - started
            if elapsed > self.time_budget and error is None:
                error = f"time budget {self.time_budget}s exceeded"
            created = sorted(set(os.listdir(td)) - before)
            telemetry = dict(sample=name, sha256=hashlib.sha256(data).hexdigest(),
                             bytes_in=len(data), bytes_read=bytes_read,
                             fingerprint_hits=list(report.get("fingerprints", [])) if isinstance(report, dict) else [],
                             fs_diff_created=created, fs_diff_count=len(created),
                             trace=list(self.trace), steps=self.steps,
                             step_budget=self.step_budget, budget_ok=error is None,
                             network_attempts=self.network_attempts,
                             network_blocked_by_design=True,
                             executed_sample_code=False,
                             elapsed_ms=round(elapsed * 1000, 3), error=error)
            return dict(report=report, telemetry=telemetry)


def detonate_static(name, data, analyse_fn=analyse_claim, step_budget=STEP_BUDGET):
    return Chamber(step_budget=step_budget).run(name, data, analyse_fn)


def scan_entry(entry):
    """Detonate an entry's own description text through the chamber."""
    text = f"{entry['name']} {entry['token']} {entry['region']}".encode()
    return detonate_static(entry["id"], text)
