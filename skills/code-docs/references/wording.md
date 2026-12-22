# Wording

Sentence-level conventions for documentation, with the measurements behind them. The rates quoted here are counts per 1,000 words of prose, with code removed. "The model docs" are the five sets measured in [evidence.md](evidence.md): the Python tutorial, the Python library reference, the Python how-to guides, the Rust standard library doc comments, and the Cargo guide and reference. "The counterexample sets" are the two documentation sets read for their faults: one written as a feature inventory and one written as a compressed specification.

## Contents

- [Who is speaking, and to whom](#who-is-speaking-and-to-whom)
- [Tense and mood](#tense-and-mood)
- [Terms](#terms)
- [Sentences](#sentences)
- [Conditions and goals](#conditions-and-goals)
- [Reasons and instances](#reasons-and-instances)
- [Certainty](#certainty)
- [Describing and rating](#describing-and-rating)
- [Punctuation](#punctuation)
- [Typeface](#typeface)
- [Lists and tables](#lists-and-tables)
- [Links and cross-references](#links-and-cross-references)
- [Notes and warnings](#notes-and-warnings)
- [Numbers and units](#numbers-and-units)
- [Words that are not faults](#words-that-are-not-faults)

## Who is speaking, and to whom

"You" is the reader. Use it wherever the reader acts, decides or is advised.

| Set | "you" per 1,000 words |
| --- | --- |
| Python how-to guides | 11.6 |
| Cargo guide and reference | 9.6 |
| Python tutorial | 9.4 |
| Rust standard library | 3.3 |
| Python library reference | 2.8 |
| Counterexample: feature inventory | 7.8 |
| Counterexample: compressed specification | 0.25 |

Tutorials and guides address the reader in almost every paragraph. Reference text does so less, because most of its sentences have the item as their subject: "Removes the last element", "The default value is `None`". Reference text still says "you" when it gives advice: "If you need to preserve the element order, use `remove` instead."

A page with no "you" at all has no reader in it. Look for sentences where the reader is the real actor and has been written out: "A file is left out by…" for "To leave a file out, …".

"We" has two uses. In a tutorial it is the author and the reader working together: "we will need to use a database cursor", "Let's check out what Cargo has generated for us". In a guide it can be the project giving its view: "we recommend". The model docs use "we" 0.5 to 2.5 times per 1,000 words. The counterexample sets use it 0.02 and 0.0 times.

Do not use "we" for the software ("we then parse the file"). The software is "it", or its name.

The software is the subject of what it does. "Cargo downloads your Rust package's dependencies". Name the actor: the compiler, the runtime, the server, the editor. "The system" hides which part acts.

"I" does not appear.

Refer to a person whose gender is unknown as "they".

Contractions are normal in tutorials and guides ("don't", "you'll", "it's") and uncommon in reference entries. Either is fine. Be consistent within a page type.

## Tense and mood

Describe behaviour in the present tense. "Returns the path", "The file is created if it does not exist". Use "will" for what follows from an action the reader has just taken: "If the timeout expires, the child process will be killed and waited for."

Give instructions in the imperative. "Call `con.cursor()` to create the `Cursor`", "Pass `--vcs none`". Do not write "you should now run" or "the user can then run".

Summary sentences follow the language's convention: imperative in Python docstrings ("Return…"), third person in Rust and most other languages ("Returns…"). See [api-reference.md](api-reference.md).

Use the past tense only for history, and keep history in release notes and version notes.

## Terms

Use the standard term for a thing. The term is what the tool's messages print, what its options are called, and what the reader will search for. If the compiler says "error" and "warning", so do the docs. A description in place of the term ("the mistakes of a program") has to be translated back by every reader.

Define a term where it first appears on a page. Put it in italics, and gloss it in the same sentence or the next.

> Strings can be *indexed* (subscripted), with the first character having index 0. (Python tutorial)
>
> A sort is stable if it guarantees not to change the relative order of elements that compare equal (Python, `sorted`)
>
> This is called a *manifest*, and it contains all of the metadata that Cargo needs to compile your package. (Cargo guide)

Use one term for one thing. If it is a "package" in one paragraph, it is not a "project", a "crate" and a "module" in the next three, unless those are different things. Where they are different things, say how.

Use one thing for one term. Where a word has two meanings in the project, give each its own entry in the glossary and say which is meant.

Say what an abbreviation stands for on first use: "Language Server Protocol (LSP)". Abbreviations the reader's field takes for granted (HTTP, JSON, CPU) need no expansion.

Keep the vocabulary of the reader's field. Do not replace "mutex", "idempotent" or "amortized" with a paraphrase when the reader of that page knows the word. Define it or link it for the reader who does not.

Do not coin names for things that have none in the product. If the interface has no label for a region or a state, describe it.

## Sentences

State one rule per sentence. A sentence that states three rules, joined by semicolons or "and", makes the reader find the seams.

| Set | Mean sentence length | Semicolons per 1,000 words |
| --- | --- | --- |
| Rust standard library | 17.0 words | 4.4 |
| Python library reference | 17.8 | 2.2 |
| Cargo guide and reference | 19.4 | 0.3 |
| Python tutorial | 23.2 | 3.1 |
| Python how-to guides | 24.7 | 3.6 |
| Counterexample: feature inventory | 24.1 | 7.2 |
| Counterexample: compressed specification | 30.1 | 14.0 |

Reference text in the model docs has the shortest sentences, at 17 to 18 words on average. The specification-style set has the longest, because each of its sentences carries several rules.

Put the main point in the main clause. The exception, the history and the aside go in their own sentences, after it.

Keep the subject and the verb close together. A subject followed by three qualifying clauses before its verb has to be held in mind until the verb arrives.

Repeat a noun where a pronoun or an ellipsis would save a few words. "An error's code names its family. A warning's code names the lint rule that produced it." reads once. "An error's names its family, and a warning's its rule." reads twice.

Keep parallel things in parallel form. Items in a list, rows in a table and entries on a page start the same way and have the same parts.

A paragraph has one topic. Start a new paragraph when the subject changes. Reference paragraphs are often one to three sentences.

## Conditions and goals

Put a condition before its consequence. The reader needs to know whether the sentence applies to them before reading what happens.

> If the iterable is empty, return `False`. (Python, `any`)
>
> If `len` is greater or equal to the vector's current length, this has no effect. (Rust, `Vec::truncate`)
>
> If the file does not exist, a `FileNotFoundError` is raised. (Python, `os.remove`)

Put a goal before its instruction. "To make a library, pass `--lib`" tells the reader at once whether to care. "Pass `--lib` to make a library" makes them read the instruction first.

Write a sequence in the order it happens. "Save the file, then run the command" and not "Run the command after saving the file".

Use a numbered list for an order of precedence or a sequence of steps, and say what the order means: "It takes its type from the first of these that applies:".

State the positive. "Use `get` if the index may be out of range" is easier to act on than "Do not use indexing unless the index is known to be in range". Use the negative for a prohibition: "Do not rely on removed data to be erased for security purposes."

## Reasons and instances

Give the reason for a rule that constrains the reader. A reader who knows why can predict the cases the rule did not list.

| Set | because, since, so that | for example, e.g., for instance |
| --- | --- | --- |
| Model docs | 1.3 to 2.2 | 1.6 to 2.9 |
| Counterexample: feature inventory | 0.7 | 1.7 |
| Counterexample: compressed specification | 0.7 | 0.06 |

> This technique is fast because the key function is called exactly once for each input record. (Python, "Sorting techniques")
>
> Note: Because this shifts over the remaining elements, it has a worst-case performance of *O*(*n*). (Rust, `Vec::remove`)

The reason must be one the reader can use. "For historical reasons" and "by design" are not reasons. A justification of the project's choices belongs on an explanation page.

Give an instance of any rule that is abstract. One concrete case, with real values, placed directly after the rule.

> If *sep* is given, consecutive delimiters are not grouped together and are deemed to delimit empty strings (for example, `'1,,2'.split(',')` returns `['1', '', '2']`). (Python, `str.split`)

The specification-style set says "for example" twice in 32,000 words.

## Certainty

Reference text has to say how firmly each statement holds. The words are listed with models in `SKILL.md` under "Stating behaviour". Their rates:

| Set | must | should | may, might | can |
| --- | --- | --- | --- | --- |
| Python tutorial | 1.0 | 0.8 | 3.0 | 7.9 |
| Python library reference | 1.4 | 1.7 | 2.3 | 4.2 |
| Python how-to guides | 0.8 | 1.5 | 2.1 | 6.3 |
| Rust standard library | 3.8 | 1.5 | 3.7 | 5.1 |
| Cargo guide and reference | 0.8 | 2.6 | 4.3 | 7.4 |
| Counterexample: feature inventory | 0.5 | 0.4 | 0.4 | 3.6 |
| Counterexample: compressed specification | 0.4 | 0.1 | 2.0 | 1.9 |

Both counterexample sets use "must" and "should" far less than any of the model docs. Most of their statements are in the flat present tense, so a reader cannot tell a requirement from a description, or a promise from an observation.

- "Can" and "may" are different. "Can" is what the reader is able to do. "May" is what the software is permitted to do, or what might happen.
- "Should" needs its consequence. Say what happens when the advice is not taken, or the reader cannot weigh it.
- "Must" needs its failure. Say what happens when the requirement is broken: an error, a panic, undefined behaviour.
- A hedge that carries information stays. "Usually", "typically", "on most platforms", "in practice" and "currently" tell the reader the statement has exceptions. Say what the exception is when you know it.
- A hedge that carries none goes. "It should be noted that", "basically", "essentially", "in some cases" with no case named.

## Describing and rating

Describe what the software does. Do not rate it. "Powerful search with regex support" rates. "Find and replace text in one file or the whole project, with plain text or regular expressions" describes.

A count of sales adjectives does not separate the model docs from the counterexample sets (see [Words that are not faults](#words-that-are-not-faults)). Where the adjective sits does. In the inventory-style set the adjectives stand in for a description, in index lines and in the first sentence of a feature. In the model docs they appear inside arguments that give the evidence: "This technique is fast because the key function is called exactly once for each input record."

Give the number when you make a claim about speed, size or limits. "Takes amortized *O*(1) time." "A file larger than 1 MiB". If you have not measured it, do not claim it.

Do not promise ease. A step is easy for the reader who finds it easy. "Simply" and "just" are acceptable when what follows really is the whole procedure, and the model docs use them that way: "just call the `sorted()` function".

Do not tell the reader how to feel about a feature, or what they no longer need to worry about. State the behaviour and stop.

## Punctuation

Dashes are rare inside sentences. The model docs use one 0.2 to 1.1 times per 1,000 words, and the inventory-style set uses 5.6. Replace a dash that joins two clauses with a period, or with a connective that names the relation: because, so, but. A dash that separates a term from its description in a definition list is a format and not a sentence dash. The Cargo guide and reference use that format about 310 times: "`CARGO_HOME` --- Cargo maintains a local cache…".

Semicolons are rare in the model docs, at 0.3 to 4.4 per 1,000 words. A semicolon between two rules usually means two sentences.

Parentheses are common in the model docs, at 13 to 39 per 1,000 words. They hold a short gloss, an alternative name, an example value or a cross-reference: "(subscripted)", "(e.g. Git)", "(for example, `key=str.lower`)". They do not hold a second topic. If the content of a parenthesis has its own verb and its own exception, give it a sentence.

A colon ends the sentence that introduces a code block, a list or a table.

Bold is rarer still. The model docs use it 0.6 to 1.9 times per 1,000 words, and the inventory-style set uses 14.1. Bold marks a label the reader must find on a screen, or the one warning on a page. It does not mark every feature name, every list item's first words, or a phrase the author wants to stress.

Exclamation marks appear in a tutorial's friendly aside and nowhere in reference.

Quotation marks go around words quoted as words, and around text from a message when it is not in code font. Do not use them for emphasis or irony.

## Typeface

Readers use typeface to tell what kind of thing a word is. Give each kind one treatment and keep it across the whole documentation set.

| Kind of thing | Treatment | Examples |
| --- | --- | --- |
| Anything the reader types, or sees in code or output: identifiers, literals, commands, options, file names, paths, keys in a configuration file, environment variables, messages | Code font | `Vec::pop`, `--release`, `Cargo.toml`, `NO_COLOR` |
| A term at the point where it is defined | Italics | a *manifest* |
| A parameter named in running text | The toolchain's convention: italics in the Python docs (*key*), code font in Rust (`index`) | |
| A key or key combination | Code font, always written one way | `Ctrl+P` |
| A label the reader must find on screen: a menu item, a button, a command's display name | Bold, spelled exactly as on screen | **Review Diff** |
| Emphasis | Italics, rarely | "The directory you are deleting *must* exist" |
| A placeholder inside code | The tool's own usage style | `--jobs N`, `[PATH]` |
| The title of another page | Link text, without quotation marks | |

Do not put a name in code font in one place and bold in another. Do not use code font for emphasis, or for product names in running text.

For headings, follow the project's existing case style. The model docs differ: the Python tutorial and the Cargo guide capitalize the main words ("Default Argument Values", "Creating a New Package"), and the Rust standard library does not ("Capacity and reallocation"). Do not end a heading with a period or a colon. Do not skip levels. A heading that is a code name stays in code font: "The `edition` field".

## Lists and tables

Use prose for ideas that relate to one another. A list cannot say "because", "but" or "so".

Use a bulleted list for items of the same kind with no order: the valid values of an option, the conditions for an error, the things a page covers. Introduce it with a sentence that ends in a colon. Keep the items parallel. An item that needs three sentences is a paragraph or a subsection.

Use a numbered list for steps and for an order of precedence.

Use a definition list, or a term followed by its description, for names with meanings: options, fields, glossary entries. This is the one place where "term, separator, description" is the right form.

Use a table for values a reader looks up along two dimensions: a method against its cost, a type against its range, a platform against its path. Keep a cell to a phrase. If the cells need sentences, the content is a set of sections.

Do not use a list to avoid writing a paragraph. Four bullets that each begin with a bold label and each hold one sentence are a paragraph with the connections removed.

## Links and cross-references

Say what the reader will find. "See `functools.reduce()` for a similar function that returns only the final accumulated value." lets the reader decide whether to follow the link. "See also: `reduce`" does not.

Link the term, the item's name or a description of the target. Do not link "here" or "this page".

Link an item's name on its first mention in an entry, and not on every mention.

Point to the alternative where the reader needs it, inside the entry: "Use `rmdir()` to remove directories."

Send detail to the page that owns it. A tutorial says "(see Transaction control for details)" and moves on. Do not copy reference text into a guide. The copies will drift apart.

A "See also" block at the end of a page lists related pages, each with a phrase saying what it covers.

The model docs use "see" 1.3 to 4.9 times per 1,000 words.

## Notes and warnings

A note or warning set apart from the text says "read this even if you read nothing else here". That works only while such blocks are rare.

In the Python library reference there is one "Note" for every 1,300 words and one "Warning" for every 7,700.

| Block | Use for | Model |
| --- | --- | --- |
| Warning | Data loss, a security risk, a crash, or undefined behaviour. Name the harm. | "It is possible to crash the Python interpreter with a sufficiently large/complex string when compiling to an AST object due to stack depth limitations in Python's AST compiler." |
| Note | A consequence the reader would not predict from the text around it. | "Note: Because this shifts over the remaining elements, it has a worst-case performance of *O*(*n*)." |
| Version note | When something was added, changed or deprecated. | "Changed in version 3.13: Added the *strict* option." |
| See also | Related pages or items. | |

Rules:

- Keep a block to one to three sentences.
- Place it where it applies: beside the step, the option or the method. A block at the top of a page applies to the whole page, which is seldom true.
- Do not use a block for a tip, an aside or a selling point. A tip that matters is part of the instructions.
- Do not stack blocks.
- "Note that" inside a sentence is a lighter form of the same thing. The model docs use it 0.7 to 1.9 times per 1,000 words, for a consequence that follows from what was just said.

## Numbers and units

- Give the unit with every quantity: seconds, bytes, lines, items. Say which of byte, character and line an offset counts.
- Write sizes with their real unit: KiB and MiB for powers of 1,024, kB and MB for powers of 1,000.
- State both ends of a range and whether they are included: "from 0 through 1,114,111".
- Put literal values in code font: `0`, `-1`, `"none"`.
- Write a default as its value.
- Use the same form for versions everywhere: "version 3.12", "since 1.4.0".
- Write time and complexity in the field's notation when the reader knows it: *O*(1), *O*(*n*).

## Words that are not faults

Some words are often removed by style rules and should not be removed from documentation. The counts show that the model docs use each of them freely.

| Word or form | Model docs | Inventory set | Specification set | Reading |
| --- | --- | --- | --- | --- |
| Passive (is, are, was, be + past participle) | 10.3 to 18.0 | 7.2 | 6.1 | The model docs use the passive most. It is the normal form when the runtime acts. |
| may, might | 2.1 to 4.3 | 0.4 | 2.0 | Hedges that carry information. |
| note that | 0.7 to 1.9 | 0.05 | 0.0 | A normal way to flag a consequence. |
| simply, just, easy, easily | 0.5 to 1.6 | 0.4 | 0.1 | Not a marker of bad docs. The fault is a promise of ease before a step that has prerequisites. |
| powerful, modern, rich, quick and similar | 0.1 to 0.5 | 0.5 | 0.1 | Not a marker by count. The fault is an adjective in place of a description. |
| now, no longer, previously | 1.4 to 2.5 | 0.6 | 0.2 | Common in the model docs, mostly inside version notes ("Changed in version 3.6: … now …") and as a step word in tutorials ("Now we can…"). The fault is history inside a description of present behaviour. |
| Parentheses | 13 to 39 | 24 | 13 | Not a marker. |

A rule of the form "never use this word" would damage good reference text. Judge each use by what it does for the reader.
