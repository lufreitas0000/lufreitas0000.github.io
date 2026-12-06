---
id: "log-2026-11-09-abstract-gov"
title: "Risk Is Not File Size: Two-Dimensional Delegation, Scientific Circuit Breakers, and Byte-Prefix Quota Accounting"
subtitle: "Separating workflow role from scientific risk, halting blind retries on physical invariant failures, and keeping quota telemetry truncation-safe"
date: "2026-11-09"
revised_at: "2026-12-06"
event_date: "2026-11-09"
publish_after: "2026-11-09"
embargo_days: 0
embargo_status: "published"
order: 100
visible: true
kind: "daily-log"
domain: "abstract-gov"
thread_id: "abstract-governance"
lang: "en"
evidence_status: "expository-synthesis"
tags:
  - "daily-log"
  - "abstract-gov"
  - "risk-classification"
  - "circuit-breaker"
  - "quota-governance"
keywords:
  - "Rule 09 model risk and delegation"
  - "W1-W4 workflow roles"
  - "R0-R3 scientific risk matrix"
  - "differentiated scientific circuit breaker"
  - "exact byte-prefix snapshot accounting"
  - "project-governance PR #1"
figures:
  - src: "../../assets/img/daily-log/2026-11-09-abstract-gov-risk-matrix-and-snapshots.svg"
    alt: "Two-panel parchment diagram illustrating Rule 09 and bounded quota governance: top panel displays the orthogonal W1–W4 workflow role by R0–R3 scientific risk matrix, contrasting a 200-line plotting boilerplate script (R0) against a one-line Fourier sign, Majorana normalization, or gauge projection rule (R3), paired with the differentiated circuit breaker allowing up to 2 mechanical repair attempts versus 0 blind changes on physical invariant failures; bottom panel contrasts enforceable OS and admission hard gates against behavioral prompt guidance alongside exact byte-prefix snapshot coverage preserving quota history across truncation or divergence."
    kind: "labeled-svg"
    caption: "Top: orthogonal workflow-role by scientific-risk delegation matrix and differentiated circuit breaker (at most 2 mechanical repairs versus 0 blind edits on physical invariants). Bottom: strict separation of enforceable technical controls from behavioral prompt guidance, paired with exact byte-prefix snapshot accounting."
summary: "In theoretical physics code, a 200-line plotting script is low-risk boilerplate while a one-line Fourier sign or Majorana normalization edit can silently corrupt every theorem. Separating workflow role from scientific risk and enforcing a zero-blind-guess circuit breaker protects physical invariants under finite AI budgets."
---

Once [Living Hypothesis Contracts](log-2026-11-07-abstract-gov.html) locked how numerical conjectures are pre-registered and falsified, a practical operational bottleneck surfaced across my AI-assisted research workflows. Under finite model quotas—sharpened by Google Jules's transition to read-only mode on November 11 and full shutdown on December 31, 2026—how should a scientific workspace route tasks across different AI models and local runners without either wasting scarce reasoning budgets on boilerplate or letting cheap retry loops quietly corrupt mathematical definitions?

Integrating bounded quota governance into my shared rule repository (`project-governance`) exposed three seductive shortcuts that fail silently in scientific software:

1. **Diff size is not scientific risk.** Naive task routers judge difficulty by file extension or line count, treating small patches as safe. In theoretical physics, the reverse is often true: a single-line sign change in a Fourier transform, Majorana normalization, or gauge projection rule carries maximal mathematical risk ($R_3$), whereas a $200$-line plotting script reading an unchanged benchmark table is purely mechanical ($R_0$).
2. **Prompt rules are not security boundaries.** Written instructions in a subagent prompt cannot substitute for operating-system enforcement; in practice, subagents inherit the parent process's OS sandbox and require real technical hard gates for network and credential isolation.
3. **Approximate quota logs lose history silently.** Naive usage trackers that estimate coverage from token counts or file lengths break whenever provider session logs truncate or diverge, unless they verify exact literal byte-prefix continuity.

**Rule 09 (Model Risk and Delegation)** resolves these traps with an **orthogonal role-by-risk matrix** paired with a **differentiated scientific circuit breaker**:

$$\begin{aligned}
\text{Task Class} &\in \{W_1\text{ Spec},\; W_2\text{ Impl},\; W_3\text{ Mech},\; W_4\text{ Audit}\} \times \{R_0,\; R_1,\; R_2,\; R_3\}, \\[4pt]
\text{Repair Budget} &=
\begin{cases}
  \le 2\text{ attempts} & (\text{syntax, import, type, or transcription typo; contract fixed}), \\
  0\text{ blind changes} & (\text{symmetry, conservation law, or analytical-limit failure}).
\end{cases}
\end{aligned}$$

Here $W_1$–$W_4$ distinguish *what kind of work* is happening (specification, implementation, mechanical chores, or independent audit), while $R_0$–$R_3$ classify *how deeply a mistake could corrupt physical or mathematical meaning*. Whenever a physical invariant fails—such as Hermiticity, a conservation law, or a known exact limit—the automated worker must halt immediately with zero blind guesses: no flipping factors of $2$ or $-1$, no mutating definitions, and no loosening numerical tolerances just to turn a test green.

Alongside the circuit breaker, the design cleanly separates **enforceable hard gates** (pre-call quota reservation caps, zero automatic fallback to paid APIs, and OS namespace sandboxing that is never disabled on model-generated code) from **behavioral guidance** checked by human and independent-referee oversight, while grounding quota history in **exact byte-prefix extension** over read-only provider logs. During isolated worktree verification, the packaged governance tests, concurrency probes, hub regressions, and a 61-log replay passed cleanly, while transparently recording that tests requiring local loopback HTTP servers fail inside the network-disabled sandbox—explicitly refusing to misreport a partial run as a full-suite pass.

Wiring these risk tiers across every research repository immediately protects the core physics tracks: [kitaev-mf](kitaev-mf.html) (Majorana mean-field solver) and `kitaev-walk-geometry` (honeycomb spectral geometry) guard high-risk Hamiltonian and flux-phase edits behind independent analytical limits; [bosonize-lean](bosonize-lean.html) (finite-lattice bosonization in Lean 4) reserves top-tier scrutiny for specification locking and non-vacuity witnesses; and `jw-and-gauge-field` (lattice Jordan–Wigner gauge transformations) shields sign conventions from blind repair loops.

<details class="kmf-figure-provenance">
<summary>Repository provenance and verification summary</summary>
<p><strong>Origin:</strong> Enacted in <code>project-governance</code> PR <code>#1</code> (<code>33ab0c2</code>, commit <code>4217246</code>: <code>core/09_model_risk_and_delegation.md</code>, <code>doc/governance/quota-governance-20261109.md</code>, <code>templates/bootstrap.py</code>). Isolated verification: <code>33/33</code> packaged tests, <code>9/9</code> boundary/concurrency probes, <code>10/10</code> hub regressions, <code>61</code>-log smoke replay (<code>38</code> failures and <code>8</code> errors in <code>144</code> full <code>agentctl</code> tests matched the network-disabled loopback baseline).</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-07-abstract-gov.html">Pre-Registering Refutation</a> · Next: <a href="log-2026-11-26-abstract-gov.html">Why Shorter Is Not Clearer</a>.</p>
</details>
