"""Monad layer, merged: MON · 10,000 TPS (stated) · ETH/EVM-equivalent.

Monad is an EVM-equivalent Layer-1: same addresses, same bytecode,
same tooling as Ethereum -- built for throughput. Published specs
(per Monad's own docs): 10,000 TPS target, ~400 ms block time,
~800 ms finality, parallel execution + MonadBFT consensus, native
token MON.

What this module does with that, honestly:
- MONAD_CHAIN: the chain spec as tracked data (stated, not measured).
- evm_equivalence(): why Darion's existing EVM wallets (same 0x
  address on Ethereum/Base) work on Monad unchanged.
- bench_tps(): a LOCAL simulation -- it runs this bot's own
  qualification check as the workload for a fixed iteration count
  and reports the measured ops/sec of the simulation. It is NOT a
  measurement of the Monad network and never claims to be.
- monad_focus(): the Monad slice of the catalog + the EVM wallet
  that enters it.
"""
from __future__ import annotations

import time

from data import CATALOG
from engine import check_qualification

MONAD_CHAIN = dict(
    name="Monad", token="MON", type="Layer-1, EVM-equivalent",
    tps_stated=10000, tps_label="per Monad's published specs (stated, not measured here)",
    block_time_ms=400, finality_ms=800,
    consensus="MonadBFT", execution="parallel (optimistic) + asynchronous",
    gas_token="MON", address_format="0x (identical to Ethereum)",
    sources=["docs.monad.xyz", "monad.xyz"],
)

EVM_EQUIVALENCE = [
    dict(item="Addresses", detail="Same 0x address on Ethereum, Base and Monad -- one wallet, every EVM chain"),
    dict(item="Bytecode", detail="EVM-equivalent: contracts deploy unchanged (Solidity/Vyper, same tooling)"),
    dict(item="Wallets", detail="Phantom / MetaMask-class EVM wallets connect by adding the Monad network"),
    dict(item="Bridges", detail="ETH and ERC-20s bridge in; bridged ETH is used for swaps/quests, gas is paid in MON"),
    dict(item="Throughput headroom", detail="10,000 TPS stated vs Ethereum ~15-30 TPS L1: quest/testnet traffic does not fight for block space"),
]


def evm_equivalence():
    return dict(chain="Monad", token="MON", equivalent=True, items=EVM_EQUIVALENCE,
                note="EVM-equivalence is why the all-wallets merge already covers Monad: "
                     "the phantom-evm wallet IS the Monad wallet.")


def bench_tps(iterations=20000, profile=None):
    """Local simulation benchmark. Workload = one qualification check.

    Reports the simulation's own measured throughput. The 10,000 TPS
    figure is Monad's stated network spec, shown beside it, never
    conflated with this local number.
    """
    from data import EXAMPLE_PROFILE
    profile = profile or EXAMPLE_PROFILE
    entry = next(e for e in CATALOG if e["chain"] == "Monad")
    start = time.perf_counter()
    for _ in range(iterations):
        check_qualification(entry, profile)
    elapsed = time.perf_counter() - start
    ops = round(iterations / elapsed) if elapsed > 0 else 0
    return dict(workload="check_qualification(us-monad-testnet) x N (local simulation)",
                iterations=iterations, elapsed_s=round(elapsed, 3),
                simulated_ops_per_sec=ops,
                monad_tps_stated=MONAD_CHAIN["tps_stated"],
                honest_note="simulated_ops_per_sec measures THIS bot on THIS machine. "
                            "It is not a Monad network measurement.")


def monad_focus(catalog, profile, wallets):
    from wallets import best_wallet
    entries = [e for e in catalog if e["chain"] == "Monad" or
               "Monad" in e.get("rules", {}).get("chains", [])]
    rows = []
    for e in entries:
        q, reasons, _ = check_qualification(e, profile)
        bw = best_wallet(e, wallets)
        rows.append(dict(id=e["id"], name=e["name"], qualified=q, blockers=reasons,
                         reward_usd=e["reward_usd"],
                         entry_wallet=(bw or {}).get("address_masked", "unset")))
    return dict(chain=MONAD_CHAIN, programmes=rows,
                evm_wallet_shared_with=["Ethereum", "Base", "Polygon", "Arbitrum",
                                        "Linea", "Scroll", "zkSync", "BNB Chain", "Arc"])
