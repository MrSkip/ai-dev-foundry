# 0004 — The reusable layer is project-neutral; the evidence layer is concrete

- Status: accepted
- Date: 2026-07-30
- Context: the foundry's docs used one bootstrapped project as the running
  example throughout. That project then changed shape, and the guide kept
  describing what it used to be — the greenfield playbook advertised a
  "worked example" whose description no longer matched the repo, and the
  README linked an example file that its own first line marked superseded.
  The coupling, not the naming, was the defect.

## Decision

Split the repo into two layers with opposite rules.

**Reusable layer** — `docs/`, `templates/` (including `templates/stacks/`),
`skills/`. Must read identically whether or not any particular project
exists. No project as a running example, no paths into a sibling repo, no
"see how X did it". Illustrations are generic.

**Evidence layer** — `PROJECTS.md`, `decisions/`, `examples/`, and the
provenance line at the top of each stack pack's README. Names real projects,
with dates. Never scrubbed; ADRs record what was true when decided.

The test for either side: **delete the other and see what breaks.** Deleting
every bootstrapped project must leave the guide fully readable; deleting the
foundry must leave every bootstrapped repo buildable. That second direction
is the self-containment rule `foundry-bootstrap` already enforces outward —
this ADR is the same rule pointed inward.

## Rationale

- **Coupling makes docs rot silently.** A guide that narrates a live project
  is wrong the moment that project pivots, and nothing fails — the reader
  simply gets a confident, stale story.
- **The evidence is load-bearing and must stay.** [ADR
  0003](0003-stack-packs.md) says packs are "extracted, never speculative".
  That claim is only falsifiable if the extraction names its source and date.
  Scrubbing project names in the name of abstraction would turn a checkable
  rule into a slogan — which is why the split runs along *dependency*, not
  along *mention*.
- **The generic guide is the product.** The pipeline is meant to serve ≥2
  projects (Phase 4). A guide written around project #1 quietly makes
  project #2 a second-class citizen.

## Consequences

- **Positive:** docs stop rotting when a project pivots; the abstraction claim
  is enforceable by reading, not taste; new projects read the guide as being
  about them.
- **Negative / accepted:** worked examples get less vivid — a named real
  system is more convincing than "an existing app". Mitigated by keeping
  `examples/` as the place where concrete case studies are allowed, provided
  they are archived snapshots rather than descriptions of a moving target.
- **Revisit if:** a genuinely finished project produces a case study worth
  narrating end to end. That belongs in `examples/`, dated and frozen — never
  woven back into `docs/`.
