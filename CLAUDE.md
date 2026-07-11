# CLAUDE.md — ai-dev-foundry

This repo is a **knowledge base + framework**, markdown only — no app code, no
build, no tests. It designs a supervised AI dev pipeline and ships the assets
to run it (`templates/`, `skills/`).

## Map

- `docs/00`–`05` — synthesized design. Read `00-overview.md` first;
  `05-greenfield-playbook.md` is the "start a new project" path.
- `docs/research/` — the cited evidence layer. Each file ends with
  **Fact-check corrections** — the load-bearing part.
- `decisions/` — ADRs (`NNNN-slug.md`). New significant decision → new ADR.
- `templates/` — copy-into-target-project starting points. `templates/stacks/`
  holds per-stack packs (toolchain configs, hooks, skeleton, conventions)
  consumed by `foundry-bootstrap`; packs are extracted from shipped
  projects, never speculative (ADR 0003).
- `skills/` — Claude Code skills, symlinked into `~/.claude/skills/` so they
  work in any repo: `foundry-spec`, `foundry-bootstrap`, `foundry-slice`.
- `PROJECTS.md` — registry of bootstrapped projects; `foundry-bootstrap`
  appends a row here (and stamps provenance in the target repo).
- `examples/` — worked examples.

## Conventions

- **Carry corrections forward.** When editing a synthesis doc (`docs/0x`),
  check the corresponding research file's "Fact-check corrections" — hedges
  must not be lost in summarization.
- **Volatile numbers carry a hedge** and a freshness expectation (see README
  "Freshness"). Never state a benchmark %, price, or "beats-X" claim as
  timeless fact.
- **Skills and docs must not drift apart.** A skill operationalizes a doc
  (`foundry-slice` ↔ `05-greenfield-playbook.md` + `checkpoint-policy.md`).
  If you edit one, check the other. Skills are live globally via symlink —
  an edit here takes effect in every session on this machine.
- "CI" for this repo is coherence: relative links resolve, the README nav
  table matches the actual files, doc numbering stays gapless.
