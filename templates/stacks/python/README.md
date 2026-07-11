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
| `claude/hooks/*.py` | `.claude/hooks/` | Test-edit confirm; deny push to main |
| `skeleton/app/` | `<module>/` | **Rename** dir + all `app` references |
| `skeleton/tests/test_health.py` | `tests/test_health.py` | Rename `app` imports |
| `conventions.md` | — | Source for the target `AGENTS.md` Conventions section; do not copy wholesale |

## Slots to fill (bootstrap must leave none behind)

- `<project-name>` and `<one-line description>` in `pyproject.toml`.
- The module name: skeleton ships as `app/`; rename the directory and every
  `app` reference in the skeleton, `pyproject.toml` (`pyright`, `bandit`),
  `ci.yml` (bandit target), and `Dockerfile` (COPY + CMD).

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
