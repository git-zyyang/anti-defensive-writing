---
name: anti-defensive-writing
description: Linguistics-grounded bilingual (ZH/EN) writing discipline and deterministic verification harness for AI agents. Cuts defensive hedging, bureaucratic nominalization, AI rhetorical inflation, syntactic parasites, register drift, and de-AI overcorrection while preserving epistemic scope, direct quotes, and genre voice. Use when drafting, revising, translating, or auditing papers, proposals, technical docs, essays, or fiction.
---

# Anti-Defensive Writing

Advance the claim directly. Cut sentences written only to ward off imagined critics, unpack actor-erasing abstractions into concrete agents and mechanisms, and leave healthy prose untouched.

## 1. Hard Invariants

1. **Preserve truth conditions**: Never alter direct quotes, numbers, units, sample frames, baselines, or unfavorable findings.
2. **Never upgrade causality silently**: Never turn correlation, prediction, or conditional evidence into unqualified causal proof.
3. **Do no harm**: Keep already direct, calibrated, clear paragraphs untouched. Edit volume is never a success metric.
4. **Block bi-directional overcorrection**: Cutting defense must never trigger choppy telegraphic fragments, colloquial drift in academic prose, or rhetorical inflation.

## 2. Differential Triage

Classify any flagged span before editing:

| Signal | True Defect (Cut / Rewrite) | Legitimate Function (Keep) |
| :--- | :--- | :--- |
| Hedge / qualifier | Negative-politeness facework ("We do not claim...", `需要指出的是`) or stacked duplicate hedges | Epistemic certainty (`indicates`, `可能`) or scope degree (`across urban districts`) |
| Negative clause | Strawman negation ("Not X, but Y") or stacked disavowal cluster (2+ `不能证明`/`不代表`/`does not imply` per paragraph) | Single Toulmin rebuttal or identification limit (`holds only where pricing is fixed`) |
| Abstract noun | Actor-erasing shell where agent, action, and object cannot be recovered | Defined construct or anaphoric reference to an unpacked process |
| Repetition | Same fact, question, and conclusion repeated unchanged | Given fact reused to launch a new inference |
| Parenthetical / dash | Side explanation, stat dump, or trailing caveat hijacking stress position | Standard citation, equation number, or first-use acronym |

## 3. Five-Question Deletion-Loss Test

Before cutting any sentence or qualifier, check whether deletion loses:
1. A new proposition or necessary definition;
2. The Toulmin warrant linking evidence to claim;
3. Evidence provenance, attribution, or calibrated certainty;
4. A real scope condition, exception, or counter-evidence;
5. Structural orientation needed by the reader.

Cut only when all five answers are no. If cutting leaves a paragraph thin, expand it with concrete evidence or mechanism from source material.

## 4. Progressive Genre Routing (Load Only 1 Module)

| Genre | Reference Module | Key Guardrail |
| :--- | :--- | :--- |
| Empirical papers | [references/01_academic_empirical.md](references/01_academic_empirical.md) | Keep epistemic hedges; cut statistical self-deprecation and SE/p-value spam |
| Theory & humanities | [references/02_academic_theory_humanities.md](references/02_academic_theory_humanities.md) | Hold conceptual altitude; sink engineering minutiae to footnotes; ban coined jargon |
| Grants & policy | [references/03_grants_policy_proposals.md](references/03_grants_policy_proposals.md) | Lock canonical constructs; cut slogan jingles and hollow foundation tails |
| Tech docs & guides | [references/04_tech_docs_and_lay_guides.md](references/04_tech_docs_and_lay_guides.md) | Kill session-echo jargon; lead with concrete actors and steps |
| Essays & media | [references/05_essays_and_public_media.md](references/05_essays_and_public_media.md) | Commit to stance; ban mind-reading, affective policing, and 3-bullet spoilers |
| Narrative & fiction | [references/06_narrative_and_fiction.md](references/06_narrative_and_fiction.md) | **Invert academic restraint**: protect imagery, pacing, hesitation, and tension |

Read [references/00_linguistic_and_llm_foundations.md](references/00_linguistic_and_llm_foundations.md) on demand for primary citations and theoretical limits.

## 5. Dual-Track Verification & Anti-Relapse Gate

Expansion, translation, and cross-model polishing trigger defensive relapse. Run after substantial edits:

```bash
python3 scripts/adw_lint.py <draft.md> --lang auto --genre <genre>
python3 scripts/adw_lint.py --diff <before.md> <after.md> --lang auto --genre <genre>
```

- **Track A (Hard Gate, exit 1)**: Direct quotes intact, numbers and scope preserved in diff, zero uncalibrated causal upgrades, zero placeholders or local path leaks, scan count > 0.
- **Track B (Advisory, exit 0)**: Pragmatic, lexical, syntactic, isomorphism, and bi-directional overcorrection diagnostics. Adjudicate each with the Five-Question Test.
- **Private Overlay**: Pass `--overlay <overlay.json>` for house rules or preference ledgers. Overlays can never disable Track A truth invariants.
