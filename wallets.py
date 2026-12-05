"""All-wallets layer: every crypto wallet Darion uses, one registry.

Wallet records live in wallets.json (LOCAL ONLY, never committed --
see wallets.example.json). Addresses are validated by chain family
and only ever printed MASKED (first 6 / last 4). The bot reads
activity counts (tx per chain) recorded per wallet and merges them:
qualification for an entry uses the BEST wallet for that chain, so
having many wallets never hurts and a thin wallet never blocks a
fat one.
"""
from __future__ import annotations

import json
import os
import re

# Darion's Phantom chain set (from his own records, 2026-11-24) plus
# every chain the catalog tracks.
WALLET_CHAINS = [
    "Solana", "Ethereum", "Bitcoin Taproot", "Bitcoin Native SegWit",
    "Robinhood Chain", "BNB Chain", "Arc", "Base", "Polygon",
    "HyperEVM", "Monad", "Arbitrum", "Linea", "Scroll", "zkSync",
    "Sui", "Aptos", "Cosmos", "TON", "Multi",
]

EVM_CHAINS = {"Ethereum", "Base", "Polygon", "BNB Chain", "Arc",
              "Robinhood Chain", "HyperEVM", "Monad", "Arbitrum",
              "Linea", "Scroll", "zkSync"}

_PATTERNS = {
    "evm": re.compile(r"^0x[0-9a-fA-F]{40}$"),
    "solana": re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$"),
    "btc_taproot": re.compile(r"^bc1p[0-9a-z]{20,}$"),
    "btc_segwit": re.compile(r"^bc1q[0-9a-z]{20,}$"),
    "generic": re.compile(r"^[A-Za-z0-9:_-]{20,}$"),
}


def family(chain):
    if chain in EVM_CHAINS:
        return "evm"
    if chain == "Solana":
        return "solana"
    if chain == "Bitcoin Taproot":
        return "btc_taproot"
    if chain == "Bitcoin Native SegWit":
        return "btc_segwit"
    return "generic"


def validate_address(chain, address):
    if not address:
        return False
    return bool(_PATTERNS[family(chain)].match(address.strip()))


def mask(address):
    if not address or len(address) < 12:
        return "unset"
    return f"{address[:6]}...{address[-4:]}"


def normalize(r):
    chain, addr = r.get("chain", ""), r.get("address", "")
    return dict(label=r.get("label", "wallet"), chain=chain,
                address_valid=validate_address(chain, addr),
                address_masked=mask(addr), tx=int(r.get("tx", 0)),
                tasks_done=list(r.get("tasks_done", [])))


def load_wallets(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return [normalize(r) for r in json.load(f)]


def profile_from_wallets(base_profile, wallets):
    """Merge all wallets into one qualification profile (best per chain)."""
    wallets = [w if "address_valid" in w else normalize(w) for w in wallets]
    p = dict(base_profile)
    chains = dict(p.get("chains", {}))
    tasks = set(p.get("tasks_done", []))
    for w in wallets:
        if w["tx"] > chains.get(w["chain"], 0):
            chains[w["chain"]] = w["tx"]
        tasks.update(w["tasks_done"])
    p["chains"], p["tasks_done"] = chains, sorted(tasks)
    p["wallet_count"] = len(wallets)
    p["wallets_valid"] = sum(1 for w in wallets if w["address_valid"])
    return p


def best_wallet(entry, wallets):
    """The wallet that would enter this programme (most tx on its chains)."""
    chains = entry.get("rules", {}).get("chains", []) or [entry["chain"]]
    wallets = [w if "address_masked" in w else normalize(w) for w in wallets]
    cands = [w for w in wallets if w["chain"] in chains]
    return max(cands, key=lambda w: w["tx"], default=None)


EXAMPLE_WALLETS = [
    dict(label="phantom-main", chain="Solana", address="7xKZ11111111111111111111111111111111abcd",
         tx=48, tasks_done=["swap_testnet", "wallet_quest"]),
    dict(label="phantom-evm", chain="Base", address="0x1234567890abcdef1234567890abcdef1234abcd",
         tx=31, tasks_done=["bridge_testnet"]),
    dict(label="phantom-evm", chain="Ethereum", address="0x1234567890abcdef1234567890abcdef1234abcd",
         tx=40, tasks_done=[]),
    dict(label="btc-taproot", chain="Bitcoin Taproot", address="bc1pexampletaprootaddress000000000000000000xyz",
         tx=3, tasks_done=[]),
    dict(label="phantom-evm", chain="Monad", address="0x1234567890abcdef1234567890abcdef1234abcd",
         tx=24, tasks_done=[]),
]
