#!/usr/bin/env python3
"""Airdrop Tracker / Earner / Contest Entry Bot -- national + international.

Core: SIx Neural Core drives every cycle. Layers merged in:
all crypto wallets (best wallet per chain), Gemini Pro Extended
Thinking DECIDER seat, sandbox-api chamber (claim pages detonated
as data only), HoneypotX (fake-airdrop bait hunter), Google Flow
(FlowX pipeline graph + storyboard, plan-only).

Modes:
  catalog    list tracked airdrops / quests / contests (US + global)
  wallets    list all wallets (masked) + merged qualification profile
  qualify    check qualifications for ALL entries across all wallets
  earn       rank by expected value per effort
  check <id> qualifications for one entry
  sandbox <id>  detonate the entry's claim text in the chamber
  honeypot   HoneypotX bait scan over the whole catalog
  decide <id>   Gemini Pro DECIDER verdict on one entry packet
  enter <id>    build the entry packet (READY or BLOCKED)
  submit <id>   SIx cycle: packet -> sandbox -> HoneypotX -> council
                -> seal into the hash-chained ledger (PROCEED only)
  flow       FlowX pipeline subtask graph (plan-only)
  storyboard Google Flow promo storyboard (plan-only, not rendered)
  six        SIx core facts + HOLD gates
  ledger     verify the entry ledger chain
  demo       full run on the example profile + example wallets
  checks     self-checks across every layer
"""
from __future__ import annotations

import json
import os
import sys

from data import CATALOG, EXAMPLE_PROFILE
from engine import Ledger, build_entry_packet, check_qualification, get, rank
from wallets import EXAMPLE_WALLETS, WALLET_CHAINS, best_wallet, load_wallets, profile_from_wallets
from six_core import HOLD_GATES, NeuralCore, SIX_FACTS, gate_check
from council import decide
from sandbox_api import scan_entry
from honeypotx import classify_entry, honeypotx_report
from flow import flowx_plan, storyboard_plan
from analytics import compute_metrics, track_analysis
import features as F
from monad import bench_tps, evm_equivalence, monad_focus, MONAD_CHAIN

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER_PATH = os.path.join(HERE, "entries.jsonl")
WALLETS_PATH = os.path.join(HERE, "wallets.json")


def load_all(argv):
    """Profile merged with ALL wallets (file wallets win over example)."""
    if "--profile" in argv:
        with open(argv[argv.index("--profile") + 1]) as f:
            base = json.load(f)
    else:
        base = EXAMPLE_PROFILE
    from wallets import normalize
    wallets = load_wallets(WALLETS_PATH) or [normalize(w) for w in EXAMPLE_WALLETS]
    return profile_from_wallets(base, wallets), wallets


def pipeline(entry, profile):
    """sandbox -> honeypotx -> council over one packet."""
    packet = build_entry_packet(entry, profile)
    sandbox = scan_entry(entry)
    honey = classify_entry(entry)
    gated = None
    verdict = decide(packet, honeypot=honey, sandbox=sandbox, gated_action=gated)
    return packet, sandbox, honey, verdict


def cmd_submit(entry, profile):
    core = NeuralCore()

    def work():
        packet, sandbox, honey, verdict = pipeline(entry, profile)
        sealed = None
        if verdict["verdict"] == "PROCEED":
            sealed = Ledger(LEDGER_PATH).submit(packet)
        return dict(packet_status=packet["status"],
                    sandbox_verdict=sandbox["report"]["verdict"],
                    honeypot_score=honey["threat_score"], bait=honey["bait"],
                    council_verdict=verdict["verdict"], council_tier=verdict["tier"],
                    council_trace=verdict["trace_sha256"],
                    sealed=bool(sealed and sealed.get("ok")))

    out = core.run_cycle(f"submit:{entry['id']}", work)
    print(json.dumps(out, indent=2))


def cmd_checks():
    ids = [e["id"] for e in CATALOG]
    assert len(ids) == len(set(ids))
    assert {e["scope"] for e in CATALOG} == {"national", "international"}
    profile, wallets = load_all([])
    assert profile["wallet_count"] == len(wallets) == len(EXAMPLE_WALLETS)
    assert profile["chains"]["Solana"] == 48  # best wallet wins
    bw = best_wallet(get("us-solana-hackathon"), wallets)
    assert bw and bw["chain"] == "Solana" and "..." in bw["address_masked"]
    assert all(w["address_valid"] for w in wallets)
    assert set(WALLET_CHAINS) >= {"Solana", "Ethereum", "Bitcoin Taproot", "Base", "Polygon"}
    # SIx core
    core = NeuralCore()
    cyc = core.run_cycle("checks", lambda: {"ok": True})
    assert cyc["ledger_verified"] and cyc["resting_state"] == "IDLE"
    assert len(HOLD_GATES) == 14 and gate_check("wallet_signing") is not None
    # council tighten-only: qualified+clean PROCEEDs, US-excluded HOLDs
    pkt = build_entry_packet(get("us-monad-testnet"), profile)
    v = decide(pkt, honeypot=classify_entry(get("us-monad-testnet")), sandbox=scan_entry(get("us-monad-testnet")))
    assert v["verdict"] == "PROCEED" and v["tier"] in (2048, 8192, 32768)
    # Muse (Meta) advisor: exactly 4 items, authority none, verdict untouched
    adv = v["muse_advisor"]
    assert len(adv["advice"]) == 4 and adv["decision_authority"] == "none"
    assert adv["models"] == ["muse-spark-1.1", "muse-wonder-1.0"] and adv["must_plug"]
    assert "strictest wins" in v["council_rule"]
    blocked = build_entry_packet(get("intl-binance-launchpool"), profile)
    v2 = decide(blocked, honeypot=classify_entry(get("intl-binance-launchpool")), sandbox=scan_entry(get("intl-binance-launchpool")))
    assert v2["verdict"] == "HOLD", "council must never loosen a blocked packet"
    # sandbox: catalog text clean, scam text malicious
    assert scan_entry(get("us-monad-testnet"))["report"]["verdict"] == "CLEAN"
    from sandbox_api import detonate_static
    scam = detonate_static("fake", b"Send 0.5 ETH fee to claim. Enter your seed phrase and private key now!")
    assert scam["report"]["verdict"] == "MALICIOUS" and scam["telemetry"]["network_attempts"] == 0
    # honeypotx: catalog clean, bait text flagged
    rep = honeypotx_report(CATALOG)
    assert rep["bait"] == [] and rep["scanned"] == len(CATALOG)
    from honeypotx import classify_text
    assert classify_text("Claim now or lose it -- enter seed phrase, approve all tokens", 0, 1)["bait"]
    # flow plan-only
    fx = flowx_plan()
    assert fx["executed"] is False and fx["total_subtasks"] == 2 + 6 * len(CATALOG)
    sb = storyboard_plan()
    assert sb["rendered"] is False and sb["total_seconds"] == sum(s["seconds"] for s in sb["shots"])
    # v2: metrics + all 20 features
    m = compute_metrics(CATALOG)
    assert m["programmes"] == len(CATALOG) and m["total_reward_pool_usd"] == 88650
    assert m["by_scope"] == {"national": 6, "international": 18} and m["avg_trust"] > 70
    assert len(F.FEATURES) == 20
    rows = rank(CATALOG, profile)
    assert F.f02_deadline_alerts(CATALOG)["URGENT"] == ["intl-zealy-sprints"]
    assert F.f04_gap_plan(get("intl-scroll-sessions"), profile)["qualified"] in (True, False)
    assert F.f05_task_unlock_plan(CATALOG, profile), "some task must unlock something"
    assert F.f06_wallet_coverage(wallets, CATALOG)[0]["covers"] >= 1
    assert F.f07_risk_score(get("us-monad-testnet")) < 60
    assert len(F.f08_snapshot(CATALOG)["sha256"]) == 64
    assert "VCALENDAR" in F.f10_calendar(rows)
    assert F.f11_budget_plan(rows, 6)["hours_used"] <= 6
    assert F.f12_region_matrix(CATALOG, "US")["eligible_count"] + \
        F.f12_region_matrix(CATALOG, "US")["excluded_count"] == len(CATALOG)
    assert F.f14_dupes(CATALOG) == []
    assert F.f15_diversity(CATALOG)["diversified"]
    assert F.f17_dry_run(CATALOG, profile)["would_proceed"] >= 1
    assert F.f20_bundle(CATALOG, LEDGER_PATH)["ledger_verify"]["ok"]
    # Monad layer: MON, 10K TPS stated, ETH/EVM-equivalent
    assert MONAD_CHAIN["token"] == "MON" and MONAD_CHAIN["tps_stated"] == 10000
    assert evm_equivalence()["equivalent"] and len(evm_equivalence()["items"]) == 5
    bench = bench_tps(iterations=2000, profile=profile)
    assert bench["simulated_ops_per_sec"] > 0 and "not a Monad network" in bench["honest_note"]
    focus = monad_focus(CATALOG, profile, wallets)
    assert focus["programmes"] and focus["programmes"][0]["id"] == "us-monad-testnet"
    assert focus["programmes"][0]["qualified"]
    print(f"CHECKS PASS: {len(CATALOG)} entries | {len(wallets)} wallets merged | "
          f"SIx cycle + 14 gates | Gemini Pro DECIDER tighten-only + Muse advisor (4, authority none) | "
          f"sandbox + HoneypotX live-fire | Flow plan-only | v2 metrics + 20 features")


def main(argv):
    if not argv:
        print(__doc__); return
    mode, rest = argv[0], argv[1:]
    profile, wallets = load_all(rest)
    entry = get(rest[0]) if rest and not rest[0].startswith("--") else None

    if mode == "catalog":
        scope = rest[rest.index("--scope") + 1] if "--scope" in rest else None
        rows = [e for e in CATALOG if not scope or e["scope"] == scope]
        for e in rows:
            print(f"{e['id']:32} {e['scope']:13} {e['kind']:8} {e['chain']:10} ${e['reward_usd']:>6}  {e['days_left']:>3}d  {e['name']}")
        print(f"\n{len(rows)} tracked ({sum(1 for e in CATALOG if e['scope']=='national')} national, "
              f"{sum(1 for e in CATALOG if e['scope']=='international')} international)")
    elif mode == "wallets":
        for w in wallets:
            print(f"{w['label']:14} {w['chain']:24} {w['address_masked']:18} tx={w['tx']:<4} valid={w['address_valid']}")
        print(f"\n{len(wallets)} wallets | merged profile: country={profile['country']} kyc={profile['kyc']} "
              f"| best chains: " + ", ".join(f"{c}={n}" for c, n in sorted(profile['chains'].items()) if n))
    elif mode == "qualify":
        for r in rank(CATALOG, profile):
            bw = best_wallet(r["entry"], wallets)
            print(f"{'QUALIFIED ' if r['qualified'] else 'not yet   '} EV ${r['ev']:>8}  due {r['deadline']}  "
                  f"via {bw['label'] + '/' + bw['chain'] if bw else '-':24} {r['entry']['name']}")
            for reason in r["reasons"]:
                print(f"           - {reason}")
    elif mode == "earn":
        for r in rank(CATALOG, profile):
            print(f"EV ${r['ev']:>8}  {'Q ' if r['qualified'] else '--'} {r['entry']['name']}")
    elif mode == "check" and entry:
        q, reasons, _ = check_qualification(entry, profile)
        print(("QUALIFIED: " if q else "NOT QUALIFIED: ") + entry["name"])
        for r in reasons:
            print(" -", r)
    elif mode == "sandbox" and entry:
        print(json.dumps(scan_entry(entry), indent=2))
    elif mode == "honeypot":
        print(json.dumps(honeypotx_report(CATALOG), indent=2))
    elif mode == "decide" and entry:
        packet, sandbox, honey, verdict = pipeline(entry, profile)
        print(json.dumps(verdict, indent=2))
    elif mode == "enter" and entry:
        print(json.dumps(build_entry_packet(entry, profile), indent=2))
    elif mode == "submit" and entry:
        cmd_submit(entry, profile)
    elif mode == "flow":
        print(json.dumps(flowx_plan(), indent=2))
    elif mode == "storyboard":
        print(json.dumps(storyboard_plan(), indent=2))
    elif mode == "six":
        print(f"SIx CORE -- {SIX_FACTS['project']}, {SIX_FACTS['modules_in_src']} modules "
              f"({', '.join(SIX_FACTS['module_groups'])})")
        print("Neural Core: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING")
        print(f"HOLD gates ({len(HOLD_GATES)}): " + ", ".join(g["name"] for g in HOLD_GATES))
    elif mode == "ledger":
        print(json.dumps(Ledger(LEDGER_PATH).verify(), indent=2))
    elif mode == "features":
        for i, name in enumerate(F.FEATURES, 1):
            print(f"{i:2}. {name}")
    elif mode == "stats":
        print(json.dumps(F.f19_stats(CATALOG, profile, wallets), indent=2, default=str))
    elif mode == "analysis":
        a = track_analysis(CATALOG, rank(CATALOG, profile))
        print("\n".join(a["digest"]))
        print(json.dumps(a["metrics"], indent=2))
    elif mode == "watch":
        for r in F.f01_watchlist(CATALOG, profile):
            print(f"{'QUALIFIED ' if r['qualified'] else 'not yet   '} EV ${r['ev']:>8}  {r['entry']['name']}")
    elif mode == "alerts":
        print(json.dumps(F.f02_deadline_alerts(CATALOG), indent=2))
    elif mode == "gaps" and entry:
        print(json.dumps(F.f04_gap_plan(entry, profile), indent=2))
    elif mode == "unlock":
        print(json.dumps(F.f05_task_unlock_plan(CATALOG, profile), indent=2))
    elif mode == "coverage":
        print(json.dumps(F.f06_wallet_coverage(wallets, CATALOG), indent=2))
    elif mode == "risk" and entry:
        from honeypotx import classify_entry as _ce
        print(json.dumps(dict(entry=entry["id"],
                              risk=F.f07_risk_score(entry, _ce(entry)["threat_score"],
                                                    scan_entry(entry)["report"]["verdict"])), indent=2))
    elif mode == "snapshot":
        print(json.dumps(F.f08_snapshot(CATALOG), indent=2))
    elif mode == "export":
        fmt = rest[rest.index("--fmt") + 1] if "--fmt" in rest else "json"
        print(F.f09_export(rank(CATALOG, profile), fmt))
    elif mode == "calendar":
        print(F.f10_calendar(rank(CATALOG, profile)), end="")
    elif mode == "budget":
        hours = int(rest[rest.index("--hours") + 1]) if "--hours" in rest else 6
        print(json.dumps(F.f11_budget_plan(rank(CATALOG, profile), hours), indent=2))
    elif mode == "region":
        cc = rest[0].upper() if rest else "US"
        print(json.dumps(F.f12_region_matrix(CATALOG, cc), indent=2))
    elif mode == "costs":
        print(json.dumps(F.f13_chain_costs(CATALOG), indent=2))
    elif mode == "dupes":
        print(json.dumps(F.f14_dupes(CATALOG), indent=2))
    elif mode == "history":
        print(json.dumps(F.f16_history(LEDGER_PATH), indent=2))
    elif mode == "dryrun":
        print(json.dumps(F.f17_dry_run(CATALOG, profile), indent=2))
    elif mode == "bundle":
        print(json.dumps(F.f20_bundle(CATALOG, LEDGER_PATH), indent=2, default=str))
    elif mode == "monad":
        print(json.dumps(monad_focus(CATALOG, profile, wallets), indent=2))
        print(json.dumps(evm_equivalence(), indent=2))
    elif mode == "tps":
        n = int(rest[rest.index("--n") + 1]) if "--n" in rest else 20000
        print(json.dumps(bench_tps(iterations=n, profile=profile), indent=2))
    elif mode == "demo":
        for r in rank(CATALOG, profile)[:5]:
            print(f"{'QUALIFIED ' if r['qualified'] else 'not yet   '} EV ${r['ev']:>8}  {r['entry']['name']}")
        print()
        cmd_submit(get("us-monad-testnet"), profile)
        print("\nLEDGER:", json.dumps(Ledger(LEDGER_PATH).verify(), indent=2))
    elif mode == "checks":
        cmd_checks()
    else:
        print(f"unknown or incomplete mode: {mode}\n{__doc__}")


if __name__ == "__main__":
    main(sys.argv[1:])
