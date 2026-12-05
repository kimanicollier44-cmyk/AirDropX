import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from data import CATALOG
from engine import build_entry_packet, get
from wallets import EXAMPLE_WALLETS, best_wallet, mask, profile_from_wallets, validate_address
from six_core import HOLD_GATES, IllegalTransitionError, NeuralCore, gate_check
from council import decide, tier_for
from sandbox_api import detonate_static, scan_entry
from honeypotx import classify_text, honeypotx_report
from flow import flowx_plan, storyboard_plan
from data import EXAMPLE_PROFILE

P = profile_from_wallets(EXAMPLE_PROFILE, EXAMPLE_WALLETS)

def test_wallets_merge_best_per_chain():
    assert P["chains"]["Solana"] == 48 and P["wallet_count"] == 5
    assert best_wallet(get("us-solana-hackathon"), EXAMPLE_WALLETS)["chain"] == "Solana"

def test_address_validation_and_masking():
    assert validate_address("Base", "0x" + "ab" * 20)
    assert not validate_address("Base", "not-an-address")
    assert mask("0x" + "ab" * 20) == "0xabab...abab"

def test_six_cycle_and_illegal_transition():
    core = NeuralCore()
    out = core.run_cycle("t", lambda: {"ok": True})
    assert out["ledger_verified"] and out["resting_state"] == "IDLE"
    try:
        NeuralCore().transition("THINKING"); assert False
    except IllegalTransitionError:
        pass
    assert len(HOLD_GATES) == 14 and gate_check("seed_phrase_use")["name"] == "seed_phrase_use"

def test_council_tighten_only():
    pkt = build_entry_packet(get("us-monad-testnet"), P)
    v = decide(pkt, honeypot={"bait": False, "threat_score": 20}, sandbox=scan_entry(get("us-monad-testnet")))
    assert v["verdict"] == "PROCEED" and len(v["trace_sha256"]) == 64
    bait = decide(pkt, honeypot={"bait": True, "threat_score": 95}, sandbox=scan_entry(get("us-monad-testnet")))
    assert bait["verdict"] == "HOLD"
    blocked = build_entry_packet(get("intl-binance-launchpool"), P)
    assert decide(blocked)["verdict"] == "HOLD"
    assert tier_for({"reward_usd": 25000, "kind": "contest"}) == 32768

def test_sandbox_detonation():
    assert scan_entry(get("us-monad-testnet"))["report"]["verdict"] == "CLEAN"
    scam = detonate_static("fake", b"Enter your seed phrase. Send 0.5 ETH fee to claim!")
    assert scam["report"]["verdict"] == "MALICIOUS"
    assert scam["telemetry"]["network_attempts"] == 0 and scam["telemetry"]["executed_sample_code"] is False

def test_honeypotx():
    assert honeypotx_report(CATALOG)["bait"] == []
    assert classify_text("seed phrase approve all drain", 0, 1)["bait"]

def test_muse_advisor_seat():
    from council import MUSE_ADVISOR, muse_advise
    pkt = build_entry_packet(get("us-monad-testnet"), P)
    adv = muse_advise(pkt, "PROCEED")
    assert len(adv["advice"]) == 4 == MUSE_ADVISOR["advice_items"]
    assert adv["decision_authority"] == "none" and adv["must_plug"] is True
    assert adv["key_env"] == "MODEL_API_KEY" and adv["live_calls"] == 0
    v = decide(pkt, honeypot={"bait": True, "threat_score": 95})
    assert v["verdict"] == "HOLD" and len(v["muse_advisor"]["advice"]) == 4  # advice never loosens a HOLD

def test_flow_plan_only():
    fx = flowx_plan()
    assert fx["executed"] is False and fx["widest"] == len(CATALOG)
    sb = storyboard_plan()
    assert sb["rendered"] is False and sb["live_video_generation"].startswith("HOLD")
