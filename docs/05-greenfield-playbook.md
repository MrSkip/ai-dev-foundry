# Greenfield playbook — from idea to production

The [rollout plan](04-rollout-plan.md) describes adopting the pipeline on an
*existing* codebase. This is the inverted — and easier — case: you have an
idea, little or no code, and one developer. Greenfield is the easy mode for
this system, because every gate can exist from the first commit. Phase 0
shrinks from "make a legacy repo legible" to an afternoon of scaffolding.

Read this as stack- and project-agnostic: it is the path every project takes,
not a retelling of one. Real runs are recorded in
[`../PROJECTS.md`](../PROJECTS.md).

## Day 0 — spec before repo (no code yet)

1. **Write the product spec with the agent, conversationally.** One page from
   [`../templates/spec-template.md`](../templates/spec-template.md): problem,
   users, goals, non-goals, and testable acceptance criteria for the *first
   vertical slice only*. Cut v1 scope until it embarrasses you. This is
   **gate 1** — approving it means approving your own clarified thinking.
2. **Choose the stack for agent legibility, not novelty.** Agents are markedly
   better on mainstream, well-documented, typed stacks with fast deterministic
   toolchains (e.g. TypeScript/Next.js, or Python/FastAPI + uv + ruff +
   pyright). Stack choice is now also a *model-performance* choice. Boring is
   fast.
3. **Define the walking skeleton**: the thinnest end-to-end slice that touches
   every layer (UI → logic → storage → deploy). Not a feature — a pipe.

## Day 1 — the bootstrap commit

One agent session produces a repo where all seven pipeline stages already run:

> The `foundry-bootstrap` skill automates this section interactively (remote
> creation via `gh`, stack choice, deploy timing, foundry registration in
> `PROJECTS.md`). It can also run **before** the spec, in *foundation mode*:
> the skeleton is then a bare healthcheck pipe, and gate 1 moves to just
> before the first feature slice instead of before bootstrap.

- [ ] `git init`; first commit contains the spec, `AGENTS.md` (from
  [the template](../templates/AGENTS.md), filled with real commands), and
  `CLAUDE.md` importing it.
- [ ] Toolchain installed: formatter, linter, typechecker, test runner — each
  runnable via the exact commands documented in `AGENTS.md`.
- [ ] CI on every PR: lint + typecheck + tests + SAST/SCA, as **required**
  checks. Branch protection: no direct pushes to `main`.
- [ ] The walking skeleton passes one real test.
- [ ] **Deploy the skeleton to production immediately** (any PaaS with
  atomic/immutable deploys). Continuous deploy from day one means the stage
  6–7 rails exist before there is anything to break — retrofitting deploy
  later is where side projects die.

Exit criterion (same as Phase 0): an agent can clone, read `AGENTS.md`, run
the documented checks, and get an unambiguous green/red — reached in an
afternoon instead of a week.

## Stack packs — Day 1 from files, not improvisation

Stack-specific best practice lives in
[`../templates/stacks/`](../templates/stacks/) as **packs**: toolchain
configs, CI, enforcement hooks, a walking-skeleton exemplar, and a short
conventions doc per stack. `foundry-bootstrap` copies the pack in instead of
hand-rolling the toolchain each session
([ADR 0003](../decisions/0003-stack-packs.md)).

The design rule is the **enforcement ladder** — push every rule as far down
as it will go, because prose compliance is ~25–40% while deterministic
checks run ~95%:

1. **Mechanical**: ruff/pyright/CI config, hooks — agent-agnostic by
   construction; the toolchain doesn't care who wrote the code.
2. **Imitable**: exemplar files named in `AGENTS.md` — agents copy working
   code far more reliably than they follow abstract guidance. Name only code
   the project will *keep*: a walking skeleton is scaffolding, and pointing
   agents at it makes them imitate a design due for deletion.
3. **Prose**: a short `AGENTS.md` conventions section — last resort only.

Packs are **extracted, never speculative**: content enters a pack after it
shipped green in a real project (each pack's README names the bootstrap it
came from; the projects are in [`../PROJECTS.md`](../PROJECTS.md)), or when a
recurring gate-3/gate-4 finding demands it.
Because a pack ships runnable files, it is checked like code:
`scripts/pack-smoke.sh` materializes it the way the bootstrap would and runs
its own commands in CI. An unverified pack only proves it worked on the day
it was extracted — unpinned dev toolchains move underneath it.

The evolution loop mirrors the escaped-defect KPI: a convention violated
twice becomes a ruff rule, CI step, or hook — updated in the pack, so every
future bootstrap inherits the lesson. Per-stack design-guidance *skills* are
deliberately deferred until slice failure data proves the plan gate + strict
tooling + exemplars insufficient.

## The loop — how every slice ships (this is "the flow")

Repeat per vertical slice. One slice per agent session; single writer; the
slice is the unit of everything (spec, session, PR, deploy).

| Step | Gate | Human time |
|---|---|---|
| Spec the slice: problem + acceptance criteria | 1 — approve spec | ~5 min |
| Plan mode → design + task list | 2 — approve plan | ~5 min |
| Agent writes tests first, then code; CI green | 3 — review the *tests* | ~10 min |
| PR opens | 4 — read the diff (all of them, at this scale) | ~10–15 min |
| Merge → auto-deploy (behind a flag if risky) | 5 — light until you have users | ~0–5 min |

Roughly 30–40 minutes of human attention per shipped slice; the agent does
everything else. If a gate regularly takes longer, the slice is too big —
shrink the slice, never skip the gate.

## The 15%, re-tiered for solo scale

At a few PRs a week, **GitHub is your checkpoint spine**: PR = gate 4,
required checks = the deterministic gates, environment protection = gate 5,
branch protection = enforcement, git history + the PR record = the audit
ledger. Build nothing until a gate hurts.

| Build-layer item | Solo v0 substitute | Build it when |
|---|---|---|
| Stage state machine + audit ledger | GitHub PRs + Actions + git history | Phase 4: ≥2 projects under one orchestrator |
| Risk router (gate 4) | Read every diff yourself | Review becomes the bottleneck (~>5–10 PRs/day) |
| Hidden held-out test suite | Never auto-approve test-file edits; review test diffs at gate 3 | Headless/autonomous runs (Phase 3) |
| Trajectory monitoring | A CI check that flags test-file changes in a diff | Phase 3 |
| Cost circuit-breakers | A subscription plan is its own cap | API-billed headless runs (Phase 3) |
| Model-agnostic adapter | The harness + portable `AGENTS.md` *is* the adapter | You actually swap engines |

## What you still never skip, even solo

- **Tests as the executable spec**, written with or before the code.
- **The security scan on every PR** — ~45% of AI code carries an OWASP Top 10
  vuln; project size doesn't change that.
- **The spec and plan gates.** Ten minutes that prevent the expensive failure
  mode: building the wrong thing fast.
- **Small slices.** Reviewer fatigue is a slice-size bug, not a gate bug.

## Graduating

When an issue or production error should become a PR without you at the
keyboard, you are at [Phase 3](04-rollout-plan.md); when the same spine must
serve a second project, Phase 4. Until then, resist building infrastructure —
each shipped slice teaches you more about gate placement than any design doc.
