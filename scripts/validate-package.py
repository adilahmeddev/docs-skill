#!/usr/bin/env python3
"""Check the code-docs package: metadata, fault numbering, links and versions.

Usage:
    python scripts/validate-package.py

Exits with status 0 and one line when the package is consistent. Otherwise it
prints every problem it found and exits with status 1.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCUMENTS = ["SKILL.md", "README.md"] + sorted(
    str(path.relative_to(ROOT)).replace("\\", "/") for path in (ROOT / "references").glob("*.md")
)
FENCE = re.compile(r"\s*>?\s*(```|~~~)")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
FAULT = re.compile(r"^### (\d+)\. (.+)$")

problems = []


def read(name):
    try:
        return (ROOT / name).read_text(encoding="utf-8")
    except OSError as error:
        raise SystemExit(f"Cannot read {name}: {error}")


def outside_code(text):
    """Yield (line number, line) for each line that is not in a fenced block."""
    fenced = False
    for number, line in enumerate(text.split("\n"), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            yield number, line


def slug(heading):
    """The anchor GitHub gives a heading."""
    text = re.sub(r"`", "", heading).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(text):
    return {slug(m.group(1)) for _, line in outside_code(text) if (m := HEADING.match(line))}


def check_metadata(skill, readme):
    front = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
    if not front:
        problems.append("SKILL.md must begin with YAML metadata between --- lines")
        return
    meta = front.group(1)
    for field in ("name:", "description:"):
        if not re.search(rf"(?m)^{field}", meta):
            problems.append(f"SKILL.md metadata has no {field[:-1]}")
    version = re.search(r'(?m)^\s+version:\s*["\']?(\d+\.\d+\.\d+)["\']?\s*$', meta)
    listed = re.search(r"(?m)^- (\d+\.\d+\.\d+):", readme)
    if not version:
        problems.append("SKILL.md needs metadata.version as a three-part version")
    elif not listed:
        problems.append("README.md needs a version history entry such as '- 1.0.0: ...'")
    elif version.group(1) != listed.group(1):
        problems.append(
            f"SKILL.md is version {version.group(1)} and the first README entry is {listed.group(1)}"
        )


def check_faults(skill, readme):
    faults = [(int(m.group(1)), m.group(2)) for _, line in outside_code(skill) if (m := FAULT.match(line))]
    numbers = [number for number, _ in faults]
    if not numbers or numbers != list(range(1, len(numbers) + 1)):
        problems.append(f"Number the faults in SKILL.md from 1 without gaps: {numbers}")
        return
    if f"## The {len(faults)} faults" not in readme:
        problems.append(f"Title the README section 'The {len(faults)} faults'")
    rows = dict(
        (int(number), name.strip())
        for number, name in re.findall(r"(?m)^\| (\d+) \| ([^|]+) \|", readme)
    )
    for number, name in faults:
        if number not in rows:
            problems.append(f"README.md has no table row for fault {number}")
        elif rows[number] != name:
            problems.append(f"Fault {number} is '{name}' in SKILL.md and '{rows[number]}' in README.md")
    for extra in sorted(set(rows) - set(numbers)):
        problems.append(f"README.md lists fault {extra}, which SKILL.md does not have")

    sections = re.split(r"(?m)^### \d+\. ", skill)[1:]
    for (number, _), body in zip(faults, sections):
        body = body.split("\n## ")[0]
        for label in ("Watch for:", "Problem:"):
            if not re.search(rf"(?m)^{label}", body):
                problems.append(f"Fault {number} has no '{label}' line")
        befores = len(re.findall(r"(?m)^Before\b", body))
        afters = len(re.findall(r"(?m)^After\b", body))
        if befores != afters:
            problems.append(f"Fault {number} has {befores} 'Before' and {afters} 'After'")


def check_links(texts):
    known = {name: anchors(text) for name, text in texts.items()}
    for name, text in texts.items():
        folder = (ROOT / name).parent
        for number, line in outside_code(text):
            if line.lstrip().startswith(">"):
                continue  # quoted passages keep the links of their source
            for target in LINK.findall(line):
                if re.match(r"[a-z]+:", target):
                    continue
                path, _, anchor = target.partition("#")
                resolved = (folder / path).resolve() if path else (ROOT / name).resolve()
                if not resolved.exists():
                    problems.append(f"{name}:{number}: link to a missing file: {target}")
                    continue
                if not anchor:
                    continue
                key = str(resolved.relative_to(ROOT)).replace("\\", "/")
                if key in known and anchor not in known[key]:
                    problems.append(f"{name}:{number}: no heading for the anchor in: {target}")


def check_references(skill):
    for name in DOCUMENTS:
        if name.startswith("references/") and name not in skill:
            problems.append(f"SKILL.md does not link to {name}")
    for script in sorted((ROOT / "scripts").glob("*.py")):
        if script.name not in read("README.md"):
            problems.append(f"README.md does not mention scripts/{script.name}")


def main():
    texts = {name: read(name) for name in DOCUMENTS}
    skill, readme = texts["SKILL.md"], texts["README.md"]
    check_metadata(skill, readme)
    check_faults(skill, readme)
    check_links(texts)
    check_references(skill)
    if problems:
        print("\n".join(problems))
        raise SystemExit(1)
    faults = len(re.findall(r"(?m)^### \d+\. ", skill))
    print(f"code-docs is consistent: {faults} faults, {len(DOCUMENTS)} documents")


if __name__ == "__main__":
    main()
