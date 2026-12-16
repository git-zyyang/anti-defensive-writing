# Linguistic, Rhetorical, and LLM Alignment Foundations

Why do large language models systematically produce defensive disclaimers, bureaucratic nominalizations, hollow rhetorical boosters, and erratic overcorrections when instructed to "sound human"? Surface word-ban lists treat symptoms without diagnosing mechanisms. This reference grounds every editing rule in six verified empirical pillars and specifies **where each theory breaks** so agents never over-apply academic heuristics.

---

## Pillar 1: Pragmatics, Politeness Theory & Metadiscourse

### Primary Scholarship
- **Brown & Levinson (1987)**, *Politeness: Some Universals in Language Usage* ([Crossref Record](https://api.crossref.org/works/10.1017/CBO9780511813085)): Assertions about contested topics operate as potential **Face-Threatening Acts (FTAs)**. Speakers deploy **Negative Politeness** (hedging, pre-emptive apologies, minimizing imposition) to protect social territory.
- **Ken Hyland (1998, 2005)**, *Boosting, hedging and the negotiation of academic knowledge* ([DOI: 10.1515/text.1.1998.18.3.349](https://doi.org/10.1515/text.1.1998.18.3.349)) and *Metadiscourse*: Splits interactional stance into **Hedges** (withholding full commitment) and **Boosters** (closing down alternatives, e.g., *clearly*, *fundamentally*, *undoubtedly*, `彻底`, `精准`, `全方位`).

### Operational Separation (The Tri-Partite Hedge Rule)
Naive anti-defensive rules ban hedges by counting them ("at most one hedge per claim"). That rule fails because three distinct linguistic functions look similar on the surface:

1. **Epistemic Modality (Certainty Calibration)** — *may*, *suggests*, *indicates*, `可能`, `表明存在关联`: Calibrates truth probability to the strength of empirical evidence. **KEEP when evidence-backed.**
2. **Scope / Degree Qualification (Propositional Precision)** — *partially*, *across urban districts*, *under fixed exchange rates*, `部分地`, `在含金矿床格网中`: Restricts where or how strongly the mechanism operates. **KEEP whenever removing it alters truth conditions.**
3. **Negative-Politeness Facework (Defensive Padding)** — *"We do not claim to resolve all debates..."*, *"It should be cautiously noted that..."*, `这并不是说`, `需要指出的是`, `不可据此认为`: Wards off an imagined critic without adding truth conditions. **CUT.**

Simultaneously, **Booster Inflation** (*profoundly underscores*, *fundamentally reshapes*, `深刻彰显`, `全方位赋能`) is the mirror-image distortion of excessive hedging: it performs fake conviction where concrete evidence is missing.

### Paragraph-Density Separation: Negative Disavowal Clusters (`否定免责簇`)
In both Chinese and English LLM prose, defensive facework rarely appears solely as `We do not claim` or `不是……而是……`. More frequently, models assemble a **Negative Disavowal Cluster** across one paragraph using phrases such as `不能证明`, `不足以说明`, `不代表`, `不等于`, `不意味着`, `并非`, `尚不能确定`, `只能说明`, `更准确地说`, or English `cannot prove`, `does not imply`, `does not constitute`, `not necessarily`.

Banning individual tokens like `不能`, `并非`, or `does not prove` triggers severe Goodhart false positives on legitimate technical or scientific boundaries (for example, `"A worker timeout does not prove your service skipped the work"`). `scripts/adw_lint.py` therefore splits detection into **two precision layers**:
1. **High-SNR Single-Hit Disavowals (`B_OVERT_DEFENSIVE`)**: Explicit meta-disavowal formulas (`cannot be taken as proof`, `does not necessarily imply`, `不能仅凭`, `不能断言`, `不足以说明`, `只能说明`, `更准确地说`) fire immediately.
2. **Paragraph-Density Cluster Gate (`B_NEGATIVE_DISAVOWAL_CLUSTER`)**: Borderline negative predicates (`cannot prove`, `does not prove`, `不能证明`, `不代表`, `不等于`, `并非`, `尚不能确定`) are **permitted once** for genuine Toulmin rebuttals, but fire an advisory diagnostic whenever **2 or more** cluster inside a single non-narrative paragraph.

### Where Theory Breaks
Disciplinary norms systematically shift acceptable hedge and booster baselines. Humanities and qualitative sociology use higher epistemic framing density than physics or engineering specs; legal, medical, and financial compliance documents carry statutory disclaimers whose removal creates real liability. Never strip domain-mandated legal, safety, or statistical uncertainty disclosures.

---

## Pillar 2: Grice's Cooperative Principle & Conversational Implicature

### Primary Scholarship
- **H. P. Grice (1975)**, *Logic and Conversation* ([Crossref Record](https://api.crossref.org/works/10.1163/9789004368811_003)): Cooperative communication obeys four maxims: **Quantity** (be as informative as required, no more and no less), **Quality** (have adequate evidence), **Relation** (be relevant), and **Manner** (be brief and orderly).

### Operational Diagnosis
- **False Antithesis / Strawman Negation** (*"This is not about X, it is about Y"*, `不是……而是……`, `并非……而是……`): When nobody asserted X, negating X violates the Maxim of Quantity and triggers an unwanted conversational implicature, forcing the reader to waste cognitive effort wondering who argued X.
- **Process Narration & Textbook Truisms** (*"We verified data alignment across tables"*, *"ROA measures firm profitability"*): Violates Quantity and Relation by reporting internal workflow logs or domain basics to expert readers.
- **Stacked Disclaimers**: Violates Manner (prolixity) and signals low writer confidence even when the underlying evidence is solid.

### Where Theory Breaks
Contrastive negation is **legitimate and high-value** when directly refuting a real competing hypothesis, overturning a cited consensus, or contrasting two explicitly analyzed mechanisms in the same study. Never mechanically delete genuine argumentative contrasts; test whether the negated claim actually exists in the literature or reader expectation.

---

## Pillar 3: Argumentation Layout (Toulmin) & Rhetorical Structure Theory

### Primary Scholarship
- **Stephen E. Toulmin (1958/2003)**, *The Uses of Argument* ([DOI: 10.1017/CBO9780511840005](https://doi.org/10.1017/CBO9780511840005)): Separates practical argument into six roles: **Claim**, **Grounds (Data)**, **Warrant** (why the data support the claim), **Backing**, **Qualifier**, and **Rebuttal** (conditions under which the claim ceases to hold).
- **William C. Mann & Sandra A. Thompson (1988)**, *Rhetorical Structure Theory* ([DOI: 10.1515/text.1.1988.8.3.243](https://doi.org/10.1515/text.1.1988.8.3.243)): Distinguishes **Nucleus** (core proposition) from **Satellite** (supporting evidence, concession, elaboration).

### Operational Diagnosis
Defensive writing commits two structural errors in Toulmin space:
1. **Conflating Rebuttal with Unasked Disclaimer**: Real rebuttals specify concrete identification conditions (*"The estimate holds only where statutory bonds remain unindexed"*). Unasked disclaimers apologize vaguely (*"While no single dataset is perfect, this study offers preliminary insights"*).
2. **Replacing Missing Warrants with Caveats**: When an LLM lacks the concrete mechanism linking data to claim, it pads the gap with defensive hedging instead of supplying the warrant. Cutting the defensive tail without restoring the warrant leaves a brittle jump from fact to assertion.

### Where Theory Breaks
Toulmin's six-part schema governs **contestable inferential arguments**. Narrative fiction, operational procedures, lyric essays, and straightforward factual chronologies do not require explicit warrants or rebuttals in every paragraph; forcing Toulmin logic onto fiction causes explanatory deflation.

---

## Pillar 4: Systemic Functional Linguistics (Grammatical Metaphor & Register)

### Primary Scholarship
- **M. A. K. Halliday & J. R. Martin (1993)**, *Writing Science: Literacy and Discursive Power* ([Routledge Catalog](https://www.routledge.com/Writing-Science-Literacy-and-Discursive-Power/Halliday-Martin/p/book/9780750700450)): Analyzes **Grammatical Metaphor** (especially **Nominalization**, turning processes into nouns) and **Register Theory** across **Field** (subject matter), **Tenor** (writer–reader social relation), and **Mode** (channel and discourse organization).

### Operational Diagnosis
1. **Functional vs. Actor-Erasing Nominalization**: Academic prose legitimately uses nominalization to encapsulate a previously explained process so it can serve as the grammatical subject of the next step (*"This divergence slows capital reallocation"*). Bureaucratic "reportese" (`报告腔`) stacks unanchored abstract nouns (*"involves the synergistic optimization of strategic empowerment dynamics"*, `涉及战略投入与机制协同之间的复杂联系`), erasing **Agent**, **Action**, and **Patient**.
   - **Test**: Can a reader recover *who did what to whom* from the sentence or prior clause? If yes, keep the construct; if no, unpack into an explicit actor and concrete verb.
2. **Register-Altitude Drift & Session-Echo Bias**:
   - **Engineering / Accounting Drop in Social Science**: Injecting granular software API flags or two-decimal quarterly accounting notes into a macro political-economy abstract violates **Field** altitude.
   - **Session-Echo Bias**: Carrying prior high-density technical jargon (econometric acronyms, OOXML internals) into a lay-audience guide violates **Tenor**.
   - **De-AI Colloquial Collapse**: Stripping formal academic syntax into casual blog chatter violates **Mode** and **Tenor**.

### Where Theory Breaks
Technical terminology is not bureaucratic nominalization. Standard domain constructs (`cost stickiness`, `fiscal decentralization`, `资本有机构成`, `外部独立鉴证`) pack verified theoretical definitions and must never be paraphrased into vague everyday synonyms.

---

## Pillar 5: Information Structure, Stress Position & QUD

### Primary Scholarship
- **George D. Gopen & Judith A. Swan (1990)**, *The Science of Scientific Writing* ([JSTOR](https://www.jstor.org/stable/29774235)): Readers expect familiar context in the **Topic Position** (clause opening) and new, high-weight conclusions in the **Stress Position** (clause ending).
- **Manfred Krifka (2008)**, *Basic Notions of Information Structure* ([PDF](https://real.mtak.hu/55105/1/aling.55.2008.3-4.2.pdf)): Formalizes **Givenness**, **Focus**, **Topic**, and **Question Under Discussion (QUD)**.

### Operational Diagnosis
- **Stress-Position Hijacking**: Appending a defensive clause, a 60-character parenthetical explanation, or a double em-dash aside to the end of a strong claim pushes the core finding out of the stress position and forces the reader to remember the caveat instead of the conclusion.
- **True Redundancy vs. Given-New Chaining**: Mentioning a finding twice is **effective chaining** when the second mention sits in Topic Position as the launchpad for a new QUD. Repetition is **true redundancy** only when fact, QUD, and inference all repeat unchanged (such as prose reciting every cell of the adjacent regression table).
- **Paragraph & Section Isomorphism**: Repeating identical 3-paragraph (`N×3`) scaffolding across every subsection turns discourse progression into mechanical template filling.

### Where Theory Breaks
English and Chinese diverge in Topic–Focus geometry. Chinese is a **topic-prominent language** that frequently fronts contrastive focus or temporal/institutional framing before the main verb (`在含金矿床格网中，金价上涨驱动……`). Never mechanically force English SVO end-focus rules onto natural Chinese topic–comment sentences.

---

## Pillar 6: LLM Post-Training Alignment & Overcorrection Dynamics

### Primary Scholarship
- **Sharma et al. (ICLR 2024)**, *Towards Understanding Sycophancy in Language Models* ([arXiv:2310.13548](https://arxiv.org/abs/2310.13548); [Anthropic Research](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models)): RLHF preference models reward agreeable, hedged, critic-appeasing responses over direct, truthful ones.
- **Kirk et al. (ICLR 2024)**, *Understanding the Effects of RLHF on LLM Generalisation and Diversity* ([arXiv:2310.06452](https://arxiv.org/abs/2310.06452)) & **Verbalized Sampling (2025)** ([arXiv:2510.01171](https://arxiv.org/abs/2510.01171)): Preference tuning sharpens output distributions around typicality attractors, compressing stylistic diversity.
- **Kobak et al. (2025)**, *Delving into LLM-assisted writing in biomedical publications through excess vocabulary* (*Science Advances*, [arXiv:2406.07016](https://arxiv.org/abs/2406.07016)): Documents massive post-2022 surges in stylistic excess words (*delves*, *underscores*, *showcasing*) concentrated heavily in discussion and framing sections.
- **Chakrabarty et al. (CHI 2024)**, *Art or Artifice? Large Language Models and the False Promise of Creativity* ([arXiv:2309.14556](https://arxiv.org/abs/2309.14556)): Shows LLM outputs lag professional writers 3x–10x on deep creative criteria **and** that LLM self-scoring rubrics fail to correlate positively with human expert assessments.
- **Anthropic (2024)**, *Scaling Monosemanticity* ([Transformer Circuits](https://transformer-circuits.pub/2024/scaling-monosemanticity/)): High-precision domain concepts steer latent representations far more accurately than vague stylistic adjectives like "sound natural."

### Operational Engineering Implications
1. **Why Prompt-Only Rules Decay (Relapse)**: Expansion, translation, and cross-model polishing pull prose back toward the model's RLHF typicality attractor. Only a **version-anchored pre/post diff check** catches silent relapse.
2. **Why Single-Loop Banned-Word Linters Backfire (Goodhart's Law)**: When surface style regexes share a hard exit-1 gate with real bugs, models game the checker by deleting legitimate epistemic qualifiers, stripping logical connectives into 15-character telegraphic fragments, or swapping accurate domain terms for awkward colloquialisms.
3. **Why LLM Self-Scoring Fails**: Following Chakrabarty et al. (2024) and the Trust Inverted Pyramid ([pstack/correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)), verification must rely on **deterministic invariant checks** (Track A) plus **structured candidate inspection and human/exemplar benchmarking** (Track B), never self-assigned 45/50 rubric grades.

### Where Theory Breaks
Deterministic lexical and structural checks cannot evaluate truth, originality, or deep argumentative elegance. They serve as high-precision seatbelts and diagnostic radar, never as a substitute for reading the revised prose end-to-end against real domain exemplars.
