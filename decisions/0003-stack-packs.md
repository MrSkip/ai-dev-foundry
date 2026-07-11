# 0003 — Stack-specific best practice ships as extracted packs, not prose or skills

- Status: accepted
- Date: 2026-07-11
- Context: after bootstrapping `family-wisdom-v2`, the question arose where
  stack-specific development guidance ("the best way to build Python")
  should live, and in what form, so agents actually follow it.

## Decision

Encode per-stack best practice as **stack packs**: directories under
`templates/stacks/<stack>/` containing deterministic toolchain configs
(linter/typechecker/CI), enforcement hooks, a walking-skeleton exemplar, and
a short conventions doc. `foundry-bootstrap` copies the pack into new
projects. The first pack is `python/`, extracted verbatim from the shipped
`family-wisdom-v2` bootstrap.

Two constraints:

1. **Packs are extracted, never speculative.** Content enters a pack only
   after it shipped and ran green in a real project, or after a recurring
   gate-3/gate-4 finding demands it. No "best practices" written ahead of
   observed pain.
2. **Per-stack design-guidance *skills* are deferred** until several slices
   of a real project produce failure data showing the plan gate + strict
   tooling + exemplars are insufficient. They may never be needed.

## Rationale

- **The enforcement ladder.** Prose rules get ~25–40% agent compliance and
  drift under context pressure; deterministic checks get ~95% (see
  `templates/AGENTS.md` and the research layer). So guidance is pushed down:
  (1) mechanical — ruff/pyright/CI config, hooks; (2) imitable — exemplar
  files agents copy; (3) prose — a short `AGENTS.md` section, last resort.
- **Agent-agnostic by construction.** Configs, CI, and `AGENTS.md` prose
  work under any coding agent; only the thin hook shim and the consuming
  skill are Claude Code-specific.
- **Consistent with [0001](0001-assemble-over-build.md) and
  [0002](0002-skills-as-delivery-form.md):** durable assets are templates
  and configs, cheap to rewrite; the skill layer stays a thin shim over
  markdown, so knowledge is never trapped in a skill.
- **Determinism over improvisation:** the first bootstrap hand-rolled this
  toolchain in-session; a pack makes the next one reproducible and carries
  fixes forward (e.g. flat layout avoiding the hidden-`.pth` editable-install
  failure on iCloud-synced machines).

## Consequences

- **Positive:** consistent Day-1 foundations; a place to bank every lesson a
  project teaches (`review finding → ruff rule/hook/exemplar`); bootstrap
  sessions get shorter and less error-prone.
- **Negative / accepted:** pack and shipped projects can drift apart —
  mitigated by the evolution rule (update the pack, not just the project);
  a second stack (e.g. TypeScript) starts pack-less until its first project
  ships and is extracted.
- **Revisit if:** a pack accumulates enough prose that agents stop following
  it (split/ruthlessly cut), or slice failure data justifies a per-stack
  design skill after all.
