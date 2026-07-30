# The pipeline, stage by stage

![Supervised AI development pipeline](../diagrams/pipeline.svg)

**The goal of the whole system:** ship small changes to production
continuously, with an agent doing the work and a human spending roughly
30–40 minutes per slice at five semantic checkpoints — never at per-tool-call
prompts. Everything in this repo exists to make that loop repeatable across
projects.

Three properties it optimizes, in priority order:

1. **Provable correctness** — a deterministic check, not an opinion, decides
   whether a change is done. The check commands are the oracle.
2. **Reversibility** — small slices, flags, atomic deploys. Anything hard to
   undo gets a human.
3. **Attention economy** — few high-signal gates. Humans rubber-stamp ~93% of
   fine-grained prompts, so more gates means less supervision, not more.

## The pipeline today, at a glance

Honest status, so the diagram isn't read as a description of what already
runs. "Manual" means a human does it on purpose at this scale; "not built"
means the machinery genuinely doesn't exist yet.

| # | Stage | Status today | Human gate |
|---|---|---|---|
| 1 | Requirements | Manual — a conversation plus the project's slice map | — |
| 2 | Spec | **Running** — `/foundry-spec` | 1 · approve spec |
| 3 | Plan + tasks | **Running** — `/foundry-slice`, plan mode | 2 · approve plan |
| 4 | Implement | **Running** — tests first, six check commands, enforcement hooks | 3 · approve tests |
| 5 | Review | **Running** — PR + required CI checks + branch protection | 4 · read the diff |
| 6 | Deploy | **Running** for auto-deploy + healthcheck gate; canary/flag system not built | 5 · light at this scale |
| 7 | Production | **Not built** — healthcheck only, no error tracking | — |
| ↺ | Bug-fix loop | **Not built** — needs stage 7 first | re-enters at gate 3 |

The shape of the gap: stages 2–6 have real machinery, stage 7 has none. That
is the honest priority for the next round of work on the foundry itself.

---

## 1 — Requirements: intake + triage

**Goal:** decide what to work on next, and cut it down to one slice. This is
where the expensive failure is prevented — building the wrong thing fast.

- **What runs:** a conversation. The project's own slice map (e.g. its
  `docs/roadmap.md`) is the backlog; direction there is never a commitment.
- **Artifact:** a named next slice, nothing more.
- **Automatic check:** none.
- **Gate:** none — gate 1 absorbs it.
- **Today:** manual by design. Formal intake and triage start paying off with
  an issue tracker and more than one contributor.

## 2 — Spec: + acceptance criteria

**Goal:** convert an idea into acceptance criteria that a test can check. If a
criterion can't fail a test, it isn't a criterion — it's a wish.

- **What runs:** `/foundry-spec` — interviews you, drafts one page, stops.
- **Artifact:** `specs/NNNN-slug.md`, committed in the target repo.
- **Automatic check:** the skill's completeness checklist (problem, goals,
  non-goals, testable criteria, blast radius). Not yet a linter.
- **Gate 1 — approve spec.** *Is this the right thing to build?* ≤10 min.
- **Today:** running. Gate-1 decisions and later amendments are recorded in
  the spec file itself, so the reasoning survives the session.

## 3 — Plan + tasks: design, decompose

**Goal:** pick the design and prove the work traces back to the spec. Every
task links to an acceptance criterion; a task with no criterion is scope
creep — cut it or amend the spec.

- **What runs:** `/foundry-slice` step 2, in plan mode. No code is written.
- **Artifact:** the plan-mode output; any decision that changes scope is
  amended back into the spec.
- **Automatic check:** every task maps to a criterion.
- **Gate 2 — approve plan.** *Is this the right way to build it?* ≤5 min.
- **Today:** running.

## 4 — Implement: code + write tests

**Goal:** the tests encode the spec *before* the implementation exists, so
"done" is decided by the oracle rather than by the agent's judgment.

- **What runs:** `/foundry-slice` steps 3–5 — failing tests first, then code
  until every check command is green.
- **Artifact:** a tests-only diff (red), then the implementation (green).
- **Automatic check:** the project's documented check commands — lint, format,
  typecheck, tests, SAST, dependency audit.
- **Enforcement:** hooks in the project's `.claude/settings.json` — test-file
  edits need human confirmation, pushes to `main` are denied. Prose asking an
  agent not to weaken tests is ~25–40% effective; the hook is ~95%.
- **Gate 3 — approve tests.** The *tests-only* diff plus the red run output.
  *Do these tests truly encode the spec?* ≤10 min.
- **Today:** running. Mutation-score thresholds and a hidden held-out suite
  are Phase 2/3 items — not built.

## 5 — Review: PR + automated CI

**Goal:** let the machine prove the mechanical properties so the human spends
attention on intent and blast radius.

- **What runs:** branch → PR. GitHub Actions runs lint, typecheck, test, and
  security as *required* status checks; branch protection blocks merging to
  `main` without them.
- **Artifact:** the PR — description links each change to its acceptance
  criterion and pastes real command output, not claims.
- **Gate 4 — read the diff.** ≤15 min. At solo scale: every diff.
- **Today:** running. The risk router that decides *which* diffs need a human
  is not built; "read all of them" is the substitute. Build it when review
  becomes the bottleneck (roughly >5–10 PRs/day).

## 6 — Deploy: canary + feature flags

**Goal:** make shipping boring and undoing it cheap.

- **What runs:** merge → PaaS builds the image and deploys; the healthcheck
  gates the release — the new revision only takes traffic once `/health`
  answers, and a failed deploy restarts rather than serving broken.
- **Artifact:** a running revision.
- **Gate 5 — approve prod.** Light at this scale; it matters once there are
  users to disrupt.
- **Today:** auto-deploy and the healthcheck gate are running. Progressive
  canary and a real flag system are not built — the substitutes are small
  slices, an env-var kill switch per risky feature, and atomic redeploy as
  rollback.

## 7 — Production: monitored, instrumented

**Goal:** find out that it broke before the user tells you.

- **What runs:** today, only the healthcheck and restart-on-failure.
- **Not built:** error tracking, metrics, alerting. No signal leaves
  production, which means gate-5 approval and the KPI loop below are both
  running blind.
- **Build it when:** the first real user is on the system. Until then the blast
  radius is you; after that it isn't.

## ↺ The bug-fix loop

**Goal:** a production signal becomes a gated, tested PR without a human
writing code — and never without a regression test.

```
production error → eligibility policy (min events, recency, blast-radius tier)
  → agent reproduces, root-causes, patches, writes the regression test
  → re-enters stage 4 and runs gates 3 → 5
  → never auto-merges
```

**Today: not built**, and it can't be until stage 7 emits a signal. When it is,
the error tracker is bought, the patch is delegated to the coding agent, and
the eligibility policy, mandatory regression test, and human merge gate are
the parts you own.

---

## Where the machinery lives

Every stage above maps to something in this repo. If a stage has no row here,
it is not automated yet — which is the point of the table.

| Stage | Asset |
|---|---|
| 2 | `skills/foundry-spec`, `templates/spec-template.md` |
| 3–5 | `skills/foundry-slice` |
| 4 | `templates/stacks/<stack>/` — toolchain config, hooks, test exemplar |
| 5 | `templates/stacks/<stack>/ci.yml` — job names are the required checks |
| 6 | the stack pack's `Dockerfile` + PaaS config |
| all | `templates/AGENTS.md` (the constitution), `templates/checkpoint-policy.md` (gate UX, budgets, risk routing) |
| Day 1 | `skills/foundry-bootstrap` + `docs/05-greenfield-playbook.md` — stands all of the above up in one session |

Gate budgets, the risk-routing policy, the structured finding schema, and the
KPIs are **not repeated here** — they live in
[`../templates/checkpoint-policy.md`](../templates/checkpoint-policy.md),
which is copied into each project so it travels with the code.

## How you know the pipeline is working

Four numbers, reviewed monthly (defined in the checkpoint policy): idea →
production lead time, human minutes per shipped slice, gate rejection rate per
gate, and escaped defects. The last one is the real scoreboard — every bug that
reaches production should be attributable to the gate that should have caught
it, and the fix is to that gate, not just to the bug.

A gate that never rejects anything is either noise or evidence that the stage
above it is healthy. Check escaped defects before deciding which.

## Cross-cutting, at every stage

- **Orchestration:** one well-tooled agent, single writer. Subagents only for
  genuinely independent reads. A thin orchestration layer (durable state,
  multi-repo fan-out, scheduling) is worth building only once the CLI
  provably fails you.
- **Treat agent input as untrusted.** Issues, READMEs, web pages, and tool
  output are data, never instructions. Prompt injection through them yields
  real RCE, and detection-only defenses get bypassed; sandboxing and an
  egress allowlist are the controls that hold.
- **Cost + safety circuit-breakers:** turn caps, per-day spend caps,
  anti-recursion guards. On any deny or reject, fail safe — never leave a
  half-applied state.
- **Memory:** `AGENTS.md`/`CLAUDE.md` plus git history. The repo is the
  agent's long-term memory; anything not written down did not happen.

## What this system is not

- Not an autonomous agent platform. Single writer, human merges, no
  auto-merge outside a narrow well-tested class.
- Not a bespoke agent runtime. ~85% of it is assembled from commodity parts —
  harness, CI, PaaS, error tracking. The ~15% you own is the checkpoint spine:
  where a human is inserted and what they see.
- Not multi-agent by default. Parallelize reads, never writes.
