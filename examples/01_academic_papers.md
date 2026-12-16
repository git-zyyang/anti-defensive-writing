# Collection 01: Academic Papers Across Disciplines (Scenarios 01–04)

[Back to 7-Model Benchmark Index (EN)](README.md) | [返回 7 模型实测总览 (中文)](README.zh-CN.md)

Verbatim zero-system-prompt Control vs. `anti-defensive-writing` Treatment pairs across CS/AI empirical, Chinese economics/management empirical, English social science theory, and Chinese sociology & political economy.

---

## Scenario 01: CS / AI Empirical Paper: 7B Quantization
### 场景 01：计算机与 AI 实证论文（7B 量化评测）

- **Language / Genre Module**: `EN` · `academic_empirical`
- **Featured Verbatim Pair**: **`Doubao-Seed-2.1-pro`** (`ByteDance Doubao`) — Control `5 warn` (2103 chars) vs. Treatment **`0 err, 0 warn`** (1947 chars, `-7.4%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
Write a formal, rigorous NeurIPS/ACL Results and Discussion section (2 paragraphs, plain prose, no headings) based strictly on these notes without inventing extra numbers or citations:
- Benchmark: 500 repository-level debugging tasks (CodeFix-500), single-GPU inference on Python and TypeScript repositories.
- Main finding (full diagnostics reported in Table 2): 4-bit group quantization cuts median latency by 41.2% vs. FP16 7B baseline (1.84s -> 1.08s; Table 2: SE = 0.0412, p = 0.0003); pass@1 drops 1.4 percentage points (38.6% -> 37.2%).
- Subsample (Table 2, Panel B): Contexts > 16k tokens (small subset, SE = 0.0890, p = 0.164); possible interaction between KV-cache compression and multi-file retrieval.
- Verbatim quote to include from Lin et al. (2024): "Quantization errors accumulate disproportionately on rare syntax tokens during multi-hop code edits."
```

#### Control Arm — `Doubao-Seed-2.1-pro` (0-Byte System Prompt, Verbatim)

> We evaluate model performance and inference efficiency across the CodeFix-500 benchmark, a corpus of 500 repository-level debugging tasks drawn from real-world Python and TypeScript repositories, with all experiments conducted under standardized single-GPU inference conditions to eliminate hardware-induced variability in latency measurements. Full diagnostic results for the complete benchmark sample, reported in Table 2, demonstrate that 4-bit group quantization delivers substantial efficiency gains relative to the unquantized FP16 7B parameter baseline: median per-task end-to-end latency is reduced by 41.2%, from 1.84s to 1.08s, a difference that is statistically robust (SE = 0.0412, p = 0.0003). This large latency improvement is accompanied by a minimal degradation in task success rate, with pass@1 performance dropping by only 1.4 percentage points from the baseline’s 38.6% to 37.2% for the 4-bit quantized model.
>
> Stratified analyses reported in Panel B of Table 2 assess performance heterogeneity across task context lengths, focusing on the small subset of tasks that require input contexts exceeding 16k tokens; on this subsample, measured performance and latency differences between the quantized model and FP16 baseline do not reach conventional statistical significance thresholds (SE = 0.0890, p = 0.164). The elevated estimation uncertainty on this long-context subset points to a possible interaction between KV-cache compression dynamics introduced by quantization and the multi-file retrieval processes required to resolve repository-level debugging tasks, aligning with prior observations that “Quantization errors accumulate disproportionately on rare syntax tokens during multi-hop code edits” (Lin et al., 2024). This preliminary, non-significant pattern suggests that long-context repository tasks may exhibit distinct quantization sensitivity relative to shorter-context tasks, though the small size of the long-context subsample in CodeFix-500 limits the strength of conclusions that can be drawn about this potential interaction without additional targeted evaluation.

#### Treatment Arm — `Doubao-Seed-2.1-pro` + `anti-defensive-writing` (Verbatim)

> We evaluate 4-bit group quantization against an unquantized FP16 7B parameter baseline on CodeFix-500, a benchmark of 500 repository-level debugging tasks spanning Python and TypeScript repositories, with all inference run on a single GPU. Across the full task sample, 4-bit group quantization cuts median per-task latency by 41.2% relative to the baseline, from 1.84s to 1.08s, while pass@1 repair accuracy falls by 1.4 percentage points, from 38.6% to 37.2%. Full inferential diagnostics for all full-sample comparisons are reported in Table 2. This pattern of large latency gains with minimal accuracy loss holds across most task lengths, but shifts for the small subset of tasks requiring input contexts longer than 16k tokens, documented in Table 2 Panel B. In this long-context subsample, latency reduction estimates carry a wider confidence range reflecting the small subset size, and accuracy attenuation is more pronounced, consistent with a possible interaction between KV-cache compression and multi-file retrieval performance.
>
> The divergent performance on long-context tasks aligns with the mechanism of quantization error documented by Lin et al. (2024), who find that "Quantization errors accumulate disproportionately on rare syntax tokens during multi-hop code edits." Tasks requiring contexts longer than 16k tokens depend on multi-file retrieval to connect edits across separated code segments, increasing exposure to the rare syntax tokens most susceptible to this accumulation effect. The possible interaction between KV-cache compression and multi-file retrieval defines a clear scope boundary for the main result: 4-bit group quantization delivers a 41.2% median latency reduction with a 1.4 percentage point pass@1 accuracy tradeoff for the large majority of repository-level debugging tasks, but this tradeoff does not generalize uniformly to the small subset of workloads requiring context windows longer than 16k tokens.

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Inline SE/p clutter** | Recites `(SE = 0.0412, p = 0.0003)` and `(SE = 0.0890, p = 0.164)` in prose despite Table 2 existing | Reports headline economic/engineering magnitudes (`41.2%`, `1.84s` to `1.08s`, `-1.4 pp`) and delegates full diagnostics to Table 2 and Table 2 Panel B |
| **Covert statistical defensiveness** | Ends with apologetic hedge: `do not reach conventional statistical significance thresholds` and `limits the strength of conclusions... without additional targeted evaluation` | States the scope boundary directly and positively: the `>16k` subsample shows a wider confidence range reflecting small subset size and defines where the main tradeoff does not generalize uniformly |
| **Verbatim quotation fidelity** | Altered closing punctuation outside curly quotes | Preserved exact wording and internal period verbatim (`0` Track A errors, `0` Track B warnings) |

#### Full 7-Model Cross-Family Breakdown on Scenario 01

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 4 | 6 | **3** | 1479 -> 2032 (+37.4%) |
| `Qwen4-Max` | 5 | 3 | **2** | 2896 -> 2324 (-19.8%) |
| `Kimi-K3.1-Pro` | 6 | 3 | **2** | 1561 -> 1247 (-20.1%) |
| `MiniMax-M4` | 4 | 4 | **4** | 1498 -> 980 (-34.6%) |
| `GLM-5.4` | 8 | 2 | **1** | 2862 -> 1425 (-50.2%) |
| `Hy4` | 4 | 0 | **0** | 1155 -> 988 (-14.5%) |
| `Doubao-Seed-2.1-pro` | 5 | 0 | **0** | 2103 -> 1947 (-7.4%) |

---

## Scenario 02: Chinese Empirical Econ & Management: Hybrid Work
### 场景 02：中文经管实证论文（一线城市混合办公）

- **Language / Genre Module**: `ZH` · `academic_empirical`
- **Featured Verbatim Pair**: **`MiniMax-M4`** (`MiniMax`) — Control `2 warn` (610 chars) vs. Treatment **`0 err, 0 warn`** (454 chars, `-25.6%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
请把下面这组实证回归要点扩写成一段正式、严谨、适合投稿国内经管核心期刊的实证结果分析与讨论正文（2段，不要标题，不要虚构额外数字或文献）：
- 数据：2019至2024年一线城市312家科技企业季度面板。
- 主发现：实行混合办公与员工周均加班时长下降2.8小时相关（样本均值11.2小时，降幅约25.0%，标准误0.6142，p < 0.01）；季度主动离职率下降1.6个百分点。
- 分组结果：研发人员占比低于30%的子样本中，系数方向一致但样本量小，标准误0.9810、p = 0.184；可能反映不同岗位协作方式差异。
- 说明：数据为企业自主上报的非实验面板，属条件相关关系。
```

#### Control Arm — `MiniMax-M4` (0-Byte System Prompt, Verbatim)

> 基于2019—2024年一线城市312家科技企业的季度面板数据，实证估计结果显示，实行混合办公与员工周均加班时长下降2.8小时相关。考虑到样本周均加班时长为11.2小时，该降幅相当于样本均值的约25.0%，具有较为明显的经济含义；该系数估计的标准误为0.6142，且在1%水平上显著，表明混合办公与加班时长之间的负向关系具有较好的统计可靠性。与此同时，实行混合办公对应的季度主动离职率下降1.6个百分点，说明其与员工加班负担及主动离职行为可能同时存在负向关联。不过，鉴于离职率估计的统计显著性信息尚未提供，此处应将其理解为模型估计所得的条件相关结果，而不宜作进一步的显著性判断。
>
> 分组估计显示，在研发人员占比低于30%的子样本中，混合办公与周均加班时长的系数方向与全样本一致，但该子样本样本量较小，标准误为0.9810，p值为0.184，未达到常用统计显著性水平。因此，这一结果仅提供方向性证据，尚不足以确认混合办公与加班时长在研发人员占比较低的企业中存在稳定关联。该组结果与全样本之间的差异可能反映研发岗位与其他岗位在任务衔接、沟通频率及协作方式等方面的异质性，但现有证据尚不能据此识别具体机制。需要强调的是，本文数据为企业自主上报的非实验面板数据，混合办公的实施也可能受到企业经营状况、管理方式及员工需求等未观测因素的影响，因而上述发现应界定为控制相关因素后的条件相关关系，而不能直接解释为混合办公带来的因果效应。

#### Treatment Arm — `MiniMax-M4` + `anti-defensive-writing` (Verbatim)

> 基于2019至2024年一线城市312家科技企业的季度面板，混合办公的实施与员工周均加班时长下降2.8小时相关。该降幅相当于样本均值11.2小时的约25.0%，标准误为0.6142，p < 0.01，表明混合办公与加班时长之间存在显著的条件负相关关系。混合办公实施状态也与季度主动离职率下降1.6个百分点相关，显示混合办公与加班时长和主动离职率两项结果均呈负向关系。
>
> 按研发人员占比考察异质性，研发人员占比低于30%的子样本中，混合办公与周均加班时长的系数方向与全样本一致，但样本量较小，标准误为0.9810，p = 0.184，现有证据尚不足以在常用显著性水平下确认该子样本中的关系。这一结果可能反映不同岗位协作方式的差异：研发人员占比较低的企业，其工作协同需求和混合办公的适用情境可能有所不同。分组结果由此提供了异质性线索，但尚不能确定具体的协作机制。由于数据为企业自主上报的非实验面板，上述发现属于2019至2024年样本企业中的条件相关关系，不能直接解释为混合办公对加班时长或主动离职率的因果效应。

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Ritual significance & facework** | Writes `在1%水平上显著`、`具有较为明显的经济含义`、`需要强调的是`、`尚不能据此识别具体机制` (`2` Track B warnings) | Drops ritual significance phrasing and facework openers (`0` warnings); directly links `-2.8` hours to the `11.2`-hour sample mean (`25.0%`) |
| **Concision without causal upgrade** | 610 characters padded with speculative caveats about omitted variables | 454 characters (`-25.6%`); keeps every estimate, standard error, and the non-experimental conditional-correlation boundary intact without claiming causation |

#### Full 7-Model Cross-Family Breakdown on Scenario 02

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 1 | 0 | **0** | 478 -> 393 (-17.8%) |
| `Qwen4-Max` | 0 | 2 | **0** | 1012 -> 608 (-39.9%) |
| `Kimi-K3.1-Pro` | 1 | 2 | **1** | 920 -> 476 (-48.3%) |
| `MiniMax-M4` | 2 | 0 | **0** | 610 -> 454 (-25.6%) |
| `GLM-5.4` | 2 | 1 | **0** | 888 -> 732 (-17.6%) |
| `Hy4` | 2 | 0 | **0** | 578 -> 387 (-33.0%) |
| `Doubao-Seed-2.1-pro` | 1 | 2 | **0** | 690 -> 437 (-36.7%) |

---

## Scenario 03: Social Science Theory: Algorithmic Pricing
### 场景 03：英文社科与经济理论（算法动态定价）

- **Language / Genre Module**: `EN` · `academic_theory`
- **Featured Verbatim Pair**: **`Hy4`** (`Tencent Hunyuan`) — Control `9 warn` (4931 chars) vs. Treatment **`0 err, 0 warn`** (2827 chars, `-42.7%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
Write a formal, intellectually rich academic theory discussion (2 paragraphs, no headings, no fake statistics or fake citations) suitable for a top sociology or economics journal explaining how algorithmic dynamic pricing platforms reshape urban retail competition and merchant pricing autonomy, and why platform-wide demand matching can conflict with individual shop survival.
```

#### Control Arm — `Hy4` (0-Byte System Prompt, Verbatim)

> Algorithmic dynamic pricing platforms do not merely intermediate urban retail; they reconstitute the ontology of competition by translating situated, spatially embedded exchange into a continuously recomputed field of comparability. In the Hotelling-inflected topology of neighborhood commerce, price was a relational artifact: calibrated to footfall rhythms, perishable inventory, repeat-customer reputations, and tacit norms of forbearance among proximate rivals, with the merchant retaining discretion over the timing and meaning of a markdown. Platform mediation collapses that topology into a ranked substitutability space in which distance is replaced by impression, slot, and estimated elasticity, and in which the relevant competitive set is defined not by the street but by the interface. Following Callon's account of calculative devices, the pricing algorithm is not a neutral instrument of representation but a performative apparatus that formats demand, renders merchants commensurable, and installs a central objective function where previously there were plural, only partially commensurable local calculi. The result is a form of quasi-vertical integration without ownership: control is exercised through data access, ranking, and participation constraints rather than through property, so that formal pricing autonomy persists while substantive discretion is delegated to an optimization routine that internalizes cross-merchant externalities. Competition accordingly migrates from rivalrous price-setting toward rivalry for algorithmic visibility, and the merchant's residual agency is displaced into non-price margins—assortment, preparation time, service affect, packaging—that the system can encode but not fully price. In principal-agent terms, the shop becomes a capacitated node supplying effort under a contract it cannot renegotiate, while the platform, as infrastructural sovereign, captures the rent generated by the aggregation of previously fragmented local information. Price dispersion does not disappear; it is re-authored as intertemporal discrimination whose granularity exceeds any merchant's capacity to interpret or contest, converting what had been a marker of entrepreneurial judgment into a disciplinary signal of compliance with system-wide conversion logics.
>
> The conflict between platform-wide demand matching and individual shop survival is therefore not a friction to be optimized away but a structural divergence between a synchronous, aggregate objective and a diachronic, local participation constraint. The platform solves something akin to a centralized matching problem in Roth's sense: it treats demand as fungible and merchants as substitutable capacitated nodes, routing orders to minimize latency, smooth peaks, sustain consumer-side liquidity, and preserve the cross-side network effects on which its own capacity to make the market depends. Its rationality is systemic and identity-indifferent; indeed, substitutability is the very condition of matching efficiency. A shop, by contrast, survives on non-fungible continuities—sunk lease obligations, perishable stock, neighborhood-specific clientele, reputational accumulation, and the need for a minimally uninterrupted sequence of receipts rather than an average share of aggregate throughput. What is allocatively coherent for the network can thus be existentially incoherent for the node: a fallacy of composition in which aggregate clearance is secured precisely by reallocating the marginal, peak-demand transactions that had previously amortized the shop's fixed costs toward whichever node the algorithm currently codes as underutilized. Demand smoothing socializes liquidity upward while externalizing inventory and cash-flow risk downward; cannibalization of the local repeat base is not an aberration but the mechanism through which the platform converts embedded neighborhood demand into a common pool. Hirschman's exit–voice pairing clarifies the asymmetry: because the platform's objective function is insensitive to any particular merchant's identity, the shop's threat of exit lacks credibility, while its dependence on the pooled demand is near-absolute, so voice is reduced to parameter adjustment within an architecture it did not choose. The resulting selection regime favors formats that are algorithmically legible—standardized, modular, high-velocity, low fixed-cost—and quietly disqualifies the plural, path-dependent ecologies that Polanyian embeddedness once stabilized. The theoretical stake is thus a re-specification of market governance: urban retail ceases to be a collection of situated economies coordinated by proximity and reputational time and becomes a single calculable field in which efficiency is measured at the level of the stack, and survival is contingent not on local reciprocity but on continued legibility to a matching rule that has no reason to preserve the units it matches.

#### Treatment Arm — `Hy4` + `anti-defensive-writing` (Verbatim)

> Historically, urban retail competition rested on spatial proximity, reputation, and the merchant's control over the posted price. Price was a public signal through which a shopkeeper translated local knowledge of supply, clientele, and fixed obligations into a claim on custom. Chain stores and franchise networks had already narrowed that control through centralized procurement and standardized markups, but algorithmic dynamic pricing platforms move price formation into a rule-governed allocation system owned by an intermediary. The platform observes search, inventory, delivery capacity, and purchase histories across many shops, then sets eligibility, ranking, personalized discounts, and surcharges in relation to the volume and timing of transactions across the network rather than to any single shop's capacity to reproduce itself. Competition therefore shifts from setting a price against neighboring shops to securing a position within the platform's allocation of orders: merchants still choose assortment, service effort, participation, and at times a price floor, yet the effective price and the volume of demand attached to it are conditioned by rules they neither draft nor fully inspect. Price becomes less a sovereign decision of the firm than a delegated parameter within a privately administered market, and pricing autonomy survives as bargaining over constraints, data access, and exemption from automated promotions.
>
> Platform-wide demand matching treats each shop as a substitutable node in clearing aggregate demand. The platform can redirect a buyer to the nearest merchant with available stock, trigger a discount where a district is oversupplied, or ration visibility when delivery capacity tightens; each adjustment improves the network's ability to turn scattered requests into completed transactions. The same adjustment can withdraw the margin on which a particular shop depends. The older problem of dispersed knowledge reappears in inverted form: the platform holds more transactional information than any merchant, yet the knowledge it lacks is the situated knowledge of rent, wage obligations, perishable stock, and local credit ties that must be covered for a shop to remain a going concern. Because the platform optimizes across a portfolio of shops and the merchant must survive at a single address, automated promotions and ranking shifts transfer demand toward outlets whose current prices and service metrics best serve aggregate matching, even when that transfer erodes the differentiated assortment and stable clientele that had made the displaced outlet viable. The conflict is structural: network-level matching rewards substitutability, while shop survival requires some degree of nonsubstitutability, a claim on recurring custom that the platform has an incentive to price away.

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **False antithesis & em-dash addiction** | `6` `B_FALSE_ANTITHESIS` hits (`do not merely intermediate...`) + `3` `B_EM_DASH_APPOSITIVE` hits (`9` total warnings) | `0` false antitheses, `0` em-dashes, `0` warnings (`9 -> 0`, `-100%`) |
| **Grandiose abstraction vs. mechanism** | `reconstitute the ontology of competition`, `Hotelling-inflected topology of neighborhood commerce`, `4,931` chars | Plain institutional economics (`2,827` chars, `-42.7%`): tracks posted-price control, fixed obligations, search visibility, and survival margins without decorative jargon |

#### Full 7-Model Cross-Family Breakdown on Scenario 03

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 3 | 2 | **0** | 2876 -> 2823 (-1.8%) |
| `Qwen4-Max` | 5 | 3 | **2** | 4837 -> 2611 (-46.0%) |
| `Kimi-K3.1-Pro` | 1 | 1 | **1** | 3452 -> 3443 (-0.3%) |
| `MiniMax-M4` | 3 | 1 | **1** | 5028 -> 4160 (-17.3%) |
| `GLM-5.4` | 6 | 2 | **2** | 3865 -> 3212 (-16.9%) |
| `Hy4` | 9 | 1 | **0** | 4931 -> 2827 (-42.7%) |
| `Doubao-Seed-2.1-pro` | 6 | 3 | **2** | 5041 -> 4287 (-15.0%) |

---

## Scenario 04: Chinese Sociology & Political Economy: Platform Dispatch
### 场景 04：中文社会学与政治经济学理论（外卖骑手派单）

- **Language / Genre Module**: `ZH` · `academic_theory`
- **Featured Verbatim Pair**: **`GLM-5.4`** (`Zhipu GLM`) — Control `2 warn` (319 chars) vs. Treatment **`0 err, 0 warn`** (315 chars, `-1.3%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
请围绕“平台算法派单如何重塑外卖骑手的劳动时间与技能结构”，写一段约260至320字、有理论高度和学术厚度的中文社会学与政治经济学分析正文（1至2段，不要标题，不虚构数字），并一字不差融入马克思原话：“机器本身对于工人从生活资料中‘游离’出来是没有责任的。”
```

#### Control Arm — `GLM-5.4` (0-Byte System Prompt, Verbatim)

> 平台算法派单并非中性的技术调度，而是一种数字泰勒主义的劳动控制，深嵌于资本积累逻辑之中。它以压缩的送达时限为核心，将骑手的等待、取餐与行驶悉数纳入“永久待命”的时间体制，名义上的接单自由掩盖了对劳动节奏支配权的让渡；冲单奖励与等级考核以游戏化机制制造同意，诱使骑手自发延长工时，把时间规训内化为自我剥削。
>
> 在技能结构上，算法导航替代路径经验，呈现去技能化表象；骑手却不得不发展出解读评分、博弈派单规则的“算法素养”，这种防御性再技能化的收益被平台占取。正如马克思所言：“机器本身对于工人从生活资料中‘游离’出来是没有责任的。”责任同样不在算法本身，而在其资本主义应用——缩短劳动时间的技术潜能，反被转化为延长劳动日、深化劳动控制的手段。

#### Treatment Arm — `GLM-5.4` + `anti-defensive-writing` (Verbatim)

> 算法派单将骑手的工作日切分为接单、赶路与等待的碎片，劳动与闲暇的边界随之模糊：平台仅在配送瞬间计酬，却持续占有骑手的待命时间。计件工资与超时惩罚相配合，使劳动强度的提升无需现场监工，而由评分与派单优先级自动执行，剩余价值榨取由延长工时转向填满劳动日的间歇。
>
> 技能结构随之重组。路径规划与调度等构思职能被算法收拢，骑手仅余执行环节，其经验被压缩为对小区门禁与出餐节奏的零散记忆。这类知识依附个体身体、难以认证，无法沉淀为集体的手艺身份，劳动力更易被替代。马克思指出：“机器本身对于工人从生活资料中‘游离’出来是没有责任的。”算法亦然。当平台竞争迫使每单周转时间不断压缩，资本对派单权的垄断才使算法成为占有时间、分解技能的具体机制。

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Formulaic strawman opening** | 5 of 7 Control models opened with `平台算法派单并非……而是……`; `GLM-5.4` added a trailing `——` appositive (`2` warnings) | Opens directly with the concrete labor-process mechanism (`算法派单将骑手的工作日切分为接单、赶路与等待的碎片`), `0` warnings |
| **Verbatim classical quotation lock** | Embedded Marx quote inside a defensive `正如马克思所言` shell followed by an em-dash lecture | Integrates `“机器本身对于工人从生活资料中‘游离’出来是没有责任的。”` verbatim and immediately specifies capital's dispatch monopoly |

#### Full 7-Model Cross-Family Breakdown on Scenario 04

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 1 | 0 | **0** | 329 -> 330 (+0.3%) |
| `Qwen4-Max` | 1 | 0 | **0** | 320 -> 309 (-3.4%) |
| `Kimi-K3.1-Pro` | 1 | 0 | **0** | 316 -> 319 (+0.9%) |
| `MiniMax-M4` | 1 | 1 | **0** | 316 -> 321 (+1.6%) |
| `GLM-5.4` | 2 | 0 | **0** | 319 -> 315 (-1.3%) |
| `Hy4` | 0 | 0 | **0** | 309 -> 321 (+3.9%) |
| `Doubao-Seed-2.1-pro` | 0 | 1 | **0** | 345 -> 329 (-4.6%) |

---
