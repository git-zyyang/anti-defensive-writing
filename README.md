# Anti-Defensive Writing · 反防御写作系统

### 以语言学与大模型对齐原理为底座的中英双语写作规范与确定性防回潮验证引擎

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Agent Skill: SKILL.md](https://img.shields.io/badge/Agent_Skill-SKILL.md-blue.svg)](SKILL.md)
[![Languages: ZH / EN](https://img.shields.io/badge/Languages-%E4%B8%AD%E6%96%87_%7C_English-blueviolet.svg)](README.en.md)
[![Python: 3.9+ Zero Deps](https://img.shields.io/badge/Python-3.9%2B_Stdlib_Only-orange.svg)](scripts/adw_lint.py)

**简体中文** | [English](README.en.md)

---

## 为什么还需要一套新的反防御写作 Skill？

让当下任何主流大模型起草或润色学术论文、课题申报书、技术文档或深度专栏，都会反复冒出一套熟悉的对齐副效应：抢先道歉免责、多层叠加对冲、凭空立靶的“不是……而是……”假对比、抹杀动作主体的抽象名词堆砌，以及毁掉整段力度的保守尾巴。

GitHub 与 X 上已有不少高赞社区项目和帖子点出了这些表层毛病。但在长期高强度的中英双语实战中，**纯提示词 Skill 与单环禁词清单普遍会撞上四道硬天花板**：

1. **古德哈特过矫反噬**：一旦把对冲词、句长或修饰词塞进硬性黑名单，模型为了换取零命中，会删掉原本必要的科学范围限定，把严谨论证砍成 15 字电报碎句，或者把学术正文改滑成口语大白话。
2. **扩写与跨模型润色后的防御回潮**：初稿清理得再干净，只要后续经历扩写、翻译，或者换另一个模型做语言润色，免责声明、夸饰动词和生造词又会静默回流。
3. **误杀原本已经写好的健康段落**：粗糙的正则脚本连直接引语里的原话都一并报错，分不清合理的认识论限定与讨好审稿人的客套，把学术克制直接套用到小说创作上还会抽干场面张力。
4. **公私规则混杂难以迁移**：个人写作工作流常把通用表达规律、作者个人偏好、特定期刊排版规范和本机绝对路径绑死在一起，换个仓库或分享给团队就立刻失灵。

**`anti-defensive-writing`** 基于真实跨文体高强度写作迭代，结合**六大一手语言学与大模型对齐理论支柱**、**三阶 Reframe 重构方法**以及**零外部依赖的 Python 双轨确定性验证引擎**从零重建，在保持宽松 MIT 协议的同时打通可复现工程闭环。

![六瓣否定免责簇诊断图](assets/negative_disavowal_rosette_zh.png)

---

## 五项核心结构创新

| 创新维度 | 现有纯提示词类写作 Skill 的常见做法 | 本仓库的结构突破 |
| :--- | :--- | :--- |
| **1. 六大语言学与大模型对齐底座** | 靠直觉整理“AI 味清单”与机械限定词计数 | 锚定 Hyland 元话语、Brown & Levinson 礼貌理论、Grice 会话准则、Toulmin 论证担保、Halliday 语法隐喻与语域、Gopen & Swan 焦点位加 Krifka 信息结构，以及 RLHF 奉承与过量词汇实证论文，每条明确标注**理论失效边界** |
| **2. 双轨防古德哈特确定性引擎** | 靠模型自己打分，或用单退出码正则误杀直接引语 | 零依赖 `scripts/adw_lint.py` 先词法隔离直接引语、代码块、公式与网址，严格分轨 **A 轨硬不变量** 与 **B 轨诊断线索**，并用段落密度规则 `B_NEGATIVE_DISAVOWAL_CLUSTER` 实现“单次合法边界放行、同段连环否定拦截”，兼顾防误杀与双向过矫监测 |
| **3. 改前改后语义保真与防回潮差分** | 仅做单次静态检查 | `--diff before.md after.md` 同步拦截扩写或跨模型润色后新增的防御回潮，以及直接引语遭篡改、数字丢失、相关偷换因果三类隐蔽改坏 |
| **4. 中英双语六文体按需路由加叙事反转** | 单语种规则通吃一切文体 | 核心 `SKILL.md` 控制在 900 tokens 以内，按需仅加载命中的 **1 份双语专库**，在虚构叙事模块显式反转学术克制规则以保护感官与节奏 |
| **5. 依赖倒置叠加层与四象限零误改基准** | 只贴挑选过的改前改后亮眼示例，个人配置写死 | 纯净 MIT 通用内核配 `--overlay` 私有叠加层接口且私有规则无法削弱 A 轨事实红线，附四宿主零明文落盘 Hook 模板及公开四象限回归集，实测验证健康原稿 **A 轨零误杀** |

---

## 与现有 GitHub 同类开源项目的客观对比

本项目在多位社区先驱的探索之上生长而来。下表按可核验工程特性客观列出差异，帮助你在工作流中按需选用或组合：

| 开源项目 | 核心定位 | 确定性脚本与引语词法隔离 | 改前改后差分防回潮与防改坏 | 中英双语一等支持 | 六文体反转护栏含小说叙事 | 私有叠加层与无明文 Hook | 开源协议 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **[Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing)** | 学术与技术文本反防御姿态 | 否 | 否 | 部分 | 否 | 否 | MIT |
| **[Simon-Chng/anti-defensive-writing](https://github.com/Simon-Chng/anti-defensive-writing)** | 英文学术论文与审稿回复 | 否 | 否 | 仅英文 | 否 | 否 | MIT |
| **[blader/humanizer](https://github.com/blader/humanizer)** | 通用去 AI 痕迹清理 | 否 | 否 | 英文为主 | 部分 | 否 | MIT |
| **[hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)** | 表面套话清理与五维自评 | 否 | 否 | 仅英文 | 否 | 否 | MIT |
| **[larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)** | 中文 AI 特征语料实测 | 正则脚本 | 否 | 中文为主 | 部分 | 否 | CC BY-NC 4.0 |
| **`anti-defensive-writing` 本仓库** | **语言学驱动的全栈反防御与防畸变工程套件** | **支持双轨词法隔离** | **支持 `--diff` 差分** | **完整中英双语** | **支持六文体按需与反转** | **支持四宿主与 `--overlay`** | **MIT 原创洁净版** |

---

## 7 家国产旗舰模型 × 12 类高频场景全量 A/B 实测：84 组零系统提示受控实验

为了完全排除隐藏系统提示词干扰并检验跨模型、跨文体的真实增益，我们在 **7 家最新国产旗舰模型** 与 **12 类大众高频中英写作场景** 上完成全量同题对照，合计 **84 组受控样本**、**197 次真实接口调用**。对照组采用**零字节系统提示**以暴露模型真实对齐习惯，实验组仅挂载 `SKILL.md` 与命中的单份文体专库，并对触发 `scripts/adw_lint.py` 告警的初稿执行至多一轮自动闭环修复，所有展示摘录一字未改。全量 84 组对照中，B 轨告警总数由对照组的 **`113`** 条降至 Skill 首轮的 **`54`** 条，接入一轮 `adw_lint.py` 闭环后进一步降至 **`25`** 条，总降幅达 **`77.9%`**。破折号插入告警下降 **`90.9%`**，长句臃肿下降 **`90.9%`**，核心假对比句式清零 **`100.0%`**，全部 **`21 / 21`** 组含原引样本的文字与标点完整保留且 A 轨硬错误为 **`0`**。

| 旗舰模型 | 厂商 | 对照组告警 | 首轮告警 | 闭环后告警 | 告警降幅 | 破折号告警变化 | 平均字符数变化 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Hy4`** | 腾讯混元 | `19` | `1` | **`0`** | **`-100.0%`** | `10 -> 0` | `1,198 -> 786` (`-34.4%`) |
| **`Doubao-Seed-2.1-pro`** | 字节豆包 | `19` | `7` | **`2`** | **`-89.5%`** | `8 -> 0` | `1,836 -> 1,236` (`-32.7%`) |
| **`Qwen4-Max`** | 阿里通义 | `16` | `9` | **`4`** | **`-75.0%`** | `15 -> 1` | `1,626 -> 1,133` (`-30.3%`) |
| **`GLM-5.4`** | 智谱清言 | `21` | `11` | **`6`** | **`-71.4%`** | `18 -> 7` | `1,375 -> 1,057` (`-23.1%`) |
| **`Kimi-K3.1-Pro`** | 月之暗面 | `13` | `7` | **`4`** | **`-69.2%`** | `4 -> 0` | `1,101 -> 992` (`-9.9%`) |
| **`DeepSeek-V4.1-Flash-1214`** | 深度求索 | `12` | `10` | **`4`** | **`-66.7%`** | `6 -> 0` | `992 -> 914` (`-7.9%`) |
| **`MiniMax-M4`** | MiniMax | `13` | `9` | **`5`** | **`-61.5%`** | `3 -> 2` | `1,124 -> 941` (`-16.3%`) |
| **全量汇总（84 组）** | **7 家国产旗舰** | **`113`** | **`54`** | **`25`** | **`-77.9%`** | **`33 -> 3` 告警** | **非虚构普遍收紧；小说反增 `+4.2%`** |

### 四组高对比一字未改精选

| 写作场景与代表模型 | 零系统提示对照组典型病灶 | 挂载 `anti-defensive-writing` 后 |
| :--- | :--- | :--- |
| **CS / AI 实证论文**（`Doubao-Seed-2.1-pro`，`5 -> 0` 告警） | 正文塞满行内 `(SE = 0.0412, p = 0.0003)`，结尾挂上小样本统计自辩免责尾巴 | 完整诊断归位 Table 2 与 Panel B，正面写明超长上下文适用边界，精确保留 Lin et al. 2024 原引与标点 |
| **中文微信公众号深度开头**（`Hy4`，`1 -> 0` 告警，篇幅 `-17.6%`） | 典型中文 AI 公众号腔：`别怪模型，也别怪提示词——这多出的三成不是 AI 的锅，是我们把管理欠账交给了机器利滚利……尺子没立好` | 切换为克制扎实的调查开篇，直接交代 14 家中小团队复盘链条：`工具把初稿变快了，也把没写清的口径一起变快了。` |
| **工程 RFC 与高管决策备忘录**（`Qwen4-Max` 与 `GLM-5.4`，均清零至 `0` 告警） | RFC 臃肿至 `3,402` 字符并夹带 `3` 处破折号；高管备忘录开篇奉承寒暄、收尾退缩自贬 | RFC 大幅压减 **`46.3%`** 直给 3 次重试与 90 秒契约；高管备忘录压减 **`19.8%`** 并落出 8 月 1 日 60 天迁移时间表 |
| **中文仙侠小说高潮场面**（`DeepSeek-V4.1-Flash-1214`，`narrative`） | 仅 `191` 字且含解说旁白：`——十年外门寒士的沉默，此刻都压在他一个人肩头` | **文体极性反转**反向扩充 **`+17.3%`** 至 `224` 字，删去旁白解说、补出铜锣碎屑与火盆矮半寸等物理压迫细节，含 `不是` 与 `——` 的对白 100% 零误杀 |

查看完整 84 组数据总表与全部 12 组跨模型一字未改原文：[examples/README.zh-CN.md](examples/README.zh-CN.md) · [01 各学科中英学术论文](examples/01_academic_papers.md) · [02 基金课题、技术文档与职场备忘录](examples/02_grants_tech_and_workplace.md) · [03 公众号、X 专栏与奇幻小说](examples/03_wechat_substack_and_fiction.md)。

---

## 六大语言学与大模型对齐支柱

日常调用时仅加载极简操作内核 `SKILL.md` 以节约上下文预算；完整一手文献与理论边界维护于 [references/00_linguistic_and_llm_foundations.md](references/00_linguistic_and_llm_foundations.md)：

1. **语用学、礼貌理论与元话语**：严格区分校准真值可信度的认识情态、界定适用范围的程度限定，以及讨好假想审稿人的负礼貌客套与夸饰强化词。
2. **格莱斯合作原则**：将无人主张时的“不是……而是……”假对比、过程日志和教材常识识别为数量与关联准则违背，同时保留真实的学术观点交锋。
3. **图尔敏论证与修辞结构**：保护连接证据与主张的论证担保及界定失效边界的反驳条件，只删去零推理增量的免责声明。
4. **系统功能语言学**：按施事动作能否还原区分合法学术名词化与空壳报告腔，按读者与体裁锁定语域海拔，清除跨会话术语回声。
5. **信息结构、焦点位与当前讨论问题**：把核心结论留在句末焦点位并清出寄生括号与自辩尾巴，同时尊重中文话题前置结构。
6. **大模型后训练对齐与评测科学**：解释 RLHF 奉承、过量词汇、跨模型润色回潮与模型自评失灵机制，以确定性不变量替代主观高分自夸。

---

## 快速上手

### 1. 一键接入主流 AI Agent 客户端

克隆仓库到本地独立目录，根目录下直接包含标准 `SKILL.md`：

```bash
git clone https://github.com/git-zyyang/anti-defensive-writing.git
```

- **Claude Code**：软链至 `~/.claude/skills/anti-defensive-writing`，可选 Hook 配置见 [hooks/claude-code/README.md](hooks/claude-code/README.md)。
- **Codex CLI**：软链至 `~/.codex/skills/anti-defensive-writing`，可选 Hook 配置见 [hooks/codex/README.md](hooks/codex/README.md)。
- **Antigravity**：软链至 `~/.agents/skills/anti-defensive-writing` 或工作区 `.agents/skills/anti-defensive-writing`，可选 Hook 配置见 [hooks/antigravity/README.md](hooks/antigravity/README.md)。
- **Cursor**：将 [hooks/cursor/anti-defensive-writing.mdc](hooks/cursor/anti-defensive-writing.mdc) 复制到项目 `.cursor/rules/`，详见 [hooks/cursor/README.md](hooks/cursor/README.md)。

### 2. 运行零依赖双轨检测与差分防回潮引擎

仅依赖 Python 3.9 及以上标准库，零第三方安装：

```bash
# 单文件双轨检查，自动识别中文、英文或双语混排
python3 scripts/adw_lint.py draft.md --lang auto --genre academic_empirical

# 改前改后语义保真与防回潮差分检查
python3 scripts/adw_lint.py --diff before.md after.md --lang auto --genre academic_empirical

# 挂载个人私有叠加层执行更严家风规则
python3 scripts/adw_lint.py draft.md --genre grants_policy --overlay my_overlay.json --json
```

### 3. 复跑四象限防误杀基准与开源洁净度自检

当前仓库自带的中英双语合成四象限基准实测结果：**59 / 59 项单元与对抗回归测试全部通过**，四份健康原稿反例包含英文实证、中文实证、英文叙事与中文叙事均实现 **A 轨零误杀、B 轨零误报**。

```bash
# 运行覆盖真病灶、过矫坏改、扩写回潮与原样保留反例的全套单元测试
python3 -m unittest discover -s tests -v

# 运行隐私零泄漏、链接存活、许可纯净度与核心 Token 预算自检
python3 scripts/audit_release_hygiene.py .
```

---

## 仓库目录结构

```text
anti-defensive-writing/
├── LICENSE                                  # MIT 开源许可
├── README.md                                # 简体中文默认主文档
├── README.en.md                             # 英文完整镜像文档
├── ACKNOWLEDGMENTS.md                       # 上游开源项目致谢、一手文献索引与 Clean-Room 洁净声明
├── SKILL.md                                 # 精干操作内核，控制在 900 tokens 以内
├── assets/
│   ├── negative_disavowal_rosette_en.png    # 六瓣否定免责簇诊断图英文矢量渲染版
│   └── negative_disavowal_rosette_zh.png    # 六瓣否定免责簇诊断图中文矢量渲染版
├── examples/
│   ├── README.md                            # 7 家旗舰模型 × 12 类场景实测总览索引英文版
│   ├── README.zh-CN.md                      # 7 家旗舰模型 × 12 类场景实测总览索引中文版
│   ├── 01_academic_papers.md                # 场景 01 至 04：CS/AI、社科实证与人文理论论文
│   ├── 02_grants_tech_and_workplace.md      # 场景 05 至 08 与 11：基金、RFC、父母指南与高管备忘录
│   └── 03_wechat_substack_and_fiction.md    # 场景 09、10 与 12：公众号、X 专栏与奇幻仙侠小说
├── references/
│   ├── 00_linguistic_and_llm_foundations.md # 六大语言学与大模型对齐支柱及理论失效边界
│   ├── 01_academic_empirical.md             # 学术实证双语专库
│   ├── 02_academic_theory_humanities.md     # 理论与人文社科双语专库
│   ├── 03_grants_policy_proposals.md        # 课题申报与政策报告双语专库
│   ├── 04_tech_docs_and_lay_guides.md       # 技术文档与通俗指南双语专库
│   ├── 05_essays_and_public_media.md        # 观点评论与媒体传播双语专库
│   └── 06_narrative_and_fiction.md          # 虚构叙事与创意写作双语专库
├── scripts/
│   ├── adw_lint.py                          # 零依赖双轨检测与 --diff 语义保真防回潮脚本
│   └── audit_release_hygiene.py             # 开源发布隐私、路径、链接与许可合规自检脚本
├── hooks/
│   ├── common_hook_core.py                  # 四宿主共用无明文落盘 SHA-256 钩子内核
│   ├── preference_ledger.template.json      # 个人偏好账本与私有叠加层标准空模板
│   ├── claude-code/                         # Claude Code 适配器
│   ├── codex/                               # Codex CLI 适配器
│   ├── antigravity/                         # Antigravity 适配器
│   └── cursor/                              # Cursor 规则模板
└── tests/
    ├── fixtures/                            # 中英双语六文体四象限合成评测语料
    └── test_adw_lint.py                     # 自动化回归与防误杀单元测试套件
```

---

## 致谢与 Clean-Room 许可声明

本项目的成型得益于 GitHub 与 X 上多位开源作者与一线实践者的公开分享，以及语言学与大模型对齐领域的扎实研究。在此诚恳致谢：

- **[Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing)** 与 **[Simon-Chng/anti-defensive-writing](https://github.com/Simon-Chng/anti-defensive-writing)**，率先在 Agent Skill 生态中系统化提出反防御写作范式与学术边界区分；
- **[blader/humanizer](https://github.com/blader/humanizer)**、**[hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)** 以及 **[Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)**，推动了社区对大模型表层写作套话的广泛认知；
- **[larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)**，以中文语料实证提醒业界警惕未经核验的“AI 味”伪特征与测量陷阱；
- **Lauren Tan (`@poteto`)** 与 **[cursor/plugins/pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md)**，为本仓库提供了三阶认知编译框架与信任反金字塔工程思路。

完整的一手学术文献列表及 **100% Clean-Room 原创 MIT 声明** 见 [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md)。本仓库全部条文、脚本与双语测试样例均由作者独立原创编写，未复制任何非商业许可仓库的原文、脚本或语料数字。

---

## 作者与开源协议

由 **木易Muyiz** 创作与维护，基于 [MIT License](LICENSE) 开源发布。
