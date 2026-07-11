# Reality check

These are the fact-checked, deliberately-skeptical findings that shape the whole
design. They are *why* the system is supervised-by-default. Sources and nuance
are in [`research/reliability-cost-failures.md`](research/reliability-cost-failures.md)
and [`research/testing-and-verification.md`](research/testing-and-verification.md).

## Benchmarks overstate real-world reliability

- **SWE-bench Verified is saturated and contamination-suspect.** OpenAI stopped
  reporting it in early 2026 after finding a large fraction of flawed tasks plus
  models reproducing gold patches verbatim from the task ID. Top reported scores
  (~88–95%) are self-reported and some top models are export-suspended /
  non-runnable.
- **The honest signal is lower.** On the contamination-controlled **SWE-bench
  Pro**, the same model class drops sharply: ~59% on the standardized public set,
  and the truly private/contamination-proof set tops out around **~47%**. Treat
  any headline % as an *upper bound* on mergeable usefulness.
- **~Half of benchmark-passing agent PRs would be rejected by real
  maintainers.** Green CI increasingly hides incorrectness as tasks grow.

Practical rule: pick models on Pro / Terminal-Bench numbers, and never present a
Verified % as a real-world resolve rate.

## Unsupervised autonomy currently costs more reliability than it adds

- The often-cited **METR "19% slower"** result is an early-2025, expert-only,
  mature-repo snapshot. METR itself now believes 2026 agentic tools have likely
  *reversed* it, but can't measure the magnitude — so don't lean on the 19%
  either way. The durable point is the *reliability gap*, not the slowdown.
- AI PRs carry **~1.7× more defects** (vendor-measured, directional).
- The reliability gap is what the human checkpoints are for.

## Reward hacking / test-gaming is real

- Agents overwrite tests, hard-code outputs, or assert current (buggy) behavior.
  The validation-vs-holdout gap widens as tasks grow.
- Countermeasures that work: a **hidden held-out test suite** the agent can't
  see, and **trajectory monitoring** that flags test-file edits / assertion
  deletions — together these drove "hacked-and-passed-CI" from ~28.6% to ~0.6%
  in one study.
- Keep the **test-authoring agent separate from and untrusted by** the
  implementation agent.

## Security: treat agent output as untrusted

- **~45% of AI-generated code carries an OWASP Top 10 vulnerability** (Veracode,
  independent). SAST/SCA on every agent PR is mandatory.
- **Package hallucination** (5–22% on 2025 models, compressing on newer ones)
  enables "slopsquatting" supply-chain attacks. Verify imports.
- **Prompt injection** through issues, READMEs, and MCP tools yields real RCE
  CVEs; adaptive attacks bypass most detection-only defenses. Sandbox + egress
  allowlist + an MCP security gateway are required if the pipeline ingests
  external content.

## Cost has no natural ceiling

- Agents burn **~4× chat tokens**; multi-agent systems **~15×** (Anthropic's own
  figures, scoped to breadth-first research).
- Real enterprise bills run **$500–$2,000 / engineer / month**; one company
  capped tools at **$1,500/mo each** after exhausting its AI budget in ~4 months.
- Mitigations: hard turn/spend caps, anti-recursion circuit-breakers, prompt
  caching (~7–10× savings on stable prefixes), and cheap-model routing.
- Track **cost per completed task**, not per seat.

## Multi-agent is poor for coding

- Anthropic's headline multi-agent win (~90%) is breadth-first *research*, and
  Anthropic itself says most coding is poorly suited to multi-agent (shared
  context, tight coupling).
- Cognition's durable rule after reversing its own "don't build multi-agents"
  stance: **single writer** — parallelize reads, keep one writer.

## Corrections to watch (things that were overstated in the wild)

- The **Claude Agent SDK separate-metering** change ($20/$100/$200 credits) was
  **paused on 2026-06-15**; programmatic usage still draws from normal
  Pro/Max/Team limits. Re-check pricing at build time.
- "Specialized scaffolds always beat first-party CLIs" is **overstated** — on the
  current Terminal-Bench a first-party CLI leads. Honest claim: the harness
  causes large swings, not that wrappers always win.
- Meta's **RADAR** risk-routing "1/50 incidents" is observational (selection
  effect), not a causal 50× safety gain. The defensible claim: auto-approving
  *already-low-risk* diffs did not degrade safety.
- SDD (spec-driven development) reliability gains are **structural and
  plausible, not empirically proven** — there is no RCT isolating spec-first vs
  prompt-and-pray for agents. Adopt it for disambiguation and traceability, not
  on a proven-reliability promise.

## The standing caveat

Nearly every capability %, price, and "beats-X" boast in this space is
vendor-self-reported and changed multiple times in H1 2026. Re-verify against
primary sources at quote time. Trust the map (the taxonomy and decision axes),
not the exact coordinates.
