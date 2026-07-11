# Tool stack

The recommended parts to **assemble**, stage by stage. All figures are mid-2026
and move fast — treat this as a starting shortlist, not a fixed bill of
materials. Deeper notes and citations live in [`research/`](research/).

## Recommended stack

| Stage | Assemble | Why / notes |
|---|---|---|
| Requirements → spec → plan → tasks | **GitHub Spec Kit** (greenfield) + **OpenSpec** (brownfield/bugfix) | Open, agent-neutral, plain-Markdown, built-in gates. Don't reinvent the artifact templates. |
| Portable constitution | **AGENTS.md** (Linux Foundation standard; ~20+ tools / 60k+ repos) + **CLAUDE.md** importing it | The one config file every agent reads; stack- and vendor-agnostic. |
| Agent engine | **Claude Code / Claude Agent SDK** primary; keep **OpenAI Codex** and **OpenHands** swappable | Don't write your own agent loop. OpenHands is the strongest *open, self-hostable* option (MIT, ships its own sandbox + REST/WS server) if you want zero model lock-in. |
| Tool + context bus | **MCP** | How you wire docs (Context7), issues (Sentry), deploy, and memory into any agent. |
| Testing / verification | CI as the oracle + **Stryker / PIT / mutmut** (mutation, nightly) + **Hypothesis** (property tests) + **Promptfoo** (LLM-judge, advisory) | Deterministic gates decide; LLM-judge only complements. Coverage ≠ adequacy — mutation score is the real metric. |
| Security gate | **Veracode / Snyk** SAST + SCA on every agent PR | ~45% of AI code carries an OWASP Top 10 vuln; packages get hallucinated (slopsquatting). Mandatory, not optional. |
| Review | **CodeRabbit / Greptile** (advisory) + human diff gate | Independent study: AI reviewers *miss* security bugs. Keep them advisory; pair with deterministic CI. |
| CI / deploy | **claude-code-action** (headless in Actions) + **GitHub Environments** protection rules + canary + **feature flags** (LaunchDarkly / Unleash / Flagsmith) | Agent proposes → CI validates → human gates → platform rolls back. Immutable deploys are the rollback rail. |
| Progressive delivery | **Argo Rollouts / Flagger**, **Kargo** for GitOps promotion | Canary with metric analysis and automatic rollback on SLO breach. |
| Bug-fix loop | **Sentry Seer** / **PostHog** via MCP → hand off code-gen to your swappable agent | Buy the signal + root-cause layer; delegate the patch. Never auto-merge to prod. |
| Context / memory | **AGENTS.md/CLAUDE.md** + a durable **memory tool** + **Context7** (fresh library docs) + optional code-graph index on large repos | Avoid a custom embedding-RAG over your own code — the field moved to agentic grep + LSP + optional graph index. |
| Orchestration / durability *(later)* | **LangGraph** (`interrupt()` = native pause/approve/resume) + **Temporal** (durable execution) | Add only when you outgrow the CLI: multi-repo fan-out, scheduling, durable state. |
| Observability / cost | **OpenTelemetry GenAI** spans + cost caps + cost-per-completed-task tracking | The token-billed executor has no natural ceiling — you must add one. |

## What to avoid (and why)

- **A bespoke multi-agent runtime.** Berkeley's MAST study finds most
  multi-agent failures are architectural, not model quality — the framework is
  largely a distraction. Assemble one; don't build one.
- **A custom embedding-RAG over your own codebase.** Adds staleness and a leak
  surface for little gain; agentic grep + LSP + an optional graph index won.
- **Building your core on closed delegate products** (Devin, Factory, Cursor,
  Replit). Excellent point tools, poor foundations: little build-on-top surface,
  model/vendor lock-in, opaque usage-based costs.
- **Multi-agent for tightly-coupled coding.** Single writer; parallelize reads.

## Model selection

Frontier models have converged, so the harness matters as much as the model
(it accounts for large, ~10–20 point swings on the same model). Two consequences:

1. Pick the model by the **contamination-controlled** signal (SWE-bench Pro /
   Terminal-Bench), not the saturated SWE-bench Verified headline.
2. Keep the model swappable behind your adapter. Route cheap/exploration work to
   smaller models; reserve the strongest model for the hard implement/verify
   steps.

## Embeddable-surface reality (if you self-host)

Only a handful of engines are genuinely build-on-top:

- **Claude Agent SDK** — library (Python + TS) + path to hosted Managed Agents.
- **OpenAI Agents / Codex SDK** — cross-surface.
- **OpenHands Software Agent SDK** — MIT, model-agnostic, ships its own sandbox
  + server. Strongest open foundation.
- **Aider / SWE-agent** — open-source building blocks / minimal harnesses.

Everything else (Cursor, Devin, Factory, Amazon Q, Replit) is largely a closed
product.
