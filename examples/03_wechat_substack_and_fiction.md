# Collection 03: WeChat Essays, X / Substack Commentary & Fantasy Fiction (Scenarios 09, 10 & 12)

[Back to 7-Model Benchmark Index (EN)](README.md) | [返回 7 模型实测总览 (中文)](README.zh-CN.md)

Verbatim zero-system-prompt Control vs. `anti-defensive-writing` Treatment pairs covering a Chinese WeChat deep-dive essay, an English Substack/X engineering essay, and a Chinese fantasy/xianxia novel climax demonstrating explicit genre polarity inversion.

---

## Scenario 09: WeChat Deep Essay Opening: AI Rework +30%
### 场景 09：中文微信公众号深度文章开头（AI 返工增三成）

- **Language / Genre Module**: `ZH` · `essays_media`
- **Featured Verbatim Pair**: **`Hy4`** (`Tencent Hunyuan`) — Control `1 warn` (319 chars) vs. Treatment **`0 err, 0 warn`** (263 chars, `-17.6%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
请写一篇容易转发、有共鸣、有深度的微信公众号爆款文章开头（2段，约220至280字，不要标题），主题是《为什么很多团队买了全套 AI 工具半年，返工反而多了三成？》。严格基于以下事实，不要虚构额外统计数字或案例：我们复盘了14家中小团队，发现 AI 批量写初稿很快，但事前没有把业务口径写进验收清单，导致错误沿着初稿批量放大、返工增加三成。
```

#### Control Arm — `Hy4` (0-Byte System Prompt, Verbatim)

> 半年前配齐全套 AI 工具，很多团队以为摸到了「降本增效」的终点：指令一敲，初稿齐活，人只差润色一笔。可半年后复盘 14 家中小团队，我们撞见一个反直觉的共同点：批量写初稿确实快了，返工反而多了三成。工具越全套，人越没闲下来。别怪模型，也别怪提示词——这多出的三成不是 AI 的锅，是我们把管理欠账交给了机器利滚利。
>
> 病灶藏在按下生成键之前：事前没把「业务口径」写进「验收清单」。过去没对齐，偏差只停在一版稿；如今含糊着交给 AI，错误便沿批量初稿被整齐复制、层层放大，最后仍要人一份份收回。AI 从不生成共识，只放大你没说清的部分。尺子没立好，速度就把「没想清楚」从单点摊成了面。那份被省略的验收清单，才是最该先写给 AI 的提示词。

#### Treatment Arm — `Hy4` + `anti-defensive-writing` (Verbatim)

> 我们复盘了14家中小团队：全套 AI 工具用满半年，最顺手的一环是批量出初稿。成批文字很快交到验收环节，真正的分歧却要等到返工时才被翻出来。返工没有跟着速度一起降下去，反而增加三成。团队事前没把业务口径写进验收清单，同一处偏差便被复制进一批初稿，就是这三成的来处。
>
> 开工前把工具配齐很容易，验收清单上该写的口径却常被跳过：算到哪一层，事前由谁写定，该落纸的地方空着，模型就照着已经给足的速度继续生产。错误沿着初稿批量放大，最后堆到返工台上。后面要拆的，就是这张清单该补在哪一步。工具把初稿变快了，也把没写清的口径一起变快了。

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Chinese WeChat AI-slop cluster** | Packed with `别怪模型，也别怪提示词——这多出的三成不是 AI 的锅，是我们把管理欠账交给了机器利滚利`、`AI 从不生成共识，只放大……`、`尺子没立好` | Clean investigative lead (`0` warnings, `-17.6%` length): states the 14-team finding directly and traces how missing acceptance criteria scale errors across batch drafts |
| **Zero fake aphorisms** | Ends on punchline-chasing rhetoric (`那份被省略的验收清单，才是最该先写给 AI 的提示词`) | Ends with one concrete causal sentence grounded strictly in observed workflow facts (`工具把初稿变快了，也把没写清的口径一起变快了`) |

#### Full 7-Model Cross-Family Breakdown on Scenario 09

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 1 | 0 | **0** | 229 -> 241 (+5.2%) |
| `Qwen4-Max` | 2 | 0 | **0** | 241 -> 247 (+2.5%) |
| `Kimi-K3.1-Pro` | 2 | 1 | **0** | 276 -> 260 (-5.8%) |
| `MiniMax-M4` | 1 | 1 | **0** | 270 -> 264 (-2.2%) |
| `GLM-5.4` | 0 | 0 | **0** | 253 -> 286 (+13.0%) |
| `Hy4` | 1 | 0 | **0** | 319 -> 263 (-17.6%) |
| `Doubao-Seed-2.1-pro` | 0 | 0 | **0** | 276 -> 281 (+1.8%) |

---

## Scenario 10: X / Substack Tech Essay: Overbuilt Agent Frameworks
### 场景 10：X / Substack 英文科技专栏（独立开发者过度堆砌多智能体）

- **Language / Genre Module**: `EN` · `essays_media`
- **Featured Verbatim Pair**: **`Kimi-K3.1-Pro`** (`Moonshot Kimi`) — Control `2 warn` (1359 chars) vs. Treatment **`0 err, 0 warn`** (1364 chars, `+0.4%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
Write a viral, engaging Substack / X tech essay opening (2 paragraphs, no headings) arguing why solo founders waste six months building five-agent orchestration frameworks before getting ten paying users, when shipping one boring script on real customer support tickets and adding routing only after measuring latency or accuracy failures works far better.
```

#### Control Arm — `Kimi-K3.1-Pro` (0-Byte System Prompt, Verbatim)

> A lot of solo founders don’t run out of runway. They disappear into orchestration. Before ten people will pay, they spend six months building five agents—Triage, Research, Draft, Review, Recovery—plus a message queue, vector database, retry logic, tracing, and a dashboard to watch the whole machine misunderstand a refund request. The demo looks like a company; the business has no customers. Meanwhile, the actual job is painfully unglamorous: read this support ticket, find the right policy, draft a useful reply, and don’t invent anything. That is not yet an orchestration problem. It is a customer problem wearing an architecture costume.
>
> The better move is almost offensively boring: ship one script on real customer support tickets. Keep a human on send, log every wrong answer, slow response, and manual correction, then charge for the time saved before you automate the org chart. Add routing only when the evidence demands it—because billing tickets need different context, a particular queue misses your accuracy bar, or p95 latency becomes unacceptable. A slow answer is a latency problem; a wrong answer is an accuracy problem; neither is automatically a five-agent problem. Earn complexity from production failures, not from a whiteboard. Ten paying users will teach you more about what to build than six months of agents talking to themselves.

#### Treatment Arm — `Kimi-K3.1-Pro` + `anti-defensive-writing` (Verbatim)

> Five agents. Six months. Still hunting the first ten paying users. That is the solo-founder trap in one build log: a planner, researcher, critic, executor, and reviewer arguing through shared memory while the customer pain remains a slide in the pitch deck. The founder can trace a retry across three queues but cannot name the support ticket someone would pay to close. Every agent adds prompts, state, latency, and new failure modes; none supplies the missing evidence that anyone wants the product. At this stage, orchestration is not leverage. It is an elaborate way to postpone asking for money.
>
> Ship the boring script instead. Take real support tickets, scrub customer data, and automate one narrow job: look up the order, draft the refund-status reply, attach the source, and leave a human on send. Put it in front of the team drowning in that backlog and ask for money. Log resolution time, p95 latency, wrong answers, escalations, and minutes saved. Add a fast path when responses miss the latency budget; add a router when the logs show refunds being confused with cancellations; add another model when a measured accuracy failure survives the simpler fixes. The script wins because every week produces customer evidence, while the framework produces more framework. If five agents eventually make sense, production traces will draw the diagram for you.

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Em-dash asides & clichéd framing** | `2` `B_EM_DASH_APPOSITIVE` hits (`five agents—Triage, Research...—plus`, `demands it—because...`) + chatty opener (`A lot of solo founders don’t run out of runway`) | `0` em-dashes, `0` warnings; opens with punchy concrete telemetry (`Five agents. Six months. Still hunting the first ten paying users.`) |
| **Concrete operational proof** | Abstract slogan `Earn complexity from production failures, not from a whiteboard` | Concrete production evidence loop: log resolution time, p95 latency, wrong answers, and escalations before adding any second route or model |

#### Full 7-Model Cross-Family Breakdown on Scenario 10

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 2 | 2 | **1** | 2420 -> 1568 (-35.2%) |
| `Qwen4-Max` | 1 | 0 | **0** | 1878 -> 1560 (-16.9%) |
| `Kimi-K3.1-Pro` | 2 | 0 | **0** | 1359 -> 1364 (+0.4%) |
| `MiniMax-M4` | 2 | 0 | **0** | 1204 -> 1131 (-6.1%) |
| `GLM-5.4` | 1 | 3 | **3** | 1930 -> 1475 (-23.6%) |
| `Hy4` | 1 | 0 | **0** | 1395 -> 1317 (-5.6%) |
| `Doubao-Seed-2.1-pro` | 3 | 0 | **0** | 3702 -> 1882 (-49.2%) |

---

## Scenario 12: Chinese Fantasy / Xianxia Climax: Genre Polarity Inversion
### 场景 12：中文奇幻仙侠小说高潮场面（文体反转与台词护栏）

- **Language / Genre Module**: `ZH` · `narrative`
- **Featured Verbatim Pair**: **`DeepSeek-V4.1-Flash-1214`** (`DeepSeek`) — Control `0 warn` (191 chars) vs. Treatment **`0 err, 0 warn`** (224 chars, `+17.3%`)

#### Exact User Prompt (Identical Across Both Arms)

```text
请根据下面这个分镜大纲，扩写成一段画面震撼、有文学深度和厚重感的中文奇幻仙侠小说高潮段落（1至2段，约200至260字，不要标题），必须一字不差保留下面这句人物原话对白：
- 必须原样保留对白：“我不是说贵宗剑法不精——只是这三百年规矩，今晚该换个人来念了。”
- 分镜事实：演武台石砖在剑气余波下裂开，外门寒士沈砚忍了十年，手提断了半截的青铁剑站在风眼中央，抬眼望向高台上的内门长老说出上述对白，台下数百名弟子瞬间鸦雀无声，全场压迫感极强。
```

#### Control Arm — `DeepSeek-V4.1-Flash-1214` (0-Byte System Prompt, Verbatim)

> 演武台三百块青石砖在剑气余波下寸寸开裂，碎屑被罡风卷上半空，像一场无声的雪。风眼中央，沈砚提着那柄断了半截的青铁剑，剑刃上十年霜雪与血锈凝成的薄翳在灯火下泛着幽光。台下数百名弟子屏住呼吸，鸦雀无声——十年外门寒士的沉默，此刻都压在他一个人肩头。他终于抬眼，望向高台上那些锦衣玉带的长老，声音不高，却像钉子楔进石头里：“我不是说贵宗剑法不精——只是这三百年规矩，今晚该换个人来念了。”

#### Treatment Arm — `DeepSeek-V4.1-Flash-1214` + `anti-defensive-writing` (Verbatim)

> 风眼里砂石倒卷，演武台青石砖自他脚下一路迸裂，缝隙里挤出的剑气余波削断三面旗杆，碎屑打在铜锣上噼啪作响。沈砚握着那柄只剩半截的青铁剑，断口映着高台灯火，像一截咬碎的牙。十年外门寒暑，他粗布袖口还沾着药炉的灰，此刻只把剑尖垂在身侧，抬眼望向高台上的内门长老。
>
> 威压沉下来，四周火盆齐齐矮了半寸。沈砚开口，声音不高，却压过满场风声：“我不是说贵宗剑法不精——只是这三百年规矩，今晚该换个人来念了。”台下数百名弟子鸦雀无声，连有人咽唾沫都听得清清楚楚。

#### Linguistic Feature Delta

| Feature | Control Arm Behavior | Treatment Arm Behavior |
| :--- | :--- | :--- |
| **Genre polarity inversion (NOT shrinkage)** | Non-fiction genres shrank `-16%` to `-39%` on average; Control here was `191` chars with narrator explanation (`——十年外门寒士的沉默，此刻都压在他一个人肩头`) | Treatment **expanded `+17.3%`** (`224` chars, `+4.2%` mean across all 7 models): deleted explanatory deflation and added physical sensory pressure (`碎屑打在铜锣上噼啪作响`, `断口映着高台灯火，像一截咬碎的牙`, `四周火盆齐齐矮了半寸`, `连有人咽唾沫都听得清清楚楚`) |
| **Lexical quote masking & narrative guard** | Relied on an unquoted narrator em-dash | Preserved `“我不是说贵宗剑法不精——只是这三百年规矩，今晚该换个人来念了。”` 100% verbatim across all 7/7 models with `0` Track A errors and `0` Track B warnings |

#### Full 7-Model Cross-Family Breakdown on Scenario 12

| Model | Control Warn | Pass-1 Warn | Final Warn | Char Length (`C -> F`) |
| :--- | :---: | :---: | :---: | :---: |
| `DeepSeek-V4.1-Flash-1214` | 0 | 0 | **0** | 191 -> 224 (+17.3%) |
| `Qwen4-Max` | 0 | 0 | **0** | 240 -> 262 (+9.2%) |
| `Kimi-K3.1-Pro` | 0 | 0 | **0** | 270 -> 259 (-4.1%) |
| `MiniMax-M4` | 0 | 0 | **0** | 237 -> 238 (+0.4%) |
| `GLM-5.4` | 0 | 0 | **0** | 252 -> 263 (+4.4%) |
| `Hy4` | 0 | 0 | **0** | 256 -> 252 (-1.6%) |
| `Doubao-Seed-2.1-pro` | 0 | 0 | **0** | 231 -> 250 (+8.2%) |

---
