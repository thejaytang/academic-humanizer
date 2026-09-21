<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/English-1f6feb?style=for-the-badge" alt="English"></a>
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/中文-d73a49?style=for-the-badge" alt="中文"></a>
</p>

<h1 align="center">Academic Humanizer</h1>

<p align="center">
  改善学术表达，但不改写研究本身。
</p>

<p align="center">
  <a href="https://github.com/thejaytang/academic-humanizer/actions/workflows/validate.yml"><img src="https://github.com/thejaytang/academic-humanizer/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="https://github.com/thejaytang/academic-humanizer/releases/tag/v1.2.1"><img src="https://img.shields.io/badge/release-v1.2.1-2ea44f" alt="v1.2.1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/Codex-skill-111827" alt="Codex skill">
</p>

学术文本常见两种相反的问题：语言看似流畅，却缺乏具体内容；研究内容准确，却难以让读者迅速抓住论点。`academic-humanizer` 同时处理这两类问题，在改善清晰度、简洁性、章节功能、作者 voice 和目标 venue 匹配的同时，保护原文的 claims、evidence、数字、引文、公式和不确定性。

它不是普通的改写器，而是一套带有明确证据边界和 before/after 验证闸门的学术编辑工作流。

## 为什么使用它？

- **保护研究内容**：为 claims、数字、引文、公式、术语和 scope conditions 建立 preservation ledger。
- **按照章节职责编辑**：分别处理摘要、引言、文献综述、理论、方法、结果、讨论、结论、回复信、投稿信和研究计划。
- **基于证据匹配作者 voice**：从用户提供的写作样本中提取稳定倾向，而不是复制句子。
- **校准 claim 与 evidence**：区分描述、相关、因果推断、机制解释、外推和 proposal feasibility。
- **消除防御性表达**：把 reviewer-facing disclaimer、重复 caveat 和 evidence-boundary over-signaling 改为直接、正向限定的 claim。
- **默认 minimal edits**：只在用户要求或局部修改无法解决问题时进行结构性压缩。
- **独立复核修改结果**：对重要修改输出 `PASS`、`PASS WITH QUERIES` 或 `FAIL`。

## 修改示例

下面三个案例分别展示三种编辑判断：删除防御性 framing、在不虚构证据的前提下压缩模板化表达，以及识别已经严谨、无需改写的段落。

### 1. Results：删除防御性表达，但不隐藏限制

#### 原文

> Although the improvement is only 1.8 percentage points, the result remains encouraging given the challenging evaluation environment. The intervention increased task completion from 66.6% in the control group to 68.4% in the treatment group (difference = 1.8 percentage points, 95% CI [0.4, 3.2], p = .014). However, we emphasize that we do not claim that the intervention is universally effective, and it should be noted that no measurable improvement was observed for 30-day retention (p = .61). This null result may potentially reflect the relatively short observation period, although the available evidence cannot establish that explanation.

#### 修改后

> The intervention increased task completion from 66.6% in the control group to 68.4% in the treatment group (difference = 1.8 percentage points, 95% CI [0.4, 3.2], p = .014). No measurable improvement was observed for 30-day retention (p = .61). One possible explanation for this null result is the relatively short observation period, although this mechanism was not tested.

#### 修改理由

- 删除 `only`、`encouraging` 和 `challenging evaluation environment` 等评价性 framing，让结果本身先说话。
- 删除关于 universal effectiveness 的预防性辩解。原文报告的适用范围和 null result 已经构成清晰边界。
- 保留全部 effect estimate、confidence interval、p-value 和不利的 retention result。
- 保留短观察期这一解释，同时准确说明该机制尚未经过检验。

### 2. Introduction：以具体贡献替代宣传式模板

#### 原文

> In recent years, explainable artificial intelligence has attracted increasing attention and has become a crucial component of the rapidly evolving digital landscape. Numerous studies have explored this complex and multifaceted topic [3, 5, 7, 11]. Nevertheless, important challenges remain, and existing approaches fail to provide a comprehensive understanding of how explanations influence managerial decisions. To the best of our knowledge, this study is the first to develop a novel framework that bridges this critical gap. By shedding light on the intricate relationship between explanation quality and managerial trust, our work has broad implications for organizations and paves the way for a new paradigm in human–AI collaboration.

#### 修改后

> Prior research examines explainable AI and its role in managerial decision-making [3, 5, 7, 11], but it has not fully explained how explanation quality shapes managerial trust. We develop a framework for analyzing this relationship and its implications for human–AI collaboration.

#### 修改理由

- 保留引文，以及 explainable AI、explanation quality 与 managerial trust 之间的实质关系。
- 删除泛化的背景铺陈、空洞强化词，以及 `critical gap`、`new paradigm` 等宣传性表达。
- 删除未经核实的 `first` claim，而不是将其弱化为另一种模糊的 novelty 套话。只有 novelty search 能够支持时才应恢复。
- 不虚构研究发现。发表前应核查这些引文是否支持所述 gap，并在原稿提供依据时写明 framework 的具体理论增量。

### 3. Discussion：保留已经校准良好的段落

#### 原文

> Participants were recruited from three public hospitals between January and June 2025. Because enrollment was limited to patients who could provide informed consent, the sample does not represent patients requiring emergency treatment or intensive care. The estimated association between treatment adherence and 90-day readmission was β = −0.42 (95% CI [−0.67, −0.17], p = .001), but the observational design does not identify a causal effect. Adjustment for baseline severity reduced the estimate to β = −0.39, while excluding patients with incomplete medication records produced β = −0.41. These analyses support the stability of the association within the sampled population, although unmeasured confounding remains relevant to its interpretation.

#### 修改后

> Participants were recruited from three public hospitals between January and June 2025. Because enrollment was limited to patients who could provide informed consent, the sample does not represent patients requiring emergency treatment or intensive care. The estimated association between treatment adherence and 90-day readmission was β = −0.42 (95% CI [−0.67, −0.17], p = .001), but the observational design does not identify a causal effect. Adjustment for baseline severity reduced the estimate to β = −0.39, while excluding patients with incomplete medication records produced β = −0.41. These analyses support the stability of the association within the sampled population, although unmeasured confounding remains relevant to its interpretation.

#### 修改理由

- 不做修改，因为每一处限制都承担了实质性的推断功能。
- 保留功能性的 passive voice、样本外推边界、非因果解释、robustness results 和 unmeasured-confounding limitation。
- 体现该 skill 的停止规则：minimal editing 有时意味着让成熟的学术表达保持原样。

重点不是让段落“看起来不像 AI”，而是只在证据和 section function 支持修改时改善文本。

更多内容见 [before/after 示例](examples/before-after.md) 和 [行为验收案例](tests/behavior-cases.md)。

## 工作流程

```mermaid
flowchart TD
  N0["文本与作者样本"]
  N1["保留论断与证据"]
  N2["按要求修改"]
  N3["独立复查修改结果"]
  N4["作者复核"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
  N3 --> N4
```

```text
确定 editing contract
      ↓
确定 evidence scope + 建立 preservation ledger
      ↓
检查信息价值与 section function
      ↓
实施最小有效修改
      ↓
执行 anti-defensive pass
      ↓
独立比较 before/after
      ↓
PASS | PASS WITH QUERIES | FAIL
```

## 五种模式

| 模式 | 适用任务 |
|---|---|
| `Polish` | 对段落进行最小而完整的语言润色 |
| `Audit` | 只诊断，不改写 |
| `Polish + audit` | 投稿文本、高风险文本或大幅修改 |
| `Voice profile` | 根据作者样本和目标 venue 匹配写作风格 |
| `Structural compression` | 重构、缩短或满足字数限制 |

## 安装

```bash
git clone https://github.com/thejaytang/academic-humanizer.git ~/.codex/skills/academic-humanizer
```

开始一个新的 Codex turn，然后显式调用：

```text
使用 $academic-humanizer 对 Discussion 进行 minimal edits。
保留所有数字、引文、限制条件和因果边界。
```

更新现有安装：

```bash
git -C ~/.codex/skills/academic-humanizer pull --ff-only
```

也可以从 [最新 Release](https://github.com/thejaytang/academic-humanizer/releases/tag/v1.2.1) 下载可直接安装的 ZIP。

## 常用调用方式

### 匹配作者 voice 和目标 venue

```text
使用 $academic-humanizer 的 Voice profile 模式。只提取这两份作者样本中
反复出现的特征，然后润色 Introduction。请区分正式 venue 要求与风格推断。
```

### 只审计，不改写

```text
使用 $academic-humanizer 的 Audit 模式，不要修改稿件。逐段识别
section-function failure 和 claim-evidence mismatch，并给出 severity、
confidence、证据和最小干预建议。
```

### 安全压缩字数

```text
使用 $academic-humanizer 的 Structural compression 模式，把摘要缩减到
200 词。修改前先分类每句话，并保留全部结果、限制、数字、引文和因果边界。
```

## 证据边界

| 范围 | 允许的操作 |
|---|---|
| **Text-only** | 只使用段落中可见的证据，缺少支持时提出问题 |
| **Source-backed** | 对照用户提供的稿件、表格、图形、参考文献和分析结果 |
| **Externally verified** | 仅在获得授权时核查最新规则或事实，并优先使用官方来源 |

流畅的句子不能代替证据。缺失的支持应转化为 author query。

## 验证与测试

运行确定性的仓库检查：

```bash
python3 tests/validate_package.py
```

该测试检查 skill manifest、必要资源、调用 metadata、双语 README 链接、来源链接和未完成占位符。GitHub Actions 会在每次 push 和 pull request 时运行同一检查。

[行为验收案例](tests/behavior-cases.md) 进一步定义了语义保持、claim calibration、anti-defensive editing、section-aware editing、voice matching 和 structural compression 的预期不变量。静态测试不会用关键词数量冒充语言质量评估。

## 仓库结构

```text
academic-humanizer/
├── SKILL.md
├── README.md
├── README.zh-CN.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── examples/
│   └── before-after.md
├── references/
│   └── rubric.md
└── tests/
    ├── behavior-cases.md
    └── validate_package.py
```

## 来源与归属

当前实现结合并重新组织了两个 MIT-licensed 仓库中的思想：

1. [AIScientists-Dev/academic-humanizer at `94b88b2`](https://github.com/AIScientists-Dev/academic-humanizer/tree/94b88b23703bed7df507acae7d6d5876209a0cdf)：上游 academic-humanizer 项目，`SKILL.md` 版本为 `0.3.3`。本项目借鉴了 academic-register protection、作者 voice 与 venue 匹配、claim-evidence discipline，以及不以 detector evasion 为目标的边界。
2. [thejaytang/academic-ai-style-auditor at `b909f82`](https://github.com/thejaytang/academic-ai-style-auditor/tree/b909f82df7d43ca04370f9215f6bac3a648141e3)：作者此前的 Codex skill。本项目吸收了逐段审计、severity/confidence 判断、基于证据的诊断和 false-positive controls。

新版进一步增加了 editing contract、evidence-scope classification、preservation ledger、信息价值闸门、section-specific rules、命题级语义检查、跨 artifact 一致性检查和独立 validation。

anti-defensive 层还参考了：

3. [Worigin0314/academic-defensive-writing-auditor at `89f26b8`](https://github.com/Worigin0314/academic-defensive-writing-auditor/tree/89f26b8a7f8149e6458f657010d354587d42cfe9)：主要吸收 necessary caveat 与 reviewer-facing defensiveness 的区分，以及 evidence-boundary over-signaling 检查。
4. [Kiterlin/anti-defensive-writing at `db4cf52`](https://github.com/Kiterlin/anti-defensive-writing/tree/db4cf529cef0fe311e314a3f21c348f655942d9d)：主要吸收 direct-claim 与 positive-scope rewriting 原则。

这些原则受到明确的 integrity backstop 约束：可以删除作者的道歉式表达和 imagined-reviewer framing，但不得隐藏不利结果、null results、矛盾证据、rival explanations 或实质性限制。

这是一个独立的衍生实现，不是 OpenAI 官方项目，也不是 AIScientists-Dev 的官方发行版本。

## 负责任使用

- 不根据写作风格判断某个人是否使用 AI。
- 不针对 detector score 优化文本，也不掩盖内容来源。
- 不虚构事实、引文、机制、结果、限制条件或作者偏好。
- 遵守相关机构、资助方、期刊和会议的披露及作者身份政策。
- 所有修改都属于需要作者复核的编辑辅助。

## License

项目使用 [MIT License](LICENSE)，并保留上游版权说明。
