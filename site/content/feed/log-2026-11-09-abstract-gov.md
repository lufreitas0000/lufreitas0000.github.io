---
id: "log-2026-11-09-abstract-gov"
title: "Risk Is Not File Size: Two-Dimensional Delegation, Scientific Circuit Breakers, and Byte-Prefix Quota Accounting"
subtitle: "Enacting Rule 09 (W1–W4 × R0–R3) and truncation-safe snapshot telemetry in project-governance PR #1"
date: "2026-11-09"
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
    alt: "Two-panel parchment diagram illustrating Rule 09 and bounded quota governance in project-governance PR #1 (4217246, merged in 33ab0c2): top panel displays the orthogonal W1–W4 workflow role by R0–R3 scientific risk matrix, contrasting a 200-line plotting boilerplate script (R0) against a one-line Fourier sign, Majorana normalization, or gauge projection rule (R3), paired with the differentiated circuit breaker allowing up to 2 mechanical repair attempts versus 0 blind changes on physical invariant failures; bottom panel contrasts enforceable OS and admission hard gates against behavioral prompt guidance alongside exact byte-prefix snapshot coverage preserving quota history across truncation or divergence."
    kind: "labeled-svg"
    caption: "Top: Rule 09's orthogonal `W1–W4 × R0–R3` delegation matrix (`core/09_model_risk_and_delegation.md`, commit `4217246`, PR `#1` `33ab0c2`) and differentiated circuit breaker (`<= 2` mechanical fixes vs. `0` blind edits on physical invariants). Bottom: strict separation of enforceable technical controls from behavioral guidance, paired with exact byte-prefix snapshot accounting (`doc/governance/quota-governance-20261109.md`)."
summary: "Merging PR #1 in project-governance (33ab0c2, commit 4217246) enacted Rule 09—classifying autonomous research work along orthogonal workflow roles (W1–W4) and scientific risk levels (R0–R3), imposing a zero-blind-guess circuit breaker on physical invariant failures, and grounding quota observation in exact byte-prefix snapshot accounting."
---
Two days after Rule 08 locked how numerical conjectures are pre-registered and falsified, a practical bottleneck surfaced across our multi-agent research workflows. Under finite model quotas—sharpened by Google Jules's announced transition to read-only mode on November 11 and full shutdown on December 31, 2026—how should a scientific repository route tasks across heterogeneous models and local runners without either burning high-capacity budgets on boilerplate or letting cheap retries corrupt mathematical definitions?

Integrating bounded quota governance in `project-governance` PR `#1` (`33ab0c2`, commit `4217246`) exposed three seductive shortcuts that fail silently in scientific software. First, naive routers classify difficulty by file extension or diff size, treating small patches as safe and prose as cheap; in physics codebases, however, a single-line sign change in a Fourier transform, Majorana normalization, or gauge projection rule carries maximal mathematical risk (`R3`), whereas a `200`-line plotting script wired to an unchanged `.dat` table is purely mechanical (`R0`). Second, prompt rules are routinely mistaken for security walls: in practice, custom subagent configuration files inherit the parent session's OS `sandbox_mode` and cannot enforce isolation on their own. Third, naive quota observers lose history whenever provider session logs truncate or diverge if they infer coverage from token magnitudes, tuple orderings, or hash ranks instead of literal byte identity.

Rule 09 (`core/09_model_risk_and_delegation.md`) resolves these traps through an **orthogonal task-risk matrix** paired with a **differentiated scientific circuit breaker**:

$$\begin{aligned}
\text{Task Class} &\in \{W_1\text{ Spec},\; W_2\text{ Impl},\; W_3\text{ Mech},\; W_4\text{ Audit}\} \times \{R_0,\; R_1,\; R_2,\; R_3\}, \\[4pt]
\text{Repair Budget} &=
\begin{cases}
  \le 2\text{ attempts} & (\text{syntax, import, type, or transcription typo; contract fixed}), \\
  0\text{ blind changes} & (\text{symmetry, conservation law, or analytical-limit failure}).
\end{cases}
\end{aligned}$$

On any physical invariant failure, the worker must halt immediately without guessing factors of `2` or `-1`, mutating definitions, or relaxing tolerances (`atol`/`rtol`). Rule 09 also splits **enforceable hard gates**—`agentctl` pre-call pool reservation caps, zero automatic fallback to paid APIs, and OS namespace sandboxing (`LLM_SANDBOX` never disabled)—from **behavioral prompt guidance** requiring explicit operator and `W4` referee oversight. Simultaneously, `doc/governance/quota-governance-20261109.md` anchors snapshot accounting in **exact byte-prefix extension** over read-only provider state, preserving history across truncation or divergence. Verification in an isolated worktree passed `33/33` packaged tests, `9/9` boundary and concurrency probes, `10/10` installed hub regressions, and a disposable smoke replay of `61` copied session logs—while transparently recording that `38` failures and `8` errors across `144` full `agentctl` tests matched the untouched local baseline because loopback fake HTTP servers are blocked inside the network-disabled sandbox, explicitly declining to call that a full-suite pass.

Wiring both opt-in Rule 08 (`packs/hypotheses/08_living_hypothesis_contracts.md`) and core Rule 09 cleanly into `templates/bootstrap.py` and `packs/hub_integration.md` immediately serves every scientific track: `kitaev-mf` and `kitaev-walk-geometry` isolate `R2`/`R3` Hamiltonian and flux-phase edits behind independent analytical limits, `bosonize-lean` reserves `R3` scrutiny for Phase A non-vacuity witnesses, and `jw-and-gauge-field` guards sign conventions against blind repair loops.
