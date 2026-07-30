#!/usr/bin/env python3
"""PreToolUse guard: deny `git push` to main — changes reach main via PR.

The decision is made from the command's own refspec whenever it has one, so
pushing an explicit feature branch is allowed even from a `main` checkout, and
even when the command targets a different repository. Only a bare `git push`
(no refspec) falls back to reading the current branch — and it reads it in the
directory the command actually runs in, honoring a leading `cd`.

Ambiguity resolves toward denying. `--all` and `--mirror` push every branch, so
they are refused outright.

Runs under the *system* `python3` (see .claude/settings.json), which on macOS is
3.9 — so: standard library only, and no syntax newer than 3.9 outside
annotations. A hook that crashes fails open, taking the guard with it, which is
why tests/test_guard_main_push.py executes this file as a subprocess.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import sys

PUSH_EVERYTHING = {"--all", "--mirror"}
# git's own options that swallow the next token, so the subcommand isn't it.
GIT_OPTIONS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--exec-path"}
HEREDOC = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?")


def strip_heredocs(command: str) -> str:
    """Drop heredoc bodies — they are data (commit messages, JSON), never commands.

    Without this, committing with a message that merely mentions `git push` reads
    as a push. The operator itself stays visible, so a real push before a heredoc
    is still seen.
    """
    kept: list[str] = []
    rest = command
    while True:
        opener = HEREDOC.search(rest)
        if opener is None:
            kept.append(rest)
            return " ".join(kept)
        kept.append(rest[: opener.start()])
        body = rest[opener.end() :]
        terminator = re.search(rf"(?m)^\s*{re.escape(opener.group(1))}\s*$", body)
        rest = body[terminator.end() :] if terminator else ""


def tokenize(command: str) -> list[str] | None:
    try:
        return shlex.split(strip_heredocs(command))
    except ValueError:  # unbalanced quotes — not parseable, stay strict below
        return None


def push_arguments(command: str) -> list[str] | None:
    """Tokens after `git … push`, or None when this command is not a push.

    `push` must sit where git's subcommand goes. The word appearing anywhere
    else — a branch called `push-fix`, a commit message about pushing — is
    prose, not an action.
    """
    tokens = tokenize(command)
    if tokens is None:
        return [] if re.search(r"\bgit\b\s+(?:-\S+\s+)*push\b", command) else None
    for index, token in enumerate(tokens):
        if token != "git":
            continue
        position = index + 1
        while position < len(tokens) and tokens[position].startswith("-"):
            position += 2 if tokens[position] in GIT_OPTIONS_WITH_VALUE else 1
        if position < len(tokens) and tokens[position] == "push":
            return tokens[position + 1 :]
    return None


def effective_cwd(command: str, fallback: str) -> str:
    """A leading `cd <dir> &&` means the push happens somewhere else."""
    tokens = tokenize(command)
    if tokens and len(tokens) >= 2 and tokens[0] == "cd":
        return os.path.expanduser(tokens[1])
    return fallback


def current_branch(cwd: str) -> str:
    try:
        out = subprocess.run(
            ["git", "symbolic-ref", "--short", "HEAD"],
            cwd=cwd or None,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,  # a detached HEAD exits non-zero; not an error here
        )
        return out.stdout.strip()
    except OSError:
        return ""


def targets_main(refspec: str, cwd: str) -> bool:
    destination = refspec.split(":")[-1]  # src:dst — only the destination lands
    destination = destination.rsplit("/", 1)[-1]  # refs/heads/main -> main
    if destination in {"", "HEAD"}:
        return current_branch(cwd) == "main"
    return destination == "main"


def pushes_to_main(command: str, cwd: str) -> bool:
    arguments = push_arguments(command)
    if arguments is None:
        return False
    cwd = effective_cwd(command, cwd)
    if any(argument in PUSH_EVERYTHING for argument in arguments):
        return True
    positional = [argument for argument in arguments if not argument.startswith("-")]
    refspecs = positional[1:]  # the first positional is the remote
    if refspecs:
        return any(targets_main(refspec, cwd) for refspec in refspecs)
    return current_branch(cwd) == "main"  # bare `git push` sends the current branch


def main() -> None:
    data = json.load(sys.stdin)
    command = data.get("tool_input", {}).get("command", "")
    if command and pushes_to_main(command, data.get("cwd", "")):
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "deny",
                        "permissionDecisionReason": (
                            "Direct push to main is not allowed — open a PR from a "
                            "branch (AGENTS.md standing rules)."
                        ),
                    }
                }
            )
        )
    sys.exit(0)


if __name__ == "__main__":
    main()
