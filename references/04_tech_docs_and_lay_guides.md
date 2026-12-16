# Genre Profile 04: Technical Documentation & Lay-Audience Guides

Load this profile when writing or editing API references, architecture specs, engineering runbooks, onboarding manuals, or plain-language guides for non-specialist readers.

## 1. Core Posture & Audience Calibration

Good documentation transfers **exact operational competence** with minimum friction. Two opposite pathologies ruin technical and instructional prose: **Session-Echo Bias** (leaking internal expert jargon from earlier work into a beginner guide) and **Defensive Over-Qualification** (burying clear instructions under endless edge-case disclaimers).

- **Kill Session-Echo Bias**: Before drafting a lay guide or onboarding doc, explicitly strip vocabulary inherited from prior high-density technical work. Replace internal tool acronyms, econometric names, or file-format internals (`OOXML`, `SHA-256`, `2SLS`, `headless LibreOffice`) with concrete user actions unless the target audience directly operates those internals.
- **Characters as Subjects, Actions as Verbs**: Name the system component, user role, or command that performs the step. Avoid passive process narration (`it was ensured that...`).
- **Structure by User Decision Flow**: Follow *why this step matters -> what to do -> what failure looks like -> how to recover*. Put verified commands, prerequisites, and exact limits where the reader needs them.
- **Separate Hard Safety Constraints from Defensive Hedging**: Keep real data-loss warnings, security boundaries, and version limits crisp and prominent; cut vague apologies like `"note that performance may vary depending on your specific environment."`

## 2. High-Frequency Failure Modes

| Failure Mode | Typical Surface Signal | Correct Rewrite Action |
| :--- | :--- | :--- |
| **Session-echo jargon leak** | Teaching a non-technical author how to submit a manuscript using terms like `OOXML mathPr`, `regex assertion`, or `headless rendering pipeline` | Translate into plain observable tasks: check font consistency, export PDF, inspect every page visually |
| **Defensive caveat clutter** | `While this script does not guarantee compatibility with every edge case, it attempts to assist users...` | State supported platforms, Python version, and explicit non-goals in one clean Compatibility table |
| **Process-diary leftovers** | `We also confirmed during testing that previous bugs were resolved and scaling does not break output` | Describe current behavior and verification commands directly; move changelogs to release notes |
| **Strawman negation in specs** | `This tool is not a silver bullet, rather it is a helper for...` | State exactly what the tool takes as input, what it checks, and what it returns |
| **Missing prerequisites or silent assumptions** | Showing a command without stating working directory, required permissions, or expected exit code | Pair every command with exact invocation context and pass/fail exit codes |

## 3. Bilingual Before / After & Keep-As-Is Exemplars

### English: Defensive Caveat & Strawman Framing in Technical Docs
- **Before (Defensive + Vague)**:
  > It is worth noting that `adw_lint.py` is not intended to replace human editorial judgment, nor does it claim to catch every nuanced stylistic issue across all possible configurations. Rather, it may potentially help surface common patterns, though users should cautiously verify results in their own workflows.
- **After (Direct Operational Contract)**:
  > `adw_lint.py` runs two checks on Markdown files under Python 3.9+ with zero third-party packages. Track A exits with code `1` on altered direct quotes, dropped numbers in `--diff` mode, unresolved placeholders, or leaked local paths. Track B prints advisory diagnostics on defensive phrasing, false antithesis, and structural drift with exit code `0` for human or agent triage.

### Chinese: 会话回声偏置与工程黑话入侵新手指南
- **改前**：
  > 本指南并非替代专业排版工程师，而是帮助投稿人避免在 OOXML 底层 XML 节点、无头 LibreOffice 渲染管线及 2SLS 回归表跨页锁定中踩坑。需要指出的是，不同投稿系统的兼容边界可能在一定程度上存在差异。
- **改后**：
  > 首次网上投稿前按以下三步自查：第一步，把 Word 文稿导出为 PDF，逐页核对公式字体、表格边框和图题编号是否清晰完整；第二步，检查正文、标题页与投稿信中的作者邮箱和标题字数是否一致；第三步，确认目标期刊采用单盲还是双盲审稿，双盲期刊须先清除文稿内的作者姓名与致谢信息。

### Keep-As-Is Negative Exemplars (Do NOT Edit)
- **EN (Necessary Safety Warning & Exact Limit)**:
  > Running `git reset --hard` permanently discards uncommitted working-tree changes. Commit or stash modified files before executing this command.
  - *Why keep*: Real irreversible safety boundary stated calmly, directly, and once.
- **ZH (必要兼容前提与硬边界)**:
  > 脚本要求 Python 3.9 及以上版本，默认读取 UTF-8 编码的 Markdown 文件；对加密 PDF 与扫描图片不做光学字符识别。
  - *Why keep*: 清楚交代运行前提与明确边界，零客套、零防御自贬。
