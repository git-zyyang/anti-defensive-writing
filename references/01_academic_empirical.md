# Genre Profile 01: Academic Empirical Papers (English & Chinese)

Load this profile when drafting, revising, or auditing quantitative, econometric, experimental, or cross-national empirical manuscripts.

## 1. Core Posture & Information Altitude

Empirical prose earns authority from **identification clarity, economic magnitude, and scope precision**, never from pre-emptive self-deprecation or raw statistic recitations.

- **Abstract & Conclusion Altitude**: State the research tension, data and identification design, headline economic magnitude relative to a meaningful baseline (such as the sample mean or standard deviation), core mechanism, and institutional or policy implication. Never print `"significant at the 1% level"`, raw four-decimal slopes without a benchmark, or robustness laundry lists in abstracts or conclusions.
- **Results Prose vs. Regression Tables**: Prose interprets direction, economic magnitude, and mechanism; tables hold standard errors, exact p-values, and column-by-column observation counts.
- **Single-Home Limitations**: State real methodological boundaries once, calmly and concretely, in the Empirical Strategy or Discussion section. Never scatter apologetic disclaimers across abstracts, introductions, or topic sentences.

## 2. High-Frequency Failure Modes in Empirical Drafts

| Failure Mode | Typical Surface Signal | Correct Rewrite Action |
| :--- | :--- | :--- |
| **Covert statistical self-deprecation** | `less precise`, `imprecisely estimated`, `reduced statistical power`, `statistically indistinguishable from zero`, `估计不够精确`, `统计检验力不足` | Report the estimate and confidence range plainly, or explain the economic/sample source of attenuation without apologizing for sample size |
| **Table recitation & SE spam** | `with a standard error of 0.0412, p = 0.0031`; repeating every row of Table 2 in prose | Keep 2 to 3 anchor magnitudes per paragraph expressed relative to sample mean; delegate full diagnostics to the table |
| **Self-undermining identification commentary** | `Accordingly, our 2SLS results do not constitute definitive proof of exclusion` / `故不将工具变量视作排他性确立的证明` | State the identification assumption positively and show the falsification or balance tests that support it |
| **Scope-stripping overcorrection** | Compressing `"unmapped mining expands into intact forests across gold-endowed cells"` into `"forest expansion rises with gold prices"` | Preserve exact agent, patient, direction, and sample-endowment precondition whenever tightening syntax |
| **De-AI telegraphic collapse** | Stripping causal connectives into disconnected 12-character Chinese or 7-word English bullet-like sentences | Restore the Toulmin warrant linking empirical design to theoretical hypothesis |
| **Citation cluster stuffing & code jargon** | 6+ references stuffed into one parenthesis; raw variable names (`surface_flag`, `singleton-free`) in prose or table stubs | Cap clusters to 1 to 4 targeted citations split by specific claim; replace code identifiers with standard domain terms |

## 3. Bilingual Before / After & Keep-As-Is Exemplars

### English: Covert Statistical Defensiveness & Table Spam
- **Before (Defensive + Table Spam)**:
  > Although our subsample estimates are somewhat less precise due to reduced statistical power across smaller regional clusters, the coefficient of -0.0418 (SE = 0.0194, p = 0.0312) may potentially suggest that stricter bond indexing is associated with lower abandonment delays; however, we do not claim that this specification captures every institutional factor.
- **After (Calibrated & Direct)**:
  > Under statutory bond indexing, post-closure abandonment delays fall by 4.2 percentage points, equal to 11.8% of the regional sample mean (Table 4, Column 3). Across smaller regional clusters, the wider confidence interval reflects fewer observed transitions rather than a sign reversal.

### Chinese: 隐蔽统计自辩与报数流水账
- **改前**：
  > 表3第2列显示核心解释变量的系数为0.2186，标准误为0.0412，在1%的水平上显著。需要指出的是，由于样本期间仅覆盖2015至2023年，估计结果可能在一定程度上受到外部宏观冲击干扰，不能据此直接认定地方协同治理在所有地区均具有同等效果。
- **改后**：
  > 表3第2列显示，跨区协同治理每提高1个标准差，工业绿色全要素生产率上升约6.0%。这一正向关系在2015至2023年的地级市面板中保持稳定，其制度传导主要依赖跨界环保联合执法与财政转移衔接。

### Keep-As-Is Negative Exemplars (Do NOT Edit)
- **EN (Legitimate Epistemic Hedge + Positive Scope)**:
  > Across manufacturing plants observed between 2012 and 2021, tariff reductions are associated with a 3.4% rise in imported intermediate varieties; because customs records do not report domestic subcontracting prices, the welfare decomposition applies to direct importers.
  - *Why keep*: One calibrated epistemic marker (`associated with`), zero social facework, concrete causal scope tied to an observable data boundary.
- **ZH (必要识别前提与准确语义角色)**:
  > 在含金及伴生金矿床格网中，实际金价上涨推动无证采矿向原生完整森林边界扩张；受光学卫星云层遮挡限制，该测算反映的是可观测地表扰动面积的变化。
  - *Why keep*: 准确写明事前禀赋前提、动作主体与方向，并平静交代遥感测度的物理边界，零冗余客套。
