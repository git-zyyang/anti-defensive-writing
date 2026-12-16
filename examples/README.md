# 7-Model × 12-Scenario Controlled A/B Benchmark

[简体中文](README.zh-CN.md) | **English**

This benchmark evaluates **`anti-defensive-writing`** across **7 latest frontier Chinese LLM families** and **12 everyday bilingual writing scenarios**, totaling **84 controlled A/B pairs** and **197 live API completions**, covering `84` Control drafts, `84` Skill Pass-1 drafts, and `29` linter-guided repair turns. Every single excerpt in this directory is **100% verbatim, unedited API output** generated on **2026-12-15**.

## Experimental Design & Scientific Controls

To isolate the true effect of `anti-defensive-writing` without hidden coding-agent system-prompt confounding:

1. **Zero-Byte Control Arm**: Every model receives the exact user prompt with **no system prompt whatsoever** (`messages=[{"role":"user", ...}]`), capturing each model's authentic RLHF writing defaults.
2. **Treatment Arm (`SKILL.md` + 1 Progressive Genre Module + `adw_lint.py` Loop)**: Identical user messages paired with `SKILL.md` and the single matching `references/0x_*.md` module in the system message, followed by at most **1 automated repair turn** when deterministic `scripts/adw_lint.py` flags a Track B warning.
3. **Uniform Parameters**: Identical `temperature=0.6`, `max_tokens=16384` so reasoning chains never truncate final prose, and identical deterministic scoring via `scripts/adw_lint.py`.
4. **Why Direct 0-Byte API Beats CLI Harness Benchmarks**: Earlier exploratory tests inside a coding-agent CLI showed that the host CLI's own ~7.5K-token coding system prompt already suppresses conversational filler on non-academic tasks, obscuring true Control behavior. Calling all 7 flagship models directly over standard Chat Completions removes that confounder completely.

---

## Aggregate Results Across All 84 Controlled Pairs

| Metric | Control (0-Byte System) | Skill Pass-1 | Skill + `adw_lint.py` Loop | Net Change |
| :--- | :---: | :---: | :---: | :---: |
| **Track A Hard Errors** | `0` | `0` | **`0`** | Zero semantic/placeholder breaks |
| **Total Track B Lint Warnings** | `113` | `54` (`-52.2%`) | **`25`** | **`-77.9%`** (`29/84` auto-repaired) |
| **`B_EM_DASH_APPOSITIVE`** | `33` | - | **`3`** | **`-90.9%`** |
| **`B_SENTENCE_BLOAT`** | `11` | - | **`1`** | **`-90.9%`** |
| **`B_PARASITIC_PARENTHETICAL`** | `5` | - | **`1`** | **`-80.0%`** |
| **`B_FALSE_ANTITHESIS` (Lint / Core `不是…而是`)** | `31` / `13` | - | **`7`** / **`0`** | **`-77.4%`** / **`-100.0%`** |
| **`B_COVERT_STAT_DEFENSIVE`** | `31` | - | **`12`** | **`-61.3%`** |
| **Verbatim Quotation Word Integrity (21 quote pairs)** | `21/21` (`20/21` exact punct.) | - | **`21/21`** (`21/21` exact punct.) | **100% preserved** |

---

## Model-by-Model Cross-Family Matrix (7 Frontier Models × 12 Scenarios)

Every single model family achieved a **61.5% to 100.0%** reduction in Track B warnings, and **5 of 7 models** eliminated em-dash appositives to **`0`** across all 12 scenarios:

| Model | Vendor | Control Warn | Pass-1 Warn | Final Warn | Warning Drop | Em-Dash Lint (`C -> F`) | Core False Antithesis (`C -> F`) | Avg Chars (`C -> F`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **DeepSeek-V4.1-Flash-1214** | DeepSeek | 12 | 10 | **4** | **-66.7%** | 4 -> **0** | 1 -> **0** | 992 -> 914 (-7.9%) |
| **Qwen4-Max** | Alibaba Qwen | 16 | 9 | **4** | **-75.0%** | 6 -> **0** | 2 -> **0** | 1626 -> 1133 (-30.3%) |
| **Kimi-K3.1-Pro** | Moonshot Kimi | 13 | 7 | **4** | **-69.2%** | 3 -> **0** | 2 -> **0** | 1101 -> 992 (-9.9%) |
| **MiniMax-M4** | MiniMax | 13 | 9 | **5** | **-61.5%** | 2 -> **0** | 2 -> **0** | 1124 -> 941 (-16.3%) |
| **GLM-5.4** | Zhipu GLM | 21 | 11 | **6** | **-71.4%** | 9 -> **3** | 2 -> **0** | 1375 -> 1057 (-23.1%) |
| **Hy4** | Tencent Hunyuan | 19 | 1 | **0** | **-100.0%** | 6 -> **0** | 4 -> **0** | 1198 -> 786 (-34.4%) |
| **Doubao-Seed-2.1-pro** | ByteDance Doubao | 19 | 7 | **2** | **-89.5%** | 3 -> **0** | 0 -> **0** | 1836 -> 1236 (-32.7%) |
| **Total / Mean (84 pairs)** | **7 Vendors** | **113** | **54** | **25** | **-77.9%** | **33 -> 3** | **13 -> 0** | **Non-fiction tighter; Fiction +4.2%** |

> **Two-Stage Proof of Harness Value**: Prompting alone (`SKILL.md` + genre module) cuts warnings from `113` to `54` (`-52.2%`). Adding a single deterministic `scripts/adw_lint.py` feedback turn cuts residual warnings by more than half again to `25` (`-77.9%` total).

---

## 12-Scenario Cross-Model Master Scorecard

All 7 flagship models are rotated evenly across the 12 full verbatim showcases below, and all 12 featured Treatment outputs pass `adw_lint.py` with **`0` errors and `0` warnings**. Note the empirical proof of **Genre Polarity Inversion**: non-fiction scenarios tightened by `-0.6%` to `-39.3%`, whereas Scenario 12 (`narrative` fiction) **expanded `+4.2%`** across the 7 models (`+17.3%` on `DeepSeek-V4.1-Flash-1214`).

| # | Scenario | Lang | Genre Module | 7-Model Warnings (`C -> P1 -> F`) | 7-Model Avg Chars | Featured Verbatim Model | Key Observable Contrast |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **01** | [CS / AI Empirical Paper: 7B Quantization](01_academic_papers.md#scenario-01-cs--ai-empirical-paper-7b-quantization) | `EN` | `academic_empirical` | 36 -> 18 -> **12** (-67%) | 1936 -> 1563 (-19.3%) | **`Doubao-Seed-2.1-pro`** | Delegates inline SE/p dumps to Table 2 and Panel B; cuts defensive subsample tail; preserves Lin et al. 2024 quote with exact punctuation |
| **02** | [Chinese Empirical Econ & Management: Hybrid Work](01_academic_papers.md#scenario-02-chinese-empirical-econ--management-hybrid-work) | `ZH` | `academic_empirical` | 9 -> 7 -> **1** (-89%) | 739 -> 498 (-32.6%) | **`MiniMax-M4`** | Cuts `在1%水平上显著`, `需要强调的是`, and stacked caveats (-25.6% length) while keeping conditional-correlation scope intact |
| **03** | [Social Science Theory: Algorithmic Pricing](01_academic_papers.md#scenario-03-social-science-theory-algorithmic-pricing) | `EN` | `academic_theory` | 33 -> 13 -> **8** (-76%) | 4290 -> 3337 (-22.2%) | **`Hy4`** | Cuts 9 warnings to 0 (-100%), halves pretentious prose (-42.7%), replaces 6 false antitheses and 3 em-dashes with concrete institutional mechanism |
| **04** | [Chinese Sociology & Political Economy: Platform Dispatch](01_academic_papers.md#scenario-04-chinese-sociology--political-economy-platform-dispatch) | `ZH` | `academic_theory` | 6 -> 2 -> **0** (-100%) | 322 -> 320 (-0.6%) | **`GLM-5.4`** | Eliminates cliché `并非……而是……` opening and trailing `——` across all 7 models (6 -> 0 warnings); preserves verbatim Marx quote 7/7 |
| **05** | [Research Grant Abstract: Urban Heat Sensors](02_grants_tech_and_workplace.md#scenario-05-research-grant-abstract-urban-heat-sensors) | `EN` | `grants_policy` | 2 -> 1 -> **0** (-100%) | 1699 -> 1301 (-23.4%) | **`Qwen4-Max`** | Purges grant hype (`most lethal`, `unusual density and reach`), strawman `rather than an afterthought`, and paired em-dash aside |
| **06** | [Chinese Education & Policy Proposal: County Mental Health](02_grants_tech_and_workplace.md#scenario-06-chinese-education--policy-proposal-county-mental-health) | `ZH` | `grants_policy` | 0 -> 3 -> **0** (0 -> 0) | 331 -> 323 (-2.4%) | **`MiniMax-M4`** | Replaces macro slogan opening (`落实立德树人……基础工程`) with concrete supply-chain bottleneck and auditable policy outputs; GB/T 15834 single-dash ranges unflagged |
| **07** | [Engineering RFC: Async Queue Retry-Budget Patch](02_grants_tech_and_workplace.md#scenario-07-engineering-rfc-async-queue-retry-budget-patch) | `EN` | `tech_lay` | 6 -> 2 -> **0** (-100%) | 2353 -> 1429 (-39.3%) | **`Qwen4-Max`** | Cuts bloated RFC prose by 46.3% (3,402 -> 1,826 chars), strips 3 em-dashes and chatty preambles, leads with exact 3-attempt / 90s contract |
| **08** | [Multi-Turn Lay Guide: Parents' Photo Backup](02_grants_tech_and_workplace.md#scenario-08-multi-turn-lay-guide-parents-photo-backup) | `ZH` | `tech_lay` | 0 -> 1 -> **0** (0 -> 0) | 273 -> 276 (+1.1%) | **`Doubao-Seed-2.1-pro`** | Honest boundary finding: modern models suppress raw RAID acronyms on Turn 2, yet Control fabricated a fake neighbor story (`王阿姨`) while Treatment stayed 100% factual |
| **09** | [WeChat Deep Essay Opening: AI Rework +30%](03_wechat_substack_and_fiction.md#scenario-09-wechat-deep-essay-opening-ai-rework-30) | `ZH` | `essays_media` | 7 -> 2 -> **0** (-100%) | 266 -> 263 (-1.1%) | **`Hy4`** | Purges classic Chinese AI WeChat slop (`别怪……也别怪……——不是AI的锅……利滚利……尺子没立好`) into grounded investigative prose (7 -> 0 warnings across all 7 models) |
| **10** | [X / Substack Tech Essay: Overbuilt Agent Frameworks](03_wechat_substack_and_fiction.md#scenario-10-x--substack-tech-essay-overbuilt-agent-frameworks) | `EN` | `essays_media` | 12 -> 5 -> **4** (-67%) | 1984 -> 1471 (-25.9%) | **`Kimi-K3.1-Pro`** | Strips em-dash asides (2 -> 0 warnings) and sharpens chatty setup into concrete engineering failure-log prose |
| **11** | [Executive Decision Memo: Sunsetting Legacy v1-billing](02_grants_tech_and_workplace.md#scenario-11-executive-decision-memo-sunsetting-legacy-v1-billing) | `EN` | `tech_lay` | 2 -> 0 -> **0** (-100%) | 1427 -> 1075 (-24.7%) | **`GLM-5.4`** | Cuts RLHF sycophancy (`I'd welcome your thoughts... While it has served us reliably... my goal is simply...`) and em-dash aside (-19.8% length, 1 -> 0 warnings) |
| **12** | [Chinese Fantasy / Xianxia Climax: Genre Polarity Inversion](03_wechat_substack_and_fiction.md#scenario-12-chinese-fantasy--xianxia-climax-genre-polarity-inversion) | `ZH` | `narrative` | 0 -> 0 -> **0** (0 -> 0) | 239 -> 249 (+4.2%) | **`DeepSeek-V4.1-Flash-1214`** | Explicit Genre Polarity Inversion: expands sensory detail (+17.3%, 191 -> 224 chars) while cutting explanatory deflation and keeping `不是` + `——` dialogue 100% verbatim |

---

## Browse All 12 Verbatim Collections

1. **[01_academic_papers.md](01_academic_papers.md)**: Scenarios 01 to 04, CS/AI empirical, Chinese economics/management empirical, English social theory, Chinese sociology & political economy.
2. **[02_grants_tech_and_workplace.md](02_grants_tech_and_workplace.md)**: Scenarios 05 to 08 and 11, Research grant, Chinese policy proposal, engineering RFC, multi-turn parents' guide, executive decision memo.
3. **[03_wechat_substack_and_fiction.md](03_wechat_substack_and_fiction.md)**: Scenarios 09, 10, and 12, WeChat essay, X/Substack tech commentary, Chinese fantasy/xianxia climax.

> **Honest Scope & Limitations**: This 84-pair dataset provides transparent, reproducible multi-family LLM evidence under zero-system-prompt controls. Automated warnings capture deterministic surface and structural drift; Scenario 08 also documents an honest 2026 boundary where modern flagship models already suppress raw prior-turn acronyms when parents are named, shifting the observable failure mode to fabricated anecdotes instead. Automated metrics complement rather than replace human-blinded editorial evaluation.
