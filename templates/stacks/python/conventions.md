# Python conventions — source for the target `AGENTS.md`

Bootstrap distills this into the target repo's `AGENTS.md` Conventions
section (keep it to ~6 bullets there — prose compliance is low, so anything
that *must* hold belongs in the toolchain config or a hook, not here).

## Layout & packaging

- Flat layout: `<module>/` at the repo root, `tests/` beside it. No build
  backend — the project is an app, not a library. Imports resolve via cwd
  (`python -m`) and pytest's `pythonpath = ["."]`.
- One module per concern, small files.
- The exemplar to imitate is `tests/test_health.py`. The skeleton server
  (`<module>/health.py`) is Day-1 scaffolding, not a design to copy — the
  first slice that needs a real HTTP surface replaces it.

## Typing

- pyright **strict** from the first commit; a new file that needs
  `# type: ignore` to pass is a design smell to raise at the plan gate.
- Type the boundaries (function signatures, dataclasses/TypedDicts for
  payloads); let inference handle locals.

## Tests

- Hermetic: temp resources, OS-assigned ports (`("127.0.0.1", 0)`), no real
  network, no shared state between tests. A test that needs the outside
  world is an integration concern — flag it at gate 3.
- Prefer one real end-to-end test through the actual surface over many
  mock-heavy unit tests; mock only what you don't own.
- Tests are the executable spec: written with or before the code, reviewed
  as the gate-3 artifact, never weakened to make a change pass.

## Style & dependencies

- ruff owns formatting and linting (`I`, `B`, `UP` to start). Run
  `uv run ruff format .`; never hand-format. Grow the rule set from review
  findings, not taste.
- Dependencies via `uv add` only; `uv.lock` is authoritative and never
  hand-edited. Before adding a dependency, verify it exists and is
  maintained. Runtime dependencies start at zero — every addition is a
  gate-2 (plan) decision.

## Hooks

- `.claude/hooks/*.py` are executed by the **system** `python3`, not the
  project venv: standard library only, and no syntax newer than 3.9 outside
  annotations. A `PreToolUse` hook that crashes fails *open* — the guard
  disappears and nothing reports it — so each hook is exercised as a
  subprocess by a test, not only imported.

## Evolution rule

A convention that gets violated twice becomes a ruff rule, CI step, or hook.
This file is the staging area, not the enforcement mechanism.
