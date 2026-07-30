# Overview

## The goal

Build a system where AI handles the full software development lifecycle —
requirements, docs, implementation, testing, deployment, and bug-fixing — as
efficiently and productively as possible. The system should be:

- **Reusable** — a general pipeline you point at many projects, not a one-off.
- **Supervised** — the AI does the work; a human approves at a few key gates.
- **Stack-agnostic** — the pipeline logic lives in specs, tests, and CI gates,
  not in language-specific glue.

## The verdict: assemble ~85%, build ~15%

The single strongest finding from the research is that this should **not** be a
bespoke agent platform. The hard parts — the agent loop, sandboxing, durable
execution, CI, deploy gates, error tracking, memory, retrieval — are all
commoditized and more battle-tested than anything you would build. What no
vendor gives you end-to-end is the **checkpoint spine**: the gated state machine
that carries a change from requirements to production and decides where a human
looks.

All 10 research dimensions independently concluded "assemble the parts, build
only the thin glue." That convergence is the main result.

## What "the system" actually is (the 15% you build)

1. A **stage state machine** implementing the pipeline, with an **audit ledger**
   recording who asked, who approved, and what ran at each gate.
2. A **risk router** for the diff-review gate, so a human only sees risky
   changes (the leverage is in calibration, not the review engine).
3. A **model-agnostic tool/adapter contract** (speak MCP) so you can swap the
   underlying agent — Claude ↔ Codex ↔ open models — as prices and scores move.
4. **Cost circuit-breakers** — turn caps, per-day spend caps, anti-recursion
   guards. Agent SDKs ship no cost ceiling by default.
5. An **anti-gaming layer** — a hidden held-out test suite the coding agent
   cannot see, plus trajectory monitoring that flags test-file edits and
   assertion deletions.
6. The **separation of duties** rule: the test-authoring agent is separate from,
   and untrusted by, the implementation agent. Tests are the executable spec;
   the coder must not be able to weaken them silently.

Everything else is assembled. See [`pipeline.md`](pipeline.md) for what runs at
each stage and [`02-tool-stack.md`](02-tool-stack.md) for the parts.

> **Scale note:** the list above is the full, team-scale system. At solo /
> side-project scale most of it is deferred — GitHub's primitives (PRs,
> required checks, branch + environment protection, git history) *are* the
> state machine, gates, and audit ledger. See
> [`05-greenfield-playbook.md`](05-greenfield-playbook.md) for which item to
> build at which scale.

## Why supervised, and not fully autonomous (yet)

The reality check (see [`03-reality-check.md`](03-reality-check.md)) is blunt:

- Coding benchmarks overstate reliability. SWE-bench Verified is saturated and
  contamination-suspect; on the contamination-controlled SWE-bench Pro the same
  model class drops to roughly half.
- Around half of benchmark-passing agent PRs would be rejected by real
  maintainers; AI PRs carry ~1.7× more defects.
- Agentic pipelines have no natural cost ceiling and multi-agent runs burn
  ~15× the tokens of chat.

Well-placed human gates are therefore a feature, not friction. The system is
designed so a human is inserted exactly where they hold context the agent lacks
(approving the spec, approving the tests, reviewing risky diffs, gating prod),
and nowhere else.

## Scope decisions on record

| Question | Choice |
|---|---|
| What are we building? | A reusable AI dev system (this project is the first test case) |
| How much human oversight? | Supervised checkpoints |
| Build vs assemble? | Researched both → **assemble ~85%, build ~15%** |
| Target stack? | Stack-agnostic |

See [`decisions/0001-assemble-over-build.md`](../decisions/0001-assemble-over-build.md)
for the full rationale.
