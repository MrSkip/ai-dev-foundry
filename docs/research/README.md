# Research archive

Raw, cited, adversarially fact-checked notes across 10 dimensions of autonomous
software development, gathered mid-2026. Each dimension was researched by an
independent web-research agent and then stress-tested by a separate
fact-checking agent — the "Fact-check corrections" section in each file records
what was overstated or disputed.

Read the synthesized conclusions in [`../`](../) first; come here for the
evidence, the specific numbers, and the source links.

> Standing caveat: nearly every capability %, price, and "beats-X" claim in this
> space is vendor-self-reported and moved multiple times in H1 2026. Trust the
> taxonomy and decision axes; re-verify exact numbers against primary sources.

## Dimensions

| File | Covers |
|---|---|
| [coding-agents.md](coding-agents.md) | The coding-agent / delegate-agent landscape, benchmarks, embeddable SDKs |
| [spec-driven-development.md](spec-driven-development.md) | Spec Kit, Kiro, OpenSpec; requirements → plan → tasks; AGENTS.md |
| [multi-agent-orchestration.md](multi-agent-orchestration.md) | LangGraph, Temporal, orchestration patterns; single-writer rule |
| [testing-and-verification.md](testing-and-verification.md) | Tests-as-oracle, mutation/property testing, reward-hacking defenses |
| [cicd-and-deployment.md](cicd-and-deployment.md) | PR-as-checkpoint, environment gates, GitOps, progressive delivery |
| [production-bugfix-loop.md](production-bugfix-loop.md) | Sentry Seer / PostHog → agent PR loops; eligibility + safety gates |
| [context-and-memory.md](context-and-memory.md) | CLAUDE.md/AGENTS.md, memory tools, MCP, context rot, code retrieval |
| [human-in-the-loop.md](human-in-the-loop.md) | Checkpoint placement, approval fatigue, risk-based routing |
| [reliability-cost-failures.md](reliability-cost-failures.md) | Benchmark-vs-reality gap, cost economics, security failure modes |
| [reference-architectures.md](reference-architectures.md) | Anthropic/OpenAI guidance, real production builds, blueprints |

## How this was produced

- Fan-out: 10 parallel web researchers (one per dimension), each doing multiple
  searches + fetching primary sources.
- Verify: 10 parallel adversarial fact-checkers, one per dimension, marking each
  load-bearing claim CONFIRMED / OVERSTATED / DISPUTED / UNVERIFIABLE.
- Synthesis: the conclusions in the top-level docs fold in the corrections.
