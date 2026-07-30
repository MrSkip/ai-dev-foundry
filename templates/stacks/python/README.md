# Python stack pack — v0

The Day-1 toolchain for a Python foundry project, as deterministic files
instead of session-time improvisation. **Extracted from the `family-wisdom-v2`
bootstrap (2026-07-11)** — nothing in here is speculative; every file shipped
and ran green in a real project first. That is the standing rule for evolving
this pack: extract from what worked, don't design ahead of the pain.

`foundry-bootstrap` consumes this pack when the chosen stack is Python. See
the "Stack packs" section of
[`../../../docs/05-greenfield-playbook.md`](../../../docs/05-greenfield-playbook.md)
for the reasoning (the enforcement ladder).

## Contents → where they land in the target repo

| Pack file | Target | Notes |
|---|---|---|
| `pyproject.toml` | `pyproject.toml` | Fill slots; rationale comments stay |
| `gitignore` | `.gitignore` | Rename (dot) |
| `ci.yml` | `.github/workflows/ci.yml` | Job names are the required checks |
| `Dockerfile` | `Dockerfile` | uv image, two-layer cache |
| `railway.toml` | `railway.toml` | **Optional** — only when deploying to Railway |
| `claude/settings.json` | `.claude/settings.json` | Hook registration |
| `claude/hooks/*.py` | `.claude/hooks/` | Test-edit confirm; deny push to main. Run by the **system** `python3` — stdlib only, no syntax past 3.9 |
| `skeleton/tests/test_guard_main_push.py` | `tests/test_guard_main_push.py` | The push guard's decision matrix; keep it — a guard nobody tests is a guard that fails open |
| `skeleton/app/` | `<module>/` | **Rename** dir + module references; the server is scaffolding (see below) |
| `skeleton/tests/test_health.py` | `tests/test_health.py` | Rename `app` imports. **The exemplar** — the file the target `AGENTS.md` should name |
| `conventions.md` | — | Source for the target `AGENTS.md` Conventions section; do not copy wholesale |

## Slots to fill (bootstrap must leave none behind)

- `<project-name>` and `<one-line description>` in `pyproject.toml`.
- `<project-name>` in the health payload — `skeleton/app/health.py` and the
  matching assertion in `skeleton/tests/test_health.py`. It is a visible slot
  on purpose: a plausible-looking default here ships wrong and nothing fails.
- The module name: the skeleton ships as `app/`. Rename the directory, then
  the `app` token in the skeleton's `.py` files, `pyproject.toml` (`pyright`
  include, `bandit` targets), `ci.yml` (bandit target), and the `COPY` and
  `CMD` lines of the `Dockerfile`.
  - **Do not** rewrite `WORKDIR /app` or `/app/.venv` in the `Dockerfile` —
    those are container paths, not the module. A blind find-and-replace over
    `app` breaks the image.

`scripts/pack-smoke.sh` in the foundry repo performs exactly this
materialization and then runs the six checks below, so it is the executable
version of the two lists above — update it when they change.

## The skeleton is scaffolding, not an exemplar

`skeleton/app/health.py` exists to prove the pipe (boot → serve → deploy) on
Day 1. It is a single-threaded stdlib `http.server`; the first feature slice
that needs a real HTTP surface should replace it, not extend it. Point the
target `AGENTS.md` at `tests/test_health.py` instead — code the project keeps
— so agents imitate the test shape rather than a throwaway server design.

## The check commands (the target `AGENTS.md` must document exactly these)

```bash
uv run ruff format --check .
uv run ruff check .
uv run pyright
uv run pytest
uv run bandit -c pyproject.toml -r <module>
uv run pip-audit
```

## Evolving the pack

When gate-3/gate-4 review keeps catching the same class of problem in a
Python project, encode the fix here — as a ruff rule, a hook, or an exemplar
change, in that order of preference; prose in `conventions.md` is the last
resort. Update the pack in the foundry, not just the project, so the next
bootstrap inherits it.

Any change here must keep `scripts/pack-smoke.sh` green — it is the only
thing standing between "the pack shipped once" and "the pack still works".
Because the dev toolchain is intentionally unpinned, that check can also go
red without anyone touching the pack: that means upstream tooling moved, and
the fix belongs here rather than in the next project to be bootstrapped.
