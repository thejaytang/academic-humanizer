# Academic AI Style Auditor

`academic-ai-style-auditor` is a Codex skill for paragraph-by-paragraph academic prose review. It flags overly AI-like, mechanical, generic, formulaic, or voice-flattened writing patterns and gives revision advice for human judgment.

It is not an AI-authorship detector. It does not claim whether a passage was written by AI, and it should not be used to evade AI detection systems.

## What It Reviews

- Generic importance claims without concrete scholarly stakes
- Formulaic transitions and paragraph skeletons
- Low-specificity academic wording
- Over-polished LLM-style diction
- Homogeneous sentence rhythm
- Nominalization and abstraction overload
- Misaligned hedging or certainty
- Section-function mismatch
- Flattened authorial stance

## Repository Contents

```text
academic-ai-style-auditor/
├── SKILL.md
├── agents/openai.yaml
├── references/rubric.md
└── scripts/ai_style_scan.py
```

## Installation

Copy the skill folder into your Codex skills directory:

```bash
cp -R academic-ai-style-auditor ~/.codex/skills/
```

Then invoke it in Codex:

```text
Use $academic-ai-style-auditor to audit this academic text paragraph by paragraph.
```

## Optional Pre-Scan Script

The bundled script performs a heuristic pre-scan for surface style signals. It is only an aid for review, not a final judgment.

```bash
python3 academic-ai-style-auditor/scripts/ai_style_scan.py manuscript.txt
python3 academic-ai-style-auditor/scripts/ai_style_scan.py manuscript.txt --json
```

## Output Philosophy

The skill is designed to support responsible academic editing:

- preserve claims, citations, data, and technical terms
- flag uncertainty instead of inventing support
- separate style risk from authorship attribution
- provide conservative and stronger revision options where useful
- leave the final decision to the human author
