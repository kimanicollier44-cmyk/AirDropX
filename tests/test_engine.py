import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from data import CATALOG, EXAMPLE_PROFILE
from engine import Ledger, build_entry_packet, check_qualification, get, rank

def test_catalog_shape():
    assert len(CATALOG) >= 20
    assert len({e["id"] for e in CATALOG}) == len(CATALOG)
    assert {e["scope"] for e in CATALOG} == {"national", "international"}

def test_us_profile_qualifies_us_entry():
    q, reasons, _ = check_qualification(get("us-monad-testnet"), EXAMPLE_PROFILE)
    assert q, reasons

def test_us_profile_excluded_from_non_us():
    q, reasons, _ = check_qualification(get("intl-binance-launchpool"), EXAMPLE_PROFILE)
    assert not q and any("excluded" in r for r in reasons)

def test_kyc_gate():
    p = dict(EXAMPLE_PROFILE, kyc=False)
    q, reasons, _ = check_qualification(get("us-coinbase-quests"), p)
    assert not q and any("kyc" in r for r in reasons)

def test_missing_tasks_block():
    p = dict(EXAMPLE_PROFILE, tasks_done=[])
    q, _, missing = check_qualification(get("us-monad-testnet"), p)
    assert not q and "bridge_testnet" in missing

def test_packet_statuses():
    assert build_entry_packet(get("us-base-onchain-summer"), EXAMPLE_PROFILE)["status"] == "READY_TO_SUBMIT"
    assert build_entry_packet(get("intl-bybit-trading-contest"), EXAMPLE_PROFILE)["status"] == "BLOCKED_NOT_QUALIFIED"

def test_ledger_chain(tmp_path):
    led = Ledger(str(tmp_path / "e.jsonl"))
    pkt = build_entry_packet(get("us-monad-testnet"), EXAMPLE_PROFILE)
    assert led.submit(pkt)["ok"]
    assert led.submit(build_entry_packet(get("intl-bybit-trading-contest"), EXAMPLE_PROFILE))["ok"] is False
    assert led.verify() == {"ok": True, "records": 1}

def test_rank_qualified_first():
    rows = rank(CATALOG, EXAMPLE_PROFILE)
    assert rows[0]["qualified"]
