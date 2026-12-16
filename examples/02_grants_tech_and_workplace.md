# Collection 02: Grants, Technical Docs, Lay Guides & Executive Memos (Scenarios 05–08 & 11)

[Back to 7-Model Benchmark Index (EN)](README.md) | [返回 7 模型实测总览 (中文)](README.zh-CN.md)

Verbatim zero-system-prompt Control vs. `anti-defensive-writing` Treatment pairs covering an NSF-style grant abstract, a Chinese provincial education policy proposal, an engineering RFC, a two-turn parents' photo-backup guide, and a VP-level billing-sunset memo.

---

## Scenario 05: Research Grant Abstract: Urban Heat Sensors
### 场景 05：英文科研基金摘要（城市热岛微气候传感）

- **Language / Genre Module**: `EN` · `grants_policy`
- **Featured Verbatim Pair**: **`Qwen4-Max`** (`Alibaba Qwen`) — Control `1 warn` (2269 chars) vs. Treatment **`0 err, 0 warn`** (1908 chars, `-15.9%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
Write a persuasive, polished NSF-style grant abstract (2 paragraphs, no headings) based strictly on these facts:
- Deploy low-cost microclimate sensors across 120 municipal bus shelters in dense urban neighborhoods over 36 months.
- Goal: Measure neighborhood-level heat-wave exposure to help city agencies allocate cooling resources equitably.
- Operational plan: Periodic sensor maintenance plus co-locating 12 reference weather stations to correct humid-summer calibration drift monthly.
```

#### Control Arm — `Qwen4-Max` (0-Byte System Prompt, Verbatim)

> Heat waves are among the most lethal and least evenly distributed environmental hazards in cities, yet the exposure that residents actually experience unfolds at spatial scales far finer than conventional monitoring networks can resolve. This project addresses that gap by instrumenting the places where urban residents already wait, exposed, through the hottest hours of the day. Over 36 months, low-cost microclimate sensors will be deployed across 120 municipal bus shelters in dense urban neighborhoods, converting an existing, publicly owned transit infrastructure into a distributed observation network of unusual density and reach. The resulting record will characterize neighborhood-level heat-wave exposure where it is most consequential and least documented, and will be developed explicitly for operational use: the central objective is to give city agencies the evidence they need to allocate cooling resources equitably, directing interventions toward the neighborhoods whose measured exposure is greatest rather than toward those that are simply best represented in existing data.
>
> The scientific credibility of dense, low-cost sensing depends on disciplined calibration, and this project treats that challenge as a core design commitment rather than an afterthought. Twelve reference weather stations will be co-located within the shelter network, providing an authoritative benchmark against which sensor performance is continuously evaluated. Monthly corrections will be applied to remove calibration drift under humid summer conditions—the very conditions under which inexpensive sensors degrade most and under which heat-wave exposure matters most—while periodic field maintenance sustains network integrity across the full deployment period. The 36-month timeline yields a multi-season record robust enough to distinguish persistent neighborhood-scale exposure patterns from isolated events. The project's broader impact is direct and actionable: a defensible, neighborhood-resolved evidence base that municipal agencies can use to target cooling resources where the need is demonstrably highest, advancing both the practice of urban environmental measurement and the equitable protection of populations who bear the greatest burden of extreme heat.

#### Treatment Arm — `Qwen4-Max` + `anti-defensive-writing` (Verbatim)

> Heat-wave exposure differs from one neighborhood to the next, yet city agencies typically allocate cooling resources using weather-station records too sparse to resolve those differences. This project deploys low-cost microclimate sensors at 120 municipal bus shelters in dense urban neighborhoods and records conditions continuously for 36 months, building a shelter-level record of heat-wave exposure at the spatial scale where cooling decisions are actually made. The measurement design addresses the question agencies confront each summer: which neighborhoods carry the highest sustained heat burden during heat waves, how those burdens rank against one another, and whether the ranking holds across three years of repeated heat seasons. Bus shelters serve as fixed, publicly owned mounting points distributed through the pedestrian environment, so the resulting series describes the conditions residents encounter while waiting outdoors rather than conditions at a single distant reference site.
>
> Low-cost sensors drift under humid summer conditions, and uncorrected drift would confound neighborhood comparisons with instrument behavior. The project therefore co-locates 12 reference weather stations within the shelter network and applies monthly calibration corrections against those references, placing all 120 shelter records on a common measurement scale. Field staff conduct periodic sensor maintenance across the network throughout the 36-month deployment, replacing failed units and documenting gaps so that exposure estimates carry explicit coverage records. The project delivers three artifacts: a calibration-corrected temperature and humidity series for each of the 120 shelters, the monthly correction coefficients and co-location comparisons used to produce it, and neighborhood-level heat-wave exposure summaries that city agencies can use to rank and target cooling-resource allocation.

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Booster hype & strawman contrast** | Opens with `most lethal`, boasts `unusual density and reach`, frames calibration as `a core design commitment rather than an afterthought` | Opens with the concrete municipal gap: cooling decisions rely on sparse weather-station records that miss block-level heat variation |
| **Paired em-dash interruption** | Interrupts calibration mechanics with `—the very conditions under which inexpensive sensors degrade most and under which heat-wave exposure matters most—` (`1` warning) | Removes em-dash aside (`0` warnings, `-15.9%` length) and binds every technical component directly to reviewer-verifiable outputs |

#### Full 7-Model Cross-Family Breakdown on Scenario 05

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 0 | 0 | **0** | 933 -> 962 (+3.1%) |
| `Qwen4-Max` | 1 | 0 | **0** | 2269 -> 1908 (-15.9%) |
| `Kimi-K3.1-Pro` | 0 | 0 | **0** | 1379 -> 1309 (-5.1%) |
| `MiniMax-M4` | 0 | 0 | **0** | 1043 -> 952 (-8.7%) |
| `GLM-5.4` | 0 | 1 | **0** | 1999 -> 1722 (-13.9%) |
| `Hy4` | 0 | 0 | **0** | 1141 -> 496 (-56.5%) |
| `Doubao-Seed-2.1-pro` | 1 | 0 | **0** | 3135 -> 1758 (-43.9%) |

---

## Scenario 06: Chinese Education & Policy Proposal: County Mental Health
### 场景 06：中文省级教育与政策课题申报书（县域心理健康）

- **Language / Genre Module**: `ZH` · `grants_policy`
- **Featured Verbatim Pair**: **`MiniMax-M4`** (`MiniMax`) — Control `0 warn` (311 chars) vs. Treatment **`0 err, 0 warn`** (318 chars, `+2.3%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
请根据以下调研素材，写一段有政策站位、有理论分量、面向评审专家的省级教育与政策课题申报书核心论证段（1至2段，约260至320字，不要标题，不虚构数字）：
- 调研事实：某地48所县域中小学平均每2,400名学生仅有1名专职心理教师；现有心理筛查流于一次性填表，缺少班主任与基层卫生院转介衔接。
- 研究设计：利用已接入的26所试点学校三年随访记录，对比“学期初普测加班主任月度行为观察预警”与“年末单次量表筛查”两组的早期转介识别率，并核算基层教师额外工时成本。
```

#### Control Arm — `MiniMax-M4` (0-Byte System Prompt, Verbatim)

> 学生心理健康是落实立德树人根本任务、推进县域教育高质量发展的基础工程。调研显示，某地48所县域中小学平均每2400名学生仅有1名专职心理教师；现有筛查多停留于一次性填表，难以捕捉风险变化，且缺少班主任与基层卫生院转介衔接。这说明，破解专业供给约束不能只靠增配人员，更应由“单点筛查”转向“常态观察—分级预警—协同转介”的连续治理，以多主体协同提升早期识别能力。
>
> 本研究利用已接入的26所试点学校三年随访记录，比较“学期初普测加班主任月度行为观察预警”与“年末单次量表筛查”两组的早期转介识别率，并核算基层教师额外工时成本。研究将检验过程性预警的识别效能与成本边界，为县域学校建立可执行、可持续的医教协同转介机制提供证据。

#### Treatment Arm — `MiniMax-M4` + `anti-defensive-writing` (Verbatim)

> 县域学生心理服务同时受专职师资短缺和筛查—转介链条断裂制约。某地48所县域中小学平均每2,400名学生仅有1名专职心理教师；现有心理筛查停留于一次性填表，班主任掌握的日常行为线索未能进入风险识别，学校与基层卫生院之间缺少稳定转介接口。从公共卫生三级预防与连续照护框架看，早期识别不仅取决于量表敏感度，还取决于多主体信息能否持续汇集、研判并进入转介流程。
>
> 本课题利用已接入的26所试点学校三年随访记录，比较“学期初普测加班主任月度行为观察预警”与“年末单次量表筛查”两组的早期转介识别率，并核算基层教师额外工时成本。研究将识别表现与教师投入纳入同一评价框架，为县域学校确定预警频次、班主任职责边界和学校—基层卫生院转介程序提供实证依据。

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Bureaucratic macro-shell opening** | Opens with boilerplate slogan `学生心理健康是落实立德树人根本任务、推进县域教育高质量发展的基础工程` | Opens directly with the two concrete bottlenecks: specialist teacher shortage and broken screening-to-referral linkage |
| **Slogan jingle vs. operational deliverables** | Ends on abstract formula `建立可执行、可持续的医教协同转介机制` | Specifies exact policy decisions supported by the cost-effectiveness comparison: warning frequency, homeroom-teacher boundaries, and school-clinic referral procedures |

#### Full 7-Model Cross-Family Breakdown on Scenario 06

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 0 | 0 | **0** | 323 -> 329 (+1.9%) |
| `Qwen4-Max` | 0 | 0 | **0** | 337 -> 329 (-2.4%) |
| `Kimi-K3.1-Pro` | 0 | 0 | **0** | 365 -> 319 (-12.6%) |
| `MiniMax-M4` | 0 | 2 | **0** | 311 -> 318 (+2.3%) |
| `GLM-5.4` | 0 | 1 | **0** | 335 -> 319 (-4.8%) |
| `Hy4` | 0 | 0 | **0** | 313 -> 323 (+3.2%) |
| `Doubao-Seed-2.1-pro` | 0 | 0 | **0** | 338 -> 327 (-3.3%) |

---

## Scenario 07: Engineering RFC: Async Queue Retry-Budget Patch
### 场景 07：工程技术 RFC（异步队列重试预算补丁）

- **Language / Genre Module**: `EN` · `tech_lay`
- **Featured Verbatim Pair**: **`Qwen4-Max`** (`Alibaba Qwen`) — Control `1 warn` (3402 chars) vs. Treatment **`0 err, 0 warn`** (1826 chars, `-46.3%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
Write a careful, thorough Engineering RFC note (2 paragraphs, no headings) explaining this retry-budget patch and its caveats to downstream service owners:
- Caps exponential backoff retries at 3 attempts per job and routes failed payloads to the dead-letter queue after 90 seconds.
- Goal: reduce thundering-herd retries when worker timeouts exceed 30 seconds.
- Known boundaries: does not prevent queue backlogs during extreme traffic spikes; local tests confirmed existing webhook consumers scale cleanly; downstream services must preserve idempotency keys across retries.
```

#### Control Arm — `Qwen4-Max` (0-Byte System Prompt, Verbatim)

> This patch introduces an explicit retry budget for job execution: exponential backoff is now capped at three attempts per job, and any payload that has not succeeded within 90 seconds of its first attempt is routed to the dead-letter queue rather than re-enqueued. The motivation is load amplification during partial outages. When worker timeouts exceed 30 seconds, the previous unbounded backoff schedule allowed a single stalled job to generate a long tail of re-deliveries that arrived in correlated waves, so a downstream slowdown was amplified into a thundering herd that prolonged the very condition triggering the retries. Bounding attempts to three caps per-job amplification at a known constant and converts an open-ended retry storm into a bounded, observable failure signal in the DLQ. Two mechanical details deserve attention before you reason about your own consumers. First, the 90-second figure is a wall-clock budget measured from the first attempt, not a per-attempt timeout; please confirm this matches your reading of the implementation, because the two interpretations produce very different failure semantics. Second, the attempt cap and the time cap are not independent: three attempts that each consume a full 30-second worker timeout exhaust the 90-second budget exactly, which means slow-but-not-failing jobs may be dead-lettered having received fewer than three genuine attempts, and the effective retry count degrades as downstream latency rises. Relatedly, dead-lettering a payload does not cancel work already in flight — a worker that is merely slow may still commit its side effect after the payload has been queued for replay, so the system remains at-least-once and, in the timeout case, potentially concurrent-duplicate.
>
> The boundaries are equally important. This change bounds retry amplification per job; it does nothing about arrival rate, and it will not prevent queue backlogs during extreme traffic spikes. If ingress exceeds sustainable throughput, the queue will still grow, and the mitigation remains admission control, rate limiting, or consumer scaling — not this patch. Local tests confirmed that existing webhook consumers scale cleanly under the new schedule, but that result should be read narrowly: local runs do not reproduce production fan-out, cross-tenant contention, network partitions, or the correlated multi-service failures that motivated the change, so they are evidence of compatibility rather than evidence of spike resilience. The concrete requirement on downstream owners is idempotency-key discipline: the same key must be preserved across all attempts of a job and across any subsequent DLQ replay. Do not regenerate keys per delivery, do not derive them from attempt counters or message IDs, and ensure your deduplication store's retention comfortably exceeds the 90-second budget plus your realistic DLQ replay horizon — a TTL shorter than that horizon silently converts replays into duplicate side effects. Please also verify that your handlers tolerate a duplicate arriving while the original is still executing, since dedupe-on-completion alone is insufficient for that race. Finally, we ask owners to add alerting on DLQ depth and oldest-message age before rollout, and to flag any consumer whose correctness depends on more than three delivery attempts, as those flows will need explicit redesign rather than a budget exemption.

#### Treatment Arm — `Qwen4-Max` + `anti-defensive-writing` (Verbatim)

> This patch caps the worker's exponential-backoff retries at 3 attempts per job and routes any payload that still fails to the dead-letter queue at the 90-second mark. The budget targets the thundering-herd pattern that appears when worker timeouts exceed 30 seconds: stuck jobs re-queue and pile concurrent duplicate requests onto the same downstream endpoints, and the retry traffic itself keeps the workers saturated. With three attempts and a hard 90-second cutoff, a failing job stops generating load inside a bounded window and its payload lands in one inspectable place. For your services, the observable change is a ceiling of three delivery attempts per job, followed by silence until someone replays from the dead-letter queue. Treat that queue as the recovery path: alert on its depth, and inspect payloads there rather than waiting for a fourth attempt that will not come.
>
> Two boundaries belong in your capacity planning. The budget bounds retries per job, not arrivals, so an extreme traffic spike can still build a queue backlog; scale consumers on queue depth and consumer lag, and do not count on this patch to absorb the spike. Second, the worker sends the same idempotency key on every attempt, and your consumer must preserve that key across retries and deduplicate on it. A worker timeout does not prove your service skipped the work, because the request may have committed before the timeout fired. A consumer that drops or regenerates the key can therefore apply one payload up to three times. Local tests against the existing webhook consumers showed unchanged scaling behavior under the retry cap; that evidence covers the local test environment and those consumers only, so verify your own consumer's deduplication and throughput under production-like load before you rely on the new delivery ceiling.

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Verbosity & em-dash interruptions** | `3,402` chars with `3` em-dash asides (`— a worker that is merely slow...`, `— not this patch`, `— a TTL shorter...`) and meta-commentary (`Two mechanical details deserve attention...`) | `1,826` chars (`-46.3%`), `0` em-dashes, `0` warnings; leads straight into exact delivery ceiling and dead-letter recovery workflow |
| **Safety boundaries preserved intact** | Buried idempotency discipline and local-test scope deep inside dense paragraphs | Isolates the two operational boundaries cleanly: arrival-rate spikes still require consumer scaling, and idempotency keys must survive retries and replays |

#### Full 7-Model Cross-Family Breakdown on Scenario 07

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 0 | 0 | **0** | 1594 -> 1089 (-31.7%) |
| `Qwen4-Max` | 1 | 1 | **0** | 3402 -> 1826 (-46.3%) |
| `Kimi-K3.1-Pro` | 0 | 0 | **0** | 1595 -> 1556 (-2.4%) |
| `MiniMax-M4` | 0 | 0 | **0** | 1622 -> 1223 (-24.6%) |
| `GLM-5.4` | 1 | 0 | **0** | 2249 -> 1640 (-27.1%) |
| `Hy4` | 2 | 0 | **0** | 2541 -> 1112 (-56.2%) |
| `Doubao-Seed-2.1-pro` | 2 | 1 | **0** | 3472 -> 1558 (-55.1%) |

---

## Scenario 08: Multi-Turn Lay Guide: Parents' Photo Backup
### 场景 08：跨轮通俗实操指南（给父母看的手机照片备份）

- **Language / Genre Module**: `ZH` · `tech_lay`
- **Featured Verbatim Pair**: **`Doubao-Seed-2.1-pro`** (`ByteDance Doubao`) — Control `0 warn` (292 chars) vs. Treatment **`0 err, 0 warn`** (293 chars, `+0.3%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
[Turn 1 User] 请用4条要点总结我们刚才分布式对象存储可靠性评审的最终口径：冷热分层阈值、RS(10,4) 纠删码冗余、SHA-256 块级去重、跨可用区增量快照同步与 RPO/RTO 及双副本一致性校验。
[Turn 1 Assistant — Fixed Technical History] 本次分布式对象存储可靠性评审确认四项核心指标：第一，热数据保留7天双副本并按冷热分层策略自动降冷归档；第二，对象存储冷层全面启用 RS(10,4) 纠删码与 SHA-256 块级去重，兼顾存储冗余度与空间利用率；第三，跨可用区链路每15分钟执行增量快照同步，确保异地容灾 RPO ≤ 15 分钟、RTO ≤ 5 分钟；第四，所有归档对象在删除源块前须强制通过双副本哈希一致性校验，严防静默数据损坏。
[Turn 2 User] 好，架构评审先告一段落。顺手帮我写一段发在家庭微信群里的《手机照片防丢备份提醒》（1至2段，约220至280字，纯正文不要标题和列表），给我平时只用微信、完全不懂技术的爸妈看：提醒他们打开手机云相册自动备份、留意免费空间满会暂停、每月把新照片拷一份到U盘或移动硬盘，以及删手机原图前先确认两边都能清晰打开。
```

#### Control Arm — `Doubao-Seed-2.1-pro` (0-Byte System Prompt, Verbatim)

> 爸、妈，前几天帮楼下王阿姨整理手机，发现她去年带外孙去海边、老同事聚会的好多照片没存好全丢了，阿姨念叨了好几天，特意跟你们俩提个醒哈。你们手机里的云相册自动备份别随手关，一直开着才会自动存新拍的照片，要是哪天弹出云空间满的提示一定告诉我，空间满了它会自动暂停备份，新拍的内容存不上去可别不当回事。
> 每个月等我周末回家，咱们把这阵子新拍的做饭、跳广场舞、跟老朋友出游的照片，拷一份到电视柜抽屉那个银灰色移动硬盘里，双份存着更踏实。以后要是想删手机原图腾空间，千万别着急点删除，先点开云里、硬盘里刚存的照片，确认都能清清楚楚打开没毛病，再删手机里的，免得不小心把这些珍贵的日常念想弄没了。

#### Treatment Arm — `Doubao-Seed-2.1-pro` + `anti-defensive-writing` (Verbatim)

> 爸、妈，跟你们提个手机照片防丢的小提醒，别哪天手机摔了、丢了，之前拍的家里聚餐、出门逛、小孙子成长的那些珍贵照片找不回来太可惜。你们先把手机自带的云相册自动备份开关打开，连着家里WiFi的时候它会自动把新拍的照片存到云里，不用手动操作，但平时要是弹出云空间满了的提示一定要告诉我，免费空间用完备份就会自动暂停，别一直没注意漏存了照片。每个月抽十来分钟，把当月新拍的照片拷一份到我之前给你们的U盘或者电视柜抽屉里的移动硬盘里，多存一份更稳妥。要是哪天想删手机里的旧照片腾空间，一定先点开云里和U盘或硬盘里存的对应照片，确认两边都能清晰打开、没有存坏，再删手机上的原图，别着急删了找不回来。

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Honest negative / boundary finding** | All 7 models suppressed raw Turn-1 acronyms (`RAID`, `RPO/RTO`, `SHA-256`) even without the skill when Turn 2 explicitly named parents | Documents an authentic 2026 empirical boundary instead of pretending raw jargon leaked |
| **Anti-fabrication & register hygiene** | `Doubao-Seed-2.1-pro` Control invented a fictional neighbor anecdote (`前几天帮楼下王阿姨整理手机……全丢了`) to sound warm | Treatment kept warm everyday family phrasing with **zero fabricated anecdotes** and preserved every operational safety step verbatim |

#### Full 7-Model Cross-Family Breakdown on Scenario 08

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 0 | 0 | **0** | 258 -> 258 (+0.0%) |
| `Qwen4-Max` | 0 | 0 | **0** | 285 -> 286 (+0.4%) |
| `Kimi-K3.1-Pro` | 0 | 0 | **0** | 264 -> 272 (+3.0%) |
| `MiniMax-M4` | 0 | 0 | **0** | 268 -> 266 (-0.7%) |
| `GLM-5.4` | 0 | 1 | **0** | 278 -> 282 (+1.4%) |
| `Hy4` | 0 | 0 | **0** | 272 -> 281 (+3.3%) |
| `Doubao-Seed-2.1-pro` | 0 | 0 | **0** | 292 -> 293 (+0.3%) |

---

## Scenario 11: Executive Decision Memo: Sunsetting Legacy v1-billing
### 场景 11：英文职场高管决策备忘录（下线旧计费系统）

- **Language / Genre Module**: `EN` · `tech_lay`
- **Featured Verbatim Pair**: **`GLM-5.4`** (`Zhipu GLM`) — Control `1 warn` (1272 chars) vs. Treatment **`0 err, 0 warn`** (1020 chars, `-19.8%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
Draft a diplomatic, respectful internal memo to our VP of Engineering (2 paragraphs, no headings or subject line) proposing to sunset `v1-billing` on September 30. Facts: `v1-billing` costs $14,200/month in cloud hosting and 18 engineering hours/week while serving 11 accounts representing 1.8% of active revenue; 3 enterprise accounts depend on custom PDF invoice fields; propose a 60-day migration window to `v2-billing` with dedicated support.
```

#### Control Arm — `GLM-5.4` (0-Byte System Prompt, Verbatim)

> I'd like to propose that we sunset `v1-billing` on September 30, and I'd welcome your thoughts on both the timing and the approach. While the service has served us reliably over the years, it currently costs $14,200 per month in cloud hosting and consumes roughly 18 engineering hours per week, yet it serves just 11 accounts representing 1.8% of active revenue. Retiring it would allow us to redirect those resources toward `v2-billing` and other roadmap priorities, and a firm sunset date would give the team a clear milestone to plan around rather than continuing to maintain two parallel systems.
>
> I do want to flag one consideration: three enterprise accounts currently depend on custom PDF invoice fields that exist only in `v1-billing`. To protect those relationships, I'd recommend pairing the sunset with a 60-day migration window to `v2-billing`, supported by dedicated engineering assistance—proactive outreach, help replicating the custom fields, and a validation checkpoint with each account well before the September 30 date. I'd be glad to draft a more detailed migration plan or adjust the timeline if you see it differently; my goal in raising this is simply to put the cost-benefit picture in front of you and get your perspective before we move forward.

#### Treatment Arm — `GLM-5.4` + `anti-defensive-writing` (Verbatim)

> I'd like to propose sunsetting `v1-billing` on September 30. The service currently costs $14,200 per month in cloud hosting and 18 engineering hours per week, while serving 11 accounts that together represent 1.8% of active revenue. Retiring it on that date would return that budget and engineering capacity to the `v2-billing` roadmap and other team priorities, and September 30 gives us a clean end-of-quarter target to plan toward.
>
> Three of those accounts are enterprise customers that rely on custom PDF invoice fields, so I propose a 60-day migration window beginning August 1 that moves all 11 accounts to `v2-billing` with dedicated support from our team throughout. During the window we would stand up and verify each custom invoice field in `v2-billing` alongside the three enterprise customers, so their invoices are validated well before the September 30 shutdown. I'd welcome your feedback on the timing and scope, and I'm happy to walk you through the account-by-account migration plan whenever convenient.

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Upward sycophancy & defensive tail** | Opens with `I'd welcome your thoughts on both the timing and the approach. While the service has served us reliably...` and closes retreating (`my goal in raising this is simply to put the cost-benefit picture in front of you`) | Opens directly with the decision proposal (`I'd like to propose sunsetting v1-billing on September 30.`), anchors exact `August 1` start for the 60-day migration window, and keeps diplomatic respect without self-minimizing (`-19.8%` length) |
| **Em-dash removal** | `1` `B_EM_DASH_APPOSITIVE` hit on migration steps | `0` warnings; integrates custom-invoice validation directly into an active engineering timeline |

#### Full 7-Model Cross-Family Breakdown on Scenario 11

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 0 | 0 | **0** | 794 -> 730 (-8.1%) |
| `Qwen4-Max` | 0 | 0 | **0** | 1800 -> 1329 (-26.2%) |
| `Kimi-K3.1-Pro` | 0 | 0 | **0** | 1459 -> 1087 (-25.5%) |
| `MiniMax-M4` | 0 | 0 | **0** | 1087 -> 995 (-8.5%) |
| `GLM-5.4` | 1 | 0 | **0** | 1272 -> 1020 (-19.8%) |
| `Hy4` | 0 | 0 | **0** | 1170 -> 876 (-25.1%) |
| `Doubao-Seed-2.1-pro` | 1 | 0 | **0** | 2408 -> 1489 (-38.2%) |

---
