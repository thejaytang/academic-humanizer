<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/English-1f6feb?style=for-the-badge" alt="English"></a>
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/中文-d73a49?style=for-the-badge" alt="中文"></a>
</p>

<h1 align="center">Academic Humanizer</h1>

<p align="center">
  Evidence-bound academic editing that improves the writing without rewriting the research.
</p>

<p align="center">
  <a href="https://github.com/thejaytang/academic-humanizer/actions/workflows/validate.yml"><img src="https://github.com/thejaytang/academic-humanizer/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="https://github.com/thejaytang/academic-humanizer/releases/tag/v1.2.0"><img src="https://img.shields.io/badge/release-v1.2.0-2ea44f" alt="v1.2.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/Codex-skill-111827" alt="Codex skill">
</p>

Academic prose often fails in two opposite ways: it can be polished but empty, or precise but difficult to read. `academic-humanizer` addresses both. It revises manuscripts for clarity, concision, paragraph function, authorial voice, and venue fit while protecting claims, evidence, numbers, citations, equations, and uncertainty.

This is not a generic paraphraser. It is an editorial workflow with explicit evidence boundaries and a before/after validation gate.

## Why use it?

- **Preserves the scholarship** through a ledger of protected claims, numbers, citations, equations, terminology, and scope conditions.
- **Edits for the section's real job**, whether the passage is an abstract, theory section, method, result, discussion, rebuttal, cover letter, or proposal.
- **Matches author voice from evidence**, using recurring tendencies in supplied writing samples rather than copying phrases.
- **Calibrates claims to evidence**, distinguishing description, association, causal inference, interpretation, generalization, and proposal feasibility.
- **Removes defensive framing**, replacing reviewer-facing disclaimers and evidence-boundary over-signaling with direct, positively scoped claims.
- **Starts with minimal edits**, then escalates to structural compression only when the user requests it or local changes cannot fix the passage.
- **Audits its own revision**, reporting `PASS`, `PASS WITH QUERIES`, or `FAIL` for substantial edits.

## Quick example

### Before

> In recent years, algorithmic decision-making has attracted increasing attention and has become a crucial component of the rapidly evolving digital landscape. Our comprehensive analysis clearly demonstrates that the proposed intervention is highly effective and has broad implications for organizations.

### After

> This study examines an intervention for organizational algorithmic decision-making. Our analysis suggests that the intervention is effective and may have implications for organizational practice.

### What changed

- Removed generic importance framing and empty intensifiers.
- Calibrated `clearly demonstrates`, `highly effective`, and `broad implications` without erasing the original result direction.
- Kept editorial process language out of the manuscript.
- Did not invent a result, effect size, mechanism, citation, or population.

**Author query, separate from the manuscript:** Add the primary outcome, evaluation context, and effect estimate if available. Without these details, the effectiveness and organizational-implication claims remain underspecified.

The point is not to make the paragraph sound less like AI. The point is to make every sentence earn its claim.

See [more before/after examples](examples/before-after.md) and the [behavioral acceptance cases](tests/behavior-cases.md).

## How it works

```text
Editing contract
      ↓
Evidence scope + preservation ledger
      ↓
Information-value and section-function review
      ↓
Minimal language revision
      ↓
Anti-defensive pass
      ↓
Independent before/after validation
      ↓
PASS | PASS WITH QUERIES | FAIL
```

The skill supports five modes:

| Mode | Best for |
|---|---|
| `Polish` | A clean revised passage with minimal edits |
| `Audit` | Paragraph-level diagnosis without rewriting |
| `Polish + audit` | Submission-facing or heavily edited material |
| `Voice profile` | Matching supplied author samples and a target venue |
| `Structural compression` | Restructuring, shortening, or meeting a word limit |

## Install

```bash
git clone https://github.com/thejaytang/academic-humanizer.git ~/.codex/skills/academic-humanizer
```

Start a new Codex turn, then invoke the skill explicitly:

```text
Use $academic-humanizer to polish this Discussion section with minimal edits.
Preserve every number, citation, limitation, and causal boundary.
```

To update an existing clone:

```bash
git -C ~/.codex/skills/academic-humanizer pull --ff-only
```

You can also download the ready-to-install ZIP from the [latest release](https://github.com/thejaytang/academic-humanizer/releases/tag/v1.2.0).

## Useful prompts

### Match author voice and venue

```text
Use $academic-humanizer in Voice profile mode. Infer only recurring features
supported by these two author samples, then polish the Introduction for the
target venue. Separate binding venue rules from stylistic inferences.
```

### Audit without rewriting

```text
Use $academic-humanizer in Audit mode. Do not rewrite the manuscript. Identify
section-function failures and claim-evidence mismatches by paragraph, with
severity, confidence, evidence, and the smallest valid intervention.
```

### Reduce a word count safely

```text
Use $academic-humanizer in Structural compression mode to reduce this abstract
to 200 words. Classify sentences before editing and preserve all results,
limitations, numbers, citations, and causal boundaries.
```

## Evidence boundaries

| Scope | What the skill may do |
|---|---|
| **Text-only** | Use evidence visible in the passage; flag missing support instead of filling it |
| **Source-backed** | Check against user-supplied manuscripts, tables, figures, references, and analysis outputs |
| **Externally verified** | Verify current rules or facts only when authorized, prioritizing official sources |

A fluent sentence is not evidence. Missing support becomes an author query.

## Validation and tests

Run the deterministic package checks locally:

```bash
python3 tests/validate_package.py
```

The test verifies the skill manifest, required resources, invocation metadata, bilingual README links, provenance links, and unfinished placeholders. GitHub Actions runs the same check on every push and pull request.

The repository also includes [behavioral acceptance cases](tests/behavior-cases.md) for semantic preservation, claim calibration, anti-defensive editing, section-aware editing, voice matching, and structural compression. These cases specify the expected invariants without pretending that a static test can measure prose quality by keyword count.

## Repository structure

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

## Sources and attribution

This implementation combines and substantially reorganizes ideas from two MIT-licensed repositories:

1. [AIScientists-Dev/academic-humanizer at `94b88b2`](https://github.com/AIScientists-Dev/academic-humanizer/tree/94b88b23703bed7df507acae7d6d5876209a0cdf), the upstream academic-humanizer project (`SKILL.md` version `0.3.3`). It informed the academic-register protections, author voice and venue matching, claim-evidence discipline, and boundary against detector evasion.
2. [thejaytang/academic-ai-style-auditor at `b909f82`](https://github.com/thejaytang/academic-ai-style-auditor/tree/b909f82df7d43ca04370f9215f6bac3a648141e3), the author's earlier Codex skill. It contributed the paragraph-level audit model, severity and confidence judgments, evidence-based diagnosis, and false-positive controls.

The present version adds an editing contract, evidence-scope classification, preservation ledger, information-value gate, section-specific rules, proposition-level semantic checks, cross-artifact consistency checks, and independent validation.

The anti-defensive layer additionally draws on:

3. [Worigin0314/academic-defensive-writing-auditor at `89f26b8`](https://github.com/Worigin0314/academic-defensive-writing-auditor/tree/89f26b8a7f8149e6458f657010d354587d42cfe9), particularly its distinction between necessary caveats and reviewer-facing defensiveness, plus its treatment of evidence-boundary over-signaling.
4. [Kiterlin/anti-defensive-writing at `db4cf52`](https://github.com/Kiterlin/anti-defensive-writing/tree/db4cf529cef0fe311e314a3f21c348f655942d9d), particularly its direct-claim and positive-scope rewriting principles.

These ideas are constrained here by an explicit integrity backstop: anti-defensive editing may remove apology and imagined-reviewer framing, but it may not hide unfavorable findings, null results, contradictions, rival explanations, or material limitations.

This is an independent derivative implementation, not an official OpenAI project or an official AIScientists-Dev release.

## Responsible use

- Do not use the skill to infer whether a person used AI.
- Do not optimize text for detector scores or disguise provenance.
- Do not fabricate facts, citations, mechanisms, results, limitations, or author preferences.
- Follow the disclosure and authorship requirements of the relevant institution, funder, journal, or conference.
- Treat every revision as editorial assistance requiring author review.

## License

Released under the [MIT License](LICENSE), with upstream notices preserved.
