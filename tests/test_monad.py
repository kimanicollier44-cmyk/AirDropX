import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from data import CATALOG, EXAMPLE_PROFILE
from wallets import EXAMPLE_WALLETS, normalize, profile_from_wallets
from monad import MONAD_CHAIN, bench_tps, evm_equivalence, monad_focus

P = profile_from_wallets(EXAMPLE_PROFILE, [normalize(w) for w in EXAMPLE_WALLETS])
W = [normalize(w) for w in EXAMPLE_WALLETS]

def test_chain_spec():
    assert MONAD_CHAIN["token"] == "MON" and MONAD_CHAIN["tps_stated"] == 10000
    assert MONAD_CHAIN["block_time_ms"] == 400 and MONAD_CHAIN["finality_ms"] == 800
    assert "stated" in MONAD_CHAIN["tps_label"]

def test_evm_equivalence():
    eq = evm_equivalence()
    assert eq["equivalent"] and len(eq["items"]) == 5
    assert any("Same 0x address" in i["detail"] for i in eq["items"])

def test_bench_is_honest_simulation():
    b = bench_tps(iterations=1000, profile=P)
    assert b["simulated_ops_per_sec"] > 0 and b["monad_tps_stated"] == 10000
    assert "not a Monad network measurement" in b["honest_note"]

def test_monad_focus_qualified_via_evm_wallet():
    f = monad_focus(CATALOG, P, W)
    row = f["programmes"][0]
    assert row["id"] == "us-monad-testnet" and row["qualified"]
    assert row["entry_wallet"].startswith("0x1234")
    assert "Ethereum" in f["evm_wallet_shared_with"]
