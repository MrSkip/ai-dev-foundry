# CLAUDE.md — template

Claude Code reads `CLAUDE.md` automatically. Keep the durable, portable rules in
`AGENTS.md` and let this file import them, so the same knowledge serves every
agent and you avoid drift between two files.

---

@AGENTS.md

## Claude-specific notes

Anything that is Claude Code-specific and does not belong in the portable
`AGENTS.md` — for example:

- Preferred subagents / skills for this repo.
- Which commands are safe to auto-approve vs must ask (mirror this in your
  permission settings / hooks — prose alone does not enforce it).
- Plan-mode expectations: "always produce a plan and stop for approval before
  writing code for anything beyond a one-line fix."

## Working style in this repo

- Explore → plan → implement → verify → commit. Do not skip the plan gate.
- Prefer reading the exemplar files named in `AGENTS.md` over guessing
  conventions.
- Provide evidence, not assertions: after a change, run the checks and paste the
  result rather than claiming it passes.
- Keep changes small and reviewable; one logical change per PR.

## Enforcement lives in hooks, not here

Reminders in this file drift after ~15 tool calls. Anything that must always
happen (block edits to test files without approval, run the security scan,
prevent pushes to `main`) belongs in a `PreToolUse`/`Stop` hook or CI check, not
in this prose.
