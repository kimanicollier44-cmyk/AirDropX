![cover](assets/cover.png)

# AirDropX — National & International Airdrop Tracker, Earner + Contest Entry Bot

## About

A national + international cryptocurrency airdrop tracker, earner and contest entry bot. It tracks US-eligible and global airdrops, quests, testnets, learn-and-earn programmes and trading contests in one catalog (24 seed programmes), merges **all** of the owner's crypto wallets into a single qualification profile, checks qualifications against every programme's real rules, ranks everything by expected value, and builds + seals the complete entry packet. Its core is **SIx**; its decider is **Gemini Pro Extended Thinking**; every claim text is detonated in the **sandbox-api** chamber and hunted by **HoneypotX** before an entry can seal; **Google Flow** plans the pipeline and the promo storyboard.

Named **AirDropX** by Darion Kellar.

## What this does

- **Tracker** — one catalog, two scopes: `national` (US-eligible: Monad testnet quests, Base buildathon, Solana / ETHGlobal hackathon tracks, Coinbase Wallet quests, Kraken drops) and `international` (Galxe, Zealy, Binance Launchpool, Bybit / OKX contests, Polygon / Arbitrum / Linea / Scroll / zkSync / Sui / Aptos / Cosmos / TON ecosystems, Gitcoin, points programmes). Non-US programmes are marked US-excluded and a US profile is correctly blocked from them.
- **All wallets** — every wallet in `wallets.json` (Phantom chain set: Solana, Ethereum, Bitcoin Taproot + Native SegWit, Robinhood Chain, BNB Chain, Arc, Base, Polygon, HyperEVM, plus every catalog chain) is validated by chain family, printed **masked only**, and merged: qualification uses the *best wallet per chain*, and each entry names the wallet that would enter it.
- **Qualification checker** — per programme: region gate (`countries_in` / `countries_not_in`), KYC requirement, chain activity (minimum tx on a listed chain), and the task list (bridge, swap, stake, deploy, submit a build, social, trading volume…). Every block is reported with its exact reason.
- **Earner** — expected value per programme = reward weighted by qualification and deadline pressure, divided by effort; `earn` and `qualify` rank the whole catalog so the best next entry is always on top.
- **Entry submitter** — `submit <id>` runs the full pipeline inside an SIx cycle and seals the packet into a sha256 hash-chained ledger **only on a council PROCEED**. Honest by design: the bot makes **zero live network calls** and never claims a live submission — the sealed packet is the complete, ready entry (every field + task proof) for the official programme page.
- **SIx core** — Neural Core 5-state machine (IDLE → LISTENING → THINKING → RESPONDING → LEARNING) with its legal-transition map, hash-chained audit ledger, and the 14-gate HOLD layer (`wallet_signing`, `seed_phrase_use`, `unlimited_token_approval`, `sybil_multi_account_entry`, … — count grounded in SIx, names modelled).
- **Gemini Pro Extended Thinking (DECIDER)** — one seat, engine `gemini-2.5-pro`, model `google/gemini-carbon-4-extended-pro-thinking`, MAP → MODEL → STRESS → DECIDE, thinking tiers 2048 / 8192 / 32768 by stakes, sha256 trace on every verdict. Tighten-only: it can HOLD a ready packet, it can never loosen a blocked one or override an SIx gate. Live door: `gemini-2.5-flash` generateContent, `GEMINI_API_KEY` read at call time only, no key = OFF. Status: *live-capable, key-gated / NOT verified-live*.
- **Muse (Meta Model API) — the ADVISOR seat** — `muse-spark-1.1` / `muse-wonder-1.0` at `https://api.meta.ai/v1`, one must-plug key (`MODEL_API_KEY`, names/presence only, never labelled free). Exactly **4 advice items** ride on every council decision: deadline sequencing, task blockers, best-wallet discipline, and the drainer warning. `decision_authority: none` — Gemini decides first, Muse advises, **strictest wins**: friendly Muse advice can never loosen a Gemini HOLD or an SIx gate. No live calls.
- **Sandbox-API chamber** — claim text is detonated as **data only** (never executed, no sockets, network attempts = 0, step/time budgets): scans for seed-phrase / private-key requests, unlimited approvals, claim fees, drainer language, guaranteed-return and urgency bait → CLEAN / SUSPICIOUS / MALICIOUS.
- **HoneypotX** — the honeyroot-x engine shape aimed at fake-airdrop bait: class weights + burst bonus for stacked red flags; any programme scoring ≥ 60 is BAIT and the council HOLDs it automatically.
- **Google Flow** — FlowX renders the entry pipeline as a subtask graph (catalog → wallets → qualify → sandbox → honeypotx → council → packet → ledger; plan-only, `executed: false`); the storyboard planner lays out an 8-shot / 80-second promo video (plan-only, `rendered: false`, `live_video_generation` HOLD).

## How it works (step by step)

1. `catalog` loads all 24 tracked programmes with scope, chain, reward, effort and deadline.
2. `wallets` loads every wallet from `wallets.json`, validates each address by chain family, masks it, and merges the best tx count per chain + all completed tasks into one profile.
3. `qualify` / `check <id>` runs the qualification checker for each programme and prints QUALIFIED or the exact blockers.
4. `earn` ranks by expected value per effort.
5. `enter <id>` builds the entry packet: programme, applicant, region, task plan with done/missing, status READY_TO_SUBMIT or BLOCKED_NOT_QUALIFIED, packet sha256.
6. `submit <id>` runs one SIx Neural Core cycle: the claim text is detonated in the sandbox chamber, HoneypotX scores the programme, the Gemini Pro DECIDER runs MAP → MODEL → STRESS → DECIDE.
7. PROCEED → the packet seals into the hash-chained entry ledger and the cycle receipt seals into the SIx audit ledger. HOLD → nothing seals, and the stress hits say why.
8. `ledger` re-verifies the whole entry chain at any time.

## Requirements

- Python 3.11+ (standard library only — no dependencies)
- Optional: `GEMINI_API_KEY` for the live Gemini door (off without it)
- Your own `wallets.json` (copy `wallets.example.json`; keep it local, never commit it)

## Who for

- Airdrop hunters running many wallets across many chains who want one ranked, qualification-checked queue instead of 40 open tabs.
- Contest and hackathon entrants who want deadlines, tasks and entry packets organised before the window closes.
- Anyone who has almost pasted a seed phrase into a fake claim page once. Once is enough.

## Who against

- Sybil farmers: multi-account duplicate entries are an SIx HOLD gate (`sybil_multi_account_entry`), not a feature.
- Anyone expecting guaranteed returns, live wallet signing, or the bot to submit on live sites by itself — it does none of those, on purpose.
- Scam "airdrop" operators: your claim page goes through the chamber and HoneypotX first.

## Where + how to install

```bash
git clone <this-repo> && cd AirDropX
cp wallets.example.json wallets.json   # fill in YOUR wallets, keep it local
python3 main.py checks                 # verify every layer
python3 main.py demo                   # full run on the example profile
docker build -t airdrop-bot . && docker run --rm airdrop-bot
```

## Commands

| Mode | What it does |
|---|---|
| `catalog [--scope national\|international]` | list tracked programmes |
| `wallets` | all wallets (masked) + merged profile |
| `qualify` / `earn` | qualification + EV ranking across all wallets |
| `check <id>` | qualifications for one programme |
| `sandbox <id>` | detonate the programme's claim text in the chamber |
| `honeypot` | HoneypotX bait scan over the whole catalog |
| `decide <id>` | Gemini Pro DECIDER verdict + trace |
| `enter <id>` | build the entry packet |
| `submit <id>` | SIx cycle → council → seal into the ledger (PROCEED only) |
| `flow` / `storyboard` | Google Flow plans (plan-only) |
| `six` | SIx core facts + the 14 HOLD gates |
| `ledger` | verify the entry ledger chain |

## Honest status

Seed catalog of 24 programmes (status *verify-live*: the official page is the final word on dates and rewards). Live calls: **0**. The Gemini door is key-gated and not verified-live. No wallet is ever signed with, no seed phrase is ever requested, and no entry is ever claimed as live-submitted.
