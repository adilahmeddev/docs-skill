# Examples and transcripts

Readers go to the example first. Many read nothing else. An example therefore has to be correct, runnable, and clear about the one thing it shows. This file covers code examples, their results, console transcripts, and how to keep them true.

## Contents

- [What an example is for](#what-an-example-is-for)
- [One point per example](#one-point-per-example)
- [Make it run](#make-it-run)
- [Show the result](#show-the-result)
- [Introduce it and follow it up](#introduce-it-and-follow-it-up)
- [Names and data](#names-and-data)
- [Comments inside examples](#comments-inside-examples)
- [Showing failure](#showing-failure)
- [Console transcripts](#console-transcripts)
- [Placeholders](#placeholders)
- [Order and number](#order-and-number)
- [Keeping examples true](#keeping-examples-true)
- [Checklist](#checklist)

## What an example is for

An example does one of four jobs. Decide which before you write it.

| Job | Where | Model |
| --- | --- | --- |
| Show ordinary use, so that the reader can copy it | The top of a type or module, a README, a how-to step | The first example on Rust's `Vec` |
| Pin down one rule, by showing its result | A reference entry, a language rule | `'1,,2'.split(',')` returns `['1', '', '2']` (Python, `str.split`) |
| Show a mistake and what it produces | A tutorial, an error's entry | `v[6]` on a four-element vector (Rust, `Vec`) |
| Carry the reader one step forward | A tutorial | `cargo new`, then `cargo build`, then `cargo run` (Cargo guide) |

An example is not a test suite. An example that tries to cover every case of a function teaches none of them.

## One point per example

Give each rule its own example. When an example prints five values to demonstrate five rules, the reader has to match each value to its cause, and a reader who gets one wrong has no way to tell which.

The Python tutorial shows one behaviour per line, with the result under it:

```text
>>> 17 / 3  # classic division returns a float
5.666666666666667
>>> 17 // 3  # floor division discards the fractional part
5
>>> 17 % 3  # the % operator returns the remainder of the division
2
```

Python's entry for `str.split` gives four inputs, each chosen for one case: the plain case, a limit, empty fields, and a separator longer than one character.

```text
>>> '1,2,3'.split(',')
['1', '2', '3']
>>> '1,2,3'.split(',', maxsplit=1)
['1', '2,3']
>>> '1,2,,3,'.split(',')
['1', '2', '', '3', '']
>>> '1<>2<>3<4'.split('<>')
['1', '2', '3<4']
```

An overview example may show several operations, as the first example on `Vec` does. It then checks the state after each one, so that every line has a visible result:

```rust
let mut vec = Vec::new();
vec.push(1);
vec.push(2);

assert_eq!(vec.len(), 2);
assert_eq!(vec[0], 1);

assert_eq!(vec.pop(), Some(2));
assert_eq!(vec.len(), 1);
```

## Make it run

A reader should be able to paste an example and run it.

- Include the imports. `use std::collections::HashMap;` or `import json` is part of the example.
- Define what you use. If the example reads `config`, the example creates `config`.
- Keep setup short. If setup is longer than the point, the toolchain may let you hide it. Rustdoc hides lines that begin with `# `. Where nothing hides it, put the setup in one block that the page's examples share, and say so.
- Do not elide the body. `/* ... */` and `// your code here` leave the reader to guess the part they came for. If a body truly does not matter, give it one real line.
- Use only released, public API. No internal modules and no functions that exist only on your branch.
- Mark an example that cannot run in the reader's hands, such as one that needs a network, a device or credentials. In the Rust standard library, 341 code blocks carry the `no_run` marker for this: they are compiled, and not executed.

A fragment is acceptable in one case. Inside a longer walkthrough that has already shown the whole program, later steps may show only the lines that change. Say where they go: "Add this to `Cargo.toml`:".

## Show the result

Every example that produces something shows what it produces. The form depends on the language and the tool.

| Form | Use for | Model |
| --- | --- | --- |
| Interpreter transcript | Languages with a REPL | `>>> sorted([5, 2, 3, 1, 4])` then `[1, 2, 3, 4, 5]` |
| Assertion | Compiled languages with tested examples | `assert_eq!(v.remove(1), 'b');` |
| Trailing comment | One-line results, where an assertion would distract | `println(wide + 1);  // 2147483648` |
| Output block after the code | Programs that print several lines | A block labelled as output |
| Console transcript | Commands | `$ cargo run`, then its output |

Rules:

- Copy the result from a real run. Never write the output you expect.
- Put the result next to the line that produced it when you can. An output block of five lines under a program of twenty makes the reader count.
- Label an output block so that it cannot be mistaken for code: a lead-in such as "This prints:", or a fence tagged `text` or `output`.
- Use one form throughout a documentation set.
- Say so when output varies between runs or machines: timings, addresses, paths, ordering. Show a typical result and name what will differ.

## Introduce it and follow it up

A sentence before the example tells the reader what to look for. It ends in a colon.

> A common pattern is to sort complex objects using some of the object's indices as keys. For example: (Python, "Sorting techniques")
>
> The `vec!` macro is provided for convenient initialization: (Rust, `Vec`)
>
> To start a new package with Cargo, use `cargo new`: (Cargo guide)

In the Cargo guide and reference, 59% of code blocks follow a line that ends in a colon, 29% follow a full sentence, and 3% sit directly under a heading. In the two counterexample sets, 13% and 14% follow a colon, and 22% and 42% follow another code block, a table or a list with no sentence between.

The lead-in says what the example shows. "Example:" and "For example:" are enough only when the sentence before has just stated the rule.

After an example whose result needs interpreting, say what it means. The Python tutorial follows a traceback with:

> The last line of the error message indicates what happened.

The Cargo guide follows a generated file with the name of what the reader is looking at:

> This is called a *manifest*, and it contains all of the metadata that Cargo needs to compile your package.

Do not paraphrase the code line by line after showing it. Say the one thing the reader should take away.

## Names and data

Name things for what they do in the example. `student_tuples`, `divide(numerator, denominator)`, `hello_world`, `ask_ok(prompt, retries=4)`. Names such as `doThing`, `MyClass`, `handler1` and `my-plugin` say nothing, and they hide what the example is about.

Use small, concrete data that makes the result easy to check by eye. The Python sorting guide uses three records for most of its length:

```text
>>> student_tuples = [
...     ('john', 'A', 15),
...     ('jane', 'B', 12),
...     ('dave', 'B', 10),
... ]
>>> sorted(student_tuples, key=lambda student: student[2])   # sort by age
[('dave', 'B', 10), ('jane', 'B', 12), ('john', 'A', 15)]
```

Three rows are enough to see the order change, and the reader can verify the result without running it.

Choose data that separates the case you mean from its neighbours. To show that a sort is stable, use records with equal keys. To show that a range excludes its end, use a range whose end would be visible if included.

Placeholder words are fine for values whose content does not matter: `"spam"`, `"foo"`, `[1, 2, 3]`. They are not fine as the name of the function or type being taught.

Keep one running example through a tutorial, and reuse data across the examples of a how-to guide. Each new data set costs the reader a moment to learn.

Use neutral, invented data. No real names, addresses, keys or tokens. Use reserved domains such as `example.com`.

## Comments inside examples

A comment in an example points at what matters. It says what a line shows or why it is there.

```rust
let v = vec![0, 2, 4, 6];
println!("{}", v[6]); // it will panic!
```

Do not restate the code (`// create a vector`). Do not use comments to carry the explanation that belongs in the prose around the example. Two or three short comments are usually enough.

## Showing failure

Readers learn the boundary of a rule from the case that crosses it. They also search the docs for the text of the error they see, so the exact message has to be on the page.

Show the mistake, then the message, then the fix. The Python tutorial shows three errors in a row, each with its traceback:

```text
>>> 10 * (1/0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    10 * (1/0)
          ~^~
ZeroDivisionError: division by zero
>>> 4 + spam*3
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    4 + spam*3
        ^^^^
NameError: name 'spam' is not defined
```

Mark code that is wrong on purpose, so that nobody copies it. Rust's `Vec` says "You cannot do this:" before the block, and the Rust error index heads each one "Erroneous code example:". In Rust doc comments the block is tagged `should_panic` or `compile_fail`, so the toolchain checks that it fails.

Follow the failure with what to do instead. After the out-of-bounds example, `Vec` says:

> Use `get` and `get_mut` if you want to check whether the index is in the `Vec`.

Copy the message exactly, including its code or name. Trim a long traceback or compiler report to the lines that matter, and show that you have trimmed it.

## Console transcripts

A transcript shows a command and what it printed.

```console
$ cargo run
   Compiling hello_world v0.1.0 (file:///path/to/package/hello_world)
     Running `target/debug/hello_world`
Hello, world!
```

Rules:

- Mark commands with a prompt (`$ `) when the block also contains output, so that the two can be told apart. A block of commands only, meant to be copied whole, may leave the prompt out. Keep to one choice for each kind of block.
- Show the output the reader will see, including status lines. It tells them the command worked.
- Replace anything specific to your machine. Cargo writes `file:///path/to/package/hello_world`. Do not publish your user name, host name or home directory.
- Shorten long output with a line containing `...`, and keep the first and last lines the reader needs to recognise.
- Say what differs between runs. The Cargo guide: "You won't see the `Compiling` line if you have not made any changes since you last compiled".
- Give each platform its own block when the commands differ, labelled by platform. Do not make the reader translate from another shell.
- Tag the fence `console` for a transcript, the shell's name for a script, and `text` for plain output.
- One command per step in a tutorial. A line that chains five commands with `&&` cannot be followed or debugged by a beginner.
- Show the change of directory when a command depends on it: `$ cd hello_world`.

Show a file's contents in a block of its own, tagged with the file's language, and introduced by its path: "Here's what's in `src/main.rs`:".

## Placeholders

When the reader must substitute a value, make the placeholder impossible to mistake for literal text, and say what goes there.

- In a synopsis, follow the tool's own usage text: `moon run [PATH] [ARGS]`, `cargo build` [*options*].
- In an example command, prefer a realistic value (`cargo new hello_world`) over a placeholder (`cargo new <name>`). The reader sees the form and a working instance at once.
- Where a placeholder is needed, use one style throughout, such as `<your-token>` or `YOUR_TOKEN`, and name it in the sentence before: "Replace `<your-token>` with the token from the settings page."
- Never use a placeholder that would work if pasted, such as a real-looking key.

## Order and number

- Put the simplest example first: the call with only required arguments, on ordinary input.
- Add one thing at a time. Each later example differs from the one before in a single respect, and its lead-in names that respect.
- A reference entry usually needs one to three examples: ordinary use, the boundary case that is most often misread, and the failure if there is one. Rust's `Vec::truncate` has three, for truncating, for a length greater than the current one, and for a length of zero.
- A type or module needs one overview example near the top. Its methods carry their own.
- Stop when a further example would show nothing new.

## Keeping examples true

An example that no longer runs is worse than none, because the reader blames themselves.

- Test examples mechanically where the toolchain allows it: Rust doc tests, Python `doctest`, Go example functions, `mdbook test`, or a script in continuous integration that extracts and runs fenced blocks.
- Where you cannot test, run each example by hand before publishing, and again whenever the API it uses changes.
- Regenerate output; do not edit it. If a message changed, run the command again and paste the new text.
- Keep versions out of example output where you can, or accept that they will age. `hello_world v0.1.0` ages well. A compiler version in every transcript does not.
- When you change behaviour in code, search the docs for the old output.

## Checklist

- The example has one point, and the lead-in says what it is.
- It runs as shown, with its imports and setup.
- Its result is shown, copied from a real run.
- Names say what things are. Data is small enough to check by eye.
- Comments point at what matters and do not restate the code.
- The most likely mistake is shown with its exact message and the fix.
- Transcripts mark commands, show output, and contain nothing from your machine.
- Code that is wrong on purpose is labelled as wrong.
