# Academic Humanizer

An evidence-bound Codex skill for polishing and auditing academic writing while preserving the underlying scholarship.

Current release: `v1.0.0`

`academic-humanizer` improves clarity, concision, paragraph function, authorial voice, and venue fit. It also checks whether claims remain proportional to the evidence supplied with the manuscript. The skill is designed for manuscripts, theses, abstracts, literature reviews, rebuttals, cover letters, and research proposals.

It is not an authorship detector and is not designed to evade AI-detection or disclosure requirements.

## 中文简介

`academic-humanizer` 是一个面向 Codex 的学术语言润色与审计 skill。它将语言修改、信息价值判断、作者 voice 匹配、目标 venue 匹配、claim-evidence calibration 和修改后独立验证整合为一个流程。

核心原则是：改善表达，但不改变研究本身。数字、引文、公式、结果方向、因果强度、研究边界和技术术语均受到 preservation ledger 保护。

## Capabilities

- **Minimal academic editing**: makes the smallest effective revision instead of rewriting correct prose for cosmetic variety.
- **Information prioritization**: classifies sentences as essential, supporting, procedural, redundant, or misplaced before structural compression.
- **Section-aware editing**: applies different functional checks to abstracts, introductions, literature reviews, theory, methods, results, discussions, conclusions, rebuttals, cover letters, and proposals.
- **Claim-evidence calibration**: maps each material claim to its evidence anchor, inference type, scope, and warranted verb.
- **Author voice matching**: derives recurring style tendencies from supplied author samples without copying distinctive sentences or importing claims.
- **Venue matching**: distinguishes binding official requirements from provisional stylistic inference.
- **False-positive controls**: preserves legitimate hedging, passive voice, technical repetition, statistical language, and discipline-specific conventions.
- **Independent validation**: compares the revision with the original for coverage, protected-content equality, semantic fidelity, consistency, and newly introduced defects.

## Workflow

```text
Editing contract
      ↓
Evidence scope + preservation ledger
      ↓
Information-value and section-function review
      ↓
Minimal language revision
      ↓
Independent before/after validation
      ↓
PASS | PASS WITH QUERIES | FAIL
```

## Modes

| Mode | Use when |
|---|---|
| `Polish` | The user asks to improve or humanize a passage |
| `Audit` | Diagnosis is needed without rewriting |
| `Polish + audit` | The text is submission-facing, high-stakes, long, or heavily edited |
| `Voice profile` | Representative author samples are available |
| `Structural compression` | The user requests restructuring, shortening, or word-limit reduction |

## Repository structure

```text
academic-humanizer/
├── SKILL.md
├── README.md
├── LICENSE
├── agents/
│   └── openai.yaml
└── references/
    └── rubric.md
```

`SKILL.md` contains the operating workflow. `references/rubric.md` contains the detailed severity scale, diagnostic families, false-positive controls, claim-verb calibration, and independent comparison checklist.

## Installation

Clone the repository directly into the Codex skills directory:

```bash
git clone https://github.com/thejaytang/academic-humanizer.git ~/.codex/skills/academic-humanizer
```

If the directory already exists, update it from the repository instead of cloning another copy:

```bash
git -C ~/.codex/skills/academic-humanizer pull --ff-only
```

The skill becomes discoverable in a new Codex turn.

## Usage

Explicit invocation:

```text
Use $academic-humanizer to polish this Discussion section with minimal edits.
Preserve every number, citation, limitation, and causal boundary.
```

Voice and venue matching:

```text
Use $academic-humanizer to match the voice in author-sample.pdf and polish
manuscript.docx for the target venue. Separate binding venue requirements
from stylistic inferences.
```

Audit only:

```text
Use $academic-humanizer in audit mode. Do not rewrite the manuscript.
Identify section-function problems and claim-evidence mismatches by paragraph.
```

Structural compression:

```text
Use $academic-humanizer to reduce this abstract to 200 words. Mark content as
essential, supporting, procedural, redundant, or misplaced before editing.
```

## Evidence boundaries

The skill distinguishes three evidence scopes:

- **Text-only**: it uses only evidence visible in the passage and does not fill missing support.
- **Source-backed**: it checks against manuscript materials, tables, figures, references, or analysis outputs supplied by the user.
- **Externally verified**: it verifies current rules or factual claims only when the task authorizes external verification, prioritizing official sources.

Missing evidence is returned as an author query. Fluent prose is never treated as evidence.

## Sources and attribution

This implementation combines and substantially reorganizes ideas from two MIT-licensed repositories:

1. [AIScientists-Dev/academic-humanizer at `94b88b2`](https://github.com/AIScientists-Dev/academic-humanizer/tree/94b88b23703bed7df507acae7d6d5876209a0cdf), the upstream academic-humanizer project (`SKILL.md` version `0.3.3`). It informed the academic-register protections, author voice and venue matching, claim-evidence discipline, and the explicit boundary against detector evasion.
2. [thejaytang/academic-ai-style-auditor at `b909f82`](https://github.com/thejaytang/academic-ai-style-auditor/tree/b909f82df7d43ca04370f9215f6bac3a648141e3), the author's earlier Codex skill. It contributed the paragraph-level audit model, severity and confidence judgments, evidence-based diagnosis, and false-positive controls.

The present version adds an explicit editing contract, evidence-scope classification, preservation ledger, information-value gate, section-specific editing rules, proposition-level semantic checks, cross-artifact consistency checks, and an independent validation gate.

This repository is an independent derivative implementation. It is not an official OpenAI project and is not an official release of AIScientists-Dev.

## Responsible use

- Do not use the skill to infer whether a person used AI.
- Do not optimize text for an AI-detector score or disguise provenance.
- Do not fabricate facts, citations, mechanisms, results, limitations, or author preferences.
- Follow the disclosure and authorship requirements of the relevant institution, funder, journal, or conference.
- Treat revisions as editorial assistance requiring author review.

## License

Released under the MIT License. See [LICENSE](LICENSE) for the license and upstream notices.
