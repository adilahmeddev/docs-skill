# Reference entries, doc comments, commands and settings

Reference text is read by someone who already knows what they want to call, set or run. They need its exact behaviour, and they read as little as they can. This file gives the form of each kind of reference entry, with models quoted from the Python and Rust standard libraries and the Cargo book.

## Contents

- [What an entry must answer](#what-an-entry-must-answer)
- [The summary sentence](#the-summary-sentence)
- [The body of an entry](#the-body-of-an-entry)
- [Parameters, defaults and return values](#parameters-defaults-and-return-values)
- [Errors, panics and preconditions](#errors-panics-and-preconditions)
- [Version notes and deprecation](#version-notes-and-deprecation)
- [Types, classes and modules](#types-classes-and-modules)
- [Doc comments by language](#doc-comments-by-language)
- [Command-line reference](#command-line-reference)
- [Configuration reference](#configuration-reference)
- [Environment variables](#environment-variables)
- [Error and diagnostic codes](#error-and-diagnostic-codes)
- [Generated reference](#generated-reference)
- [Checklist for an entry](#checklist-for-an-entry)

## What an entry must answer

A reader should be able to answer these from the entry alone, without opening the source:

1. What do I get back, or what changes?
2. What happens with empty, missing, duplicate or out-of-range input?
3. How does it fail, and what will I see when it does?
4. What does each argument accept, and what happens if I leave it out?
5. Is there something I must do before or after the call?
6. Does it cost more than it looks, block, or behave differently on another platform?
7. Should I be using something else?

An entry does not need a sentence for a question whose answer is "nothing unusual". It needs one for every question whose answer the reader could get wrong.

Two complete entries show the form. The first is from Rust's `Vec`:

> Removes and returns the element at position `index` within the vector, shifting all elements after it to the left.
>
> Note: Because this shifts over the remaining elements, it has a worst-case performance of *O*(*n*). If you don't need the order of elements to be preserved, use `swap_remove` instead. If you'd like to remove elements from the beginning of the `Vec`, consider using `VecDeque::pop_front` instead.
>
> **Panics**
>
> Panics if `index` is out of bounds.
>
> **Examples**
>
> ```rust
> let mut v = vec!['a', 'b', 'c'];
> assert_eq!(v.remove(1), 'b');
> assert_eq!(v, ['a', 'c']);
> ```

In nine lines it answers questions 1, 2, 3, 6 and 7. The second is from Python's `os` module:

> `os.remove(path, *, dir_fd=None)`
>
> Remove (delete) the file *path*. If *path* is a directory, an `OSError` is raised. Use `rmdir()` to remove directories. If the file does not exist, a `FileNotFoundError` is raised.
>
> This function can support paths relative to directory descriptors.
>
> On Windows, attempting to remove a file that is in use causes an exception to be raised; on Unix, the directory entry is removed but the storage allocated to the file is not made available until the original file is no longer in use.
>
> This function is semantically identical to `unlink()`.
>
> Changed in version 3.3: Added the *dir_fd* parameter.
>
> Changed in version 3.6: Accepts a *path-like object*.

The first paragraph gives the action, both failures and the alternative. Platform differences follow. History is at the end, in version notes.

## The summary sentence

The first sentence of an entry appears alone in module indexes, search results, completion lists and tooltips. Write it to stand alone.

Say what the name and signature do not. A summary that turns the name into a sentence adds nothing.

| Item | Restates the name | Says something |
| --- | --- | --- |
| `Vec::pop` | Pops an element from the vector. | Removes the last element from a vector and returns it, or `None` if it is empty. |
| `dict.get` | Get the value for a key. | Return the value for *key* if *key* is in the dictionary, else *default*. |
| `checked_add` | Checked addition. | Checked integer addition. Computes `self + rhs`, returning `None` if overflow occurred. |
| `thread::sleep` | Sleeps the thread. | Puts the current thread to sleep for at least the specified amount of time. |

The right-hand column is the published text. Each summary states the result, and most state the boundary case in the same sentence: "or `None` if it is empty", "else *default*", "for at least".

Start with a verb for anything that acts. Use the mood your language's convention asks for (see [Doc comments by language](#doc-comments-by-language)). In the Python library reference, 22% of described signatures open with "Return" and 4% with "Returns". In the Rust standard library, 85% of function summaries open with a third-person verb, and "Returns" alone opens 26%.

Start with a noun phrase for anything that is. A type, module, constant or field is described by what it is:

> A contiguous growable array type, written as `Vec<T>`, short for 'vector'. (Rust, `Vec`)
>
> A UTF-8–encoded, growable string. (Rust, `String`)
>
> A trait for dealing with iterators. (Rust, `Iterator`)

An exception or error type is described by when it occurs:

> Raised when the second argument of a division or modulo operation is zero. (Python, `ZeroDivisionError`)
>
> Raised when a file or directory is requested but doesn't exist. Corresponds to `errno` `ENOENT`. (Python, `FileNotFoundError`)

A predicate says what `true` means:

> Returns `true` if the vector contains no elements. (Rust, `Vec::is_empty`)

Keep it to one sentence, two at most. Do not begin with "This function", "This method" or the item's own name, unless the language's convention requires the name (Go does). Do not put the history, the implementation or a usage tip in the summary.

An alias says so after describing the behaviour, or in place of it when the target is one click away: "This function is semantically identical to `unlink()`."

Before (a plugin API):

> ### `killProcess`
>
> Kill a process by ID (alias for killBackgroundProcess)
>
> Forcibly terminates the process (SIGKILL on Unix). Its `spawnBackgroundProcess` promise then settles with `exit_code` -1. Returns true once the kill request has been sent.

After:

> ### `killProcess`
>
> Forcibly terminates a background process. Returns `true` once the kill request has been sent. [State what is returned for an ID that is unknown or has already exited.]
>
> On Unix the process receives `SIGKILL`. [State what happens on Windows.] The promise returned by `spawnBackgroundProcess` then settles with an `exit_code` of -1.
>
> `killProcess` is an alias of `killBackgroundProcess`.

The rewrite moves the result into the summary, and it exposes two questions that the original left open. Bracketed notes like these mark facts to be checked in the code. They do not stay in the published page.

## The body of an entry

Order the body by how many readers need each part.

1. Summary. One sentence.
2. Behaviour. What happens in more detail, including the boundary cases. Put the common case before the rare one.
3. Parameters and return value, where the signature and the summary leave something unsaid.
4. Failures. Each error, exception or panic, and its condition.
5. Requirements and guarantees. What the caller must ensure, and what the item promises or declines to promise.
6. Cost, blocking and platform differences.
7. Examples.
8. Related items. What to use instead, and when.
9. Version notes.

Leave out any part with nothing to say. Do not write "Parameters: none" or "Raises: nothing".

Write the behaviour section in full sentences, one rule to a sentence. Python's entry for `min` shows how much a short entry can settle:

> Return the smallest item in an iterable or the smallest of two or more arguments.
>
> If one positional argument is provided, it should be an *iterable*. The smallest item in the iterable is returned. If two or more positional arguments are provided, the smallest of the positional arguments is returned.
>
> There are two optional keyword-only arguments. The *key* argument specifies a one-argument ordering function like that used for `list.sort()`. The *default* argument specifies an object to return if the provided iterable is empty. If the iterable is empty and *default* is not provided, a `ValueError` is raised.
>
> If multiple items are minimal, the function returns the first one encountered.

It covers both calling forms, both optional arguments, the empty case with and without a default, and ties.

State what the reader would otherwise assume wrongly. Rust's `thread::sleep` does this in three sentences:

> The thread may sleep longer than the duration specified due to scheduling specifics or platform-dependent functionality. It will never sleep less.
>
> This function is blocking, and should not be used in `async` functions.

Point to the alternative, with the trade-off. Rust's `Vec::swap_remove`:

> This does not preserve ordering of the remaining elements, but is *O*(1). If you need to preserve the element order, use `remove` instead.

Mark platform-specific and current behaviour as such. Rust uses a "Platform-specific behavior" heading and the word "currently":

> Currently, specifying a zero duration on Unix platforms returns immediately without invoking the underlying `nanosleep` syscall, whereas on Windows platforms the underlying `Sleep` syscall is always invoked.

## Parameters, defaults and return values

For each parameter, a reader may need its type, its valid values, its unit, its default and what the default means. Say whichever of these the signature does not already say.

Describe a parameter by its role and not by its type alone. "`processId`: ID returned from spawnBackgroundProcess" is useful. "`processId`: the process ID" is not.

State what a default does. `key=None` in a signature says only that there is a default. Python's `sorted` says what it means:

> *key* specifies a function of one argument that is used to extract a comparison key from each element in *iterable* (for example, `key=str.lower`). The default value is `None` (compare the elements directly).

State how an omitted argument differs from a present one, when the behaviour changes and does not merely take a default value. Python's `str.split`:

> If *sep* is not specified or is `None`, a different splitting algorithm is applied: runs of consecutive whitespace are regarded as a single separator, and the result will contain no empty strings at the start or end if the string has leading or trailing whitespace.

State units and bounds. "A *timeout* may be specified in seconds" (Python, `subprocess.run`). "The valid range for the argument is from 0 through 1,114,111" (Python, `chr`). Say whether a range includes its ends, and whether an index or offset counts bytes, characters, lines or items.

State how arguments interact. Python's `subprocess.run`:

> The *stdout* and *stderr* arguments may not be supplied at the same time as *capture_output*.

Describe the return value by its content. "Returns a `BufferInfo`" repeats the signature. Say what the value holds, in what order, and what the empty or absent form means: "Return a list of the words in the string", "returns a tuple containing a count (from *start* which defaults to 0) and the values obtained from iterating over *iterable*".

Use one convention for "nothing" across a module, and state it once at the top: `None`, `null`, an empty string, an empty list, zero or an error. Where an entry departs from the convention, say so in that entry.

A parameter table suits an item with many independent parameters. Keep each cell to a phrase. A parameter with conditions or interactions gets a paragraph under the table. An entry whose parameters all explain themselves needs no table.

Before (a library page):

> | `read_full(r, n)` | Exactly `n` bytes, or `err.UnexpectedEof` |

After:

> `read_full(r, n)`
>
> Reads exactly `n` bytes from `r` and returns them. If the input ends first, fails with `err.UnexpectedEof`. [State whether the bytes already read are lost.]

## Errors, panics and preconditions

Give every failure its condition and its kind. "Returns an error on failure" tells the reader nothing they can handle.

Name the error and say when it occurs. Rust's `env::var`:

> **Errors**
>
> Returns `VarError::NotPresent` if:
> - The variable is not set.
> - The variable's name contains an equal sign or NUL (`'='` or `'\0'`).
>
> Returns `VarError::NotUnicode` if the variable's value is not valid Unicode. If this is not desired, consider using `var_os`.

When the list cannot be complete, say so. Rust's `fs::read`:

> This function will return an error if `path` does not already exist. Other errors may also be returned according to `OpenOptions::open`.

Separate the three kinds of failure, because the caller handles them differently.

| Kind | Meaning | Rust heading | Elsewhere |
| --- | --- | --- | --- |
| An error the caller is expected to handle | Bad input, a missing file, a refused connection | Errors | "Raises", `@throws`, a documented error return |
| A bug in the caller | An index out of bounds, a broken invariant | Panics | An unchecked exception, an assertion, an abort |
| A requirement the caller must uphold, unchecked | Breaking it is undefined behaviour or silent corruption | Safety | "Precondition", "The caller must ensure" |

Write a requirement as a list of conditions the reader can check. Rust's `Vec::set_len`:

> **Safety**
>
> - `new_len` must be less than or equal to `capacity()`.
> - The elements at `old_len..new_len` must be initialized.

Say what state a failure leaves behind, when the operation has effects: whether a partial write happened, whether a file was created, whether the object can still be used. Python's `subprocess.run` does this for a timeout:

> If the timeout expires, the child process will be killed and waited for. The `TimeoutExpired` exception will be re-raised after the child process has terminated.

Say when an operation cannot fail if a reader would expect it to: "so that this method never raises a `KeyError`" (Python, `dict.get`).

## Version notes and deprecation

History goes at the end of the entry, in notes with a fixed form. The body describes present behaviour only.

> Added in version 3.12.
>
> Changed in version 3.13: Added the *strict* option. (Python, `itertools.batched`)

A note about a change says what is different for the caller, in one sentence. It does not tell the story of the change.

A deprecation says what to use instead, and when the old form stops working if that is decided:

> Deprecated since version 3.14: Passing a complex number as the *real* or *imag* argument is now deprecated; it should only be passed as a single positional argument. (Python, `complex`)

Use the mechanism your toolchain provides, so that the note reaches the reader's editor and compiler: `#[deprecated(since = "…", note = "…")]` in Rust, `@deprecated` in JSDoc, TSDoc, Javadoc and KDoc, `[Obsolete("…")]` in C#, `warnings.deprecated` or a Sphinx `deprecated` directive in Python. Put the replacement in the note.

If the project has no released versions, leave version notes out. Do not write "recently added".

## Types, classes and modules

A type's documentation is read in two ways. Someone deciding whether to use the type reads the top. Someone using it looks up one method. Write the top for the first reader.

A type or class, in order:

1. A noun-phrase summary.
2. What it is for and when to choose it over its neighbours.
3. A short example of ordinary use: creating one, and the two or three operations most people need.
4. Concepts the methods depend on, each under a heading that names it. `Vec` has "Indexing", "Slicing", "Capacity and reallocation" and "Guarantees".
5. What is promised and what is not.

`Vec` states its guarantees and their limits in a section of their own:

> Due to its incredibly fundamental nature, `Vec` makes a lot of guarantees about its design. [...]
>
> `Vec` does not guarantee any particular growth strategy when reallocating when full, nor when `reserve` is called.

A module or package opens with what it provides and for whom, then routes the reader:

> If you've never used this module before or just aren't sure which class is right for your task, `Path` is most likely what you need. (Python, `pathlib`)

Follow the opening with a short example, then group the contents by what the reader wants to do. An alphabetical list is for the index. Python's `itertools` opens with two tables, "General iterators" and "Combinatoric iterators". Each row gives the function, its arguments, its results and a one-line example such as `chain('ABC', 'DEF') → A B C D E F`.

A field, property or constant says what the value represents, its unit, its valid range, and whether it can change.

An enum or a set of options lists every value with its meaning, and marks the default.

## Doc comments by language

The content rules above apply everywhere. The mechanics differ. Follow the project's existing majority where it has one, and its style guide where it has one.

| Language | Summary | Structure |
| --- | --- | --- |
| Python | Imperative, one line, ending in a period: "Return the median (middle value) of numeric data." (PEP 257) | A blank line, then the details. For parameters and errors, the project's format: reStructuredText fields (`:param:`, `:returns:`, `:raises:`), Google style (`Args:`, `Returns:`, `Raises:`) or NumPy style. |
| Rust | Third person: "Returns the number of elements in the vector". The first paragraph is the summary. | Markdown headings in this order: `# Examples`, `# Panics`, `# Errors`, `# Safety`. Code blocks are compiled and run as tests. |
| Go | A full sentence that begins with the declared name. | Plain paragraphs. No tags. |
| Java, Kotlin | Third person: "Returns the …". The first sentence is the summary. | `@param`, `@return`, `@throws`, `@see`, `@since`, `@deprecated`. |
| JavaScript, TypeScript | No fixed rule. Third person is most common. | JSDoc or TSDoc tags: `@param`, `@returns`, `@throws`, `@example`, `@deprecated`, and `@remarks` in TSDoc. |
| C# | Third person, in `<summary>`. | `<param>`, `<returns>`, `<exception cref="…">`, `<remarks>`, `<example>`. |
| C, C++ | Third person, in `@brief` where Doxygen is used. | `@param`, `@return`, `@throws`, `@pre`, `@post`, `@note`. |

In the Rust standard library, "Examples" appears as a section heading 3,754 times, "Safety" 605 times, "Panics" 454 times and "Errors" 162 times.

A Python docstring from the standard library, complete:

```python
def median(data):
    """Return the median (middle value) of numeric data.

    When the number of data points is odd, return the middle data point.
    When the number of data points is even, the median is interpolated by
    taking the average of the two middle values:

    >>> median([1, 3, 5])
    3
    >>> median([1, 3, 5, 7])
    4.0

    """
```

Rules that hold in every language:

- Do not repeat the type in words when the signature or a type annotation already states it. `@param {number} id The id (number)` says "number" twice and "id" three times.
- Do not write a tag with nothing in it. `@returns {void}` and `@param name The name` are noise. A parameter whose name says everything needs no tag, unless the project's linter demands one. If it does, write something true and useful: the unit, the valid values, where the value comes from.
- Document the contract and not the code. A doc comment says what the caller can rely on. A comment inside the body says why the code is written the way it is. Keep "we loop twice here because" out of the doc comment.
- Document every public item. An undocumented public function tells the reader that it is not meant to be used.
- Write examples that run. Where the toolchain can test them (Rust doc tests, Python `doctest`, Go example functions), let it.

## Command-line reference

Each command gets a page or section with the same parts in the same order. The Cargo book uses this order for every command:

| Part | Content | From `cargo build` |
| --- | --- | --- |
| Name | The command and a one-line purpose | "cargo-build --- Compile the current package" |
| Synopsis | Every form of the invocation | `cargo build` [*options*] |
| Description | What the command does, in a paragraph or two | "Compile local packages and all of their dependencies." |
| Options | Each option, grouped by purpose | "Package Selection", "Target Selection", "Feature Selection", "Compilation Options", "Output Options", "Display Options" |
| Environment | Variables the command reads | A link to the environment variable reference |
| Exit status | Each status and its meaning | "`0`: Cargo succeeded." "`101`: Cargo failed to complete." |
| Examples | Common invocations, each with a sentence | "Build with optimizations: `cargo build --release`" |
| See also | Related commands | `cargo(1)`, `cargo-rustc(1)` |

An option entry gives the option with its argument, what it does, its default, and any other way to set it:

> `--release`
>
> Build optimized artifacts with the `release` profile. See also the `--profile` option for choosing a specific profile by name.

> `-j` *N*, `--jobs` *N*
>
> Number of parallel jobs to run. May also be specified with the `build.jobs` config value. Defaults to the number of logical CPUs. If negative, it sets the maximum number of parallel jobs to the number of logical CPUs plus provided value. If a string `default` is provided, it sets the value back to defaults. Should not be 0.

Rules:

- Use the term the tool itself prints. If the tool's output says "error" and "warning", the reference says "error" and "warning".
- Show the argument's placeholder in the option's name (`--jobs N`, `--color WHEN`) and list the valid values with the default marked.
- Group options by purpose once there are more than about ten. Alphabetical order helps only a reader who already knows the name, and that reader will search.
- State precedence where an option, an environment variable and a configuration key set the same thing. Write it as an ordered list.
- Give the exit statuses. Scripts depend on them.
- Say where output goes: standard output or standard error, and which of the two is safe to parse.
- Give examples that show whole command lines, each introduced by what it does.
- Keep the tool's `--help` text and the reference in agreement. If one is generated from the other, say which.

Before (an exit status table):

> | 0 | Nothing is wrong |
> | 1 | The program has mistakes, a test failed, a file is not formatted, or `--deny-warnings` met a warning |
> | 2 | The command could not do its work: a mistake in the command line or in `moon.toml`, or a file that cannot be read |

After:

> | 0 | The command succeeded. |
> | 1 | The command ran and found a problem: a compile error, a failed test, an unformatted file, or a warning when `--deny-warnings` is set. |
> | 2 | The command could not run: the command line or `moon.toml` is invalid, or a file could not be read. |

The content was already right. The rewrite names the things the tool itself names (compile error, warning) and states the difference between statuses 1 and 2 as "ran and found a problem" against "could not run".

## Configuration reference

Each key gets an entry with a fixed header and a description. The Cargo configuration reference uses this form for every key:

> #### `build.jobs`
>
> * Type: integer or string
> * Default: number of logical CPUs
> * Environment: `CARGO_BUILD_JOBS`
>
> Sets the maximum number of compiler processes to run in parallel. If negative, it sets the maximum number of compiler processes to the number of logical CPUs plus provided value. Should not be 0. If a string `default` is provided, it sets the value back to defaults.
>
> Can be overridden with the `--jobs` CLI option.

The header answers the three lookups that bring most readers to the page: what type, what default, and what else sets it. The description then gives the effect, the special values and the override.

For a key with a fixed set of values, list each value with its meaning. Cargo's `opt-level`:

> The valid options are:
>
> * `0`: no optimizations
> * `1`: basic optimizations
> * `2`: some optimizations
> * `3`: all optimizations
> * `"s"`: optimize for binary size
> * `"z"`: optimize for binary size, but also turn off loop vectorization.

Advice follows the facts and is marked as advice: "It is recommended to experiment with different levels to find the right balance for your project."

Rules:

- Give the full path of the key as the heading (`build.jobs`, `languages.<lang>.auto_indent`), so that a search finds it.
- Show a minimal snippet of the key in its file, in the file's own syntax.
- Before the keys, explain the file once: where it lives, which files are read, the order in which they override one another, and what happens with an unknown key or an invalid value.
- State the default as a value, not as "on" or "the usual".
- Say when a change takes effect: at once, on reload, or on restart.
- Say which setting wins when two keys can disagree.

## Environment variables

List the variables the software reads apart from the ones it sets. For each, give the name, what it controls, its valid values, and what happens when it is unset. Cargo:

> `CARGO_HOME` --- Cargo maintains a local cache of the registry index and of git checkouts of crates. By default these are stored under `$HOME/.cargo` (`%USERPROFILE%\.cargo` on Windows), but this variable overrides the location of this directory.

For a variable that mirrors a configuration key or an option, name the key and say which wins.

## Error and diagnostic codes

A reader arrives at an error's page with the message in front of them and code that does not work. Each entry answers "what does this mean?" and "what do I change?" in that order. The Rust error index uses one form throughout. Its entry for E0382:

> A variable was used after its contents have been moved elsewhere.
>
> Erroneous code example:
>
> ```rust
> struct MyStruct { s: u32 }
>
> fn main() {
>     let mut x = MyStruct{ s: 5u32 };
>     let y = x;
>     x.s = 6;
>     println!("{}", x.s);
> }
> ```
>
> Since `MyStruct` is a type that is not marked `Copy`, the data gets moved out of `x` when we set `y`.

The entry then gives each way to fix the code, with a corrected example for each.

The parts, in order:

1. One sentence that says what was wrong, in plain terms.
2. The smallest code that produces the error.
3. Why that code is wrong.
4. Each fix, with corrected code, starting with the most common.
5. A link to the explanation of the underlying rule.

Head each entry with the code and the exact text of the message, so that a search for either finds it.

The message itself is documentation too. A message should say what was wrong, where, and what was expected, in the reader's terms: "expected `int`, found `string`" and not "type mismatch".

## Generated reference

Reference pages built from doc comments or a schema are only as good as their source. When a generated page is poor, fix the comments in the code and regenerate. Do not edit the output.

Generation does not supply these, so write them by hand:

- An introduction to each module or page: what it is for and where to start.
- Grouping by purpose.
- Conventions that hold across the whole API, stated once: units, indexing, how absence is represented, how errors are reported, which calls block.
- Examples that combine several calls.

A generator copies whatever is in the comment. A summary of "Get buffer info by ID" in the source becomes the entry in the published reference, so the faults in section C of `SKILL.md` have to be fixed in the code.

## Checklist for an entry

- The summary says something that the name and signature do not.
- The summary uses the language's conventional mood.
- The result for empty, missing and out-of-range input is stated.
- Every failure has a named kind and a condition.
- Every default is stated, with what it means.
- Units are given, and ranges say whether they include their ends.
- Requirements use "must", and say what happens when one is broken.
- Behaviour that may change is marked "currently".
- There is an example, it runs, and it shows its result.
- The alternative is named where a reader might want it.
- Nothing describes the past, except a version note at the end.
