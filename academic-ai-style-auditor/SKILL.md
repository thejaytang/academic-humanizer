---
name: academic-ai-style-auditor
description: Audit academic manuscripts paragraph by paragraph for overly AI-like, mechanical, generic, formulaic, or voice-flattened prose and provide severity ratings plus revision suggestions for human judgment. Use when Codex needs to review, polish, or prepare scholarly writing such as abstracts, literature reviews, journal articles, conference papers, theses, dissertations, essays, grant text, or cover letters without adding facts, fabricating citations, or trying to evade AI detection.
---

# Academic AI Style Auditor

## Overview

Use this skill to identify prose that reads too much like generic LLM-assisted academic writing and to suggest evidence-based edits that a human author can accept, reject, or adapt. The goal is scholarly clarity, specificity, and authorial control, not authorship attribution or AI-detection evasion.

## Non-Negotiable Rules

- Never claim that a passage was written by AI. Say "AI-style risk", "formulaic academic style", or "mechanical prose signal".
- Do not optimize for bypassing AI detectors or promise lower detector scores.
- Preserve all technical terms, claims, citations, numbers, variables, methods, results, and disciplinary conventions unless the user explicitly asks for a substantive rewrite.
- Do not add literature, facts, data, mechanisms, or conclusions. If a sentence needs evidence, flag it instead of inventing support.
- Default to Chinese for commentary when the user writes Chinese, but preserve the manuscript language in revisions unless asked otherwise.
- Prefer minimal edits first. Offer stronger rewrites only when the original paragraph has high severity or the user asks for deeper polishing.

## Workflow

1. Identify the text type, field, target audience, and required style if provided. If missing, use a conservative general academic style.
2. Segment the text by paragraph. Preserve paragraph order and labels.
3. For long plain-text inputs, optionally run `scripts/ai_style_scan.py` for a fast heuristic pre-scan, then use judgment to confirm or reject each flag.
4. Apply the rubric in `references/rubric.md` when the task requires strong detection, detailed review, scoring, or consistency across many paragraphs.
5. Produce a paragraph-by-paragraph audit with evidence, severity, reason, and revision advice.
6. If asked to revise, provide edits in the original manuscript language and include short change notes.

## Detection Signals

Use multiple signal families before assigning high severity:

- Generic evaluative language: broad praise, inflated importance, and vague stakes without concrete object or evidence.
- Formulaic paragraph skeletons: predictable opening, transition, abstract claim, and summary patterns.
- Low specificity: missing actors, methods, variables, mechanisms, scope, evidence, or citation anchors.
- Mechanical cohesion: repeated transitions such as "Furthermore", "Moreover", "Additionally", or forced contrast markers.
- Homogeneous rhythm: similar sentence length, repeated syntax, and monotonous explanatory cadence.
- Over-polished diction: words like "delve", "intricate", "landscape", "pivotal", "underscore", "robust", or "multifaceted" when they do not add precision.
- Weak authorial stance: conclusions sound balanced but do not state what the data or literature actually supports.
- Misaligned certainty: excessive hedging where evidence is strong, or excessive confidence where evidence is limited.
- Abstraction overload: dense nominalizations, noun strings, and vague nouns replacing clear actions.
- Section mismatch: methods written like discussion, results written like background, or literature review written as generic synthesis.

Do not penalize ordinary academic formality, necessary passive voice, discipline-specific boilerplate, or minor non-native grammar unless it harms clarity.

## Severity

- `0`: No meaningful AI-style issue. Leave unchanged or make normal copy edits only.
- `1`: Minor local issue. One phrase or sentence feels generic, but the paragraph remains clear and specific.
- `2`: Moderate issue. Several signals reduce clarity, specificity, or authorial voice. Revision recommended.
- `3`: Strong issue. The paragraph is dominated by generic, formulaic, vague, or mechanically balanced language. Rewrite recommended.

Also assign confidence as `low`, `medium`, or `high`. High severity requires at least two independent signal families.

## Output Formats

For an audit-only request, use this compact structure:

```markdown
整体判断：...

| 段落 | 风险 | 置信度 | 证据 | 问题 | 修改建议 |
|---|---:|---|---|---|---|
| P1 | 2 | high | "..." | ... | ... |
```

For a revision request, add:

```markdown
P1 修改版：
...

Change notes:
- ...
```

For high-risk paragraphs, offer two edits:

- Minimal edit: preserve structure and most wording.
- Stronger edit: rebuild sentence order and remove formulaic framing while preserving facts.

## Script

Use the script only as a pre-scan, not as the final judgment:

```bash
python3 scripts/ai_style_scan.py manuscript.txt
python3 scripts/ai_style_scan.py manuscript.txt --json
```

The script flags surface patterns such as LLM-like phrases, vague nouns, transition density, long sentences, repeated sentence starts, hedging/booster imbalance, and nominalization density. Confirm each flag against the manuscript's field and argument before reporting it.
