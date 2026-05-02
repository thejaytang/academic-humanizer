#!/usr/bin/env python3
"""Heuristic pre-scan for AI-style academic prose signals.

This script is intentionally conservative: it flags surface patterns for human
review and does not classify authorship.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


CLICHE_TERMS = {
    "delve",
    "delves",
    "delving",
    "intricate",
    "landscape",
    "pivotal",
    "underscore",
    "underscores",
    "underscored",
    "robust",
    "comprehensive",
    "nuanced",
    "multifaceted",
    "realm",
    "foster",
    "harness",
    "transformative",
    "paramount",
    "profound",
    "tapestry",
}

TRANSITIONS = {
    "furthermore",
    "moreover",
    "additionally",
    "in addition",
    "overall",
    "in conclusion",
    "consequently",
    "therefore",
    "thus",
}

VAGUE_NOUNS = {
    "aspect",
    "aspects",
    "factor",
    "factors",
    "issue",
    "issues",
    "area",
    "areas",
    "domain",
    "domains",
    "field",
    "fields",
    "landscape",
    "framework",
    "frameworks",
    "approach",
    "approaches",
    "strategy",
    "strategies",
    "implication",
    "implications",
    "challenge",
    "challenges",
    "opportunity",
    "opportunities",
    "consideration",
    "considerations",
    "dynamic",
    "dynamics",
    "perspective",
    "perspectives",
    "phenomenon",
}

HEDGES = {
    "may",
    "might",
    "could",
    "suggest",
    "suggests",
    "appear",
    "appears",
    "likely",
    "potentially",
    "possibly",
    "generally",
    "relatively",
}

BOOSTERS = {
    "clearly",
    "undoubtedly",
    "certainly",
    "obviously",
    "significantly",
    "substantially",
    "critically",
    "notably",
    "essentially",
    "crucial",
    "vital",
}

PHRASE_PATTERNS = [
    (
        re.compile(r"\bplays? an? (?:pivotal|crucial|vital|important|key) role\b", re.I),
        "inflated importance",
        "Generic importance formula; replace with concrete mechanism, scope, or stake.",
        2,
    ),
    (
        re.compile(r"\b(?:rapidly|ever)[ -]evolving landscape\b", re.I),
        "inflated importance",
        "Broad landscape phrase; specify the actual field change or context.",
        2,
    ),
    (
        re.compile(r"\bit is important to note that\b", re.I),
        "formulaic framing",
        "Metadiscourse often delays the claim; state the claim directly.",
        1,
    ),
    (
        re.compile(r"\bthis (?:paper|study|article) (?:aims|seeks) to (?:delve|explore)\b", re.I),
        "formulaic framing",
        "Template-like purpose statement; name the research action more precisely.",
        2,
    ),
    (
        re.compile(r"\bhas significant implications\b", re.I),
        "low specificity",
        "Implication claim lacks the actual consequence unless specified nearby.",
        2,
    ),
    (
        re.compile(r"\bthe importance of\b", re.I),
        "generic evaluation",
        "Importance phrasing may replace a concrete scholarly claim.",
        1,
    ),
]

NOMINAL_SUFFIXES = ("tion", "sion", "ment", "ity", "ness", "ance", "ence", "ship")


@dataclass
class Flag:
    category: str
    severity: int
    evidence: str
    note: str


@dataclass
class ParagraphReport:
    paragraph: str
    word_count: int
    sentence_count: int
    score: int
    flags: list[Flag]


def read_text(path: str | None) -> str:
    if path:
        return Path(path).read_text(encoding="utf-8")
    return sys.stdin.read()


def paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n+", text) if p.strip()]


def words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z][A-Za-z'-]*", text)


def sentences(text: str) -> list[str]:
    chunks = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in chunks if s.strip()]


def first_words(sentence: str, count: int = 2) -> str:
    toks = words(sentence.lower())
    return " ".join(toks[:count])


def unique_matches(tokens: Iterable[str], vocabulary: set[str], limit: int = 6) -> list[str]:
    seen: list[str] = []
    for token in tokens:
        lowered = token.lower()
        if lowered in vocabulary and lowered not in seen:
            seen.append(lowered)
        if len(seen) >= limit:
            break
    return seen


def scan_paragraph(text: str, index: int) -> ParagraphReport:
    flags: list[Flag] = []
    token_list = words(text)
    lowered = [t.lower() for t in token_list]
    sentence_list = sentences(text)
    word_count = len(token_list)
    sentence_count = len(sentence_list)

    for pattern, category, note, severity in PHRASE_PATTERNS:
        match = pattern.search(text)
        if match:
            flags.append(Flag(category, severity, match.group(0), note))

    cliches = unique_matches(lowered, CLICHE_TERMS)
    if len(cliches) >= 3:
        flags.append(
            Flag(
                "over-polished diction",
                2,
                ", ".join(cliches),
                "Several decorative academic terms appear; keep only terms that add precision.",
            )
        )
    elif cliches:
        flags.append(
            Flag(
                "over-polished diction",
                1,
                ", ".join(cliches),
                "Check whether these terms are precise or just generic academic polish.",
            )
        )

    transition_hits = []
    lowered_text = text.lower()
    for transition in TRANSITIONS:
        if re.search(r"\b" + re.escape(transition) + r"\b", lowered_text):
            transition_hits.append(transition)
    if len(transition_hits) >= 3:
        flags.append(
            Flag(
                "mechanical cohesion",
                2,
                ", ".join(transition_hits[:6]),
                "Transition density is high; replace with causal, evidentiary, or contrastive logic where needed.",
            )
        )
    elif len(transition_hits) >= 2:
        flags.append(
            Flag(
                "mechanical cohesion",
                1,
                ", ".join(transition_hits),
                "Multiple stock transitions may make the paragraph feel template-like.",
            )
        )

    vague_hits = unique_matches(lowered, VAGUE_NOUNS, limit=8)
    if word_count and len(vague_hits) >= 5:
        flags.append(
            Flag(
                "low specificity",
                2,
                ", ".join(vague_hits),
                "Many vague nouns appear; replace them with concrete variables, actors, methods, or evidence.",
            )
        )
    elif len(vague_hits) >= 3:
        flags.append(
            Flag(
                "low specificity",
                1,
                ", ".join(vague_hits),
                "Check whether these nouns refer to clear objects in the paragraph.",
            )
        )

    long_sentences = [s for s in sentence_list if len(words(s)) > 35]
    if len(long_sentences) >= 2:
        flags.append(
            Flag(
                "sentence rhythm",
                2,
                f"{len(long_sentences)} sentences over 35 words",
                "Several long sentences may hide the main claim; split around claim, evidence, and interpretation.",
            )
        )
    elif long_sentences:
        flags.append(
            Flag(
                "sentence rhythm",
                1,
                long_sentences[0][:120],
                "Long sentence; check whether the claim and evidence can be separated.",
            )
        )

    starts = [first_words(s) for s in sentence_list if first_words(s)]
    repeated = sorted({s for s in starts if starts.count(s) >= 2})
    if sentence_count >= 4 and repeated:
        flags.append(
            Flag(
                "homogeneous syntax",
                1 if len(repeated) == 1 else 2,
                ", ".join(repeated[:5]),
                "Repeated sentence starts can create a mechanical cadence.",
            )
        )

    nominalizations = [
        t for t in lowered if len(t) > 6 and any(t.endswith(suffix) for suffix in NOMINAL_SUFFIXES)
    ]
    if word_count >= 80 and len(nominalizations) / max(word_count, 1) > 0.14:
        sample = []
        for item in nominalizations:
            if item not in sample:
                sample.append(item)
            if len(sample) >= 6:
                break
        flags.append(
            Flag(
                "abstraction overload",
                2,
                ", ".join(sample),
                "Nominalization density is high; restore verbs and actors where possible.",
            )
        )

    hedge_hits = [t for t in lowered if t in HEDGES]
    booster_hits = [t for t in lowered if t in BOOSTERS]
    if len(hedge_hits) >= 4:
        flags.append(
            Flag(
                "hedging density",
                1,
                ", ".join(sorted(set(hedge_hits))[:6]),
                "Check whether hedging matches the evidence or weakens the author's claim.",
            )
        )
    if len(booster_hits) >= 3:
        flags.append(
            Flag(
                "booster density",
                1,
                ", ".join(sorted(set(booster_hits))[:6]),
                "Check whether emphasis is supported by evidence or should be made more specific.",
            )
        )

    score = 0
    if flags:
        max_severity = max(flag.severity for flag in flags)
        independent_categories = len({flag.category for flag in flags})
        score = max_severity
        if max_severity >= 2 and independent_categories >= 3:
            score = 3
        elif independent_categories >= 4:
            score = min(3, score + 1)

    return ParagraphReport(f"P{index}", word_count, sentence_count, score, flags)


def report_markdown(reports: list[ParagraphReport]) -> str:
    lines = [
        "# AI-Style Academic Prose Pre-Scan",
        "",
        "This is a heuristic pre-scan for human review. It does not classify authorship.",
        "",
        "| Paragraph | Words | Score | Flags |",
        "|---|---:|---:|---|",
    ]
    for report in reports:
        if report.flags:
            flag_text = "; ".join(
                f"{flag.category} ({flag.severity}): {flag.evidence}" for flag in report.flags
            )
        else:
            flag_text = "No surface flags"
        lines.append(f"| {report.paragraph} | {report.word_count} | {report.score} | {flag_text} |")

    lines.append("")
    lines.append("Scores: 0 none, 1 minor, 2 moderate, 3 strong. Confirm all flags manually.")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-scan academic prose for AI-style surface signals.")
    parser.add_argument("path", nargs="?", help="Text file to scan. Reads stdin when omitted.")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of Markdown.")
    args = parser.parse_args()

    text = read_text(args.path)
    reports = [scan_paragraph(paragraph, i) for i, paragraph in enumerate(paragraphs(text), 1)]

    if args.json:
        payload = []
        for report in reports:
            item = asdict(report)
            item["flags"] = [asdict(flag) for flag in report.flags]
            payload.append(item)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(report_markdown(reports))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
