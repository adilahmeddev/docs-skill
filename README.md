# Code docs

Code docs is an agent skill for writing, reviewing and rewriting documentation for code. It holds the agent to the standard of the Python and Rust standard library documentation and the Cargo book: say what the thing does, state its edge cases and failures, and show an example with its real output.

A reference entry before and after the skill is applied:

```markdown
### `getBufferPath`

Get file path for a buffer
Returns an empty string for unsaved buffers, virtual buffers, or an unknown buffer ID. Use the path to determine file type, construct related paths, or display to the user.
```

```markdown
### `getBufferPath`

Returns the path of a buffer's file, or an empty string if the buffer has no file or the ID is unknown. Unsaved and virtual buffers have no file.
```

The summary now says what comes back and what the boundary case returns, which the function's name did not.

## Installation

The skill is the folder `skills/code-docs` in this repository. It holds Markdown files and optional Python scripts, and it has no build step. How you install it depends on your agent.

### Installing in Claude Code or Codex

Clone this repository, and copy `skills/code-docs` into your agent's skills directory. For Claude Code, that directory is `~/.claude/skills/` for every project, or `.claude/skills/` inside one project:

```console
$ mkdir -p ~/.claude/skills
$ cp -r skills/code-docs ~/.claude/skills/
```

For Codex, the directory is `~/.codex/skills/`:

```console
$ mkdir -p ~/.codex/skills
$ cp -r skills/code-docs ~/.codex/skills/
```

A session that starts after the copy lists the skill. In Claude Code, the skill answers to `/code-docs`, and the agent also loads it when a request matches its description. To have the agent load it before every Markdown edit, see [Loading the skill before every Markdown edit](#loading-the-skill-before-every-markdown-edit).

### Installing in Devin

This repository is a Devin *plugin*: a bundle of skills that Devin installs from a Git repository. The plugin's manifest is `.devin-plugin/plugin.json`, and the plugin holds this one skill.

With the Devin CLI, install the plugin by naming the repository:

```console
$ devin plugins install adilahmeddev/docs-skill
```

The command asks you to trust the plugin before it installs it. It adds the plugin to your personal plugins. To install it on one machine only, pass `--local`.

In the Devin web app, open **Customize**, choose **Plugins**, then **Add plugin** and **From repository**, and enter `adilahmeddev/docs-skill`.

To check the installation, list your plugins:

```console
$ devin plugins list
Installed plugins

  • code-docs v1.0.0
```

In Devin, the skill answers to `/code-docs:code-docs`. The plugin registers no hooks. The hook described below works in Claude Code and Codex only.

## Usage

Name the task and the files:

```text
/code-docs Write reference documentation for src/parser.rs.
```

```text
/code-docs Review docs/ and report what a reader could not do from the text alone.
```

```text
/code-docs Rewrite docs/getting-started.md as a tutorial.
```

The skill has four modes, and each returns something different.

| Request | The agent returns |
| --- | --- |
| Write new docs | The files, a list of claims it could not verify, and any behaviour that looked like a bug |
| Review | Findings, most costly first, each with a location, a fault number and a proposed rewrite. No edits. |
| Rewrite | The edited prose, and a list of claims it corrected |
| Doc comments | Comments in the language's own convention for mood and sections |

For new docs and rewrites, the agent reads the code and runs the examples. It marks a claim it could not check as `[unverified: reason]` and does not guess.

## Loading the skill before every Markdown edit

An agent decides for itself when a request calls for the skill. To make it load the skill whenever it edits Markdown, register the installed skill's `scripts/markdown-hook.py` as a hook. A *hook* is a command that Claude Code or Codex runs at a set point, such as before a tool call.

The hook refuses the agent's first edit of a Markdown file in each session. The refusal tells the agent to load the skill and to make the edit again:

```text
Load the code-docs skill before you edit a Markdown file. Invoke it with the Skill tool (skill: "code-docs"), follow it, and then make this edit again. If the Skill tool is not available, read /home/ada/.claude/skills/code-docs/SKILL.md instead. If the skill is already loaded in this conversation, make the edit again.
```

The script needs Python 3 and no other packages.

### Registering the hook in Claude Code

Add a `hooks` key to `~/.claude/settings.json`, or merge these three entries into the `hooks` key that is there. Replace `/home/ada` with your home directory:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": ["-I", "/home/ada/.claude/skills/code-docs/scripts/markdown-hook.py", "claude"],
            "timeout": 10
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Skill",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": ["-I", "/home/ada/.claude/skills/code-docs/scripts/markdown-hook.py", "claude"],
            "timeout": 10
          }
        ]
      }
    ],
    "PostCompact": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": ["-I", "/home/ada/.claude/skills/code-docs/scripts/markdown-hook.py", "claude"],
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

The path must be written in full. Claude Code starts the command without a shell, so `~` is not expanded. On Windows, write the path with forward slashes, for example `C:/Users/ada/.claude/skills/code-docs/scripts/markdown-hook.py`. If Python 3 is installed as `python3` on your machine, write `python3` as the command.

Each entry runs the same command at a different point:

- `PreToolUse` runs it before the Write and Edit tools. This is where an edit is refused.
- `PostToolUse` runs it after the Skill tool. When the tool has loaded `code-docs`, the hook records that. An agent that loads the skill before its first Markdown edit is therefore not refused.
- `PostCompact` runs it after Claude Code compacts the session. The hook then forgets that the skill was loaded, because the compacted conversation may no longer hold the skill's text. The next Markdown edit is refused again.

`-I` starts Python in isolated mode, which ignores `PYTHONPATH` and the other `PYTHON*` environment variables. `timeout` is in seconds, and the script finishes in a fraction of a second.

To check the hook, start a new session and ask the agent to create a Markdown file. Its first attempt is refused with the message above.

### Registering the hook in Codex

Create `~/.codex/hooks.json` with these two entries, or merge them into the file that is there. Replace `/home/ada` with your home directory:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "apply_patch",
        "hooks": [
          {
            "type": "command",
            "command": "python -I /home/ada/.codex/skills/code-docs/scripts/markdown-hook.py codex",
            "timeout": 10
          }
        ]
      }
    ],
    "PostCompact": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python -I /home/ada/.codex/skills/code-docs/scripts/markdown-hook.py codex",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

Codex edits files with its `apply_patch` tool, so the first entry names that tool. The hook refuses a patch that adds or changes a Markdown file. It does not refuse a patch that only deletes one.

Codex does not run a new or changed hook until you trust it. Start Codex, enter `/hooks`, and trust both entries.

In Codex, the hook cannot tell that the agent has read the skill. It refuses the first Markdown patch of every session, and the refusal tells an agent that has already read the skill to apply the patch again.

The Claude Code registration was tested on Windows. The Codex registration follows the Codex hooks documentation, and the script was tested with sample Codex events, not in a Codex session.

### What the hook checks and what it misses

The hook treats a file as Markdown when its name ends in `.md`, `.mdx` or `.markdown`, in upper or lower case. It never refuses an edit to a file under `~/.claude` or `~/.codex`, because the agents keep their own memory and skills there.

The hook refuses one edit in each session, and one more after each compaction. After a refusal, it lets every Markdown edit through, whether or not the agent loaded the skill. An agent that cannot load the skill is therefore delayed once and not stopped. In Claude Code, each subagent is refused once as well.

The hook runs only for the tools named in its registration. It does not see a Markdown file that the agent writes with a shell command, such as `echo "# Notes" > notes.md`.

If the script cannot read the event or cannot write its record, it exits with status 0 and the edit goes ahead.

The hook keeps one empty file for each session in a folder named `code-docs-hook` in the system's temporary directory. When it writes a record, it deletes the records that are more than 14 days old. To make the hook refuse the next Markdown edit in every session, delete the folder.

To turn the hook off, delete its entries from `~/.claude/settings.json` or `~/.codex/hooks.json`.

## The 31 faults

`SKILL.md` describes two ways documentation fails. A feature inventory is written from the changelog. A compressed specification is written from the spec. The faults are grouped by what they cost the reader, most costly first. The first four groups are fixed before any sentence is polished.

### A. The page is wrong or cannot be followed

| # | Fault | The test |
| --- | --- | --- |
| 1 | A claim the code contradicts | Does every claim match the code or a real run? |
| 2 | A task the reader cannot finish | Can you follow the page from a clean state to the end? |

### B. The page serves the author

| # | Fault | The test |
| --- | --- | --- |
| 3 | An inventory where an entry point should be | Does each link say who should follow it? |
| 4 | Two page types, or two readers, on one page | Can you say who the page is for in one sentence? |
| 5 | No reader, prerequisite or outcome | Does the opening say what the page covers and assumes? |
| 6 | No default is recommended | Is the option most readers want named first? |
| 7 | Everything at one level | Does the common case come before the exception? |

### C. Reference that withholds the contract

| # | Fault | The test |
| --- | --- | --- |
| 8 | A summary that restates the name | Does the summary say what the name does not? |
| 9 | The edges are missing | Are empty, missing and invalid input covered? |
| 10 | Behaviour with no grade | Can the reader tell a requirement from advice? |
| 11 | Rules packed into a table cell | Is each cell a phrase? |

### D. Examples that do not teach

| # | Fault | The test |
| --- | --- | --- |
| 12 | An example without its result | Is the real output shown? |
| 13 | One example that tests many rules | Does each example make one point? |
| 14 | An example with no lead-in | Does a sentence say what to look for? |
| 15 | Only the successful path | Is the likely mistake shown with its message? |
| 16 | Fragments and empty names | Can the example be pasted and run? |

### E. Spec prose

| # | Fault | The test |
| --- | --- | --- |
| 17 | Rule soup | Is there one rule to a sentence? |
| 18 | A roundabout phrase for a standard term | Is the thing called what the tool calls it? |
| 19 | Dropped nouns | Does each sentence read once? |
| 20 | No reader, reason or instance | Is there a "you", a "because" and a "for example"? |
| 21 | Defined by another tool | Is the behaviour described in full first? |

### F. Changelog prose

| # | Fault | The test |
| --- | --- | --- |
| 22 | Bold-label bullets | Would prose, a table or headed sections say more? |
| 23 | Selling and reassurance | Does the sentence describe, or rate? |
| 24 | Implementation narration and design defence | Does the reader need this to use the feature? |
| 25 | Dash chains | Is the relation between the clauses stated? |
| 26 | A command dump before the explanation | Does the page say what the feature is for first? |

### G. Leftovers

| # | Fault | The test |
| --- | --- | --- |
| 27 | History in the body | Is the past confined to version notes? |
| 28 | Status reports and internal notes | Can the reader act on it? |

### H. Formatting

| # | Fault | The test |
| --- | --- | --- |
| 29 | Headings that name a container | Does the heading name its content? |
| 30 | Admonitions as decoration | Does the box name a harm or a surprise? |
| 31 | One kind of thing in several typefaces | Is each kind of thing set one way? |

Each fault in `SKILL.md` has a list of what to watch for, the cost to the reader, a model quoted from the Python, Rust or Cargo documentation where one applies, and a real passage before and after.

## What is in the folder

Every file of the skill is in `skills/code-docs`. The paths in this table are relative to that folder.

| File | Contents |
| --- | --- |
| `SKILL.md` | The diagnosis, the working method, how to state behaviour, the 31 faults, and what not to over-correct. The agent reads this first. |
| `references/page-types.md` | The parts of each page type in order: landing page, README, tutorial, how-to guide, explanation, glossary, FAQ, troubleshooting, release notes. |
| `references/api-reference.md` | The form of a reference entry, doc comments by language, a command, a configuration key, an environment variable and an error code. |
| `references/examples.md` | Rules for code examples, their results, and console transcripts. |
| `references/wording.md` | Sentence-level conventions, with the measurements behind them. |
| `references/evidence.md` | What was read, how it was measured, the full table, and what the counts do not show. |
| `scripts/prose-metrics.py` | Measures a docs tree against the rates in the model docs. |
| `scripts/entry-shapes.py` | Counts how reference entries open and which sections they carry. |
| `scripts/validate-package.py` | Checks this package: numbering, links and versions. |
| `scripts/markdown-hook.py` | A hook for Claude Code and Codex. Refuses an agent's first Markdown edit in a conversation until the agent has loaded the skill. |

The agent loads a reference file only when the task needs it.

The repository root holds two more files: this `README.md`, and `.devin-plugin/plugin.json`, the manifest that makes the repository a Devin plugin.

## Measuring a docs tree

`scripts/prose-metrics.py` needs Python 3 and no other packages. It was tested with Python 3.13. Give it one or more files or directories. This run, from the repository root, measures the skill's own reference files:

```console
$ python skills/code-docs/scripts/prose-metrics.py --files 3 skills/code-docs/references
skills/code-docs/references: 5 files, 14599 words of prose, 961 sentences

measure                                per 1,000  model docs    flag
you, your                                   5.41  2.80-11.58
we, our, let's                              1.51  0.52-2.49
bold spans                                  0.82  0.57-1.92
semicolons                                  1.16  0.32-4.36
parentheses                                13.84  13.08-39.20
for example, e.g., for instance             1.16  1.57-2.89     below
...
```

Your figures will differ. Each row is a rate per 1,000 words of prose, with code removed. The "model docs" column is the range across the five model sets. A flag marks a rate outside that range on the side that matters: here the reference files say "for example" less often than the model docs do. `--files 3` lists, for each measure flagged as above its range, the three files where the rate is highest.

A flag is a place to look. Most faults in the skill cannot be counted, and several counts mislead on their own. `references/evidence.md` says which.

For Rust doc comments, add `--rustdoc` and pass source directories. `scripts/entry-shapes.py rustdoc src/` reports how function summaries open, and how many items have "Examples", "Panics", "Errors" and "Safety" sections.

## Where the rules come from

The models are the Python 3.15 documentation, the Rust 1.100 standard library documentation and the Cargo book. The counterexamples are the documentation of two projects, quoted in the "Before" passages. The rules about wording are backed by counts across all seven sets, and the rules about content by quoted passages. `references/evidence.md` has the sources, the method and the numbers.

## Changing the skill

- Number the faults from 1 without gaps. When you add, remove or renumber one, update the tables above and every reference to a fault number.
- Quote models and counterexamples exactly, and name the source. Do not write an "after" that states a fact the "before" did not contain, unless you checked the fact and the "After" label says how. Use a bracketed note for a fact to be checked.
- Keep the same version in three places: `SKILL.md` under `metadata.version`, `.devin-plugin/plugin.json` under `version`, and the first entry of the version history below.
- Hold the skill to its own rules. From `skills/code-docs`, run `python scripts/prose-metrics.py SKILL.md references` after a change. Semicolons are flagged in `SKILL.md` because each "Watch for" line is a list separated by semicolons, and because the counterexamples are quoted.
- Run `python skills/code-docs/scripts/validate-package.py` before publishing.
- If you measure a newer version of the model docs, update the ranges in `scripts/prose-metrics.py`, the table in `references/evidence.md`, and the figures quoted in `SKILL.md` and `references/wording.md` together.

## Version history

- 1.0.0: First version. 31 faults in eight groups, five reference files, two measurement scripts, and a hook that makes an agent load the skill before it edits Markdown.
