![cover](assets/cover.png)

# 🪂 AirDropX — National & International Airdrop Tracker, Earner + Contest Entry Bot 🏆

> 🇺🇸 **National** + 🌍 **International** cryptocurrency airdrops, quests, testnets & contests — tracked 📡, qualified ✅, ranked 💰, entered 🎟️, sealed 🔗.

Named **AirDropX** by Darion Kellar.

## 🧰 Tech Stack Badges

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-24-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?logo=githubactions&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Pro-8E75B2?logo=googlegemini&logoColor=white)
![Meta Muse](https://img.shields.io/badge/Meta_Muse-Model_API-0081FB?logo=meta&logoColor=white)
![Solana](https://img.shields.io/badge/Solana-Wallet-9945FF?logo=solana&logoColor=white)
![Ethereum](https://img.shields.io/badge/Ethereum-EVM-3C3C3D?logo=ethereum&logoColor=white)
![Bitcoin](https://img.shields.io/badge/Bitcoin-Taproot-F7931A?logo=bitcoin&logoColor=white)
![SHA256](https://img.shields.io/badge/SHA256-Ledger-111111)
![Stdlib](https://img.shields.io/badge/Stdlib_Only-Zero_Dependencies-2E7D32)
![Monad](https://img.shields.io/badge/Monad-MON_%C2%B7_10K_TPS-836EF9)
![Tests](https://img.shields.io/badge/Tests-27_Passing-44CC11?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

☑️ *All 13 badge URLs verified live (HTTP 200) on 2026-12-04.*

---

## 📖 What is this about?

AirDropX is about **never missing — and never getting robbed by — a crypto airdrop again** 🛡️.

Airdrops, quests and contests are scattered across dozens of chains 🌐, regions 🗺️ and platforms, each with its own rules: this one excludes your country 🚫, that one needs KYC 🪪, the next one needs 15 transactions on a chain you barely use ⛓️, and half the "claim pages" in your DMs are wallet drainers wearing an airdrop costume 🎭. AirDropX puts **one bot** in front of all of it:

- 📡 One catalog for **national (US-eligible 🇺🇸)** and **international (global 🌍)** programmes
- 👛 **All your crypto wallets** merged into one qualification profile
- ✅ A qualification checker that says *exactly* why you do or don't qualify
- 🧠 A council — **SIx core** + **Gemini Pro Extended Thinking** DECIDER + **Muse (Meta)** advisor — that must stamp **PROCEED ✅** before any entry seals
- 💣 A **sandbox-api** chamber that detonates claim text as data-only, and a **HoneypotX** hunter that flags fake-airdrop bait 🍯
- 🔗 Every sealed entry lands in a **sha256 hash-chained ledger** — provable forever, faked never

---

## ⚙️ What this does?

| # | Capability | Emoji pitch |
|---|---|---|
| 1 | 📡 **Tracker** | 24 seed programmes: 6 national 🇺🇸 + 18 international 🌍 — airdrops 🪂, quests 🗺️, testnets 🧪, learn-&-earn 🎓, trading contests 🏆 |
| 2 | 👛 **All-wallets merge** | Phantom chain set (Solana ◎, Ethereum Ξ, Bitcoin ₿ Taproot + SegWit, Robinhood Chain, BNB Chain, Arc, Base, Polygon, HyperEVM) + every catalog chain — validated ✔️, masked 🎭, best wallet per chain wins 🥇 |
| 3 | ✅ **Qualification check** | Region gate 🗺️ · KYC 🪪 · chain activity ⛓️ · task list 📋 — every blocker printed with its exact reason |
| 4 | 💰 **Earner ranking** | Expected value = reward × qualification × deadline pressure ÷ effort — best next entry always on top 🔝 |
| 5 | 🎟️ **Entry submitter** | Builds the complete entry packet 📦 and seals it 🔗 — **only** on a council PROCEED. Zero live calls 📵, zero fake "submitted" claims 🤥❌ |
| 6 | 🧠 **SIx core** | Neural Core 5-state machine 🔄 + hash-chained audit ledger + 14 HOLD gates 🚧 |
| 7 | ♊ **Gemini Pro DECIDER** | MAP → MODEL → STRESS → DECIDE, tiers 2048 / 8192 / 32768, sha256 trace 🧾, tighten-only 🔒 |
| 8 | 🎭 **Muse advisor (Meta)** | `muse-spark-1.1` / `muse-wonder-1.0`, exactly 4 advice items 💡, authority **none** — strictest wins ⚖️ |
| 9 | 💣 **Sandbox-API chamber** | Claim text detonated as **data only** — never executed ⛔, no sockets 🔌❌, network attempts = **0** |
| 10 | 🍯 **HoneypotX** | Fake-airdrop bait hunter — class weights + burst bonus; score ≥ 60 = **BAIT** 🪤 → automatic HOLD |
| 11 | 🎬 **Google Flow** | FlowX pipeline graph 🕸️ + 8-shot storyboard 🎞️ — both plan-only, nothing rendered behind your back |

---

## 🔄 How does this work? Step by step

1. 📡 **Load the catalog** — `catalog` reads all 24 programmes with scope, chain, reward, effort, deadline.
2. 👛 **Merge all wallets** — `wallets` loads `wallets.json`, validates every address by chain family (EVM `0x…`, Solana base58, BTC `bc1p…` / `bc1q…`), masks it (`0x1234...abcd`), and merges the **best tx count per chain** + all completed tasks into one profile.
3. ✅ **Check qualifications** — `qualify` / `check <id>` tests region 🗺️, KYC 🪪, chain activity ⛓️ and tasks 📋 per programme → `QUALIFIED` or the exact blockers.
4. 💰 **Rank the earn** — `earn` sorts by expected value per effort, qualified first 🥇.
5. 📦 **Build the packet** — `enter <id>` assembles the entry packet: programme, applicant, region, task plan (done ✔️ / missing ❌), status `READY_TO_SUBMIT` or `BLOCKED_NOT_QUALIFIED`, packet sha256 🧾.
6. 💣 **Detonate the claim text** — the sandbox chamber scans for seed-phrase 🌱 / private-key 🔑 requests, unlimited approvals ♾️, claim fees 💸, drainer language 🧛 → `CLEAN` / `SUSPICIOUS` / `MALICIOUS`.
7. 🍯 **Score the bait** — HoneypotX weighs the programme's own flags; ≥ 60 = BAIT 🪤.
8. 🧠 **Run the SIx cycle** — `submit <id>` walks the Neural Core: `IDLE → LISTENING → THINKING → RESPONDING → LEARNING → IDLE` 🔄.
9. ♊ **Council decides** — Gemini Pro runs MAP → MODEL → STRESS → DECIDE at the stakes tier; Muse adds its 4 advice items 💡 (authority none). Any stress hit — not qualified, bait, malicious sandbox verdict, SIx gate — tightens to **HOLD 🚧**.
10. 🔗 **Seal it** — PROCEED ✅ → the packet seals into the hash-chained entry ledger + the cycle receipt seals into the SIx audit ledger. HOLD → nothing seals, and the stress hits say why 🧾.
11. 🔍 **Verify any time** — `ledger` re-walks the whole chain and proves nothing was tampered with.

---

## 📊 Track analysis & metrics (v2 — updated)

> 📡 Every programme now carries tracked metrics: **participants hunting it** 👥, **trust score** 🛡️ (0–100), **days tracked** 🗓️. Run `python3 main.py analysis` for the live digest, `stats` for the full dashboard.

| Metric | Value |
|---|---|
| 🪂 Programmes tracked | **24** (6 national 🇺🇸 / 18 international 🌍) |
| 💰 Total reward pool | **$88,650** (national $45,450 · international $43,200) |
| 🏆 Biggest pool by kind | **contest — $63,300** |
| ⛓️ Chains covered | **16** (most programmes: Multi ×6, Base ×3) |
| 👥 Tracked participants | **22,974,000** — most hunted: TON ecosystem (5.2M) |
| 🛡️ Trust | average **83.9/100** · **10** programmes at 85+ |
| ⏰ Deadline pressure | later>30: 10 · month≤30: 9 · soon≤14: 4 · **urgent≤7: 1** |
| ✅ Example profile position | **16/24 qualified (67%)** · qualified EV **$15,555.83** |
| 🚧 Top blockers | tasks missing ×7 · region ×4 · chain ×2 |

## 🌟 20 recommended features (v2 — all implemented)

| # | Feature | Mode |
|---|---|---|
| 1 | 📌 Watchlist pins | `watch` |
| 2 | ⏰ Deadline alert tiers (URGENT / SOON / OPEN) | `alerts` |
| 3 | ⛓️ Per-chain portfolio (pool + EV per chain) | `stats` |
| 4 | 🧩 Qualification gap plan — exact actions to unlock an entry | `gaps <id>` |
| 5 | 🔓 Task unlock planner — one task, many entries | `unlock` |
| 6 | 👛 Wallet coverage report | `coverage` |
| 7 | ⚠️ Per-entry risk score (HoneypotX + sandbox + trust + urgency) | `risk <id>` |
| 8 | 🧾 Catalog snapshot hash — detect silent changes | `snapshot` |
| 9 | 📤 Export ranked entries (JSON / CSV) | `export [--fmt csv]` |
| 10 | 🗓️ Deadline calendar (.ics) | `calendar` |
| 11 | 🕐 Weekly effort-budget planner | `budget [--hours N]` |
| 12 | 🗺️ Region eligibility matrix — any country code | `region <CC>` |
| 13 | ⛽ Chain cost tiers | `costs` |
| 14 | 👯 Duplicate programme detector | `dupes` |
| 15 | 🌈 Diversity index (tokens / chains / kinds) | `stats` |
| 16 | 📜 Entry history report (from the sealed ledger) | `history` |
| 17 | 🧪 Batch dry-run — council verdicts on everything, **seals nothing** | `dryrun` |
| 18 | 🎯 Smart filters (reward / effort / kind / scope) | library |
| 19 | 🖥️ One-screen stats dashboard | `stats` |
| 20 | 🎒 Backup bundle manifest (ledger verify + snapshot — **never** wallets.json 🔒) | `bundle` |

---

## 🟣 Monad merged — MON · 10K TPS · ETH/EVM (v3)

> ⛓️ **Monad** is now a first-class layer of AirDropX (`monad.py`, modes `monad` + `tps`): an EVM-equivalent Layer-1 running the **MON** token at a stated **10,000 TPS** — Ethereum's tooling and addresses, none of Ethereum's congestion.

| Spec | Monad (per Monad's published specs) |
|---|---|
| 🪙 Native token | **MON** (also the gas token) |
| ⚡ Throughput | **10,000 TPS** — *stated by Monad, not measured here* |
| 🧱 Block time | ~400 ms |
| ✔️ Finality | ~800 ms (MonadBFT) |
| 🔀 Execution | Parallel (optimistic) + asynchronous |
| 🟦 EVM equivalence | Same `0x` addresses · same bytecode · same wallets & tooling as Ethereum |

**Why it matters for this bot 👛:** EVM equivalence means the all-wallets merge already covers Monad — your `phantom-evm` wallet **is** your Monad wallet (same address as Ethereum/Base). Bridged ETH works for swaps and quests; gas is paid in MON. The Monad Testnet Ecosystem Quests programme (catalog #1) qualifies through that wallet today: `python3 main.py monad`.

**🧪 The TPS bench, honestly:** `python3 main.py tps` runs a **local simulation** — this bot's own qualification check as the workload — and reports the simulation's measured ops/sec *beside* Monad's stated 10,000 TPS. The two numbers are never conflated: one is this machine, the other is Monad's published network spec.

---

## 📋 Requirements?

- 🐍 **Python 3.11+** — standard library only, **zero dependencies** 🎉
- 🐳 Docker (optional) — `python:3.12-slim` image included
- 👛 Your own `wallets.json` — copy `wallets.example.json`, fill in **your** wallets, keep it **local** 🔒 (never commit it)
- ♊ `GEMINI_API_KEY` (optional) — the live Gemini door; **no key = OFF** 📵
- 🎭 `MODEL_API_KEY` (optional) — Muse (Meta) must-plug key, names/presence only; mint it in the Meta AI developer console, add it as a repo secret yourself (owner step 👑)
- 🚫 **Never required:** your seed phrase 🌱❌, your private keys 🔑❌ — any programme asking for them is a drainer, and this bot will flag it 💣

## 👥 Who is this for?

- 🪂 Airdrop hunters running **many wallets across many chains** who want one ranked, qualification-checked queue instead of 40 open tabs
- 🏆 Contest & hackathon entrants who want deadlines ⏰, tasks 📋 and entry packets 📦 organised **before** the window closes
- 🌍 International users tired of discovering "US only" — or "no US" — *after* doing the tasks
- 🛡️ Anyone who has almost pasted a seed phrase into a fake claim page once. Once is enough.

## 🚫 Who is this against?

- 👥 **Sybil farmers** — multi-account duplicate entries are an SIx HOLD gate (`sybil_multi_account_entry`), not a feature 🚧
- 🎰 Anyone expecting guaranteed returns 📈❌, live wallet signing ✍️❌, or the bot submitting on live sites by itself 🤖❌ — it does none of those, on purpose
- 🎭 **Scam "airdrop" operators** — your claim page goes through the chamber 💣 and HoneypotX 🍯 first

---

## 📍 Where to install this?

| Place | Address |
|---|---|
| 🐙 GitHub | `kimanicollier44-cmyk/AirDropX` |
| 🐳 Docker Hub (after your workflow paste + secrets) | `credkellar/airdropx:latest` |
| 💻 Local | any machine with Python 3.11+ — home server, laptop, phone (Termux) 📱 |

## 💾 How to install this?

```bash
# 1️⃣ Clone it
git clone https://github.com/kimanicollier44-cmyk/AirDropX.git
cd AirDropX

# 2️⃣ Add YOUR wallets (local only — never commit this file 🔒)
cp wallets.example.json wallets.json

# 3️⃣ Verify every layer ✅
python3 main.py checks        # CHECKS PASS line = all layers green
python3 -m pytest -q          # 27 passed

# 4️⃣ Run it 🚀
python3 main.py catalog       # 📡 the 24 programmes
python3 main.py wallets       # 👛 all wallets, masked
python3 main.py qualify       # ✅ who you qualify for, ranked
python3 main.py submit us-monad-testnet   # 🧠 SIx cycle → council → seal 🔗

# 🐳 …or Docker
docker build -t airdropx . && docker run --rm airdropx
```

🔑 **Optional live doors (your secrets, your step 👑):** add `GEMINI_API_KEY` and `MODEL_API_KEY` as repo secrets — both doors stay **OFF** without them, and the Gemini door is *live-capable, key-gated / NOT verified-live*.

---

## 🎮 Commands

| Mode | What it does |
|---|---|
| `catalog [--scope national\|international]` | 📡 list tracked programmes |
| `wallets` | 👛 all wallets (masked) + merged profile |
| `qualify` / `earn` | ✅ qualification + 💰 EV ranking across all wallets |
| `check <id>` | ✅ qualifications for one programme |
| `sandbox <id>` | 💣 detonate the programme's claim text in the chamber |
| `honeypot` | 🍯 HoneypotX bait scan over the whole catalog |
| `decide <id>` | ♊ Gemini Pro DECIDER verdict + trace (+ 🎭 Muse advice) |
| `enter <id>` | 📦 build the entry packet |
| `submit <id>` | 🧠 SIx cycle → council → seal into the ledger (PROCEED only ✅) |
| `flow` / `storyboard` | 🎬 Google Flow plans (plan-only) |
| `six` | 🧠 SIx core facts + the 14 HOLD gates 🚧 |
| `ledger` | 🔍 verify the entry ledger chain |
| `demo` / `checks` | 🚀 full run / ✅ self-checks across every layer |
| `features` | 🌟 list the 20 v2 features |
| `stats` / `analysis` | 📊 dashboard / track-analysis digest + metrics |
| `watch` / `alerts` | 📌 watchlist / ⏰ deadline tiers |
| `gaps <id>` / `unlock` | 🧩 gap plan / 🔓 task unlock planner |
| `coverage` / `risk <id>` | 👛 wallet coverage / ⚠️ risk score |
| `snapshot` / `export` / `calendar` | 🧾 snapshot hash / 📤 JSON·CSV / 🗓️ .ics deadlines |
| `budget` / `region <CC>` / `costs` | 🕐 effort planner / 🗺️ region matrix / ⛽ chain costs |
| `dupes` / `history` / `dryrun` / `bundle` | 👯 duplicates / 📜 ledger history / 🧪 dry-run / 🎒 backup manifest |
| `monad` / `tps [--n N]` | 🟣 Monad focus + EVM equivalence / 🧪 local TPS simulation bench |

---

## 🕸️ Master flow — one entry, end to end

```mermaid
flowchart TD
    A["📡 catalog: 24 programmes"] --> B["👛 wallets.json merged<br/>best wallet per chain"]
    B --> C["✅ qualify: region · KYC · chain · tasks"]
    C -->|blocked| X["🚧 BLOCKED<br/>exact reasons printed"]
    C -->|qualified| D["📦 entry packet + sha256"]
    D --> E["💣 sandbox chamber<br/>claim text, data only"]
    D --> F["🍯 HoneypotX<br/>bait score"]
    E --> G["🧠 SIx cycle<br/>LISTENING → THINKING"]
    F --> G
    G --> H["♊ Gemini Pro DECIDER<br/>MAP → MODEL → STRESS → DECIDE"]
    H --> I["🎭 Muse advisor<br/>4 advice items, authority none"]
    I -->|stress hit| Y["🚧 HOLD — nothing seals"]
    I -->|clean| J["✅ PROCEED"]
    J --> K["🔗 seal packet in entry ledger"]
    K --> L["🧾 seal cycle receipt in SIx audit ledger"]
```

---

## 📜 Mermaid flow charts — per script

### 🎛️ `main.py` — the CLI conductor

```mermaid
flowchart TD
    A["argv: mode + entry id"] --> B["load_all: profile + ALL wallets merged"]
    B --> C{mode?}
    C -->|catalog / wallets / qualify / earn| D["📡 read-only reports"]
    C -->|check / enter / decide| E["📦 packet pipeline"]
    C -->|submit| F["🧠 NeuralCore.run_cycle"]
    F --> G["sandbox 💣 → HoneypotX 🍯 → council ♊"]
    G -->|PROCEED| H["🔗 Ledger.submit"]
    G -->|HOLD| I["🚧 nothing sealed"]
    C -->|flow / storyboard / six / ledger / checks| J["🎬 plans · 🧠 facts · 🔍 verify · ✅ checks"]
```

### 📡 `data.py` — the catalog

```mermaid
flowchart LR
    A["CATALOG: 24 entries"] --> B["🇺🇸 national ×6"]
    A --> C["🌍 international ×18"]
    B --> D["rules: chains · min_tx · tasks"]
    C --> D
    A --> E["TASK_CATALOG: 10 task labels"]
    A --> F["EXAMPLE_PROFILE"]
    D --> G["→ engine.check_qualification"]
```

### ⚙️ `engine.py` — qualify · rank · seal

```mermaid
flowchart TD
    A["entry + profile"] --> B{"region gate 🗺️"}
    B -->|fail| Z["blocker recorded"]
    B -->|pass| C{"KYC? 🪪"}
    C -->|fail| Z
    C -->|pass| D{"chain tx ≥ min? ⛓️"}
    D -->|fail| Z
    D -->|pass| E{"tasks done? 📋"}
    E -->|missing| Z
    E -->|all done| F["✅ QUALIFIED"]
    F --> G["EV score 💰 → rank"]
    F --> H["📦 build_entry_packet + sha256"]
    H --> I["🔗 Ledger.submit → hash-chained record"]
    I --> J["Ledger.verify re-walks the chain"]
```

### 👛 `wallets.py` — all wallets, one profile

```mermaid
flowchart TD
    A["wallets.json (local 🔒)"] --> B["normalize each wallet"]
    B --> C{"address valid for its chain family?"}
    C -->|EVM 0x… · SOL base58 · BTC bc1p/bc1q| D["🎭 mask: first6...last4"]
    C -->|invalid| E["⚠️ flagged, never hidden"]
    D --> F["merge: BEST tx per chain wins 🥇"]
    F --> G["+ union of all tasks_done"]
    G --> H["one qualification profile"]
    H --> I["best_wallet: which wallet enters this programme"]
```

### 🧠 `six_core.py` — the SIx core

```mermaid
flowchart TD
    A["IDLE 😴"] --> B["LISTENING 👂"]
    B --> C["THINKING 🧠"]
    C --> D["RESPONDING 📣"]
    D --> E["LEARNING 🌱"]
    E --> A
    C --> F["work_fn: qualify + council"]
    E --> G["🧾 cycle receipt → AuditLedger"]
    G --> H["sha256 chain verify"]
    I["14 HOLD gates 🚧"] -.->|tighten-only| F
```

### ♊ `council.py` — Gemini DECIDER + Muse advisor

```mermaid
flowchart TD
    A["📦 packet"] --> B["MAP 🗺️ scope · chain · qualified"]
    B --> C["MODEL ♊ gemini-2.5-pro<br/>tier 2048 / 8192 / 32768 by stakes"]
    C --> D["STRESS 🧪 not qualified? bait? malicious? gated?"]
    D -->|any hit| E["🚧 HOLD"]
    D -->|clean| F["✅ PROCEED"]
    E --> G["sha256 trace 🧾"]
    F --> G
    G --> H["🎭 Muse advisor: exactly 4 advice items<br/>authority NONE — strictest wins ⚖️"]
    H --> I["live door 🚪 gemini-2.5-flash<br/>GEMINI_API_KEY at call time only · no key = OFF"]
```

### 💣 `sandbox_api.py` — the chamber

```mermaid
flowchart TD
    A["claim text 📄"] --> B["Chamber: isolated temp dir 📦"]
    B --> C["write sample as DATA ONLY"]
    C --> D["analyse_claim: 7 scam markers 🔍"]
    D --> E{"risk score"}
    E -->|"≥ 80"| F["🔴 MALICIOUS"]
    E -->|"≥ 30"| G["🟠 SUSPICIOUS"]
    E -->|"< 30"| H["🟢 CLEAN"]
    B --> I["telemetry: network attempts = 0 🔌❌<br/>executed_sample_code = false · budgets enforced ⏱️"]
```

### 🍯 `honeypotx.py` — the bait hunter

```mermaid
flowchart TD
    A["programme text + reward + effort"] --> B["classify: seed/key bait 🌱 · drainer 🧛<br/>urgency ⏰ · impossible reward 📈"]
    B --> C["weights summed"]
    C --> D{"≥ 2 red flags?"}
    D -->|yes| E["+10 burst bonus 💥"]
    D -->|no| F["raw score"]
    E --> G{"score ≥ 60?"}
    F --> G
    G -->|yes| H["🪤 BAIT → council HOLD"]
    G -->|no| I["🟢 pass to council"]
```

### 🎬 `flow.py` — Google Flow (plan-only)

```mermaid
flowchart LR
    A["FlowX 🕸️"] --> B["catalog → wallets → qualify →<br/>sandbox → honeypotx → council → packet → ledger"]
    B --> C["levels + budget 32768<br/>executed: false"]
    D["Storyboard 🎞️"] --> E["8 shots · 80 seconds"]
    E --> F["rendered: false<br/>live_video_generation: HOLD 🚧"]
```

### 📊 `analytics.py` — track analysis + metrics

```mermaid
flowchart TD
    A["CATALOG + TRACK_METRICS"] --> B["pools by scope / kind / chain 💰"]
    A --> C["deadline buckets ⏰ · trust 🛡️ · participants 👥"]
    B --> D["compute_metrics"]
    C --> D
    D --> E["qualification_metrics: rate · qualified EV · top blockers 🚧"]
    E --> F["track_analysis digest 📜"]
```

### 🌟 `features.py` — the 20 v2 features

```mermaid
flowchart LR
    A["rows + wallets + ledger"] --> B["📌 watch · ⏰ alerts · ⛓️ portfolio"]
    A --> C["🧩 gaps · 🔓 unlock · 👛 coverage · ⚠️ risk"]
    A --> D["🧾 snapshot · 📤 export · 🗓️ calendar · 🕐 budget"]
    A --> E["🗺️ region · ⛽ costs · 👯 dupes · 🌈 diversity"]
    A --> F["📜 history · 🧪 dryrun · 🎯 filters · 🖥️ stats · 🎒 bundle"]
```

### 🟣 `monad.py` — the Monad layer

```mermaid
flowchart TD
    A["MONAD_CHAIN spec 🟣<br/>MON · 10,000 TPS stated · 400ms blocks · 800ms finality"]
    A --> B["evm_equivalence: same 0x address · bytecode · wallets 🔀"]
    B --> C["phantom-evm wallet = Monad wallet 👛"]
    C --> D["monad_focus: catalog Monad slice + qualification ✅"]
    A --> E["bench_tps 🧪 local simulation only"]
    E --> F["measured ops/sec HERE<br/>never claimed as network TPS ⚠️"]
```

### 🖼️ `make_cover.py` — the cover

```mermaid
flowchart LR
    A["PIL canvas 2736×912"] --> B["gradient + deterministic coin rain 🪙"]
    B --> C["split line: NATIONAL 🇺🇸 | INTERNATIONAL 🌍"]
    C --> D["title + layer band + verdict chips ✅"]
    D --> E["assets/cover.png"]
```

### 🧪 `tests/test_engine.py` — engine proofs

```mermaid
flowchart LR
    A["catalog shape"] --> B["US qualifies 🇺🇸"]
    B --> C["US excluded from non-US 🚫"]
    C --> D["KYC gate 🪪"]
    D --> E["missing tasks block 📋"]
    E --> F["packet statuses 📦"]
    F --> G["ledger chain 🔗"]
    G --> H["qualified ranks first 🥇"]
```

### 🧪 `tests/test_layers.py` — layer proofs

```mermaid
flowchart LR
    A["wallets merge 👛"] --> B["address validation 🎭"]
    B --> C["SIx cycle + illegal transition 🚧"]
    C --> D["council tighten-only ♊"]
    D --> E["Muse: 4 advice · authority none 🎭"]
    E --> F["sandbox detonation 💣"]
    F --> G["HoneypotX bait 🍯"]
    G --> H["Flow plan-only 🎬"]
```

---

## 🌳 Full project structure tree

```text
AirDropX/
├── 🖼️ assets/
│   └── cover.png                  # 2736×912 cover (upload step — binary)
├── 📜 main.py                     # 🎛️ CLI: 15 modes (catalog → checks)
├── 📡 data.py                     # 24-entry catalog + task catalog + example profile
├── ⚙️ engine.py                   # ✅ qualification · 💰 EV rank · 📦 packets · 🔗 entry ledger
├── 👛 wallets.py                  # all-wallets registry: validate · mask · merge · best wallet
├── 🧠 six_core.py                 # SIx Neural Core 5-state · audit ledger · 14 HOLD gates
├── ♊ council.py                   # Gemini Pro DECIDER + 🎭 Muse advisor + live door
├── 💣 sandbox_api.py              # sandbox-api chamber: data-only detonation
├── 🍯 honeypotx.py                # HoneypotX fake-airdrop bait classifier
├── 🎬 flow.py                     # Google Flow: FlowX graph + storyboard (plan-only)
├── 📊 analytics.py                # v2 track analysis + metrics (pools · trust · participants)
├── 🌟 features.py                 # v2: the 20 recommended features, all implemented
├── 🟣 monad.py                    # v3 Monad layer: MON · 10K TPS (stated) · ETH/EVM equivalence · TPS bench
├── 🖼️ make_cover.py               # deterministic cover generator
├── 🐳 Dockerfile                  # python:3.12-slim → python main.py demo
├── 📄 ABOUT.txt                   # exactly 350 characters
├── 👛 wallets.example.json        # template — copy to wallets.json (local only 🔒)
├── 👤 profile.example.json        # template profile
└── 🧪 tests/
    ├── test_engine.py             # 8 engine tests
    ├── test_layers.py             # 8 layer tests (wallets · SIx · council · Muse · sandbox · HoneypotX · Flow)
    ├── test_v2.py                 # 7 v2 tests (metrics · 20 features · planners · exports · dry-run)
    └── test_monad.py              # 4 Monad tests (spec · EVM equivalence · honest bench · focus)
```

---

## 🔍 Honest status

- 🌱 Seed catalog of 24 programmes — status **verify-live**: the official page is the final word on dates and rewards.
- 📵 Live calls: **0**. The Gemini door is key-gated and **not verified-live**.
- ✍️ No wallet is ever signed with, 🌱 no seed phrase is ever requested, 🤥 no entry is ever claimed as live-submitted.
- ✅ Verified locally before every push: `main.py checks` PASS · pytest **27/27**.
- 🌟 v2: tracked metrics on all 24 programmes (participants · trust · days tracked) + 20 implemented features — see the two v2 sections above.
- 🟣 v3: Monad layer merged — MON, 10,000 TPS *stated by Monad* (the local `tps` bench is a simulation and says so), ETH/EVM equivalence wired into the wallet merge.
