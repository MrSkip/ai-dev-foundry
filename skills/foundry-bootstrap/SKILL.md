---
name: foundry-bootstrap
description: Interactive Day-1 bootstrap of a brand-new project per the AI Dev Foundry greenfield playbook — asks the setup questions (remote/visibility, stack, deploy timing), scaffolds the standard foundation (AGENTS.md/CLAUDE.md, toolchain, CI with required checks, enforcement hooks, walking skeleton), creates the GitHub remote via gh when available, deploys, and registers the project in the foundry. Works from an approved spec, or spec-less in foundation mode. Triggers - "bootstrap the project", "scaffold this", "new project", "day 1", "set up the repo".
---

# Foundry: greenfield bootstrap

Turn an idea (ideally an approved gate-1 spec) into a repo where every
pipeline stage already runs — the same standard foundation every foundry
project starts from. Target: one session.

Read first:
- `~/Documents/Projects/ai-dev-foundry/docs/05-greenfield-playbook.md`
- `~/Documents/Projects/ai-dev-foundry/templates/`
- `~/Documents/Projects/ai-dev-foundry/templates/stacks/` — the stack packs;
  read the chosen stack's pack README before scaffolding.

Two modes:

- **Spec mode** (preferred): an approved spec exists; the walking skeleton is
  the thinnest end-to-end slice from that spec.
- **Foundation mode**: no spec yet. Scaffold everything generic; the walking
  skeleton is a healthcheck pipe (app boots, one real end-to-end test proves
  it). Gate 1 then happens before the *first feature slice* — record that in
  `specs/README.md` so it can't be silently skipped.

## 1 — Preflight + interview

- Get the project **name** and a **one-line purpose** from the conversation;
  ask plainly if missing.
- Check `gh auth status` to learn whether GitHub is available.
- Ask the setup questions in **one round** (use AskUserQuestion when
  available; give a recommendation per question):
  1. **Remote**: GitHub private / GitHub public / local-only for now. Offer
     GitHub options only if `gh` is authenticated. If public, settle the
     license in the same breath.
  2. **Stack**: recommend the most agent-legible mainstream stack for the
     idea (typed, well-documented, fast deterministic toolchain — e.g.
     Python + uv + ruff + pyright + pytest, or TypeScript/Next.js +
     vitest); offer 1–2 sane alternatives. Prefer a stack that has a pack
     in `templates/stacks/` and say so in the recommendation.
  3. **Deploy**: production deploy today (playbook default — recommend it)
     or defer. If deferred, record deploy as the first open task and state
     what deferring risks (retrofitting deploy later is where side projects
     die).

## 2 — Scaffold the standard foundation

In a **new sibling directory** (never inside the foundry repo):

- `git init`; `.gitignore` for the stack; `README.md` with the one-liner.
- `AGENTS.md` from the template — every command real and verified by the end
  of step 3; no placeholders left at exit.
- `CLAUDE.md` importing `AGENTS.md`.
- `specs/`: the approved spec if one exists; otherwise `specs/README.md`
  stating "gate 1 pending — no feature slice before an approved spec".
- `docs/checkpoint-policy.md` **copied** from the foundry templates
  (self-containment rule below).

## 3 — Toolchain, skeleton, CI, hooks

- **If `templates/stacks/<stack>/` exists, use the pack**: copy its files to
  the targets listed in the pack README, fill every slot it names (project
  name, description, module rename), and distill its `conventions.md` into
  the target `AGENTS.md` Conventions section. Do not hand-roll what the
  pack provides. Only for a stack without a pack: scaffold by hand — then
  extract the result into a new pack afterward (ADR 0003).
- Toolchain per the chosen stack: formatter, linter, typechecker, test
  runner — run each documented command and confirm it actually works.
- Walking skeleton per mode (foundation mode: the pack's skeleton, renamed),
  covered by one real test, green.
- CI on every PR: lint + typecheck + tests + SAST/SCA, as required checks.
- Enforcement hooks in the new repo's `.claude/settings.json`: confirm-on-
  edit for test files, deny/ask for pushes to `main`. Packs ship these
  pre-verified; if writing hooks fresh, verify the syntax against current
  Claude Code hooks docs at write time — do not trust memory.

## 4 — Remote (if chosen)

- `gh repo create <name> --private|--public --source=. --push`. The user's
  visibility answer in the interview is the approval to create it — do not
  create a remote they didn't ask for.
- Attempt branch protection / required status checks via `gh api`. If the
  plan or permissions block it (common for private repos on free plans),
  say so plainly, fall back to hooks + discipline, and list the manual
  toggles for later.

## 5 — Deploy (if chosen)

- Deploy the skeleton to a PaaS with atomic/immutable deploys; document the
  exact deploy command in `AGENTS.md`.

## 6 — Register with the foundry (the two-way link)

- In the **new repo**: a Provenance line in `README.md` — "Bootstrapped by
  [ai-dev-foundry] at commit `<hash>` on `<date>`."
- In the **foundry repo**: append a row to `PROJECTS.md` (project, path,
  remote, bootstrapped date, foundry commit, status) and commit it there.

## 7 — Exit check + report

- A fresh agent could: clone → read `AGENTS.md` → run every documented
  check → get an unambiguous green/red. Verify by actually running the
  commands, not by asserting.
- Report: what was scaffolded, verified command outputs, which mode ran,
  and the short list of actions only the user can do (tokens, PaaS account,
  plan-limited repo settings).

## Rules

- **The target repo is self-contained**: copy foundry assets in; never
  reference foundry paths from the new project — clones and CI must work
  without this machine.
- Nothing outward-facing beyond what the interview approved.
- No placeholder left behind: if a value is unknown, ask or cut the
  feature — don't scaffold TODOs.
