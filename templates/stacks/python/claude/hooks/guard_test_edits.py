#!/usr/bin/env python3
"""PreToolUse guard: edits to test files must be confirmed by the human.

Separation of duties (docs/checkpoint-policy.md): the implementation agent
must not silently change the executable spec.
"""

import json
import os
import sys


def is_test_file(path: str) -> bool:
    name = os.path.basename(path)
    parts = path.replace("\\", "/").split("/")
    return "tests" in parts or name.startswith("test_") or name.endswith("_test.py")


def main() -> None:
    data = json.load(sys.stdin)
    path = data.get("tool_input", {}).get("file_path", "")
    if path and is_test_file(path):
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "ask",
                        "permissionDecisionReason": (
                            "Edit to a test file — tests are the executable spec "
                            "(checkpoint policy, gate 3). Confirm this change."
                        ),
                    }
                }
            )
        )
    sys.exit(0)


if __name__ == "__main__":
    main()
