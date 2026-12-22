# Page types

Each page type answers one question for a reader in one state of mind. This file gives the shape of each type: who reads it, how it opens, its parts in order, sentence patterns from the model docs, and what to check before you finish.

Reference entries, doc comments, commands, configuration keys and error codes have their own file, [api-reference.md](api-reference.md).

## Contents

- [Choosing a type](#choosing-a-type)
- [Landing page](#landing-page)
- [README](#readme)
- [Tutorial](#tutorial)
- [How-to guide](#how-to-guide)
- [Explanation](#explanation)
- [Glossary](#glossary)
- [FAQ](#faq)
- [Troubleshooting](#troubleshooting)
- [Release notes, changelog and migration guide](#release-notes-changelog-and-migration-guide)
- [What every page shares](#what-every-page-shares)

## Choosing a type

| The reader | Write |
| --- | --- |
| Has never used the tool and wants a first success | A tutorial |
| Knows the basics and has a task to do | A how-to guide |
| Is calling, configuring or invoking something and needs its exact behaviour | Reference |
| Wants to know why, or wants a model of how the parts fit | An explanation |
| Has just arrived at the documentation | A landing page |
| Has just arrived at the repository | A README |
| Has met a word they do not know | A glossary entry |
| Sees an error or something misbehaving | A troubleshooting entry |
| Is upgrading | Release notes and a migration guide |

A single document may hold several types as labelled sections. Python's `sqlite3` page does, and says so at the top:

> This document includes four main sections:
>
> * Tutorial teaches how to use the `sqlite3` module.
> * Reference describes the classes and functions this module defines.
> * How-to guides details how to handle specific tasks.
> * Explanation provides in-depth background on transaction control.

What may not happen is one section doing two jobs. A tutorial step that stops to list every option has become reference, and the learner is lost.

## Landing page

Reader: anyone arriving at the docs. Some are new. Some are returning to look one thing up.

Opens with: one or two sentences that say what the software is and does, using verbs.

> Cargo is the Rust *package manager*. Cargo downloads your Rust package's dependencies, compiles your packages, makes distributable packages, and uploads them to crates.io, the Rust community's *package registry*. (Cargo book, index)

Parts, in order:

1. What the software is.
2. Routes. One entry for each part of the documentation, in the order a reader progresses: where to start, the guide, the reference, the commands, the FAQ. Each entry has a sentence that says what is there or who should go there. Mark the starting point.
3. Other material: release notes, the glossary, how to contribute.

Patterns:

> **Tutorial.** Start here: a tour of Python's syntax and features
>
> **Library reference.** Standard library modules
>
> **Python setup and usage.** How to install, configure, and use Python (Python docs, front page)

> If you already know the name of what you are looking for, the fastest way to find it is to use the search button at the top of the page.
>
> Otherwise, you may want to jump to one of these useful sections: (Rust `std`, crate root)

The Rust page routes by the reader's state: you know the name, you do not know the name, this is your first time.

Check:

- The first link is the one a new reader needs.
- No two descriptions could be swapped without anyone noticing. A description that fits any section says nothing.
- No description ends in "and more".
- Release posts and news come after the guide and the reference.
- Nothing for contributors appears above the fold.

## README

Reader: someone who has found the repository and is deciding whether to use the project. A minute later, the same person installing it.

Parts, in order:

1. The name, and one sentence that says what the project is and what it is for.
2. A small example of it in use, with its output. This is the fastest proof that the first sentence is true.
3. Installation: the one recommended way, as a command that can be copied. Link to the other ways.
4. First use: the smallest command or program that does something, with the output to expect.
5. Where the documentation is. Link to the tutorial and the reference by name.
6. Facts that affect the decision to use it: supported platforms, stability, licence.
7. A link for contributors: how to build from source, the layout of the source tree, how to send a change.

Check:

- A reader can install the project and run something from the first screen.
- Every command shown is one a user runs. `cargo run -p cli -- run hello.mn` is a contributor's command. The user's command is `moon run hello.mn`.
- The description of the source tree comes after the instructions for use, or lives in a contributor's guide.
- Nothing describes the project's past or its plans, except a stability statement.

## Tutorial

Reader: new to the tool, not necessarily new to programming. They follow from top to bottom with the tool open, typing as they go. They want something working and a first understanding of why it works.

Opens with: who it is for, what the reader will build or be able to do, and what it assumes.

> This tutorial is designed for *programmers* that are new to the Python language, **not** *beginners* who are new to programming. (Python tutorial)

> In this tutorial, you will create a database of Monty Python movies using basic `sqlite3` functionality. It assumes a fundamental understanding of database concepts, including cursors and transactions. (Python, `sqlite3`)

It may also say what it leaves out:

> This tutorial does not attempt to be comprehensive and cover every single feature, or even every commonly used feature. Instead, it introduces many of Python's most noteworthy features, and will give you a good idea of the language's flavor and style. (Python tutorial)

Parts, in order:

1. Audience, outcome and prerequisites.
2. Setup: the minimum needed to begin.
3. Steps. Each step has four parts: the purpose, the action, the visible result, and one sentence on what the result means.
4. An ending: one sentence on what the reader has now done, and where to go next for each likely goal.

Each step follows the same pattern. State the purpose, then give the action as an imperative, ending in a colon before the code:

> In order to execute SQL statements and fetch results from SQL queries, we will need to use a database cursor. Call `con.cursor()` to create the `Cursor`: (Python, `sqlite3`)

Check the result before moving on:

> We can verify that the new table has been created by querying the `sqlite_master` table built-in to SQLite, which should now contain an entry for the `movie` table definition (Python, `sqlite3`)

Say what the output means:

> The result is a `list` of two `tuple`s, one per row, each containing that row's `score` value. (Python, `sqlite3`)

Name a new thing at the moment the reader first sees it:

> This is called a *manifest*, and it contains all of the metadata that Cargo needs to compile your package. (Cargo guide)

Tell the reader when their output will differ from yours:

> You won't see the `Compiling` line if you have not made any changes since you last compiled (Cargo guide)

End by naming what was achieved and where to go:

> You've now created an SQLite database using the `sqlite3` module, inserted data and retrieved values from it in multiple ways. (Python, `sqlite3`)

Rules:

- Keep one running example from start to finish: the Monty Python film database, `hello_world`.
- Choose one path. Mention an alternative in a clause and move on: "Cargo defaults to `--bin` to make a binary program. To make a library, we would pass `--lib`, instead."
- Introduce one new idea per step.
- Explain only what the step needs. Link to the reference or an explanation for the rest: "(see Transaction control for details)".
- Show the mistake a beginner is most likely to make, with the real message, and then the fix.
- Show every command with its real output.
- Address the reader as "you". Use "we" for the reader and author working together. A light remark is welcome.

A getting-started page is a tutorial of the smallest possible size: install, run one command, see a result, follow one link. Cargo's "First Steps with Cargo" is about eighty lines.

Check:

- You followed it from a clean state and every step worked as written.
- No step offers a choice that the reader lacks the knowledge to make.
- No section lists options, flags or forms. That list is reference. Link to it.
- Each new term is defined where it first appears.
- The last section tells the reader what to read next.

## How-to guide

Reader: knows the basics and has a goal. They read the title to see whether it is their task, then scan for the step they need.

Title: the task, in the reader's words: "How to use placeholders to bind values in SQL queries", "Creating a New Package", "Sorting techniques".

Opens with: one or two sentences on what the task achieves and what the reader starts from.

> Python lists have a built-in `list.sort()` method that modifies the list in-place. There is also a `sorted()` built-in function that builds a new sorted list from an iterable.
>
> In this document, we explore the various techniques for sorting data using Python. (Python, "Sorting techniques")

Parts, in order:

1. The goal and when it applies.
2. The technique, or the steps. Each has a lead-in sentence, an example with its result, and any constraint.
3. Variations, from the most common to the least.
4. Links to the reference entries for what was used.

Give the recommended way first, then the alternative with its trade-off:

> You can also use the `list.sort()` method. It modifies the list in-place (and returns `None` to avoid confusion). Usually it's less convenient than `sorted()` - but if you don't need the original list, it's slightly more efficient. (Python, "Sorting techniques")

Give the reason a technique is a good one, when that helps the reader choose:

> This technique is fast because the key function is called exactly once for each input record. (Python, "Sorting techniques")

Start with a summary and a rule of thumb when the reader may only need those:

> * `Cargo.toml` is about describing your dependencies in a broad sense, and is written by you.
> * `Cargo.lock` contains exact information about your dependencies. It is maintained by Cargo and should not be manually edited.
>
> When in doubt, check `Cargo.lock` into the version control system (e.g. Git). (Cargo guide)

Extend a technique to the next case in one sentence:

> The same technique works for objects with named attributes. For example: (Python, "Sorting techniques")

Rules:

- Organize by what the reader wants to achieve ("Ascending and Descending", "Sort Stability and Complex Sorts"), not by the API's structure.
- Put a pitfall next to the step where it bites, not in a list at the end.
- Do not teach the concept at length. Link to the explanation.
- Do not list every option. Show the ones the task uses and link to the reference.

Check:

- The title would match what the reader types into a search box.
- A reader who knows the basics can finish the task without leaving the page.
- Every example shows its result.

## Explanation

Reader: wants a model of how something works, or wants to know why it is the way it is. They read away from the keyboard and are willing to read at length.

Opens with: the problem or the question, in a form the reader has met.

> Users are often surprised by results like this:
>
> ```
> >>> 1.2 - 1.0
> 0.19999999999999996
> ```
>
> and think it is a bug in Python. It's not. (Python FAQ)

> When starting with Rust, the first source code most people encounter is that of the classic "hello world" program, which they compile by invoking `rustc` directly (Cargo, "Why Cargo Exists")

Parts, in order:

1. The question or problem, with a concrete case.
2. The explanation, built up from something the reader already knows.
3. The consequences the reader will meet, each with an example.
4. What to do about them, with links to the guide and the reference.

Start from the familiar:

> The problem is easier to understand at first in base 10. Consider the fraction 1/3. (Python tutorial, floating point)

Reason in a chain, where each sentence follows from the one before:

> If the backing array was exactly the right size at all times, then every time an element is inserted, the collection would have to grow the array to fit it. Due to the way memory is allocated and managed on most computers, this would almost surely require allocating an entirely new array and copying every single element from the old one into the new one. (Rust, `std::collections`)

Show a real alternative and what is wrong with it. This is the one page type where an alternative deserves a paragraph:

> You could fix this problem by defining a specific `rev` value in our `Cargo.toml`, so Cargo could know exactly which revision to use when building the package [...] Now our builds will be the same. But there's a big drawback: now you have to manually think about SHA-1s every time you want to update our library. (Cargo guide)

Admit the limits:

> It is theoretically possible, though very unlikely, for `HashMap` to experience significantly worse performance than the expected cost. (Rust, `std::collections`)

Answer the reader's worry when a result is surprising:

> Note that this is in the very nature of binary floating point: this is not a bug in Python, and it is not a bug in your code either. (Python tutorial, floating point)

Rules:

- No step-by-step instructions and no complete lists. Link to them.
- An alternative gets space only if a reader would really consider it.
- A page about internals or architecture is an explanation for contributors. Label its audience and keep it out of the user's path.

Check:

- A reader who finishes can predict behaviour they have not yet seen.
- Every claim about the design names the trade-off it makes.

## Glossary

Entry form: the term, then a definition that begins with a noun phrase of the same kind as the term. Then what sets it apart from its neighbours, an example if one helps, and related terms.

> **argument**: A value passed to a *function* (or *method*) when calling the function. There are two kinds of argument: (Python glossary)

> **atomic operation**: An operation that appears to execute as a single, indivisible step: no other thread can observe it half-done, and its effects become visible all at once. (Python glossary)

> An *artifact* is the file or set of files created as a result of the compilation process. This includes linkable libraries, executable binaries, and generated documentation. (Cargo glossary)

Rules:

- One entry per term. A synonym gets an entry that points to the main one: "**Cargo.lock**: See *lock file*."
- When a word has several meanings, say so and list them: "The meaning of *feature* depends on the context:".
- Record loose usage where readers will meet it: "Loosely, the term *crate* may refer to either the source code of the target or to the compiled artifact that the target produces."
- Do not define a term with itself, or with a term that is not defined.
- Elsewhere in the docs, link the first use of a term on each page to its entry.

## FAQ

Reader: has a question in their own words, often a doubt or a complaint.

Heading: the question as the reader would ask it: "Why are floating-point calculations so inaccurate?", "Will Cargo work with C code (or other languages)?"

Answer: the direct answer first, then the reasons, then a link to the full treatment.

> No. The plan for Cargo is to use crates.io, like npm or Rubygems do with npmjs.com and rubygems.org. (Cargo FAQ)

> There are several advantages.
>
> One is performance: knowing that a string is immutable means we can allocate space for it at creation time, and the storage requirements are fixed and unchanging. (Python FAQ)

> For a fuller explanation, please see the floating-point arithmetic chapter in the Python tutorial. (Python FAQ)

Rules:

- Include only questions people ask.
- If an answer is a procedure, it belongs in a how-to guide. Answer in a sentence and link.
- Group questions by topic once there are more than a screenful.

## Troubleshooting

Reader: something has failed. They have a symptom or a message, and little patience.

Organize by symptom. The reader knows what they see. They do not know which subsystem is responsible, so a page arranged by subsystem cannot be searched.

Heading: the symptom in the reader's words, or the exact text of the message: "Hebrew or Arabic text looks reversed", "``error: linker `cc` not found``".

Each entry, in order:

1. The symptom: what the reader sees, with the exact message in code font.
2. The cause, in one sentence.
3. The fix, as steps with their commands.
4. How to confirm that it worked.
5. What to try or report if it did not.

Before:

> | Symptom | Likely Cause | Solution |
> | :--- | :--- | :--- |
> | Colors look completely wrong | Truecolor detected but not supported | Use `FRESH_COLOR_MODE=256` |
> | Weird artifacts/rendering issues | Terminal multiplexer interference | Try `FRESH_COLOR_MODE=256` or check TERM |

After:

> ### Colors look wrong
>
> Fresh has detected 24-bit color, and the terminal or a multiplexer such as GNU Screen or tmux does not support it. Force 256 colors:
>
> ```console
> $ FRESH_COLOR_MODE=256 fresh
> ```
>
> If the colors are now right, set `FRESH_COLOR_MODE=256` in your shell's startup file. If they are not, check what the terminal reports:
>
> ```console
> $ echo $TERM
> $ echo $COLORTERM
> ```
>
> [What each value means, and what to do for each.]

Rules:

- Put the most common problem first.
- Describe a symptom so that the reader can recognise it. "Weird artifacts" matches nothing.
- When one symptom has several causes, say how to tell them apart.
- Give the command to run. "Check TERM" does not say what to look for.

## Release notes, changelog and migration guide

Reader: an existing user deciding whether to upgrade and what will break. These are the only documents where history belongs.

There are three documents. Keep them apart.

The changelog is complete and terse. Group the entries of each version: added, changed, deprecated, removed, fixed, security. An entry is one sentence about what a user can observe, linked to the docs or the issue.

Release notes, or "what's new", tell the story of the important changes. Open by saying what the document is and is not:

> This article doesn't attempt to provide a complete specification of all new features, but instead gives a convenient overview. For full details refer to the documentation, such as the Library Reference and Language Reference. (Python, "What's new in Python 3.15")

For each feature give the problem, what is new, an example, the limits, and a link to the reference:

> Large Python applications often suffer from slow startup times. A significant contributor to this problem is the import system [...]
>
> Python now provides a cleaner solution through explicit `lazy` imports using the new `lazy` soft keyword. [...]
>
> There are some restrictions on where the `lazy` keyword can be used. (Python, "What's new in Python 3.15")

A migration guide has one section for each breaking change: what changed, who is affected, how to find affected code, and what to write instead, with code before and after.

Rules:

- Write what the user can now do or must now change. "Rewrote the diff engine" is the developer's news. If nothing a user can observe has changed, leave it out.
- Describe a fixed bug by the wrong behaviour that no longer happens: "Fixed: the blame view opened on the wrong line in files that contain multi-byte characters."
- Use the past tense for the change ("Added", "Removed", "Fixed") and the present for the new behaviour.
- Document every feature in its permanent place as well, and link to it from the release notes. Do not paste release-note prose into the reference. It arrives full of "now" and "no longer".
- In a reference entry, history is a version note at the end:

> Added in version 3.12.
>
> Changed in version 3.13: Added the *strict* option. (Python, `itertools.batched`)

- A deprecation note says what to use instead:

> Deprecated since version 3.14: Passing a complex number as the *real* or *imag* argument is now deprecated; it should only be passed as a single positional argument. (Python, `complex`)

## What every page shares

Whatever its type, a page has these parts:

- A title that names the subject. A module or package page adds its purpose: "`pathlib` --- Object-oriented filesystem paths", "`itertools` --- Functions creating iterators for efficient looping".
- A first paragraph that says what the subject is. A reader who stops after it should know whether to go on.
- Text under every heading. Two headings in a row, with nothing between them, mean the upper section has no introduction.
- Headings that name their content. See fault 29 in `SKILL.md`.
- Links that say what the reader will get. "See `functools.reduce()` for a similar function that returns only the final accumulated value." tells the reader whether to follow it. "See also: reduce" does not.
- An end. A tutorial ends with what comes next. A reference page ends with related items. No page ends with a summary of itself or a wish for the reader's success.
