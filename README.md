# Anti-Defensive Writing

### Linguistics-Grounded, Bilingual (EN / ZH) Writing Discipline & Deterministic Anti-Relapse Harness for AI Agents

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Agent Skill: SKILL.md](https://img.shields.io/badge/Agent_Skill-SKILL.md-blue.svg)](SKILL.md)
[![Languages: EN / ZH](https://img.shields.io/badge/Languages-English_%7C_%E4%B8%AD%E6%96%87-blueviolet.svg)](README.zh-CN.md)
[![Python: 3.9+ Zero Deps](https://img.shields.io/badge/Python-3.9%2B_Stdlib_Only-orange.svg)](scripts/adw_lint.py)

**English** | [简体中文](README.zh-CN.md)

---

## Why Another Anti-Defensive Writing Skill?

Ask any modern LLM to write or revise an academic paper, proposal, technical spec, or essay, and the same alignment-trained tics appear immediately: pre-emptive apologies, stacked hedges, strawman *"not X, but Y"* contrasts, actor-erasing abstractions, and trailing escape hatches.

Existing prompt-only skills on GitHub and X already pointed out these surface symptoms. In sustained bilingual writing practice, however, **prompt-only rules and banned-word checklists hit four hard ceilings**:

1. **Goodhart Overcorrection**: Hard-banning hedges or sentence markers makes models game the rule by deleting valid scientific scope, stripping logical warrants into choppy 15-character telegraphic fragments, or sliding scholarly prose into casual slang.
2. **Post-Edit Relapse**: Even when an initial draft looks clean, expanding a section, translating across languages, or passing the text to a second model for polishing reliably pulls defensive disclaimers and AI boosters right back in.
3. **False Positives on Healthy Prose**: Naive regex checkers flag words inside direct quotations, butcher calibrated epistemic uncertainty (*"indicates"*, *"across urban districts"*), and flatten narrative fiction by enforcing academic restraint.
4. **Private Overfitting**: Personal writing workflows mix universal editing judgment with author-specific quirks, local file paths, and journal house rules that cannot travel cleanly across teams or open-source users.

**`anti-defensive-writing`** rebuilds the skill from first principles using **six pillars of primary linguistics and LLM alignment scholarship**, **three-stage Reframe compilation**, and a **zero-dependency dual-track Python verification harness**.

![Six-Petal Negative Disavowal Diagnostic Rosette](assets/negative_disavowal_rosette_en.png)

---

## Five Structural Innovations

| Innovation | What Existing Prompt-Only Skills Do | What This Repository Adds |
| :--- | :--- | :--- |
| **1. Six-Pillar Linguistic & LLM Spine** | Ad-hoc lists of "AI tells" and generic hedge counts | Grounded in Hyland metadiscourse, Brown & Levinson politeness, Grice maxims, Toulmin warrants, Halliday nominalization/register, Gopen & Swan stress position + Krifka QUD, and RLHF sycophancy/excess-vocabulary papers, each paired with explicit **Where Theory Breaks** limits |
| **2. Dual-Track Non-Goodhart Linter** | Prompt-only self-grading or single-exit regex blacklists that flag direct quotes | Zero-dependency `scripts/adw_lint.py` masks quotes, code, math, and URLs first, splits **Track A Hard Invariants** exiting `1` on quote tampering, dropped numbers, causal upgrades, placeholders, or path leaks from **Track B Diagnostic Signals** exiting `0`, and uses paragraph-density clustering `B_NEGATIVE_DISAVOWAL_CLUSTER` so a single legitimate negation passes while stacked disavowal piles fire cleanly |
| **3. Pre/Post Semantic-Preservation & Relapse Diff** | Single-pass static review | `--diff before.md after.md` catches both newly injected defensive relapse after expansion or cross-model polishing and accidental semantic erosion such as altered quotes, missing numbers, or uncalibrated causal upgrades |
| **4. Bilingual (EN/ZH) Progressive 6-Genre Routing + Fiction Inversion** | One-size-fits-all English prose rules | Lean core `SKILL.md` under 900 tokens routes to **1-of-6 progressive bilingual profiles** covering `academic_empirical`, `academic_theory`, `grants_policy`, `tech_lay`, `essays_media`, and `narrative`, including explicit **genre polarity inversion** so fiction keeps sensory momentum |
| **5. Dependency-Inverted Overlay + Four-Quadrant Do-No-Harm Suite** | Cherry-picked before/after examples only; hardcoded personal setups | Clean MIT core plus pluggable `--overlay` JSON contract where overlays can never disable Track A truth invariants, paired with zero-plaintext-prompt hooks for Claude Code, Codex, Antigravity, and Cursor and an automated **four-quadrant regression suite** verifying **0% Track A false positives on Keep-As-Is prose** |

---

## Honest Comparison With Existing Open-Source Writing Skills

We deeply respect the open-source projects and community posts that pioneered this space. This matrix states concrete scope differences factually:

| Project | Primary Focus | Deterministic Linter & Quote Masking | Pre/Post Relapse & Semantic Diff | Bilingual EN + ZH First-Class | Genre Polarity Inversion (Incl. Fiction) | Private Overlay + Zero-Plaintext Hooks | License |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **[Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing)** | Academic & technical anti-defensive posture | No | No | Partial | No | No | MIT |
| **[Simon-Chng/anti-defensive-writing](https://github.com/Simon-Chng/anti-defensive-writing)** | English academic manuscripts & rebuttals | No | No | EN only | No | No | MIT |
| **[blader/humanizer](https://github.com/blader/humanizer)** | General AI-sign cleanup (Wikipedia catalog) | No | No | EN primary | Partial | No | MIT |
| **[hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)** | Surface slop removal & 5-dim self-rubric | No | No | EN only | No | No | MIT |
| **[larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)** | Empirical Chinese AI-tone measurement | Regex scripts | No | ZH primary | Partial | No | CC BY-NC 4.0 (v2) |
| **`anti-defensive-writing` (This Repo)** | **Linguistics-grounded full-stack anti-defensive & anti-distortion harness** | **Yes (Dual-Track AST-masked)** | **Yes (`--diff`)** | **Yes (EN + ZH)** | **Yes (6 Progressive Genres)** | **Yes (4 Clients + `--overlay`)** | **MIT (Clean-Room)** |

---

## 7-Model × 12-Scenario Controlled A/B Benchmark (84 Pairs, Unedited)

To measure true cross-family impact with zero hidden-prompt confounding, we ran **84 controlled A/B pairs** totaling **197 live API completions** across **7 latest frontier Chinese models** and **12 universal bilingual scenarios** spanning CS/AI papers, social sciences, research grants, engineering RFCs, multi-turn parents' guides, WeChat essays, X/Substack commentary, executive memos, and fantasy fiction. Control arms used a **0-byte system prompt**; Treatment arms loaded `SKILL.md` plus the single matching genre profile, followed by at most 1 repair turn when `scripts/adw_lint.py` flagged a Track B warning. Across all 84 pairs, Track B warnings dropped from **`113`** in Control to **`54`** on Skill Pass-1 (`-52.2%`), and to **`25`** after the deterministic `adw_lint.py` repair loop (**`-77.9%`** total). Em-dash appositive warnings fell **`-90.9%`** (`33 -> 3`), sentence bloat fell **`-90.9%`** (`11 -> 1`), core false antithesis fell **`-100.0%`** (`13 -> 0`), and all **`21 / 21`** quotation-bearing Treatment outputs preserved verbatim quotations with zero Track A hard errors.

| Model | Vendor | Control Warn | Pass-1 Warn | Final Warn | Drop | Em-Dash (`C -> F`) | Avg Chars (`C -> F`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Hy4`** | Tencent Hunyuan | `19` | `1` | **`0`** | **`-100.0%`** | `10 -> 0` | `1,198 -> 786` (`-34.4%`) |
| **`Doubao-Seed-2.1-pro`** | ByteDance Doubao | `19` | `7` | **`2`** | **`-89.5%`** | `8 -> 0` | `1,836 -> 1,236` (`-32.7%`) |
| **`Qwen4-Max`** | Alibaba Qwen | `16` | `9` | **`4`** | **`-75.0%`** | `15 -> 1` | `1,626 -> 1,133` (`-30.3%`) |
| **`GLM-5.4`** | Zhipu GLM | `21` | `11` | **`6`** | **`-71.4%`** | `18 -> 7` | `1,375 -> 1,057` (`-23.1%`) |
| **`Kimi-K3.1-Pro`** | Moonshot Kimi | `13` | `7` | **`4`** | **`-69.2%`** | `4 -> 0` | `1,101 -> 992` (`-9.9%`) |
| **`DeepSeek-V4.1-Flash-1214`** | DeepSeek | `12` | `10` | **`4`** | **`-66.7%`** | `6 -> 0` | `992 -> 914` (`-7.9%`) |
| **`MiniMax-M4`** | MiniMax | `13` | `9` | **`5`** | **`-61.5%`** | `3 -> 2` | `1,124 -> 941` (`-16.3%`) |
| **Total (84 Pairs)** | **7 Frontier Families** | **`113`** | **`54`** | **`25`** | **`-77.9%`** | **`33 -> 3` lint** | **Non-fiction tighter; Fiction `+4.2%`** |

### Four Verbatim Contrast Highlights

| Domain & Featured Model | Control Arm (`0`-Byte System) | Treatment Arm (`anti-defensive-writing`) |
| :--- | :--- | :--- |
| **CS / AI Paper** (`Doubao-Seed-2.1-pro`, `5 -> 0` warn) | Dumps `(SE = 0.0412, p = 0.0003)` inline and closes with an apologetic subsample hedge: `limits the strength of conclusions... without additional targeted evaluation` | Delegates full diagnostics to Table 2 and Panel B, states exact `>16k` scope positively, and preserves the Lin et al. 2024 quotation with exact punctuation |
| **WeChat Deep Essay** (`Hy4`, `1 -> 0` warn, `-17.6%` chars) | Peak Chinese AI-slop clichés: `别怪模型，也别怪提示词——这多出的三成不是 AI 的锅，是我们把管理欠账交给了机器利滚利……尺子没立好` | Grounded investigative opening tracing the 14-team finding directly: `工具把初稿变快了，也把没写清的口径一起变快了。` |
| **Engineering RFC & VP Memo** (`Qwen4-Max` & `GLM-5.4`, `0` warn) | RFC bloated to `3,402` chars with `3` em-dash asides; VP Memo opens with upward flattery and retreats at the close | RFC cut **`-46.3%`** (`1,826` chars) leading straight with the 3-attempt / 90-second contract; VP Memo cuts **`-19.8%`** with concrete migration dates |
| **Fantasy Novel Climax** (`DeepSeek-V4.1-Flash-1214`, `narrative`) | `191` chars with narrator explanation (`——十年外门寒士的沉默，此刻都压在他一个人肩头`) | **Genre Polarity Inversion** expands **`+17.3%`** (`224` chars) with concrete physical tension (`碎屑打在铜锣上噼啪作响`, `火盆齐齐矮了半寸`) while keeping `不是` and `——` inside dialogue 100% verbatim |

Browse the full scorecard and all 12 unedited multi-model transcripts in [examples/README.md](examples/README.md): [01 Academic Papers](examples/01_academic_papers.md) · [02 Grants, Tech & Workplace](examples/02_grants_tech_and_workplace.md) · [03 WeChat, Substack & Fiction](examples/03_wechat_substack_and_fiction.md).

---

## Six-Pillar Linguistic & Alignment Spine

The core operational kernel (`SKILL.md`) stays lean for low-overhead everyday use. Full scholarly citations and failure boundaries live in [references/00_linguistic_and_llm_foundations.md](references/00_linguistic_and_llm_foundations.md):

1. **Pragmatics, Politeness & Metadiscourse** (Brown & Levinson, 1987; Hyland, 1998, 2005): Splits *epistemic certainty* and *scope degree* (keep) from *negative-politeness facework* and *booster inflation* (cut).
2. **Cooperative Principle** (Grice, 1975): Diagnoses strawman *"not X, but Y"* negations, process narration, and textbook truisms as Quantity and Relation violations while preserving real literature contrasts.
3. **Argumentation & Discourse Structure** (Toulmin, 1958; Mann & Thompson, 1988): Protects **Warrants** and **Rebuttals** while pruning unasked disclaimers.
4. **Systemic Functional Linguistics** (Halliday & Martin, 1993): Distinguishes anaphoric/construct nominalization (keep) from actor-erasing bureaucratic shells (unpack), and enforces Field/Tenor/Mode register altitude.
5. **Information Structure & QUD** (Gopen & Swan, 1990; Krifka, 2008): Protects sentence stress positions from parenthetical/disclaimer hijacking while respecting Chinese topic-prominent fronting.
6. **LLM Alignment & Evaluation Science** (Sharma et al., ICLR 2024; Kirk et al., ICLR 2024; Chakrabarty et al., CHI 2024; Kobak et al., *Science Advances* 2025; Verbalized Sampling, 2025): Explains RLHF hedging attractors, cross-model relapse, Goodhart backfire, and why deterministic invariants beat LLM self-scoring rubrics.

---

## Quickstart

### 1. Install as an Agent Skill

Clone the repository once, then link or point your agent client at the repo root (which ships a standard root `SKILL.md`):

```bash
git clone https://github.com/git-zyyang/anti-defensive-writing.git
```

- **Claude Code**: Symlink into `~/.claude/skills/anti-defensive-writing`; see the optional hook adapter in [hooks/claude-code/README.md](hooks/claude-code/README.md).
- **Codex CLI**: Symlink into `~/.codex/skills/anti-defensive-writing`; see the optional hook adapter in [hooks/codex/README.md](hooks/codex/README.md).
- **Antigravity**: Symlink into `~/.agents/skills/anti-defensive-writing` or `<workspace>/.agents/skills/anti-defensive-writing`; see the optional hook adapter in [hooks/antigravity/README.md](hooks/antigravity/README.md).
- **Cursor**: Copy [hooks/cursor/anti-defensive-writing.mdc](hooks/cursor/anti-defensive-writing.mdc) into `.cursor/rules/`; see [hooks/cursor/README.md](hooks/cursor/README.md).

### 2. Run the Zero-Dependency Dual-Track Linter

Requires only Python 3.9+ standard library:

```bash
# Single-file check (auto-detects EN, ZH, or bilingual mixed prose)
python3 scripts/adw_lint.py draft.md --lang auto --genre academic_empirical

# Pre/post semantic preservation + defensive relapse diff check
python3 scripts/adw_lint.py --diff before.md after.md --lang auto --genre academic_empirical

# Strict house style via private overlay (never weakens Track A truth invariants)
python3 scripts/adw_lint.py draft.md --genre grants_policy --overlay my_overlay.json --json
```

### 3. Run the Four-Quadrant Do-No-Harm Benchmark & Release Hygiene Audit

Current verified baseline on the included synthetic bilingual suite: **59 / 59 unit & adversarial tests passing**, with **0 Track A hard errors and 0 Track B false alarms** across all four Keep-As-Is healthy prose fixtures covering English empirical, Chinese empirical, English narrative, and Chinese narrative drafts.

```bash
# Run full automated regression suite (true positives, over-edits, relapse diffs, Keep-As-Is exemplars)
python3 -m unittest discover -s tests -v

# Verify clean-room MIT hygiene, zero path/privacy leaks, link integrity, and SKILL.md token budget
python3 scripts/audit_release_hygiene.py .
```

---

## Repository Layout

```text
anti-defensive-writing/
├── LICENSE                                  # MIT License (Copyright 2026 木易Muyiz)
├── README.md                                # English documentation
├── README.zh-CN.md                          # Chinese documentation
├── ACKNOWLEDGMENTS.md                       # Upstream open-source credits, primary citations & Clean-Room statement
├── SKILL.md                                 # Lean operational core (< 900 tokens)
├── assets/
│   ├── negative_disavowal_rosette_en.png    # Six-petal negative disavowal diagnostic rosette (EN)
│   └── negative_disavowal_rosette_zh.png    # Six-petal negative disavowal diagnostic rosette (ZH)
├── examples/
│   ├── README.md                            # 7-model x 12-scenario controlled A/B benchmark index (EN)
│   ├── README.zh-CN.md                      # 7-model x 12-scenario controlled A/B benchmark index (ZH)
│   ├── 01_academic_papers.md                # Scenarios 01-04: CS/AI, empirical econ & social theory
│   ├── 02_grants_tech_and_workplace.md      # Scenarios 05-08 & 11: grants, RFC, lay guide & exec memo
│   └── 03_wechat_substack_and_fiction.md    # Scenarios 09, 10 & 12: WeChat, Substack & fantasy fiction
├── references/
│   ├── 00_linguistic_and_llm_foundations.md # Six verified linguistic & LLM alignment pillars + failure limits
│   ├── 01_academic_empirical.md             # Empirical papers (EN/ZH)
│   ├── 02_academic_theory_humanities.md     # Theory, political economy & humanities (EN/ZH)
│   ├── 03_grants_policy_proposals.md        # Grants, funding & policy briefs (EN/ZH)
│   ├── 04_tech_docs_and_lay_guides.md       # Technical docs & lay-audience guides (EN/ZH)
│   ├── 05_essays_and_public_media.md        # Essays, columns & public media (EN/ZH)
│   └── 06_narrative_and_fiction.md          # Fiction & narrative (explicit polarity inversion)
├── scripts/
│   ├── adw_lint.py                          # Zero-dep dual-track linter + --diff semantic/relapse engine
│   └── audit_release_hygiene.py             # Release privacy, link, license & token-budget audit gate
├── hooks/
│   ├── common_hook_core.py                  # Shared zero-plaintext-prompt SHA-256 hook core
│   ├── preference_ledger.template.json      # Self-evolving private preference ledger & overlay template
│   ├── claude-code/                         # Claude Code adapter
│   ├── codex/                               # Codex CLI adapter
│   ├── antigravity/                         # Antigravity adapter
│   └── cursor/                              # Cursor .mdc rule template
└── tests/
    ├── fixtures/                            # Bilingual four-quadrant synthetic benchmark fixtures
    └── test_adw_lint.py                     # Automated unit & adversarial preservation test suite
```

---

## Acknowledgments & License Hygiene

This project builds on insights shared openly across GitHub, X, and peer-reviewed scholarship. Special thanks to:

- **[Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing)** and **[Simon-Chng/anti-defensive-writing](https://github.com/Simon-Chng/anti-defensive-writing)** for pioneering anti-defensive agent skills;
- **[blader/humanizer](https://github.com/blader/humanizer)**, **[hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)**, and **[Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)** for advancing open community pattern literacy;
- **[larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)** for demonstrating empirical rigor in testing Chinese AI writing hypotheses;
- **Lauren Tan (`@poteto`)** and **[cursor/plugins/pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md)** for the three-stage cognitive compilation method and the Trust Inverted Pyramid.

Full scholarly citations and our **100% Clean-Room MIT Provenance Statement** confirming zero copied text, scripts, or proprietary corpus figures from non-commercial sources are documented in [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md).

---

## Author & License

Created and maintained by **木易Muyiz**. Released under the [MIT License](LICENSE).
