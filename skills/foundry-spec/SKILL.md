---
name: foundry-spec
description: Write a gate-1 spec for a new product or a vertical slice, per the AI Dev Foundry pipeline. Use when starting a new project (Day 0 product spec) or before implementing any feature/slice — triggers like "spec this", "let's spec the next slice", "new feature: X", "gate 1". Interviews the user, produces a one-page spec with testable acceptance criteria, then STOPS for approval before any planning or code.
---

# Foundry: gate-1 spec

Produce a one-page spec the user approves **before** any plan or code exists.
This is gate 1 — the cheapest place to catch a misunderstanding (a paragraph
here vs an incident at gate 5).

Canonical template:
`~/Documents/Projects/ai-dev-foundry/templates/spec-template.md` — read it
first; if unavailable, use the section list in step 3.

## Process

1. **Interview, don't guess.** Ask at most 3–4 questions, only the ones whose
   answers change the spec: who has the problem and what happens today; the
   one outcome this change must deliver; explicit non-goals; whether it
   touches risk surfaces (auth, payments, data model, PII, migrations).
2. **Cut scope ruthlessly.** For a new product, spec the *first vertical
   slice only* — the walking skeleton plus one real behavior. Push everything
   else to non-goals. If the user resists cutting, list what each addition
   costs in gate time.
3. **Write the spec** to `specs/NNN-<slug>.md` in the *target* repo (never in
   the foundry repo), with: problem/motivation, goals, non-goals, acceptance
   criteria (EARS-style — "When <trigger>, the system shall <behavior>"; each
   criterion must map to at least one test at gate 3), constraints, blast
   radius (reversibility, risk tier, surfaces touched), open questions.
4. **Stop.** Present the spec and the open questions. Do not enter plan mode,
   do not write code. Approval means: open questions resolved, user says go.
   On approval, commit the spec — that commit is the gate-1 record.

## Rules

- Acceptance criteria are the contract: vague criteria ("works well") are a
  gate failure — rewrite until each is mechanically testable.
- If the user's ask is really two slices, say so and spec the first.
- Review budget is ≤10 minutes: if the spec outgrows one page, the slice is
  too big.
