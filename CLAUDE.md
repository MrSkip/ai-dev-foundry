# CLAUDE.md — ai-dev-foundry

This repo is a **knowledge base + framework**. It designs a supervised AI dev
pipeline and ships the assets to run it (`templates/`, `skills/`). Almost all
of it is markdown; the exception is `templates/stacks/`, where the packs ship
runnable toolchain files, hooks, and a walking skeleton — those are verified
by `scripts/pack-smoke.sh` (see CI below), not written by hand and hoped for.

## Map

- `docs/pipeline.md` — the operational front door: what happens at each of the
  seven stages, which asset does it, and what is actually built vs. deferred.
  Keep its status table honest; a stage described as running must really run.
- `docs/00`–`05` — synthesized design (numbering is historical, with gaps).
  `05-greenfield-playbook.md` is the "start a new project" path; the rest is
  background that justified the design.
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
- **The guide stays project-neutral; the evidence layer stays concrete.**
  Anything reusable — `docs/`, `templates/`, `skills/` — must read the same
  whether or not any particular project exists: no project names as running
  examples, no paths into a sibling repo. Concrete project names belong in
  `PROJECTS.md`, `decisions/` (history, never rewritten), `examples/` (when
  archived as a case study), and a pack's provenance line. This is the mirror
  of the rule `foundry-bootstrap` enforces outward — a bootstrapped repo must
  never reference foundry paths either. Each side has to survive the other
  being deleted (ADR 0004).
- "CI" for this repo is coherence — relative links resolve, the README nav
  table matches the actual files, no doc claims a capability that isn't
  built — plus one real
  check: `.github/workflows/pack-smoke.yml` runs `scripts/pack-smoke.sh`,
  which materializes a stack pack the way `foundry-bootstrap` does and runs
  its six commands. Run it locally before touching anything in
  `templates/stacks/`.
