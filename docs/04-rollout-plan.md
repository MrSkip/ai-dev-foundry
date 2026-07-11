# Rollout plan

Adopt in phases. Each phase is usable on its own — you get value without
finishing the whole thing. Do not skip Phase 0.

> This plan is written for adopting the pipeline on an **existing** codebase.
> For a brand-new project, Phase 0 collapses into an afternoon bootstrap and
> the gates exist from the first commit — follow
> [`05-greenfield-playbook.md`](05-greenfield-playbook.md) instead (that is
> the path the `family-wisdom` restart takes).

## Phase 0 — foundation (highest ROI; do this first)

Make the repo legible to an agent and give it a ground-truth oracle.

- Write `AGENTS.md` + `CLAUDE.md` (see [`../templates/`](../templates/)).
- Get CI green and non-bypassable: lint, typecheck, tests.
- Stand up the eval / test harness; capture existing behavior as tests.
- Add SAST/SCA to CI.

Exit criteria: an agent can clone, read `AGENTS.md`, run the build/test commands,
and get a clear pass/fail. Without this, everything downstream is unreliable.

> Hedge: "strong foundations absorb AI change volume" is contested — Faros's
> 2026 telemetry found quality degradation across both high- and low-maturity
> orgs. Treat Phase 0 as necessary, not sufficient; the gates do the rest.

See the worked example: [`../examples/family-wisdom-phase0.md`](../examples/family-wisdom-phase0.md).

## Phase 1 — supervised manual

Prove the checkpoints feel high-signal before automating anything.

- Use the agent harness interactively: **plan mode (gate 2)** → implement →
  **PR (gate 4)**.
- Adopt the PR-as-checkpoint workflow: agent pushes only to its own branch, CI
  runs, human reviews and merges.

Exit criteria: you trust the gates and they don't feel like approval-fatigue
noise.

## Phase 2 — spec-driven

Front-load the cheap, high-leverage gates.

- Add **Spec Kit**: requirements → spec → plan → tasks, with **gate 1 (approve
  spec)** and **gate 2 (approve plan)**.
- Add **gate 3 (approve tests + CI)**: a human signs off on the tests; CI is
  green.
- Add mutation testing (nightly), property tests on pure/logic modules, and a
  hidden held-out test suite.

Exit criteria: a change flows spec → plan → tests → code with three sign-offs and
a green, adequacy-checked suite.

## Phase 3 — semi-autonomous loops

Let it run headless, still gated.

- Headless `claude -p` / `claude-code-action` in CI: issue → PR.
- Wire the **bug-fix loop** from Sentry / PostHog via MCP (see the reference
  architecture). Start read-only → advised → approval-gated PRs; do not flip full
  autonomy on at once.
- Add cost caps, circuit-breakers, and OpenTelemetry observability.

Exit criteria: an issue or a production error can become a gated, tested PR with
no human writing code — only approving.

## Phase 4 — the thin orchestrator (only if you outgrow the CLI)

- Add **Agent SDK + LangGraph** (`interrupt()` for pause/approve/resume) +
  **Temporal** (crash-proof long runs) for multi-repo fan-out, scheduling, and
  durable state.
- Generalize the checkpoint spine so you can point it at the next project.

Exit criteria: the same supervised pipeline runs across ≥2 projects from one
orchestrator.

## Maturity curve for autonomy (applies within every phase)

Never flip autonomy on at once. Walk each capability up the curve:

```
read-only insights  →  advised fixes  →  approval-gated PRs  →  auto-merge
                                                                 (only a narrow,
                                                                  well-tested class)
```

Independent data shows over-automation raises engineer toil — earn each step.

## What you are building vs assembling, by phase

| Phase | Mostly assembled | The bit you build |
|---|---|---|
| 0 | CI, SAST/SCA, test runner | `AGENTS.md`/`CLAUDE.md` content |
| 1 | Harness, PR workflow | gate placement (plan, PR) |
| 2 | Spec Kit, mutation/property tools | acceptance-criteria → tests bridge; hidden suite |
| 3 | claude-code-action, Sentry/PostHog MCP | eligibility policy, cost caps, audit ledger |
| 4 | LangGraph, Temporal, Agent SDK | the stack-agnostic checkpoint state machine |
