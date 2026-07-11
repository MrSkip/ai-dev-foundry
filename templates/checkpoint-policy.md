# Checkpoint policy — template

The checkpoint policy is the heart of the "15% you build." It defines *where* a
human is inserted and *what* they see. The design goal: a few high-signal gates,
never per-tool-call prompts (users rubber-stamp ~93% of those — approval
fatigue). Place a human only where they hold context the agent lacks.

## The five gates

| # | Gate | Trigger | Human decides | Automated pre-check that must pass first |
|---|---|---|---|---|
| 1 | Approve spec | Spec + acceptance criteria drafted | Is this the right thing to build? | Spec completeness checklist |
| 2 | Approve plan | Design + task list produced | Is this the right way to build it? | Plan schema valid; tasks link to requirements |
| 3 | Approve tests + CI | Tests written, implementation claims done | Do the tests truly encode the spec? | Lint, typecheck, unit, SAST/SCA green; mutation score ≥ threshold |
| 4 | Review diff | PR opened | Ship this change? (risk-routed) | CI required checks + security scan green; advisory AI review posted |
| 5 | Approve prod + canary | Deploy requested | Release to production? | Environment protection rule; canary metric analysis |

Gates 1–3 are the cheap, high-leverage ones — front-load them. A misunderstanding
caught at gate 1 costs a paragraph; caught at gate 5 it costs an incident.

## What the human sees (the gate UX)

A gate lives or dies on its review UX — verbose artifacts get rubber-stamped.
Budget the human's attention per gate; when the budget is blown, shrink the
artifact (usually: shrink the slice of work), never skip the gate.

| # | Artifact the human reviews | Where | Budget |
|---|---|---|---|
| 1 | One-page spec: problem, goals/non-goals, testable acceptance criteria | In-repo file | ≤10 min |
| 2 | Plan-mode output: design + ordered task list | Harness plan mode | ≤5 min |
| 3 | The *test files* diff + CI status — not the implementation | PR (tests commit) | ≤10 min |
| 4 | Diff + structured findings (schema below), risk-routed | PR review | ≤15 min |
| 5 | Deploy summary + canary metrics | Deploy approval UI | ≤5 min |

If a gate never rejects anything for weeks, it is either noise (loosen it) or
upstream quality is genuinely high — check the escaped-defect KPI below before
concluding which.

## Pipeline KPIs (is the spine working?)

Log per change; review monthly. These are what tell you whether the gates are
high-signal or fatigue:

- **Idea → production lead time** per slice.
- **Human minutes per shipped slice**, summed across gates (target: the budgets
  above).
- **Gate rejection rate**, per gate — never-rejects is a loosening candidate;
  always-rejects means an upstream stage is broken.
- **Escaped defects**: bugs found in production that some gate should have
  caught. Attribute each to a gate, fix the gate, and turn the bug into a
  regression test / eval.
- **Cost per merged change** (never per seat), once on API billing.

## Risk-based routing (gate 4)

Not every PR needs a human read. Route by risk so humans spend attention where it
matters. Auto-fast-track only changes that are **all** of: low blast radius,
fully covered by tests, and trivially reversible.

Escalate to a required human review if **any** of:

- Touches auth, payments, secrets, access control, or the data model.
- Includes a database migration or a breaking API change.
- Diff exceeds <N> lines or touches <M> files (tune to your repo).
- Adds or changes a dependency.
- The risk classifier / static heuristics score it above threshold.
- CI is red, or the security scan flags anything.

Log every routing decision to the audit ledger (see below). Start conservative
(escalate more) and loosen as you gain confidence — never the reverse.

## Non-negotiable gates (never auto-approve)

- Any production deploy of a high-risk change.
- Any edit to test files by the implementation agent (separation of duties).
- Any change to CI config, permissions, or the checkpoint policy itself.
- Any action that is irreversible or exceeds the cost cap.

## The audit ledger

Every gate decision records: who/what asked, who approved (or auto-approved and
why), what checks ran and their results, the risk tier, and a link to the diff.
This is your accountability trail and your training signal for tuning the router.

## Structured finding schema (make gates high-signal)

When an automated check or reviewer surfaces something to a human, present it as:

```
title        one line
severity      blocker | high | medium | low
file:line     where
evidence      what/why (with a repro or snippet)
recommendation  suggested fix
confidence    high | medium | low
risk_hints    surfaces touched, reversibility
```

A gate is only as good as the summary the human sees. Raw diffs cause fatigue;
structured findings keep the gate high-signal.

## Cost + safety circuit-breakers (cross-cutting)

- Per-run turn cap and per-day spend cap; hard-stop on breach.
- Anti-recursion guard against runaway subagent spawning.
- Sandbox with egress allowlist; MCP tools behind a security gateway.
- On any deny/reject, fail safe — leave no half-applied state.
