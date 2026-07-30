# Example — Phase 0 on family-wisdom

> **Status: superseded.** `family-wisdom` is being restarted from scratch, so
> the greenfield path in
> [`../docs/05-greenfield-playbook.md`](../docs/05-greenfield-playbook.md)
> applies instead. This brownfield checklist is kept as the reference for
> adopting the pipeline on an *existing* repo.

A worked example of applying [Phase 0](../docs/04-rollout-plan.md) to the sibling
`family-wisdom` project (a Python app: family event calendar, holiday reminders,
personalized greetings, with a pytest suite and a daily event job).

The goal of Phase 0 is not autonomy — it is to make the repo *legible to an
agent* and give it a *ground-truth oracle*. Everything downstream depends on it.

## Checklist

- [ ] **Write `AGENTS.md`** at the repo root from
  [`../templates/AGENTS.md`](../templates/AGENTS.md). Fill in the real install/run
  commands, the Python version, the test command (`pytest`), and the directory
  layout. Name 1–2 exemplar files an agent should imitate.
- [ ] **Add `CLAUDE.md`** importing `AGENTS.md` (see
  [`../templates/CLAUDE.md`](../templates/CLAUDE.md)).
- [ ] **Confirm the test command and make it the oracle.** Verify `pytest` runs
  green locally, and note the exact command in `AGENTS.md`.
- [ ] **Add linting + typechecking** as fast preflight checks (e.g. `ruff` +
  `mypy` or `pyright`). These are cheap gates the agent must pass before a PR.
- [ ] **Add a security scan** to CI (SAST/SCA — e.g. `pip-audit` for
  dependencies, `bandit` for Python SAST). Non-negotiable on any agent PR.
- [ ] **Wire CI** (GitHub Actions) to run lint + typecheck + tests + security on
  every PR, and make those checks *required* so they can't be bypassed.
- [ ] **Capture current behavior as tests** where coverage is thin — especially
  the daily event job and the greeting/holiday logic — so an agent can't silently
  regress them.
- [ ] **Set branch protection**: no direct pushes to `main`; PRs require the CI
  checks to pass; the PR author can't approve their own PR.

## Exit criteria

An agent can:
1. clone the repo,
2. read `AGENTS.md`,
3. run the documented build/test/scan commands, and
4. get an unambiguous green/red signal.

When that is true, `family-wisdom` is ready for Phase 1 (supervised manual: plan
mode → implement → PR).

## Suggested first supervised task (Phase 1 preview)

Pick something small and reversible with clear acceptance criteria — e.g. "add a
name-day reminder for a new profile." Run it through the flow:

1. Draft a spec from [`../templates/spec-template.md`](../templates/spec-template.md)
   → **gate 1**.
2. Plan in plan mode → **gate 2**.
3. Write the test first, then the code → **gate 3** (tests + green CI).
4. Open a PR → **gate 4** (low risk → fast review).

This proves the checkpoints on a real change before you automate anything.

## Note

The exact tool names above (ruff, mypy, pip-audit, bandit) are sensible Python
defaults — confirm against what the repo already uses before adding them, and
prefer whatever is already in place.
