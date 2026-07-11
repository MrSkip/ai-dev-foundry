---
name: foundry-slice
description: Ship one vertical slice through the AI Dev Foundry 5-gate loop — spec → plan → tests-first → implement → PR. Use for any feature or change in a foundry-run project — triggers like "next slice", "ship X", "add feature Y", "run the loop". Enforces hard gate stops - never plans before spec approval, never implements before the tests are approved.
---

# Foundry: ship a slice

One slice = one session = one PR. Single writer — no parallel implementation
agents. Gates are hard stops: present, wait for approval, only then proceed.
Budget ~30–40 min of the user's total attention across all gates.

## The loop

1. **Gate 1 — spec.** If this slice has no approved spec in `specs/`, run the
   `foundry-spec` flow now. STOP for approval.
2. **Gate 2 — plan.** Enter plan mode. Produce the design and an ordered task
   list where every task links to an acceptance criterion (a task with no
   criterion is scope creep — cut it or amend the spec). STOP for approval.
3. **Tests first.** Write failing tests that encode each acceptance
   criterion. Never modify existing tests without explicitly flagging it —
   tests are the executable spec.
4. **Gate 3 — tests.** Show the user the *tests-only* diff plus the (red) run
   output. STOP for approval. This is the user signing off that the tests
   truly encode the spec.
5. **Implement to green.** Code until lint, typecheck, tests, and the
   security scan all pass. If a test seems wrong, flag it and stop — never
   weaken or delete it to get green.
6. **Gate 4 — PR.** Branch → push → open a PR whose description links each
   change to its acceptance criterion and includes verification evidence
   (actual command output, not claims). The user reviews the diff — at solo
   scale, every diff.
7. **After merge.** Confirm the deploy (or auto-deploy) succeeded. If the
   project tracks KPIs, log: lead time, human minutes spent, any gate
   rejections.

## Failure handling

- A gate rejection means revise and re-present at the *same* gate — never
  proceed past a rejection, never "fix it later".
- If any gate artifact blows its review budget (spec >1 page, plan >~10
  tasks, PR diff painful to read), the slice is too big: split it and take
  the first half back to gate 1. Shrink the slice, never skip the gate.
- On repeated CI failure, report the actual output and stop rather than
  looping — the user decides whether the plan or the tests were wrong.
