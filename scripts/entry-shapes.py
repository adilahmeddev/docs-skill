#!/usr/bin/env python3
"""Count how reference entries open and which sections they carry.

Usage:
    python entry-shapes.py rustdoc PATH [PATH ...]
    python entry-shapes.py sphinx-text PATH [PATH ...]

rustdoc      Reads `///` doc comments in .rs files. Reports the first word of
             the summary of each documented `pub fn`, the share that open with
             a third-person verb, the section headings used, and the markers
             on code blocks.
sphinx-text  Reads the plain-text build of a Sphinx project (.txt files).
             Reports the first word of the description under each function or
             class signature, and counts version notes, notes and warnings.

These counts produced the entry figures in references/evidence.md. On your own
Rust code, the rustdoc mode shows whether summaries follow the convention and
how many items document their panics and errors.
"""

from __future__ import annotations

import collections
import os
import re
import sys

SKIP_DIRS = {"node_modules", ".git", "target"}
RUST_ITEM = re.compile(
    r"\s*pub(?:\([^)]*\))?\s+(?:const\s+|unsafe\s+|async\s+|extern\s+\"[^\"]*\"\s+)*"
    r"(fn|struct|enum|trait|mod|type|const|static|union)\b"
)
DOC_LINE = re.compile(r"\s*/// ?(.*)$")
SIGNATURE = re.compile(r"^\s*(?:class |exception |async |static |classmethod |@)?[\w.]+\(.*\)\s*$")
TAGS = (
    "Added in version",
    "Changed in version",
    "Deprecated since version",
    "Note:",
    "Warning:",
    "See also",
)
NOT_VERBS = {"This", "Its", "As", "Unless", "Does"}


def files_under(paths, extension):
    for path in paths:
        if os.path.isfile(path):
            yield path
            continue
        if not os.path.isdir(path):
            raise SystemExit(f"No such file or directory: {path}")
        for root, dirs, names in os.walk(path):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for name in sorted(names):
                if name.endswith(extension):
                    yield os.path.join(root, name)


def lines_of(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read().split("\n")
    except OSError as error:
        raise SystemExit(f"Cannot read {path}: {error}")


def shares(counter, limit):
    total = sum(counter.values())
    return ", ".join(f"{word} {100.0 * n / total:.1f}%" for word, n in counter.most_common(limit))


def rustdoc(paths):
    first_words = collections.Counter()
    headings = collections.Counter()
    markers = collections.Counter()
    for path in files_under(paths, ".rs"):
        comment = []
        fenced = False
        for line in lines_of(path):
            doc = DOC_LINE.match(line)
            if doc:
                text = doc.group(1)
                fence = re.match(r"```(\S*)", text)
                if fence:
                    if not fenced:
                        markers[fence.group(1) or "(none)"] += 1
                    fenced = not fenced
                elif not fenced:
                    heading = re.match(r"#+\s+(.*)$", text)
                    if heading:
                        headings[heading.group(1).strip()] += 1
                comment.append(text)
                continue
            if not line.strip() or re.match(r"\s*#\[", line):
                continue
            item = RUST_ITEM.match(line)
            if item and item.group(1) == "fn" and comment:
                word = re.match(r"([A-Za-z]+)", comment[0])
                if word:
                    first_words[word.group(1)] += 1
            comment = []
            fenced = False
    total = sum(first_words.values())
    if not total:
        raise SystemExit("No documented `pub fn` found.")
    third = sum(n for w, n in first_words.items() if w[0].isupper() and w.endswith("s") and w not in NOT_VERBS)
    print(f"{total} documented pub fn summaries")
    print(f"open with a third-person verb: {100.0 * third / total:.1f}%")
    print(f"first words: {shares(first_words, 16)}")
    print("section headings: " + ", ".join(f"{h} {n}" for h, n in headings.most_common(10)))
    print("code block markers: " + ", ".join(f"{m} {n}" for m, n in markers.most_common(8)))


def sphinx_text(paths):
    first_words = collections.Counter()
    tags = collections.Counter()
    for path in files_under(paths, ".txt"):
        lines = lines_of(path)
        for index, line in enumerate(lines):
            stripped = line.strip()
            for tag in TAGS:
                if stripped.startswith(tag):
                    tags[tag] += 1
            if not SIGNATURE.match(line) or stripped.startswith(">>>"):
                continue
            following = index + 1
            while following < len(lines) and (not lines[following].strip() or SIGNATURE.match(lines[following])):
                following += 1
            if following < len(lines) and lines[following].startswith(" "):
                word = re.match(r"\s+([A-Za-z]+)", lines[following])
                if word:
                    first_words[word.group(1)] += 1
    total = sum(first_words.values())
    if not total:
        raise SystemExit("No described signatures found.")
    print(f"{total} described signatures")
    print(f"first words: {shares(first_words, 16)}")
    print("tags: " + ", ".join(f"{tag} {n}" for tag, n in tags.most_common()))


def main(argv):
    modes = {"rustdoc": rustdoc, "sphinx-text": sphinx_text}
    if len(argv) < 3 or argv[1] not in modes:
        raise SystemExit(__doc__)
    modes[argv[1]](argv[2:])


if __name__ == "__main__":
    main(sys.argv)
