# Worked example — Phase 0 on an existing codebase

[Phase 0](../docs/04-rollout-plan.md) applied to a repo that already exists: a
mature app with real users, a partial test suite, and no agent tooling. The
example stack here is Python (pytest, ruff, pyright) — substitute your own; the
shape does not change.

> Greenfield? Skip this. Phase 0 collapses into the Day-1 bootstrap in
> [`../docs/05-greenfield-playbook.md`](../docs/05-greenfield-playbook.md),
> where every gate exists from the first commit.

The goal of Phase 0 is not autonomy — it is to make the repo *legible to an
agent* and give it a *ground-truth oracle*. Everything downstream depends on it.

## Checklist

- [ ] **Write `AGENTS.md`** at the repo root from
  [`../templates/AGENTS.md`](../templates/AGENTS.md). Fill in the real
  install/run commands, the language version, the test command, and the
  directory layout. Name 1–2 exemplar files an agent should imitate — files the
  project will keep, not scaffolding.
- [ ] **Add `CLAUDE.md`** importing `AGENTS.md` (see
  [`../templates/CLAUDE.md`](../templates/CLAUDE.md)).
- [ ] **Confirm the test command and make it the oracle.** Verify it runs green
  locally *before* an agent touches anything, and note the exact command in
  `AGENTS.md`. A flaky or slow suite is a Phase 0 blocker, not a later problem.
- [ ] **Add linting + typechecking** as fast preflight checks (e.g. `ruff` +
  `pyright`). These are cheap gates the agent must pass before a PR.
- [ ] **Add a security scan** to CI (SAST/SCA — e.g. `pip-audit` for
  dependencies, `bandit` for Python SAST). Non-negotiable on any agent PR.
- [ ] **Wire CI** (GitHub Actions) to run lint + typecheck + tests + security on
  every PR, and make those checks *required* so they can't be bypassed.
- [ ] **Capture current behavior as tests** wherever coverage is thin —
  prioritize paths that are hard to verify by eye (scheduled jobs, money,
  anything with no UI) so an agent can't silently regress them.
- [ ] **Set branch protection**: no direct pushes to `main`; PRs require the CI
  checks to pass; the PR author can't approve their own PR.

## Exit criteria

An agent can:
1. clone the repo,
2. read `AGENTS.md`,
3. run the documented build/test/scan commands, and
4. get an unambiguous green/red signal.

When that is true, the repo is ready for Phase 1 (supervised manual: plan mode →
implement → PR).

## Suggested first supervised task (Phase 1 preview)

Pick something small and reversible with clear acceptance criteria — one new
field, one new endpoint, one bug with a known repro. Run it through the flow:

1. Draft a spec from [`../templates/spec-template.md`](../templates/spec-template.md)
   → **gate 1**.
2. Plan in plan mode → **gate 2**.
3. Write the test first, then the code → **gate 3** (tests + green CI).
4. Open a PR → **gate 4** (low risk → fast review).

This proves the checkpoints on a real change before you automate anything.

## Note

The tool names above are sensible Python defaults. Confirm against what the repo
already uses before adding anything, and prefer whatever is already in place —
Phase 0 is about legibility, not about re-tooling a project mid-flight.
