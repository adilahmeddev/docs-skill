#!/usr/bin/env python3
"""Make an agent load the code-docs skill before it edits a Markdown file.

Claude Code and Codex run this script as a hook, and pass the event to it as
JSON on standard input. Name the agent as the only argument:

    python scripts/markdown-hook.py claude
    python scripts/markdown-hook.py codex

The script answers three events.

Before a file is written or patched, it refuses the edit if the file is
Markdown and the skill has not been loaded in this session. The refusal tells
the agent to load the skill and to make the edit again. It refuses once for
each session, so an agent that cannot load the skill is not stopped twice.

After the Skill tool loads code-docs in Claude Code, it records that the skill
is loaded, so the next Markdown edit is not refused.

After a session is compacted, it forgets that the skill was loaded, because
compaction can drop the skill's text.

A file under ~/.claude or ~/.codex is never refused. The agents keep their own
notes there.

The script prints nothing unless it refuses an edit. If it cannot read the
event or cannot write its record, it exits with status 0 and the edit goes
ahead.
"""

from __future__ import annotations

import json
import os
import re
import sys

MARKDOWN = (".md", ".mdx", ".markdown")
SKILL = "code-docs"
SKILL_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "SKILL.md")
PATCHED_FILE = re.compile(r"(?m)^\*\*\* (?:Add File|Update File|Move to): (.+?)\s*$")
KEEP_DAYS = 14


def state_folder():
    import tempfile

    return os.path.join(tempfile.gettempdir(), "code-docs-hook")


def session_name(agent, event):
    """The name of the record for this session, or for this subagent within it."""
    parts = [agent, str(event.get("session_id") or "unknown")]
    if event.get("agent_id"):
        parts.append(str(event["agent_id"]))
    return re.sub(r"[^A-Za-z0-9._-]", "_", "-".join(parts))


def is_loaded(name):
    return os.path.exists(os.path.join(state_folder(), name))


def record_loaded(name):
    folder = state_folder()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), "w", encoding="utf-8"):
        pass
    forget_old(folder)


def forget_old(folder):
    import time

    limit = time.time() - KEEP_DAYS * 86400
    for entry in os.scandir(folder):
        if entry.is_file() and entry.stat().st_mtime < limit:
            os.remove(entry.path)


def forget_session(agent, event):
    """Remove the records of a session and of its subagents."""
    folder = state_folder()
    if not os.path.isdir(folder):
        return
    session = session_name(agent, {"session_id": event.get("session_id")})
    for entry in os.scandir(folder):
        if entry.name == session or entry.name.startswith(session + "-"):
            os.remove(entry.path)


def edited_paths(event):
    """The files that this tool call writes, as absolute paths."""
    tool_input = event.get("tool_input") or {}
    if event.get("tool_name") == "apply_patch":
        patch = tool_input.get("command") or ""
        if isinstance(patch, list):
            patch = "\n".join(str(part) for part in patch)
        paths = PATCHED_FILE.findall(patch)
    else:
        paths = [tool_input.get("file_path") or ""]
    base = event.get("cwd") or os.getcwd()
    return [os.path.abspath(os.path.join(base, path)) for path in paths if path]


def is_agent_file(path):
    """Whether the path is inside an agent's own folder, ~/.claude or ~/.codex."""
    path = os.path.normcase(path)
    home = os.path.expanduser("~")
    for folder in (".claude", ".codex"):
        root = os.path.normcase(os.path.join(home, folder)) + os.sep
        if path.startswith(root):
            return True
    return False


def refusal(agent):
    if agent == "codex":
        reason = (
            f"Before you create or edit a Markdown file, read the {SKILL} skill at "
            f"{SKILL_FILE} and follow it. Then apply this patch again. If you have "
            "already read it in this conversation, apply the patch again."
        )
    else:
        reason = (
            f"Load the {SKILL} skill before you edit a Markdown file. Invoke it with "
            f'the Skill tool (skill: "{SKILL}"), follow it, and then make this edit '
            f"again. If the Skill tool is not available, read {SKILL_FILE} instead. "
            "If the skill is already loaded in this conversation, make the edit again."
        )
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }


def main():
    agent = sys.argv[1] if len(sys.argv) > 1 else "claude"
    try:
        event = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
    except ValueError:
        return
    if not isinstance(event, dict):
        return
    kind = event.get("hook_event_name")

    if kind == "PostCompact":
        forget_session(agent, event)
        return

    if kind == "PostToolUse":
        loaded = str((event.get("tool_input") or {}).get("skill") or "")
        if event.get("tool_name") == "Skill" and loaded.split(":")[-1] == SKILL:
            record_loaded(session_name(agent, event))
        return

    if kind != "PreToolUse":
        return
    markdown = [
        path
        for path in edited_paths(event)
        if path.lower().endswith(MARKDOWN) and not is_agent_file(path)
    ]
    name = session_name(agent, event)
    if not markdown or is_loaded(name):
        return
    record_loaded(name)
    print(json.dumps(refusal(agent)))


if __name__ == "__main__":
    try:
        main()
    except OSError:
        pass
