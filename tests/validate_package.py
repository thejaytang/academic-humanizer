#!/usr/bin/env python3
"""Deterministic repository checks for the academic-humanizer skill."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        ERRORS.append(message)


required = [
    "SKILL.md",
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "agents/openai.yaml",
    "references/rubric.md",
    "examples/before-after.md",
    "tests/behavior-cases.md",
]
for relative in required:
    check((ROOT / relative).is_file(), f"Missing required file: {relative}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
english = (ROOT / "README.md").read_text(encoding="utf-8")
chinese = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
agent = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")

frontmatter = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
check(frontmatter is not None, "SKILL.md must start with YAML frontmatter")
header = frontmatter.group(1) if frontmatter else ""
check(re.search(r"^name:\s*academic-humanizer\s*$", header, re.MULTILINE) is not None,
      "SKILL.md name must be academic-humanizer")
check(re.search(r"^description:\s*\S", header, re.MULTILINE) is not None,
      "SKILL.md must include a non-empty description")
check(re.search(r"^license:\s*MIT\s*$", header, re.MULTILINE) is not None,
      "SKILL.md must declare the MIT license")
check("references/rubric.md" in skill, "SKILL.md must route advanced audits to the rubric")
check("$academic-humanizer" in agent, "Default prompt must explicitly invoke $academic-humanizer")

for name, readme in (("README.md", english), ("README.zh-CN.md", chinese)):
    check("README.md" in readme and "README.zh-CN.md" in readme,
          f"{name} must link both language versions")
    check("AIScientists-Dev/academic-humanizer" in readme,
          f"{name} must attribute AIScientists-Dev/academic-humanizer")
    check("thejaytang/academic-ai-style-auditor" in readme,
          f"{name} must attribute thejaytang/academic-ai-style-auditor")
    check("Worigin0314/academic-defensive-writing-auditor" in readme,
          f"{name} must attribute Worigin0314/academic-defensive-writing-auditor")
    check("Kiterlin/anti-defensive-writing" in readme,
          f"{name} must attribute Kiterlin/anti-defensive-writing")
    check("66.6%" in readme and "30-day retention" in readme,
          f"{name} must include the defensive-results example")
    check("[3, 5, 7, 11]" in readme and "managerial trust" in readme,
          f"{name} must include the introduction example")
    check("β = −0.42" in readme and "unmeasured confounding" in readme,
          f"{name} must include the no-change discussion example")

all_text = "\n".join(
    path.read_text(encoding="utf-8")
    for path in ROOT.rglob("*")
    if path.is_file() and ".git" not in path.parts and path.suffix in {".md", ".yaml", ".py"}
)
check("[TO" + "DO" not in all_text and "TO" + "DO:" not in all_text,
      "Repository contains an unfinished TODO placeholder")

if ERRORS:
    for error in ERRORS:
        print(f"FAIL: {error}")
    print(f"{len(ERRORS)} of {CHECKS} checks failed")
    sys.exit(1)

print(f"PASS: {CHECKS} package checks passed")
