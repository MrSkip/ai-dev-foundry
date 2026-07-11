# 0002 — Deliver the framework as harness assets (skills + templates), not an app

- Status: accepted
- Date: 2026-07-11
- Context: making the foundry usable — how should "the framework" be invoked
  from target projects?

## Decision

Operationalize the foundry as **Claude Code harness assets**: three personal
skills (`foundry-spec`, `foundry-bootstrap`, `foundry-slice`) plus the
existing `templates/`. Skills are version-controlled in this repo under
`skills/` and symlinked into `~/.claude/skills/` so they trigger in any repo
on this machine. No custom agents, no orchestrator code, no app.

## Rationale

1. **Consistent with [0001](0001-assemble-over-build.md):** the durable
   assets are prompts, specs, and templates — not runtime code. Skills are
   exactly that: markdown, cheap to rewrite when models improve.
2. **The gates become executable instead of aspirational.** Prose guidance
   drifts; a skill invoked as a slash command re-loads the gate discipline
   into context at the moment it matters.
3. **Symlinking keeps one source of truth** — edits here are live everywhere,
   and the git history of `skills/` is the change record.
4. **No custom agents yet**, per the single-writer principle: the
   test-author/implementer separation of duties is deferred to Phase 3
   (headless runs), where it earns its cost. Until then gate 3 (human reviews
   the tests-only diff) covers it.
5. **No hooks in this repo** — a markdown repo has nothing to enforce.
   Enforcement hooks belong in target projects; the bootstrap skill installs
   them there.

## Consequences

- **Positive:** framework usable today in any repo; zero infrastructure;
  nothing to maintain but markdown.
- **Negative / accepted:** skills reference this repo by absolute path
  (single-machine assumption); skill/doc drift is possible — mitigated by the
  convention in [`CLAUDE.md`](../CLAUDE.md) (edit one → check the other).
- **Revisit if:** multi-machine or team use (package as a Claude Code
  plugin), or Phase 3+ (headless orchestration per the rollout plan).
