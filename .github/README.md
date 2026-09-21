<p align="center"><img src="assets/cover.svg" alt="Review academic prose for generic patterns and weak authorial voice, paragraph by paragraph." width="100%"></p>

<p align="center"><a href="README.md"><img src="assets/lang-en.svg" alt="Read in English" width="132" height="40"></a> <a href="README.zh-CN.md"><img src="assets/lang-zh.svg" alt="切换到简体中文" width="132" height="40"></a></p>

# Academic AI Style Auditor

**Review academic prose for generic patterns and weak authorial voice, paragraph by paragraph.**

[Project usage and maintenance](../README.md) · [Report an issue](https://github.com/thejaytang/academic-ai-style-auditor/issues)

## 1. What you can do

- Separate a writing diagnosis from the author’s decision to revise.
- Use an optional heuristic scan as a starting point, then apply a paragraph-level rubric.


## 2. Start here

Install the [skill folder](../academic-ai-style-auditor) into your agent’s skill directory, then ask:

```text
Use $academic-ai-style-auditor to review these paragraphs.
Preserve claims and citations. Explain the main style issue and offer a minimal revision.
```

## 3. Use cases

These are illustrative scenarios. Only explicitly linked execution artifacts represent checks performed for this update.

| Input or request | Expected result |
|---|---|
| Generic opening paragraphs | Specificity and paragraph-function feedback |
| A flattened author voice | Conservative and stronger revision options |

### A small example

Illustrative text, not a detection benchmark.

> In today's rapidly evolving landscape, this study aims to delve into the intricate relationship between explanation length and user trust.

**Diagnosis:** The sentence names the research relationship but buries it under generic scene-setting and decorative wording.

**Minimal revision:** “This study examines the relationship between explanation length and user trust.”

**Success:** The same research purpose remains, with no new result or authorship claim.

```mermaid
flowchart TD
  N0["Paragraphs"]
  N1["Optional heuristic scan"]
  N2["Contextual style review"]
  N3["Human revision decision"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
```

## 4. Requirements and current limits

This is not an AI-authorship detector and does not establish who wrote a text. Python is required only for the optional scanner. For a broader editing workflow with voice matching, claim-evidence calibration and revision validation, see academic-humanizer.

## 5. Documentation and sources

These links identify the implementation, operating instructions or related projects for a closer fit check.

- [Project guide](../README.md)
- [Review rubric](../academic-ai-style-auditor/references/rubric.md)
- [Broader editing workflow](https://github.com/thejaytang/academic-humanizer)

## 6. License and maintenance

See the root [LICENSE](../LICENSE) for terms and attribution. Third-party materials retain their own terms.

This is the public introduction. Linked project documents remain authoritative for operation, constraints and maintenance. Presentation updated: 2026-09-22.
