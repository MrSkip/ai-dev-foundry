# Coding-agent landscape

> Research note · AI Dev Foundry knowledge base
> Source: fan-out web research (mid-2026), adversarially fact-checked. Every specific benchmark %, price, and "beats-X" claim below is largely vendor-self-reported and shifted repeatedly in H1 2026 — re-verify against primary sources at quote time.

## Summary

By mid-2026 the coding-agent market has bifurcated into (a) IDE-embedded
assistants/agents (Cursor, GitHub Copilot, Windsurf → Devin Desktop, Amazon Q)
and (b) asynchronous "delegate" agents that run in their own cloud VM or CI and
open PRs (Devin, Google Jules, GitHub Copilot coding agent, Factory Droid,
Zencoder, OpenHands Cloud). Frontier models have converged, so the harness now
extracts as much differentiation as the model — the same model scores materially
differently across Claude Code, Codex CLI, Droid, and OpenHands. SWE-bench
Verified is saturated and contamination-suspect (top reported ~88–95%; OpenAI
withdrew from it in early 2026), so SWE-bench Pro and Terminal-Bench are the more
honest signals. For a reusable, stack-agnostic, supervised pipeline the key
structural fact is that only a few of these are genuinely API/SDK-embeddable:
Claude Agent SDK, OpenAI Agents/Codex SDK, the OpenHands Software Agent SDK
(MIT, model-agnostic, ships its own sandbox + server), Aider/SWE-agent, and
Jules' (alpha) API — while Cursor, Devin, Factory, Amazon Q, and Replit are
largely closed products. The 2026 decision turns on governance,
model-agnosticism, and cost predictability more than raw features.

## Key findings

- **SWE-bench Verified is saturated and contamination-suspect** — top reported scores cluster 88–95% (Jun–Jul 2026) but are self-reported; OpenAI withdrew from it in early 2026 in favor of SWE-bench Pro. _(confidence: medium)_ · sources: [Steel.dev](https://leaderboard.steel.dev/leaderboards/swe-bench-verified/), [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified), [CodeAnt](https://www.codeant.ai/blogs/swe-bench-scores)
- **On the contamination-resistant SWE-bench Pro the same models drop ~20–35 points**, and the "right" number depends on the split (standardized public ~59% top; vendor-aggregate ~69%; private commercial ~17–47%). _(confidence: medium)_ · sources: [morphllm](https://www.morphllm.com/swe-bench-pro), [Scale](https://labs.scale.com/leaderboard/swe_bench_pro_public), [llm-stats](https://llm-stats.com/benchmarks/swe-bench-pro)
- **The harness/scaffold matters as much as the model** — identical models score differently across agents; on Terminal-Bench 2.1 Codex CLI (GPT-5.5) leads at 83.4% while Claude Code (Opus 4.8) is 78.9%. See fact-check: "scaffolds always beat first-party CLIs" is overstated. _(confidence: medium)_ · sources: [Factory](https://factory.ai/news/terminal-bench), [morphllm](https://www.morphllm.com/ai-coding-agent)
- **The Claude Agent SDK is Anthropic's embeddable harness** (same agent loop/tools as Claude Code) in Python + TS, with a path to hosted Managed Agents; requires API-key auth. _(confidence: high; but see correction on metering)_ · sources: [Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/overview), [Anthropic blog](https://claude.com/blog/building-agents-with-the-claude-agent-sdk)
- **OpenHands is the strongest genuinely open, embeddable option** — MIT, model-agnostic, and its Software Agent SDK uniquely ships a built-in REST/WebSocket server plus Docker/K8s sandboxing (not library-only), scoring ~66–77% Verified by harness. _(confidence: high)_ · sources: [OpenHands SDK](https://docs.openhands.dev/sdk), [arXiv 2511.03690](https://arxiv.org/html/2511.03690v1)
- **Google Jules is a fully async cloud agent** (repo → VM → plan → multi-file edit → PR) and exposes an API for CI/CD — but that API is alpha (see correction). _(confidence: high)_ · sources: [Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/jules/), [TechCrunch](https://techcrunch.com/2025/08/06/googles-ai-coding-agent-jules-is-now-out-of-beta/), [Jules limits](https://jules.google/docs/usage-limits/)
- **GitHub Agent HQ + Mission Control** is a vendor-neutral orchestration layer running first- and third-party agents (Claude, Codex, Google, Cognition, xAI) under one governance perimeter, with custom agents via source-controlled `AGENTS.md`. _(confidence: high)_ · sources: [GitHub Blog](https://github.blog/news-insights/company-news/welcome-home-agents/), [VentureBeat](https://venturebeat.com/ai/githubs-agent-hq-aims-to-solve-enterprises-biggest-ai-coding-problem-too)
- **Billing converged on token/credit metering in 2026**, making cost forecasting for agent-heavy pipelines harder and now a primary selection criterion (blended seat+token ~$200–600/eng/mo). _(confidence: high)_ · sources: [GitHub billing](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/), [Codex pricing](https://developers.openai.com/codex/pricing), [getDX](https://getdx.com/blog/ai-coding-assistant-pricing/)
- **The cloud-delegate pattern (issue → isolated VM/CI → reviewable PR) is now the dominant shape** for the implement→test→PR stage (Devin, Jules, Copilot agent, Factory Missions, Zencoder, Amazon Q, OpenHands Cloud), all keeping a human PR-review checkpoint. _(confidence: high)_ · sources: [Zencoder](https://zencoder.ai/blog/best-autonomous-coding-solutions), [Amazon Q](https://aws.amazon.com/q/developer/pricing/)
- **Model-agnostic interoperability is emerging via open protocols** — MCP for tools, Agent Client Protocol (ACP) for swapping agents inside an editor/orchestrator — which de-risks the build-on-top decision against single-model lock-in. _(confidence: high)_ · sources: [OpenHands ACP](https://www.openhands.dev/blog/use-any-coding-agent-in-openhands-with-acp), [GitHub Blog](https://github.blog/news-insights/company-news/welcome-home-agents/)

## Notable tools

| Tool | What it does | Role in pipeline | Maturity | Link |
|---|---|---|---|---|
| Claude Code + Agent SDK | Terminal harness + embeddable SDK (same loop, tools, subagents, MCP, permission gates) | Core engine for a custom supervised pipeline | Mature (SDK GA) | [docs](https://code.claude.com/docs/en/agent-sdk/overview) |
| OpenAI Codex + Codex SDK | Multi-surface agent (CLI/IDE/web) with long-horizon mode, AGENTS.md, MCP | Implementation + terminal refactors; embeddable | GA | [pricing](https://developers.openai.com/codex/pricing) |
| OpenHands + Software Agent SDK | MIT, model-agnostic engine; ships own sandbox + REST/WS server, deterministic replay | Best open, self-hostable foundation to build on | Mature OSS | [SDK](https://docs.openhands.dev/sdk) |
| Google Jules | Async cloud agent (VM → plan → PR); per-repo memory | Async implement→test→PR; alpha API | GA product, alpha API | [Jules](https://blog.google/innovation-and-ai/models-and-research/google-labs/jules/) |
| GitHub Copilot agent + Agent HQ | Issue → Actions sandbox → PR; Agent HQ orchestrates 1st/3rd-party agents | Async PR delivery + vendor-neutral orchestration | GA | [Agent HQ](https://github.blog/news-insights/company-news/welcome-home-agents/) |
| Cognition Devin (+ Devin Desktop) | Autonomous cloud engineer with its own VM; IDE (ex-Windsurf) | Hands-off delegation of well-scoped tickets | GA | [migration](https://www.digitalapplied.com/blog/windsurf-becomes-devin-desktop-ide-migration-2026) |
| Factory Droid | Enterprise agent platform; long-horizon Missions; governance/compliance | Enterprise autonomous implementation | Growth-stage | [Factory](https://factory.ai/news/terminal-bench) |
| Amazon Q Developer | Multi-file features on approval, testing, large-scale upgrades | Implementation + modernization in AWS stacks | GA | [pricing](https://aws.amazon.com/q/developer/pricing/) |
| Aider | OSS CLI pair-programmer with git integration, architect mode | Developer-in-the-loop edits; scriptable | Mature (Apache-2.0) | [comparison](https://www.codesota.com/agentic/openhands-vs-swe-agent) |
| SWE-agent / Mini-SWE-agent | Minimal reference agent harness (~100 LOC) | Research building block / model harness | Mature (MIT) | [Local AI Master](https://localaimaster.com/blog/openhands-vs-swe-agent) |

## Assemble vs build

The decision hinges on how much control, model-agnosticism, and governance you
need versus time-to-value.

- **Assemble (fastest):** if your team lives in GitHub, Agent HQ + Copilot coding
  agent already gives a vendor-neutral orchestration/governance layer running
  Claude/Codex/Google agents under one perimeter with `AGENTS.md` custom agents —
  issue → implement → test → PR with human review nearly for free (cost:
  usage-based unpredictability + GitHub lock-in). For async delegation, Jules is
  the most pipeline-friendly closed product (public, if alpha, API).
- **Build (recommended for a reusable, stack-agnostic, supervised system):** the
  embeddable primitives are the Claude Agent SDK, OpenAI Agents/Codex SDK, and
  especially the OpenHands Software Agent SDK. OpenHands is the strongest
  build-on-top foundation: MIT, explicitly model-agnostic, and — unlike the
  library-only Anthropic/OpenAI SDKs — ships its own sandbox, server, and
  deterministic replay.
- **Pragmatic hybrid:** build the orchestration/checkpoint/state layer yourself
  so you stay model-agnostic; wrap Claude Agent SDK and/or Codex as swappable
  execution backends behind it; standardize tools via MCP and agent-swap via ACP;
  keep human PR-review + permission gates as the supervised checkpoints.
- **Avoid** building your core on closed delegate products (Devin, Factory,
  Cursor, Amazon Q, Replit) — excellent point tools, little build-on-top surface,
  model/vendor lock-in, opaque costs.

## Fact-check corrections

Adversarial fact-check verdict: the structural thesis (bifurcation, Verified
saturation, harness-matters, only a few embeddable SDKs with OpenHands the
strongest open one, MCP/ACP interoperability) survives scrutiny; the single
material error is the Claude Agent SDK metering claim. Trust the map, not the
exact coordinates — re-check every benchmark %, price, and "beats-X" boast.

- **CRITICAL:** the Claude Agent SDK does **not** meter usage on a separate
  credit as of June 2026. Anthropic announced the split ($20/$100/$200 credit at
  API rates) but **paused it on 2026-06-15**; programmatic usage (Agent SDK,
  `claude -p`, GitHub Actions, third-party apps) still draws from normal
  Pro/Max/Team/Enterprise limits. The rename (claude-code-sdk → claude-agent-sdk)
  and provider-flexible auth remain true.
- Do not conflate Terminal-Bench versions. Factory's "Droid 58.8% > Claude Code
  43.2%" are Factory's own Sept-2025 TB v1 numbers; on the current TB 2.1 board a
  first-party CLI (Codex) is #1. Honest claim: the harness causes large (~10–20
  pt) swings, not "wrappers always beat first-party."
- The top Verified models (Mythos 5, Fable 5) are self-reported and partly
  export-suspended / non-runnable — quote the best *usable* model (Opus 4.8 ~88.6%
  Verified / 78.9% TB2.1) rather than the suspended toppers.
- SWE-bench Pro has three non-comparable numbers — always name the split
  (standardized public ~59% vs vendor-aggregate ~69% vs private ~17–47%).
- Jules' public API is **alpha/experimental** (max 3 keys, individual-account
  gated), not a stable GA embedding surface.
- The Nubank/Devin "100k implementations, 18 months → weeks" line is a vendor
  case study and narrower than stated (only specific business units finished in
  weeks). The Windsurf "~$250M Dec 2025" acquisition figure is unverified.

## Sources

- [SWE-bench Verified Leaderboard (Steel.dev)](https://leaderboard.steel.dev/leaderboards/swe-bench-verified/)
- [SWE-bench Pro (morphllm)](https://www.morphllm.com/swe-bench-pro) · [SWE-bench Pro Public (Scale)](https://labs.scale.com/leaderboard/swe_bench_pro_public) · [llm-stats: Pro](https://llm-stats.com/benchmarks/swe-bench-pro)
- [SWE-bench scores explained (CodeAnt)](https://www.codeant.ai/blogs/swe-bench-scores)
- [Claude Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Building agents with the Claude Agent SDK](https://claude.com/blog/building-agents-with-the-claude-agent-sdk)
- [OpenHands Software Agent SDK docs](https://docs.openhands.dev/sdk) · [arXiv 2511.03690](https://arxiv.org/html/2511.03690v1) · [Use any coding agent in OpenHands (ACP)](https://www.openhands.dev/blog/use-any-coding-agent-in-openhands-with-acp)
- [Jules (Google blog)](https://blog.google/innovation-and-ai/models-and-research/google-labs/jules/) · [Jules out of beta (TechCrunch)](https://techcrunch.com/2025/08/06/googles-ai-coding-agent-jules-is-now-out-of-beta/) · [Jules limits](https://jules.google/docs/usage-limits/)
- [Introducing Agent HQ (GitHub)](https://github.blog/news-insights/company-news/welcome-home-agents/) · [Agent HQ (VentureBeat)](https://venturebeat.com/ai/githubs-agent-hq-aims-to-solve-enterprises-biggest-ai-coding-problem-too)
- [Copilot usage-based billing](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/) · [Codex pricing](https://developers.openai.com/codex/pricing) · [AI coding pricing & ROI (getDX)](https://getdx.com/blog/ai-coding-assistant-pricing/)
- [Droid / Terminal-Bench (Factory)](https://factory.ai/news/terminal-bench) · [Factory (Latent.Space)](https://www.latent.space/p/factory)
- [Windsurf → Devin Desktop migration](https://www.digitalapplied.com/blog/windsurf-becomes-devin-desktop-ide-migration-2026)
- [Amazon Q pricing](https://aws.amazon.com/q/developer/pricing/) · [Autonomous coding solutions (Zencoder)](https://zencoder.ai/blog/best-autonomous-coding-solutions)
- [OpenHands vs SWE-agent (CodeSOTA)](https://www.codesota.com/agentic/openhands-vs-swe-agent) · [(Local AI Master)](https://localaimaster.com/blog/openhands-vs-swe-agent)
- [Coding agents comparison (Artificial Analysis)](https://artificialanalysis.ai/agents/coding) · [Terminal-Bench ranked (morphllm)](https://www.morphllm.com/ai-coding-agent)
