# AI Dev Foundry

A reusable, supervised, stack-agnostic system for letting AI run the software
development lifecycle — requirements → docs → implementation → testing →
deployment → bug-fixing — with a human at a small number of high-signal
checkpoints.

This repo is the **knowledge base and design** for that system: mostly Markdown,
diagrams, and copy-paste templates, plus the per-stack packs in
[`templates/stacks/`](templates/stacks/) that a bootstrap copies in wholesale.
It is not an application — the pipeline runs inside the projects it bootstraps,
which are listed in [`PROJECTS.md`](PROJECTS.md).

> The name is a placeholder — a "foundry" forges raw material into a finished
> product, which is what this pipeline does. Rename freely.

## The one-line verdict

**Assemble ~85%, build ~15%.** Do not build a bespoke agent platform. Assemble
commodity parts (agent harness, spec framework, CI, deploy gates, error
tracking, memory) and build only the thin *checkpoint spine* that walks a change
from requirements to production and decides where a human looks. All 10 research
dimensions reached this independently. See
[`decisions/0001-assemble-over-build.md`](decisions/0001-assemble-over-build.md).

## The pipeline

![Supervised AI development pipeline](diagrams/pipeline.svg)

Seven automated stages, five human checkpoints, one production feedback loop.
The stages are commodity; the checkpoints and the loop are what you own.

## How to navigate

| Start here | For |
|---|---|
| [`docs/pipeline.md`](docs/pipeline.md) | **What the system does**: each of the seven stages — goal, what runs, artifact, gate, and honest status |
| [`docs/00-overview.md`](docs/00-overview.md) | The idea, the verdict, and what "the system" actually is |
| [`docs/02-tool-stack.md`](docs/02-tool-stack.md) | The recommended stack, stage by stage, plus what to avoid |
| [`docs/03-reality-check.md`](docs/03-reality-check.md) | Corrected benchmarks, cost, security, and failure modes |
| [`docs/04-rollout-plan.md`](docs/04-rollout-plan.md) | Phase 0→4 adoption on an *existing* codebase |
| [`docs/05-greenfield-playbook.md`](docs/05-greenfield-playbook.md) | **Start here for a new project**: idea → spec → bootstrap → the slice loop |
| [`docs/research/`](docs/research/) | The raw, cited, fact-checked research notes (10 dimensions) |
| [`templates/`](templates/) | `AGENTS.md`, `CLAUDE.md`, spec + checkpoint-policy starting points; per-stack packs in [`templates/stacks/`](templates/stacks/) |
| [`skills/`](skills/) | The pipeline as Claude Code skills: `/foundry-spec`, `/foundry-bootstrap`, `/foundry-slice` |
| [`PROJECTS.md`](PROJECTS.md) | Registry of projects bootstrapped by the foundry (the foundry↔project link) |
| [`scripts/`](scripts/) | `pack-smoke.sh` — materializes a stack pack and runs its checks (also runs in CI) |
| [`examples/`](examples/) | Worked examples — the Phase 0 brownfield checklist |

## Using it (the skills)

The gate loop is packaged as Claude Code skills in [`skills/`](skills/),
symlinked into `~/.claude/skills/` so they work in any repo on this machine:

```bash
mkdir -p ~/.claude/skills
for s in skills/*/; do ln -sfn "$PWD/$s" ~/.claude/skills/"$(basename "$s")"; done
```

- `/foundry-spec` — gate-1 spec for a product or slice; stops for approval.
- `/foundry-bootstrap` — interactive Day-1 scaffold: setup questions
  (remote/visibility, stack, deploy timing), `AGENTS.md`, CI, hooks, walking
  skeleton, GitHub remote via `gh`, first deploy; registers the project in
  [`PROJECTS.md`](PROJECTS.md). Runs from an approved spec or spec-less in
  foundation mode.
- `/foundry-slice` — the loop: spec → plan → tests-first → implement → PR,
  with hard gate stops.

See [`decisions/0002-skills-as-delivery-form.md`](decisions/0002-skills-as-delivery-form.md)
for why skills and not an orchestrator app.

## Design principles (the load-bearing ones)

1. **Your durable assets are specs, `AGENTS.md`/`CLAUDE.md`, hooks, prompts, and
   eval-suites — not runtime code.** Models improve every few months and each
   generation lets you delete scaffolding. Keep custom code thin and swappable.
2. **Deterministic gates decide; agents self-heal; LLM judges only complement;
   humans sign off.** Never let an LLM be the sole gate.
3. **Treat agent output as untrusted by default.** ~45% of AI-generated code
   carries an OWASP Top 10 vuln; benchmarks overstate real-world reliability.
4. **Supervise at a few semantic boundaries, not every tool call.** Per-call
   prompts cause approval fatigue (users rubber-stamp ~93% of them).
5. **Single writer.** Default to one well-tooled agent; parallelize reads, not
   writes. Multi-agent is great for research, poor for coding.

## Status

- Research complete (mid-2026, fan-out + adversarial fact-check). See
  `docs/research/`.
- Design complete (this repo).
- Implementation: in use on the projects in [`PROJECTS.md`](PROJECTS.md), each
  bootstrapped via the [greenfield playbook](docs/05-greenfield-playbook.md).
  Phase 4 needs ≥2 of them under one spine.

## A standing caveat

This space moved multiple times in H1 2026. Every specific benchmark number,
price, and "beats-X" claim in here is largely vendor-self-reported. Re-verify
against primary sources before betting on any single figure.

**Freshness:** numbers verified as of **2026-07**; re-verify the volatile docs
(`02-tool-stack.md`, `03-reality-check.md`, `docs/research/`) quarterly —
next check due **2026-10**.
