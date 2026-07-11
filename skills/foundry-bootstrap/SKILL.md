---
name: foundry-bootstrap
description: Day-1 bootstrap of a brand-new project per the AI Dev Foundry greenfield playbook — scaffold the repo, AGENTS.md/CLAUDE.md, toolchain, CI with required checks, enforcement hooks, walking skeleton, first deploy. Use when starting a new repo from an approved spec — triggers like "bootstrap the project", "scaffold this", "day 1", "set up the new repo".
---

# Foundry: greenfield bootstrap

Turn an approved gate-1 spec into a repo where every pipeline stage already
runs. Target: one session, exit criterion met.

**Precondition:** an approved spec exists. If not, run the `foundry-spec`
flow first — do not scaffold from a verbal idea.

Read first:
- `~/Documents/Projects/ai-dev-foundry/docs/05-greenfield-playbook.md`
- `~/Documents/Projects/ai-dev-foundry/templates/` (AGENTS.md, CLAUDE.md)

## Steps

1. **Stack.** Propose the most agent-legible mainstream stack that fits the
   spec (typed, well-documented, fast deterministic toolchain — e.g.
   TypeScript/Next.js or Python/FastAPI + uv + ruff + pyright). One
   confirmation from the user, then proceed.
2. **Scaffold.** `git init`; fill `AGENTS.md` from the template with *real,
   verified* commands (no placeholders left); add `CLAUDE.md` importing it;
   copy the approved spec into `specs/`.
3. **Toolchain.** Formatter, linter, typechecker, test runner installed; run
   each documented command and confirm it actually works.
4. **Walking skeleton.** The thinnest end-to-end pipe through every layer
   (UI → logic → storage), covered by one real test, green.
5. **CI.** Lint + typecheck + tests + SAST/SCA (e.g. `pip-audit`/`bandit` or
   `npm audit`/semgrep) on every PR. Tell the user which repo settings need
   their click: required checks, branch protection (no direct pushes to
   `main`), no self-approval.
6. **Enforcement hooks, not prose.** Add `.claude/settings.json` in the
   target repo: a `PreToolUse` hook that requires confirmation on edits to
   test files, and a deny/ask rule for `git push` to `main`. Verify the
   syntax against current Claude Code hooks docs at write time.
7. **Deploy the skeleton to production now** (any PaaS with atomic deploys).
   Document the deploy command in `AGENTS.md`. Do not defer this step.
8. **Exit check.** A fresh agent could: clone → read `AGENTS.md` → run every
   documented check → get an unambiguous green/red. Verify by actually
   running the commands, then report results with evidence.

## Report back

What was scaffolded, the verified command outputs, and the short list of
actions only the user can do (create the remote repo, PaaS account, flip
branch-protection settings).
