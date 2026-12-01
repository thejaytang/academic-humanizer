# Academic AI-Style Audit Rubric

Use this reference when the user asks for strong detection, paragraph-by-paragraph review, scoring, or detailed academic polishing advice.

## Purpose

Detect prose patterns that commonly make academic writing feel generic, over-smoothed, mechanical, or LLM-like. This rubric evaluates style and rhetoric, not authorship. It must not be used to accuse a writer of using AI or to help evade AI detection.

## Review Units

Audit one paragraph at a time. For each paragraph, identify:

- Function: background, literature review, theory, methods, results, discussion, contribution, limitation, conclusion, abstract, cover letter, or other.
- Core claim: the specific point the paragraph should make.
- Evidence anchor: data, citation, method, example, variable, model, result, or textual evidence.
- Style risk: whether the wording obscures or weakens the paragraph's function.

If the paragraph has no clear claim or evidence anchor, flag that as a writing problem before proposing stylistic edits.

## Severity Scale

Use severity for the paragraph, not for isolated words.

| Score | Meaning | Action |
|---:|---|---|
| 0 | Natural or field-appropriate academic prose. | Leave unchanged except normal copyediting. |
| 1 | Minor AI-style or mechanical signal. | Suggest local phrase or sentence edit. |
| 2 | Multiple signals reduce clarity, specificity, or authorial stance. | Recommend revision and explain the main cause. |
| 3 | Paragraph is dominated by generic, formulaic, vague, or over-smoothed language. | Recommend a paragraph-level rewrite. |

Assign confidence:

- `low`: signal may be field convention, translation effect, or normal academic phrasing.
- `medium`: several local signals exist, but the paragraph still has a clear scholarly function.
- `high`: at least two independent signal families appear and materially weaken the paragraph.

Do not assign severity `3` based on a word list alone.

## Signal Families

### 1. Inflated Importance Without Concrete Stakes

Flag broad importance claims that do not identify the exact object, mechanism, population, field gap, or consequence.

Common signs:

- "plays a pivotal/crucial/vital role"
- "is increasingly important in today's rapidly evolving landscape"
- "has significant implications"
- "is essential for understanding"
- "cannot be overstated"

Better direction:

- Replace abstract importance with the actual research problem.
- State who is affected, what changes, what mechanism matters, or what gap remains.

### 2. Formulaic LLM-Style Transitions

Flag excessive or predictable cohesion markers when they substitute for real logic.

Common signs:

- Paragraphs repeatedly begin with "Furthermore", "Moreover", "Additionally", "In addition", or "Overall".
- Sentences follow a template: broad claim -> importance phrase -> generic implication.
- "This paper aims to delve into..." or "This study seeks to explore the intricate relationship..."

Better direction:

- Use causal, contrastive, or evidentiary links that match the argument.
- Remove transitions when paragraph order already carries the logic.

### 3. Low Specificity and Missing Scholarly Anchors

Flag paragraphs that sound polished but do not name the actual research object.

Common signs:

- Vague nouns dominate: aspect, factor, issue, area, domain, landscape, framework, approach, challenge, opportunity, implication.
- Main actors, variables, method, dataset, citation target, or result are missing.
- The paragraph could fit many unrelated papers with small edits.

Better direction:

- Add or restore specific nouns already present in the manuscript or source material.
- Ask for missing facts rather than inventing them.

### 4. Over-Polished Diction

Flag decorative academic vocabulary when simpler terms would be more precise.

Common signs:

- delve, intricate, nuanced, robust, comprehensive, multifaceted, underscore, illuminate, foster, harness, transformative, realm, tapestry, landscape.
- Intensifiers that add emphasis but not information: deeply, significantly, critically, notably, substantially, effectively.

Better direction:

- Replace with field-specific verbs: estimate, compare, classify, test, observe, code, regress, infer, measure, sample, model.
- Keep the word if it is the most accurate discipline-specific term.

### 5. Homogeneous Sentence Rhythm

Flag prose where all sentences have similar length, syntax, and cadence.

Common signs:

- Repeated sentence openings: "This...", "These...", "It is...", "The..."
- Many sentences use the pattern "X is important because Y".
- Paragraph reads like a balanced summary instead of a developed argument.

Better direction:

- Vary sentence function: claim, evidence, explanation, limitation, implication.
- Put the strongest claim near the start and the evidence near the claim.

### 6. Abstraction and Nominalization Overload

Flag unnecessary noun-heavy phrasing that hides action.

Common signs:

- "the implementation of the analysis"
- "the consideration of the development of..."
- "an examination of the relationship between..."
- Dense noun stacks without clear verbs.

Better direction:

- Restore verbs and actors where appropriate.
- Prefer "we analyzed", "the model estimates", "the results show", or "the authors argue" when accurate.

### 7. Misaligned Hedging or Certainty

Flag tone that is either too cautious or too absolute for the evidence.

Common signs:

- Every claim uses may, might, could, suggests, appears, potentially.
- Strong claims use clearly, undoubtedly, proves, demonstrates conclusively without sufficient support.

Better direction:

- Match certainty to evidence type.
- Use hedging for inference, association, limitation, and interpretation.
- Use direct verbs for reported methods and observed results.

### 8. Section-Function Mismatch

Flag paragraphs whose style does not match their section.

Examples:

- Methods paragraph explains why the topic matters but does not specify procedure.
- Results paragraph interprets implications before reporting findings.
- Literature review lists broad themes without positioning sources.
- Discussion paragraph repeats the abstract instead of explaining meaning, limitation, or contribution.

Better direction:

- Restore the section's job before doing surface polishing.

### 9. Voice Flattening

Flag prose that sounds balanced but avoids the author's actual judgment.

Common signs:

- "It is important to consider both..." without saying which account is stronger or why.
- "This highlights the complexity..." without specifying the analytical consequence.
- The paragraph reports consensus-like statements where the paper needs a claim.

Better direction:

- State the author's interpretive move.
- Use "I argue", "we show", "this finding suggests", or discipline-appropriate alternatives when allowed.

## False Positive Controls

Avoid over-flagging:

- Standard field phrases required by methods, reporting guidelines, legal framing, or statistical convention.
- Passive voice in methods or when actor is irrelevant.
- Repeated technical terms that preserve precision.
- Careful hedging in observational, qualitative, or small-sample work.
- Non-native grammar features that are not LLM-style and do not harm meaning.
- Reviewer-requested wording or required journal language.

When unsure, mark the issue as "检查点" rather than "问题".

## Revision Principles

Use these priorities in order:

1. Preserve meaning.
2. Clarify claim and evidence.
3. Reduce generic phrasing.
4. Improve sentence rhythm.
5. Adjust academic tone.
6. Copyedit grammar and style.

Never improve style by adding facts, citations, or stronger conclusions.

## Recommended Output

Start with a short overall diagnosis:

- Main risk pattern.
- Highest-priority paragraphs.
- Whether revision should be local, paragraph-level, or structural.

Then provide a table:

| Paragraph | Function | Severity | Confidence | Evidence | Diagnosis | Human decision |
|---|---|---:|---|---|---|---|

For revision suggestions:

- Quote only the minimum evidence needed.
- Explain why the phrase weakens scholarly style.
- Provide a conservative edit.
- Provide a stronger edit only for severity `2` or `3`.

## Example Comment Patterns

- "这里的问题不是词本身，而是它承担了本应由具体研究对象承担的解释功能。建议把重要性判断替换为具体机制或研究空缺。"
- "这一段有明显的模板化推进：广义背景、泛化重要性、宽泛结论。建议先确定本段要证明的单一 claim。"
- "该句可以保留学术谨慎，但目前 hedging 过密，使作者判断变弱。建议只在解释性 claim 上保留 hedge。"
- "这属于可能的误报：该表达在方法部分是常规写法，不建议为了去除 AI-style 而改动。"
