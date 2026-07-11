# Spec — <feature name>

A spec is the source of truth an agent implements against — not the chat history.
Keep it durable and version-controlled. This maps to gate 1 (approve spec). When
this is signed off, the agent proceeds to the plan.

> Tip: this is a lightweight template. For a full spec-driven flow, generate this
> with GitHub Spec Kit (`/specify`) or OpenSpec and keep the artifacts in-repo.

## Problem / motivation

Who has the problem, and what happens today without this change. One paragraph.

## Goals

- <goal 1>
- <goal 2>

## Non-goals

Explicitly out of scope, so the agent doesn't over-build.

- <non-goal 1>

## Acceptance criteria (testable)

Write each as a condition that maps directly to a test. Prefer EARS-style
phrasing ("When <trigger>, the system shall <response>"). Every criterion here
becomes at least one test at gate 3.

- [ ] When <trigger/condition>, the system shall <observable behavior>.
- [ ] When <error condition>, the system shall <safe/failure behavior>.
- [ ] <data/edge case> is handled: <expected result>.

## Constraints

- Performance / limits: <...>
- Compatibility / migrations: <backward-compatible? data migration needed?>
- Security / privacy: <data handled, authz, PII>

## Blast radius

- Reversibility: <trivially reversible / behind a flag / hard to undo>
- Risk tier: <low / medium / high> — drives the review routing at gate 4.
- Surfaces touched: <auth / payments / data model / public API / none>

## Open questions

Anything the agent should ask a human before planning. Resolve these at the spec
gate, not mid-implementation.

- <question 1>
