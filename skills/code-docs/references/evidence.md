# Evidence

The rules in this skill come from reading five documentation sets as models and two as counterexamples, and from counting how each set uses the words and forms the rules are about. This file lists what was read, how the counts were made, the full table, and what the counts cannot show.

## Contents

- [What was read](#what-was-read)
- [How the counts were made](#how-the-counts-were-made)
- [Prose rates](#prose-rates)
- [How entries open](#how-entries-open)
- [How code blocks are introduced](#how-code-blocks-are-introduced)
- [What the counts support](#what-the-counts-support)
- [What the counts do not show](#what-the-counts-do-not-show)
- [Reproducing the counts](#reproducing-the-counts)

## What was read

### Model docs

| Set | Source | Measured | Size |
| --- | --- | --- | --- |
| Python tutorial | Python 3.15.3 documentation, plain-text build, `tutorial/` | All files | 17 files, 29,715 words |
| Python library reference | The same build, `library/` and `builtins/` | All files | 335 files, 835,193 words |
| Python how-to guides | The same build, `howto/` | All files | 30 files, 78,609 words |
| Rust standard library | Rust 1.100.1 source, `library/std`, `library/alloc`, `library/core` | `///` and `//!` doc comments | 1,032 files, 459,461 words |
| Cargo guide and reference | The Cargo Book in `rust-lang/cargo` at commit `6467ce4` (Cargo 0.103.0) | `guide/`, `reference/`, `getting-started/`, `faq.md` | 46 files, 72,210 words |

Pages quoted in the skill: the Python documentation front page; the tutorial's introduction, chapters on control flow and errors, and its chapter on floating-point arithmetic; the library entries for the built-in functions and types, `os`, `subprocess`, `pathlib`, `sqlite3`, `itertools` and `json`; the "Sorting techniques" how-to; the glossary; the design FAQ; and "What's new in Python 3.15". From Rust: the `std` crate root, `Vec`, `std::collections`, `Option`, `std::fs`, `std::env`, `std::thread`, and the error index. From Cargo: the index, "First Steps with Cargo", "Why Cargo Exists", "Creating a New Package", "Cargo.toml vs Cargo.lock", the manifest, profile, configuration and environment variable references, the `cargo build` command page, the FAQ and the glossary.

### Counterexamples

| Set | Source | Measured | Size |
| --- | --- | --- | --- |
| Feature inventory | Fresh editor documentation, `sinelaw/fresh` at commit `ed879a8` (version 0.5.13), also published at getfresh.dev/docs | `docs/features/`, `docs/configuration/`, `docs/getting-started/`, `docs/plugins/`, `docs/index.md`, `docs/troubleshooting.md` | 57 files, 82,414 words |
| Compressed specification | Moon language documentation | `docs/` and `language-reference/` | 34 files, 32,298 words |

Each "Before" passage in the skill is quoted from one of these two sets. Passages that mention Fresh, plugins, buffers or the command palette come from the first. Passages that mention `moon`, `.mn` files or `moon.toml` come from the second. The skill quotes in full every passage it takes from the Moon documentation, so you do not need that documentation to read a "Before".

The two sets fail in opposite directions, which is why the skill describes two failures. Both projects document a great deal of real behaviour, and most of what they say is accurate. The faults are in what the reader can do with it.

## How the counts were made

`scripts/prose-metrics.py` produced every rate in this file. It reads each file, removes code, and counts patterns in the prose that is left.

Removed before counting:

- Fenced code blocks.
- Inline code. Each span is replaced by one placeholder word, so a sentence about `Vec::pop` keeps its length.
- Lines that begin an interpreter or shell transcript (`>>>`, `...`, `$ `) after three or more spaces. This is how the Python plain-text build marks its examples.
- Link reference definitions and the rule lines of tables.

Rates are occurrences per 1,000 words of the remaining prose. A sentence is a run of text that ends in a period, question mark or exclamation mark followed by white space, and has at least three words.

Limits of the method:

- Indented literal blocks in the Python plain-text build are not removed unless they are transcripts. A small amount of code is therefore counted as prose in the three Python sets.
- The passive count is a pattern: a form of "be" followed by a word ending in "-ed". It misses irregular participles ("is given", "is set") and catches some adjectives ("is complicated"). It is a floor, and it is comparable across sets.
- Table cells are counted as prose. Sets that keep much of their content in tables have their sentences measured from cell text.
- A dash is counted as inside a sentence unless it follows a list term, a link, a code span or bold text at the start of a line, or is in a heading. Those are counted apart, as a definition-list format.
- The sales adjective list is short: powerful, seamless, robust, blazing, lightning, instant, effortless, rich, modern, elegant, cleanly, smart, quick. Several of these have neutral uses.

## Prose rates

Occurrences per 1,000 words of prose, except where a unit is given.

| Measure | Python tutorial | Python library | Python how-to | Rust std | Cargo | Fresh | Moon |
| --- | --- | --- | --- | --- | --- | --- | --- |
| you, your | 9.39 | 2.80 | 11.58 | 3.34 | 9.62 | 7.84 | 0.25 |
| we, our, let's | 1.65 | 0.52 | 2.49 | 1.72 | 2.33 | 0.02 | 0.00 |
| Bold spans | 0.57 | 1.92 | 0.85 | 0.73 | 1.00 | 14.09 | 0.00 |
| Semicolons | 3.06 | 2.19 | 3.60 | 4.36 | 0.32 | 7.15 | 13.96 |
| Dashes inside sentences | 1.11 | 1.14 | 0.61 | 0.18 | 0.62 | 5.61 | 0.34 |
| Dashes after a list term or heading | 0.07 | 0.43 | 0.01 | 0.01 | 4.29 | 1.18 | 0.00 |
| for example, e.g., for instance | 2.73 | 1.57 | 2.07 | 1.62 | 2.89 | 1.65 | 0.06 |
| because, since, so that | 2.15 | 1.26 | 1.90 | 2.11 | 1.80 | 0.66 | 0.74 |
| must | 1.04 | 1.40 | 0.83 | 3.80 | 0.76 | 0.45 | 0.43 |
| should | 0.77 | 1.67 | 1.54 | 1.48 | 2.60 | 0.36 | 0.09 |
| may, might | 3.03 | 2.26 | 2.06 | 3.66 | 4.28 | 0.44 | 1.98 |
| can | 7.94 | 4.21 | 6.31 | 5.05 | 7.40 | 3.60 | 1.92 |
| note that, note: | 1.08 | 1.36 | 1.17 | 1.89 | 0.72 | 0.05 | 0.00 |
| see | 1.78 | 2.09 | 1.26 | 2.75 | 4.93 | 1.87 | 0.65 |
| Passive (be + -ed) | 13.80 | 17.99 | 10.32 | 15.78 | 15.29 | 7.18 | 6.10 |
| simply, just, easy, easily | 1.62 | 0.53 | 1.28 | 0.74 | 0.62 | 0.44 | 0.09 |
| Sales adjectives | 0.40 | 0.13 | 0.47 | 0.19 | 0.17 | 0.53 | 0.12 |
| now, no longer, previously, formerly | 1.65 | 2.53 | 1.55 | 1.38 | 2.10 | 0.58 | 0.19 |
| Parentheses | 27.56 | 39.20 | 38.95 | 13.08 | 15.68 | 24.04 | 13.47 |
| Mean sentence length, in words | 23.2 | 17.8 | 24.7 | 17.0 | 19.4 | 24.1 | 30.1 |
| Sentences over 40 words | 11.6% | 4.5% | 10.9% | 3.1% | 4.5% | 9.9% | 12.3% |

## How entries open

`scripts/entry-shapes.py` counted the first word of each entry's description.

In the Python library reference, 7,713 signatures have a description. Of these, 22.2% open with "Return" and 3.9% with "Returns". The other common openings are imperative verbs (Set 3.2%, Create 2.4%, Remove 1.1%, Get 1.1%, Convert 1.0%, Add 1.0%), a noun phrase for a class ("A" 3.1%, "The" 1.9%), and a condition ("If" 1.5%).

In the Rust standard library, 4,222 `pub fn` items have a doc comment. Of these, 84.9% open with a third-person verb. "Returns" opens 25.7%, "Creates" 8.2%, "Converts" 4.3%, "Gets" 4.1% and "Constructs" 2.7%.

As a section heading in Rust doc comments, "Examples" appears 3,754 times, "Safety" 605, "Panics" 454, "Errors" 162 and "Platform-specific behavior" 64.

Of the code blocks in Rust doc comments, 4,340 have no marker and are compiled and run as tests. 341 are marked `no_run`, 92 `should_panic`, and 47 `text`.

In the Python library reference, "Changed in version" appears 2,489 times, "Added in version" 2,040 and "Deprecated since version" 186, which is 4,715 version notes. "Note:" appears 637 times, or once in 1,311 words. "Warning:" appears 109 times, or once in 7,662 words. "See also" appears 375 times.

## How code blocks are introduced

For Markdown sources, `scripts/prose-metrics.py` reports what the last line of text before each fenced block is.

| Set | Blocks | Ends in a colon | Another full sentence | A heading | A block, table or list |
| --- | --- | --- | --- | --- | --- |
| Cargo guide and reference | 466 | 59% | 29% | 3% | 9% |
| Rust std doc comments | 5,413 | 25% | 10% | 57% | 8% |
| Fresh | 872 | 13% | 57% | 9% | 22% |
| Moon | 423 | 14% | 39% | 5% | 42% |

In Rust doc comments most blocks sit under an "Examples" heading, which is the convention there. The Python sets are left out because the plain-text build does not use fenced blocks.

## What the counts support

Each row gives a rule, the measure behind it, and whether the measure separates the model docs from one or both counterexample sets.

| Rule in the skill | Measure | Model docs | Fresh | Moon |
| --- | --- | --- | --- | --- |
| Address the reader | you, your | 2.80 to 11.58 | 7.84 | 0.25 |
| Give instances | for example | 1.57 to 2.89 | 1.65 | 0.06 |
| Give reasons | because, since, so that | 1.26 to 2.15 | 0.66 | 0.74 |
| Grade requirements | must | 0.76 to 3.80 | 0.45 | 0.43 |
| Grade advice | should | 0.77 to 2.60 | 0.36 | 0.09 |
| Grade promises | may, might | 2.06 to 4.28 | 0.44 | 1.98 |
| One rule per sentence | Semicolons | 0.32 to 4.36 | 7.15 | 13.96 |
| One rule per sentence | Mean sentence length | 17.0 to 24.7 | 24.1 | 30.1 |
| No dash chains | Dashes inside sentences | 0.18 to 1.14 | 5.61 | 0.34 |
| No bold labels | Bold spans | 0.57 to 1.92 | 14.09 | 0.00 |
| Introduce examples | Blocks after a colon | 59% (Cargo) | 13% | 14% |

The two counterexample sets fall outside the model range on different measures. Fresh is outside on bold, dashes and semicolons. Moon is outside on "you", "for example", semicolons and sentence length. Both are below the range on "must", "should" and "because". That last group is the evidence for the second and third tests in `SKILL.md`: both sets under-state how firmly behaviour holds and why.

## What the counts do not show

Several measures do not separate the sets, and the skill does not treat them as faults by count.

- Sales adjectives do not separate the sets. The Python how-to guides have 0.47 and Fresh has 0.53. The fault observed in Fresh is where the adjectives sit: in index lines and feature openings, in place of a description.
- Neither do "simply", "just" and "easy". The model docs use these more than either counterexample set.
- Neither do "now", "no longer" and "previously". The model docs use these two to four times as often as Fresh. In the Python library reference they sit mostly in the 4,715 version notes. The fault is history inside a description of present behaviour, and only reading finds it.
- The passive is most common in the model docs.
- Parentheses show no pattern.
- "You" does not separate Fresh from the model docs. Fresh addresses the reader at a rate inside the model range, and its faults are elsewhere.

Most faults in the skill cannot be counted at all. A summary that restates its name, a missing error case, an example without output, a page with two audiences, a default that is not recommended: these were found by reading, and each is shown in the skill with a quoted passage. The counts support the rules about wording. The rules about content rest on the quoted models and counterexamples.

The model docs are not uniform or faultless. The Python library reference has sentences of more than 40 words in 4.5% of cases, and the tutorial in 11.6%. The Rust standard library uses semicolons at 4.36 per 1,000 words. Cargo's option descriptions include "Should not be 0." without saying what happens at 0. The skill takes from each set what it does well.

## Reproducing the counts

```console
$ python scripts/prose-metrics.py --ext .txt python-3.15-docs-text/tutorial
$ python scripts/prose-metrics.py --ext .txt python-3.15-docs-text/library python-3.15-docs-text/builtins
$ python scripts/prose-metrics.py --ext .txt python-3.15-docs-text/howto
$ python scripts/prose-metrics.py --rustdoc library/std/src library/alloc/src library/core/src
$ python scripts/prose-metrics.py --ext .md doc/book/src/guide doc/book/src/reference doc/book/src/getting-started doc/book/src/faq.md
$ python scripts/entry-shapes.py sphinx-text python-3.15-docs-text/library python-3.15-docs-text/builtins
$ python scripts/entry-shapes.py rustdoc library/std/src library/alloc/src library/core/src
```

The Python text build is the "Plain text" download on docs.python.org. The Rust source is installed by `rustup component add rust-src`, under the toolchain's `lib/rustlib/src/rust/` directory. The Cargo paths are relative to a checkout of `rust-lang/cargo`. Figures will differ for other versions of these documents.

The reference ranges in `scripts/prose-metrics.py` are the lowest and highest values in the five model columns of the table above. If you measure a newer version of the model docs, update the ranges in the script and the figures quoted in `SKILL.md` and `wording.md` together.
