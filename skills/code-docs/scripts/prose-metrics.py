#!/usr/bin/env python3
"""Measure the prose of a documentation tree against the code-docs reference rates.

Usage:
    python prose-metrics.py PATH [PATH ...] [options]

Each PATH is a file or a directory, searched recursively.

Options:
    --ext .md,.txt   File extensions to read (default: .md,.mdx,.rst,.txt).
    --rustdoc        Read only the `///` and `//!` comment lines of .rs files.
    --skip a,b       Directory names to skip, added to node_modules, .git, target.
    --files N        For each measure flagged as above its range, list the N files
                     with the highest rate.
    --label NAME     A name for the tree, shown in the heading.

Code is removed before counting: fenced blocks, inline code, interpreter and
shell transcript lines, link definitions and table rules. Rates are per 1,000
words of the prose that is left.

The reference range for each measure is the lowest and highest rate among the
five model sets described in references/evidence.md. A flag marks a rate that
falls outside the range on the side that matters. A flag is a place to look.
It is not a verdict: read the passages before changing anything. Rates from
fewer than 2,000 words vary too much to rely on.
"""

from __future__ import annotations

import os
import re
import sys

SKIP_DIRS = {"node_modules", ".git", "target"}
DEFAULT_EXTS = (".md", ".mdx", ".rst", ".txt")

FENCE = re.compile(r"\s*(```|~~~)")
CONTAINER = re.compile(r"\s*:::")
TRANSCRIPT = re.compile(r"\s{3,}(>>>|\.\.\.|\$ )")
LINK_DEFINITION = re.compile(r"\s*\[[^\]]+\]:\s")
TABLE_RULE = re.compile(r"\s*[|+][-=|+ :]+[|+]?\s*$")
RUSTDOC_LINE = re.compile(r"\s*//[/!] ?(.*)$")
INLINE_CODE = re.compile(r"`[^`\n]*`")
WORD = re.compile(r"[A-Za-z][A-Za-z'-]*")
DASH = re.compile(r"—|–| --- | -- ")
# A dash that separates a term from its description, as in a definition list.
LABEL_DASH = re.compile(
    r"(?:(?:[*+-]|\d+\.)\s+)?"
    r"(?:\*\*[^*]+\*\*|\[[^\]]+\](?:\([^)]*\)|\[[^\]]*\])?|`[^`]+`)"
    r"\s*(?:—|–|---|--)\s"
    r"|\"?[\w.]+\"? --- "
)

# (key, label, pattern, low, high, side) where side says which way is a concern.
MEASURES = [
    ("you", "you, your", r"\byou(r|'re|'ll|'ve|'d)?\b", 2.80, 11.58, "low"),
    ("we", "we, our, let's", r"\b(we|our|let's|let’s)\b", 0.52, 2.49, ""),
    ("bold", "bold spans", r"\*\*[^*\n]+\*\*", 0.57, 1.92, "high"),
    ("semicolon", "semicolons", r";", 0.32, 4.36, "high"),
    ("parenthesis", "parentheses", r"\(", 13.08, 39.20, ""),
    ("example", "for example, e.g., for instance", r"\bfor\s+example\b|\be\.g\.|\bfor\s+instance\b", 1.57, 2.89, "low"),
    ("because", "because, since, so that", r"\bbecause\b|\bsince\b|\bso\s+that\b", 1.26, 2.15, "low"),
    ("must", "must", r"\bmust\b", 0.76, 3.80, "low"),
    ("should", "should", r"\bshould\b", 0.77, 2.60, "low"),
    ("may", "may, might", r"\b(may|might)\b", 2.06, 4.28, "low"),
    ("can", "can", r"\bcan\b", 4.21, 7.94, ""),
    ("note", "note that, note:", r"\bnote\s+that\b|\bnote:", 0.72, 1.89, ""),
    ("see", "see", r"\bsee\b", 1.26, 4.93, ""),
    ("passive", "passive (be + -ed)", r"\b(is|are|was|were|be|been|being)\s+\w+ed\b", 10.32, 17.99, ""),
    ("ease", "simply, just, easy, easily", r"\b(simply|just|easy|easily)\b", 0.53, 1.62, ""),
    ("sales", "sales adjectives", r"\b(powerful|seamless(ly)?|robust|blazing(ly)?|lightning|instant(ly)?|effortless(ly)?|rich|modern|elegant|cleanly|smart|quick(ly)?)\b", 0.13, 0.47, ""),
    ("history", "now, no longer, previously, formerly", r"\b(now|no\s+longer|formerly|previously|used\s+to|older|legacy)\b", 1.38, 2.53, ""),
]
DASH_RANGE = (0.18, 1.14)
SENTENCE_MEAN_RANGE = (17.0, 24.7)
COLON_LEAD_IN_MODEL = 59
SMALL_SAMPLE = 2000


def collect(paths, exts, rustdoc, skip):
    files = []
    for path in paths:
        if os.path.isfile(path):
            files.append(path)
            continue
        if not os.path.isdir(path):
            raise SystemExit(f"No such file or directory: {path}")
        for root, dirs, names in os.walk(path):
            dirs[:] = sorted(d for d in dirs if d not in skip)
            for name in sorted(names):
                extension = os.path.splitext(name)[1]
                if (rustdoc and extension == ".rs") or (not rustdoc and extension in exts):
                    files.append(os.path.join(root, name))
    return files


class Page:
    """The prose of one file, with what was counted while removing its code."""

    def __init__(self, path, rustdoc):
        self.path = path
        self.blocks = {"colon": 0, "sentence": 0, "heading": 0, "other": 0}
        self.label_dashes = 0
        self.sentence_dashes = 0
        lines = self._read(path, rustdoc)
        kept = []
        fenced = False
        last_text = ""
        for line in lines:
            if FENCE.match(line):
                if not fenced:
                    self._count_block(last_text)
                fenced = not fenced
                last_text = "```"
                continue
            if fenced or TRANSCRIPT.match(line) or LINK_DEFINITION.match(line) or TABLE_RULE.match(line):
                continue
            kept.append(line)
            if line.strip() and not CONTAINER.match(line):
                last_text = line.strip()
            self._count_dashes(line)
        self.text = INLINE_CODE.sub(" CODE ", "\n".join(kept))
        self.words = len(WORD.findall(self.text))

    @staticmethod
    def _read(path, rustdoc):
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                lines = handle.read().split("\n")
        except OSError as error:
            raise SystemExit(f"Cannot read {path}: {error}")
        if not rustdoc:
            return lines
        return [m.group(1) for m in map(RUSTDOC_LINE.match, lines) if m]

    def _count_block(self, previous):
        if previous.endswith(":"):
            self.blocks["colon"] += 1
        elif previous.startswith("#"):
            self.blocks["heading"] += 1
        elif previous.endswith((".", "!", "?", ")")):
            self.blocks["sentence"] += 1
        else:
            self.blocks["other"] += 1

    def _count_dashes(self, line):
        found = len(DASH.findall(INLINE_CODE.sub(" CODE ", line)))
        if not found:
            return
        stripped = line.strip()
        if stripped.startswith("#") or LABEL_DASH.match(stripped):
            self.label_dashes += 1
            found -= 1
        self.sentence_dashes += found

    def count(self, pattern):
        return len(re.findall(pattern, self.text, re.IGNORECASE))


def per_thousand(count, words):
    return 1000.0 * count / words if words else 0.0


def flag(rate, low, high, side):
    if side == "high" and rate > high:
        return "above"
    if side == "low" and rate < low:
        return "below"
    return ""


def worst_files(pages, counter, limit):
    rated = [(per_thousand(counter(p), p.words), p.path) for p in pages if p.words >= 200]
    rated.sort(reverse=True)
    return rated[:limit]


def report(label, pages, show_files):
    words = sum(p.words for p in pages)
    if not words:
        raise SystemExit("No prose found. Check the paths and --ext.")
    text = re.sub(r"\s+", " ", " ".join(p.text for p in pages))
    lengths = [len(s.split()) for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) >= 3]
    mean = sum(lengths) / len(lengths) if lengths else 0.0
    long_share = 100.0 * sum(1 for n in lengths if n > 40) / len(lengths) if lengths else 0.0

    print(f"{label}: {len(pages)} files, {words} words of prose, {len(lengths)} sentences")
    if words < SMALL_SAMPLE:
        print(f"Fewer than {SMALL_SAMPLE:,} words: the rates below vary too much to rely on.")
    print()
    print(f"{'measure':<38}{'per 1,000':>10}  {'model docs':<14}flag")
    rows = []
    for key, name, pattern, low, high, side in MEASURES:
        counter = lambda page, pattern=pattern: page.count(pattern)
        rows.append((name, sum(counter(p) for p in pages), low, high, side, counter))
    rows.append(("dashes inside sentences", sum(p.sentence_dashes for p in pages), *DASH_RANGE, "high", lambda p: p.sentence_dashes))
    flagged = []
    for name, total, low, high, side, counter in rows:
        rate = round(per_thousand(total, words), 2)
        mark = flag(rate, low, high, side)
        print(f"{name:<38}{rate:>10.2f}  {f'{low:.2f}-{high:.2f}':<14}{mark}")
        if mark:
            flagged.append((name, side, counter))

    low, high = SENTENCE_MEAN_RANGE
    mark = "above" if mean > high else ""
    print(f"{'mean sentence length (words)':<38}{mean:>10.1f}  {f'{low:.1f}-{high:.1f}':<14}{mark}")
    print(f"{'sentences over 40 words (%)':<38}{long_share:>10.1f}")
    print(f"{'dashes after a list term or heading':<38}{per_thousand(sum(p.label_dashes for p in pages), words):>10.2f}  (a format, not a fault)")

    blocks = {kind: sum(p.blocks[kind] for p in pages) for kind in ("colon", "sentence", "heading", "other")}
    total_blocks = sum(blocks.values())
    if total_blocks:
        share = {kind: round(100.0 * n / total_blocks) for kind, n in blocks.items()}
        print()
        print(f"{total_blocks} fenced code blocks, {per_thousand(total_blocks, words):.1f} per 1,000 words of prose. The line before each block:")
        print(f"  ends in a colon           {share['colon']:>3}%   (Cargo guide and reference: {COLON_LEAD_IN_MODEL}%)")
        print(f"  is another full sentence  {share['sentence']:>3}%")
        print(f"  is a heading              {share['heading']:>3}%")
        print(f"  is a block, table or list {share['other']:>3}%")

    if show_files and flagged:
        print()
        for name, side, counter in flagged:
            if side != "high":
                continue
            print(f"{name}: files with the highest rate")
            for rate, path in worst_files(pages, counter, show_files):
                print(f"  {rate:>7.2f}  {path}")


def main(argv):
    paths, exts, skip = [], DEFAULT_EXTS, set(SKIP_DIRS)
    rustdoc, show_files, label = False, 0, None
    arguments = iter(argv[1:])
    for argument in arguments:
        if argument == "--rustdoc":
            rustdoc = True
        elif argument in ("--ext", "--skip", "--files", "--label"):
            value = next(arguments, None)
            if value is None:
                raise SystemExit(f"{argument} needs a value")
            if argument == "--ext":
                exts = tuple(e if e.startswith(".") else "." + e for e in value.split(","))
            elif argument == "--skip":
                skip.update(value.split(","))
            elif argument == "--files":
                show_files = int(value)
            else:
                label = value
        elif argument in ("-h", "--help"):
            print(__doc__)
            return
        elif argument.startswith("--"):
            raise SystemExit(f"Unknown option: {argument}")
        else:
            paths.append(argument)
    if not paths:
        raise SystemExit(__doc__)
    files = collect(paths, exts, rustdoc, skip)
    pages = [Page(path, rustdoc) for path in files]
    report(label or ", ".join(paths), pages, show_files)


if __name__ == "__main__":
    main(sys.argv)
