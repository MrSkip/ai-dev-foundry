# 0001 — Assemble over build

- Status: accepted
- Date: 2026-07-11
- Context: choosing how to build a reusable, supervised, stack-agnostic AI
  software-development system.

## Decision

Build the system as **~85% assembled** commodity parts and **~15% custom glue**.
Do not build a bespoke agent platform. The custom 15% is the *checkpoint spine*:
the gated state machine that walks a change from requirements to production and
decides where a human looks.

## Context

Scope was fixed up front:

| Question | Choice |
|---|---|
| What are we building? | A reusable AI dev system (family-wisdom is the first test case) |
| Oversight model | Supervised checkpoints |
| Build vs assemble | Research both, then recommend |
| Target stack | Stack-agnostic |

Ten dimensions were researched (fan-out web research, mid-2026) and each was
adversarially fact-checked. See [`../docs/research/`](../docs/research/).

## Rationale

1. **Convergent evidence.** All 10 research dimensions independently concluded
   "assemble the parts, build only the thin glue." That unanimous convergence is
   the primary basis for this decision.
2. **The hard parts are commodities.** Agent loop, sandboxing, durable execution,
   CI, deploy gates, error tracking, memory, retrieval — all exist as mature,
   battle-tested products/standards. Rebuilding them duplicates hardened work and
   is where custom builds fail (especially distributed durable execution).
3. **The framework is not the differentiator.** Berkeley's MAST study finds most
   multi-agent failures are architectural (specification, verification,
   termination), not model or framework quality. Anthropic and multiple 2026
   analyses call framework choice "largely a distraction."
4. **Durability of assets.** Prompts, specs, `AGENTS.md`/`CLAUDE.md`, hooks, and
   eval-suites survive model and stack changes; custom agent-runtime code does
   not. Models improve every few months and each generation lets you delete
   scaffolding. Keep custom code thin and swappable.
5. **Supervision is required by the reliability data.** Benchmarks overstate
   real-world reliability (SWE-bench Verified saturated/contaminated; ~half of
   passing agent PRs would be rejected by maintainers; ~45% of AI code carries an
   OWASP Top 10 vuln). A human at a few high-signal gates is a feature, not
   friction. This is inherently an assembly-plus-gates problem, not a
   from-scratch autonomy engine.

## What we build (the 15%)

- Stage state machine + audit ledger.
- The 5 gates and their placement/risk-routing policy.
- Model-agnostic tool/adapter contract (speak MCP).
- Cost circuit-breakers.
- Anti-gaming: hidden held-out tests + trajectory monitoring; test-authoring
  agent separated from and untrusted by the implementation agent.

## What we assemble (the 85%)

Spec Kit / OpenSpec, `AGENTS.md`, an existing agent harness (Claude Code / Agent
SDK, Codex, or OpenHands), MCP, CI + mutation/property testing + SAST/SCA, PR +
environment protection rules + canary + feature flags, Sentry/PostHog for the
bug-fix loop, and (later) LangGraph + Temporal for orchestration/durability. See
[`../docs/02-tool-stack.md`](../docs/02-tool-stack.md).

## Consequences

- **Positive:** fastest time-to-working-system; least lock-in; stays
  stack-agnostic; easy to swap models as prices/scores shift; low maintenance
  surface.
- **Negative / accepted risk:** dependency on third-party tool roadmaps and
  pricing (which shifted repeatedly in H1 2026); the value concentrates in the
  15% we build, so that glue must be designed well (it is where all the leverage
  — and the risk — lives).
- **Revisit if:** we hit extreme scale, strict regulatory isolation, or we
  provably outgrow the assembled frameworks' abstractions. Only then does a
  heavier custom build become justified.

## Notes / caveats

Specific benchmark numbers, prices, and "beats-X" claims cited in the research
are largely vendor-self-reported and volatile — this decision rests on the
*structural* findings (which are robust), not on any single figure. Re-verify
numbers before acting on them.
