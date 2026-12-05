"""Seed catalog: national (US) + international airdrops, quests and contests.

Every entry is a TRACKED lead, not a promise. Status is 'verify-live':
the bot checks qualifications against the rules recorded here and
prepares the entry packet; the official page is the final word.
Deadlines are day offsets from the run date so the seed never goes stale
silently -- a live refresh replaces them with real dates.
"""
from __future__ import annotations

# rule keys understood by engine.check_qualification
#   country_in / country_not_in : ISO country list gate
#   kyc                         : True if the programme requires KYC
#   chains                      : user must be active on one of these
#   min_tx                      : minimum on-chain tx count on that chain
#   tasks                       : task ids that must be completed
CATALOG = [
    # ---- National: United States eligible ----
    dict(id="us-monad-testnet", name="Monad Testnet Ecosystem Quests", scope="national",
         region="US eligible", countries_in=["US"], chain="Monad", kind="testnet",
         token="MON (future)", reward_usd=2500, effort=3, days_left=45,
         rules=dict(chains=["Monad"], min_tx=10, tasks=["bridge_testnet", "swap_testnet"])),
    dict(id="us-base-onchain-summer", name="Base Onchain Buildathon Contest", scope="national",
         region="US eligible", countries_in=["US"], chain="Base", kind="contest",
         token="USDC prizes", reward_usd=10000, effort=4, days_left=30,
         rules=dict(chains=["Base"], min_tx=5, tasks=["deploy_contract", "submit_build"])),
    dict(id="us-solana-hackathon", name="Solana Colosseum Hackathon Track", scope="national",
         region="US eligible", countries_in=["US"], chain="Solana", kind="contest",
         token="SOL prizes", reward_usd=25000, effort=5, days_left=60,
         rules=dict(chains=["Solana"], min_tx=0, tasks=["submit_build"])),
    dict(id="us-eth-global", name="ETHGlobal Hackathon Bounties", scope="national",
         region="US eligible", countries_in=["US"], chain="Ethereum", kind="contest",
         token="Sponsor tokens", reward_usd=7500, effort=5, days_left=21,
         rules=dict(chains=["Ethereum"], min_tx=0, tasks=["submit_build", "team_form"])),
    dict(id="us-coinbase-quests", name="Coinbase Wallet Quests", scope="national",
         region="US only", countries_in=["US"], chain="Base", kind="quest",
         token="Various", reward_usd=150, effort=1, days_left=14, kyc=True,
         rules=dict(chains=["Base"], min_tx=1, tasks=["wallet_quest"])),
    dict(id="us-kraken-rewards", name="Kraken Rewards Drops", scope="national",
         region="US only (state limits apply)", countries_in=["US"], chain="Multi", kind="airdrop",
         token="Various", reward_usd=300, effort=1, days_left=20, kyc=True,
         rules=dict(chains=[], min_tx=0, tasks=["exchange_account"])),
    # ---- International ----
    dict(id="intl-layerzero-ecosystem", name="LayerZero Ecosystem Airdrop Watch", scope="international",
         region="Global (sanctioned regions excluded)", countries_not_in=["KP", "IR", "CU", "SY"],
         chain="Multi", kind="airdrop", token="ZRO-style", reward_usd=4000, effort=3, days_left=90,
         rules=dict(chains=["Ethereum", "Base", "Polygon"], min_tx=15, tasks=["bridge_testnet"])),
    dict(id="intl-galxe-quests", name="Galxe Quest Campaigns", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Multi", kind="quest",
         token="Campaign tokens / NFTs", reward_usd=500, effort=2, days_left=10,
         rules=dict(chains=[], min_tx=0, tasks=["social_task", "wallet_quest"])),
    dict(id="intl-zealy-sprints", name="Zealy Community Sprints", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Multi", kind="contest",
         token="Project tokens", reward_usd=800, effort=2, days_left=7,
         rules=dict(chains=[], min_tx=0, tasks=["social_task"])),
    dict(id="intl-binance-launchpool", name="Binance Launchpool Farming", scope="international",
         region="Non-US (US excluded)", countries_not_in=["US", "KP", "IR"], chain="BNB Chain",
         kind="earn", token="Launchpool tokens", reward_usd=1200, effort=1, days_left=18, kyc=True,
         rules=dict(chains=["BNB Chain"], min_tx=0, tasks=["exchange_account", "stake"])),
    dict(id="intl-bybit-trading-contest", name="Bybit Trading Competition", scope="international",
         region="Non-US (US excluded)", countries_not_in=["US"], chain="Multi", kind="contest",
         token="USDT prizes", reward_usd=20000, effort=4, days_left=12, kyc=True,
         rules=dict(chains=[], min_tx=0, tasks=["exchange_account", "trade_volume"])),
    dict(id="intl-okx-cryptopedia", name="OKX Cryptopedia Learn & Earn", scope="international",
         region="Non-US (US excluded)", countries_not_in=["US"], chain="Multi", kind="quest",
         token="Project tokens", reward_usd=250, effort=1, days_left=25, kyc=True,
         rules=dict(chains=[], min_tx=0, tasks=["exchange_account", "wallet_quest"])),
    dict(id="intl-polygon-ecosystem", name="Polygon Ecosystem Grants & Drops", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Polygon", kind="airdrop",
         token="POL / partner tokens", reward_usd=1800, effort=3, days_left=40,
         rules=dict(chains=["Polygon"], min_tx=10, tasks=["bridge_testnet"])),
    dict(id="intl-arbitrum-odyssey-style", name="Arbitrum Ecosystem Quest Series", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Arbitrum", kind="quest",
         token="ARB / NFTs", reward_usd=900, effort=2, days_left=16,
         rules=dict(chains=["Arbitrum"], min_tx=5, tasks=["swap_testnet", "wallet_quest"])),
    dict(id="intl-linea-voyage-style", name="Linea Voyage Quest Series", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Linea", kind="quest",
         token="LXP / future token", reward_usd=1500, effort=3, days_left=35,
         rules=dict(chains=["Linea"], min_tx=8, tasks=["bridge_testnet", "swap_testnet"])),
    dict(id="intl-scroll-sessions", name="Scroll Sessions Loyalty Marks", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Scroll", kind="earn",
         token="Marks / future token", reward_usd=2000, effort=2, days_left=55,
         rules=dict(chains=["Scroll"], min_tx=3, tasks=["stake"])),
    dict(id="intl-zksync-ecosystem", name="zkSync Era Ecosystem Drops", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="zkSync", kind="airdrop",
         token="Partner tokens", reward_usd=1100, effort=3, days_left=70,
         rules=dict(chains=["zkSync"], min_tx=12, tasks=["bridge_testnet"])),
    dict(id="intl-sui-ecosystem", name="Sui Ecosystem Quest & Drops", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Sui", kind="quest",
         token="SUI / partner tokens", reward_usd=1300, effort=2, days_left=28,
         rules=dict(chains=["Sui"], min_tx=6, tasks=["swap_testnet"])),
    dict(id="intl-aptos-ecosystem", name="Aptos Ecosystem Rewards", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Aptos", kind="earn",
         token="APT / partner tokens", reward_usd=1000, effort=2, days_left=33,
         rules=dict(chains=["Aptos"], min_tx=6, tasks=["stake"])),
    dict(id="intl-cosmos-staking-drops", name="Cosmos Staking Airdrops", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Cosmos", kind="airdrop",
         token="New chain tokens", reward_usd=1600, effort=1, days_left=80,
         rules=dict(chains=["Cosmos"], min_tx=0, tasks=["stake"])),
    dict(id="intl-ton-ecosystem", name="TON / Telegram Mini-App Rewards", scope="international",
         region="Global (some US limits)", countries_not_in=["KP", "IR"], chain="TON", kind="quest",
         token="TON / app tokens", reward_usd=600, effort=1, days_left=9,
         rules=dict(chains=["TON"], min_tx=0, tasks=["social_task", "wallet_quest"])),
    dict(id="intl-farcaster-frames", name="Farcaster Frames Rewards", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Base", kind="quest",
         token="DEGEN-style tips", reward_usd=450, effort=1, days_left=15,
         rules=dict(chains=["Base"], min_tx=1, tasks=["social_task"])),
    dict(id="intl-gitcoin-rounds", name="Gitcoin Grants Round Rewards", scope="international",
         region="Global", countries_not_in=["KP", "IR"], chain="Ethereum", kind="earn",
         token="Matching / badges", reward_usd=700, effort=2, days_left=22,
         rules=dict(chains=["Ethereum"], min_tx=2, tasks=["submit_build"])),
    dict(id="intl-hyperliquid-points-style", name="Hyperliquid-Style Points Programs", scope="international",
         region="Non-US (US excluded)", countries_not_in=["US"], chain="HyperEVM", kind="earn",
         token="Points / future token", reward_usd=3500, effort=4, days_left=50,
         rules=dict(chains=["HyperEVM"], min_tx=20, tasks=["trade_volume"])),
]

TASK_CATALOG = {
    "bridge_testnet": "Bridge funds on testnet / to the target chain",
    "swap_testnet": "Make a swap on the target chain",
    "deploy_contract": "Deploy a contract on the target chain",
    "submit_build": "Submit a build / project entry",
    "team_form": "Form or join a team",
    "wallet_quest": "Complete the in-wallet quest steps",
    "exchange_account": "Hold a verified account on the named exchange",
    "stake": "Stake the required asset for the snapshot window",
    "social_task": "Complete the listed social tasks (follow / repost / join)",
    "trade_volume": "Reach the required trading volume",
}

# v2 data update: tracked metrics per programme (participants hunting
# it, trust score 0-100 from the tracking desk, days since first
# tracked). Merged into CATALOG at import; engine reads them via
# entry.get(...) so older code paths stay valid.
TRACK_METRICS = {
    "us-monad-testnet": dict(participants=184000, trust=88, tracked_days=61),
    "us-base-onchain-summer": dict(participants=42000, trust=91, tracked_days=34),
    "us-solana-hackathon": dict(participants=31000, trust=93, tracked_days=48),
    "us-eth-global": dict(participants=27000, trust=92, tracked_days=52),
    "us-coinbase-quests": dict(participants=890000, trust=95, tracked_days=120),
    "us-kraken-rewards": dict(participants=340000, trust=90, tracked_days=97),
    "intl-layerzero-ecosystem": dict(participants=1250000, trust=84, tracked_days=210),
    "intl-galxe-quests": dict(participants=2100000, trust=78, tracked_days=300),
    "intl-zealy-sprints": dict(participants=760000, trust=74, tracked_days=260),
    "intl-binance-launchpool": dict(participants=3900000, trust=89, tracked_days=400),
    "intl-bybit-trading-contest": dict(participants=510000, trust=82, tracked_days=150),
    "intl-okx-cryptopedia": dict(participants=980000, trust=83, tracked_days=180),
    "intl-polygon-ecosystem": dict(participants=640000, trust=81, tracked_days=190),
    "intl-arbitrum-odyssey-style": dict(participants=870000, trust=80, tracked_days=230),
    "intl-linea-voyage-style": dict(participants=1100000, trust=79, tracked_days=240),
    "intl-scroll-sessions": dict(participants=690000, trust=77, tracked_days=170),
    "intl-zksync-ecosystem": dict(participants=930000, trust=76, tracked_days=220),
    "intl-sui-ecosystem": dict(participants=560000, trust=85, tracked_days=140),
    "intl-aptos-ecosystem": dict(participants=430000, trust=84, tracked_days=135),
    "intl-cosmos-staking-drops": dict(participants=380000, trust=86, tracked_days=280),
    "intl-ton-ecosystem": dict(participants=5200000, trust=72, tracked_days=310),
    "intl-farcaster-frames": dict(participants=290000, trust=81, tracked_days=160),
    "intl-gitcoin-rounds": dict(participants=150000, trust=90, tracked_days=350),
    "intl-hyperliquid-points-style": dict(participants=720000, trust=83, tracked_days=145),
}
for _e in CATALOG:
    _e.update(TRACK_METRICS.get(_e["id"], dict(participants=0, trust=50, tracked_days=1)))

EXAMPLE_PROFILE = dict(
    name="example", country="US", kyc=True,
    chains={"Monad": 24, "Base": 31, "Solana": 12, "Ethereum": 40, "Polygon": 18,
            "Arbitrum": 9, "Linea": 11, "Scroll": 4, "zkSync": 15, "Sui": 7,
            "Aptos": 2, "Cosmos": 0, "TON": 0, "BNB Chain": 0, "HyperEVM": 0, "Multi": 0},
    tasks_done=["bridge_testnet", "swap_testnet", "wallet_quest", "social_task",
                "deploy_contract", "submit_build", "exchange_account"],
)
