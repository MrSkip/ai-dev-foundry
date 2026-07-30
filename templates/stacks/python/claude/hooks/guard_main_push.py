#!/usr/bin/env python3
"""PreToolUse guard: deny `git push` to main — changes reach main via PR."""

import json
import re
import subprocess
import sys


def current_branch(cwd: str) -> str:
    try:
        out = subprocess.run(
            ["git", "symbolic-ref", "--short", "HEAD"],
            cwd=cwd or None,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,  # detached HEAD is a non-zero exit, not an error here
        )
        return out.stdout.strip()
    except OSError:
        return ""


def pushes_to_main(command: str, cwd: str) -> bool:
    if not re.search(r"\bgit\b(?:[^\n;|&]*\s)?push\b", command):
        return False
    if re.search(r"\bmain\b", command):
        return True
    # Bare `git push` with no refspec pushes the current branch.
    return current_branch(cwd) == "main"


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
