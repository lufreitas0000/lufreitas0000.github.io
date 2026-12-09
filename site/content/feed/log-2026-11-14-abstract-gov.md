---
id: "log-2026-11-14-abstract-gov"
title: "Why Good Governance Refuses to Rewrite History—and Knows When Not to Add a Rule"
subtitle: "Separating four research planning records, auditing 173 legacy journal rows read-only, and choosing Option A over bureaucratic churn in project-governance"
date: "2026-11-14"
revised_at: "2026-12-08"
event_date: "2026-11-14"
publish_after: "2026-11-14"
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
  - "planning-records"
  - "epistemic-discipline"
  - "archival-integrity"
keywords:
  - "Four-Record research planning standard"
  - "Wave 3 Option A minimal adoption"
  - "read-only legacy journal audit"
  - "planning_records.py audit-log"
  - "portable collaboration profile separation"
  - "project-governance PR #11 PR #13 PR #17 PR #18"
figures:
  - src: "../../assets/img/daily-log/2026-11-14-abstract-gov-four-records-and-legacy-audit.svg"
    alt: "Two-panel parchment diagram illustrating the 2026-11-14 project-governance consolidation across PRs #9, #11, #13, #16, #17, and #18: top panel contrasts Wave 3 Option A (retaining existing Rules 03, 05, 08, and 09 without redundant prose churn in Option B or premature validators in Option C) alongside the Four-Record research planning split—CURRENT_SPRINT.md, adaptive MILESTONE_ROADMAP.md, BACKLOG.md, and LOG_DISCOVERY_AND_PIVOTS.md—plus machine-readable PROJECT_STATE.yaml; bottom panel plots the read-only audit-log structural census across 8 accessible repositories totaling 173 historical dated rows (including 69 rows with legacy four-column tables or bare mathematical pipes left intact without silent rewriting)."
    kind: "labeled-svg"
    caption: "Top: Wave 3 Option A anti-bloat ruling (`project-governance` PR `#11`, `9db3f28`) paired with the Four-Record planning split (`PR #13`, `66f58ec`) and machine-readable `PROJECT_STATE.yaml`. Bottom: read-only structural inventory (`PR #17`, `cd5c68c`; `PR #18`, `f524152`) cataloging `173` dated rows across eight active research journals without silently rewriting legacy formats or mathematical pipes."
summary: "Merging PRs #9, #11, #13, #16, #17, and #18 in project-governance established two complementary restraints: declining redundant rule churn under Wave 3 Option A while splitting monolithic TODO lists into four distinct research records backed by a read-only legacy journal auditor across 173 historical rows."
---
When an empirical research workflow catches a real reasoning lapse—a false second-order implication slipping past review, or a sprawling task file conflating active sprint goals with speculative ideas—the reflexive engineering impulse is always additive: write another rule, tighten another linter, and bulk-reformat old logs so every repository looks tidy. Both instincts quietly damage scientific governance. Adding overlapping prose turns rules into noise that reviewers skim past, while silently normalizing old research journals destroys provenance and corrupts mathematical expressions containing literal vertical bars like $|K|$.

Eighteen commits merged in `project-governance` on November 14 (`bfeebe2` through `f524152`, spanning `PR #9`, `PR #11`, `PR #13`, `PR #16`, `PR #17`, and `PR #18`) confronted both temptations directly. First, after separating portable personal collaboration preferences from project rules (`1b7a04b`) and adding Git-backed immutable hypothesis tooling (`fbc58ad`), Wave 3 (`PR #11`, `9db3f28`) evaluated three responses to an earlier scientific-claim audit: **Option A** (keep existing Rules `03`, `05`, `08`, and `09` intact and apply disciplined independent review), **Option B** (insert two new canonical prose paragraphs), or **Option C** (build new schema validators). Independent review and owner disposition (`577daaa`) explicitly chose **Option A**, preserving Options B and C strictly as unadopted archival records. Naming why a reasoning error was a failure of execution—not a missing paragraph in a rulebook—prevented needless synchronization churn across downstream mirrors.

Second, `PR #13` (`66f58ec`) and `PR #16` (`30170a4`) dismantled monolithic planning documents into a clean **Four-Record** separation alongside machine-readable `PROJECT_STATE.yaml` and immutable hypothesis ledgers:

$$\begin{aligned}
\text{Research Planning} &\;=\; \underbrace{\texttt{CURRENT\_SPRINT.md}}_{\text{bounded active brief}}
\;\oplus\; \underbrace{\texttt{ROADMAP.md}}_{\text{persistent phases}}
\;\oplus\; \underbrace{\texttt{BACKLOG.md}}_{\text{unscheduled IDEA IDs}}
\;\oplus\; \underbrace{\texttt{LOG\_DISCOVERY\_AND\_PIVOTS.md}}_{\text{dated 5-column pivot index}}.
\end{aligned}$$

Every record owns one distinct kind of fact, and migration follows a lossless ledger so old wording stays traceable instead of disappearing during cleanup. To keep the five-column discovery journal safe in practice, `scripts/planning_records.py` (`168` LOC across `66f58ec` and `cd5c68c`) pairs explicit `--apply` insertion and duplicate-row rejection with a strictly **read-only** `audit-log` command (`PR #17`, `cd5c68c`).

Running that read-only inventory across eight accessible repositories (`PR #18`, `f524152`, `docs/PLANNING_ROLLOUT_AUDIT_20261114.md`) cataloged `173` historical dated rows: `82` in `bosonize-lean` (`63` non-five-cell, `1` legacy four-column header), `37` in a legacy reference archive (`0`), `30` in `kitaev-mf` (`5` carrying bare mathematical pipes), `12` in `finite-QMB` (`1`), `8` in the companion honeycomb walk-geometry journal (`0`), `2` in `project-governance` (`0`), `1` in the hub root (`0`), and `1` in `Thouless-Bogoliubov` (`0`). Rather than auto-rewriting those `69` legacy rows, the audit recorded them as structural warnings—preserving original equations, row order, and dates—while transparently marking unmigrated repositories (such as the finite-cluster exact-diagonalization track awaiting operator acceptance) as incomplete rather than declaring a premature universal rollout.

That restraint mirrors the verification boundary across our physics stack: `bosonize-lean` locks verified Lean 4 theorems separately from exploratory drafts, `finite-QMB` keeps universal proofs distinct from finite-size witnesses, and `kitaev-mf` separates solver state from scientific interpretation. Good methodology knows both what to separate and what to leave untouched.

<details class="kmf-figure-provenance">
<summary>Repository provenance and series navigation</summary>
<p><strong>Origin:</strong> Consolidated across <code>project-governance</code> PRs <code>#9</code>, <code>#11</code>, <code>#13</code>, <code>#16</code>, <code>#17</code>, and <code>#18</code> (commits <code>bfeebe2</code>–<code>f524152</code>: Wave 3 Option A disposition, Four-Record planning split, <code>scripts/planning_records.py</code>, and <code>docs/PLANNING_ROLLOUT_AUDIT_20261114.md</code>).</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-12-abstract-gov.html">Private Visibility Is Not Encryption</a> · Next: <a href="log-2026-11-15-abstract-gov.html">Why Valid Endpoints Are Not Enough</a>.</p>
</details>
