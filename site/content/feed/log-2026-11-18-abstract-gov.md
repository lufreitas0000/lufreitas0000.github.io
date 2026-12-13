---
id: "log-2026-11-18-abstract-gov"
title: "Why a Commit Log Is Not a Scientific History"
subtitle: "Separating active sprints from future horizons, splitting changelogs into ideas versus code, and preserving pinned SHA-256 receipts"
date: "2026-11-18"
revised_at: "2026-12-13"
event_date: "2026-11-18"
publish_after: "2026-11-18"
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
  - "horizon-planning"
  - "dual-changelog"
  - "deterministic-navigation"
keywords:
  - "three-tier milestone horizon"
  - "Ideas versus Code changelog split"
  - "deterministic read-first navigation"
  - "pinned SHA-256 verification receipt"
  - "Adaptation Ledger"
figures:
  - src: "../../assets/img/daily-log/2026-11-18-abstract-gov-horizon-changelog-and-navigator.svg"
    alt: "Two-panel warm-vellum diagram contrasting Horizon 1 active sprint authority, Horizon 2 ready milestones without preallocated task IDs, and Horizon 3 strategic deferrals alongside an Adaptation Ledger preserving a SHA-256-pinned planning script, paired with a dual-section Ideas-versus-Code changelog and deterministic read-first navigation."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Top: three-tier intra-project horizon architecture (`HORIZON.md`) and the Adaptation Ledger decision preserving a SHA-256-pinned verification script unmodified. Bottom: dual-section changelog separating evolved ideas and contracts from file diffs, paired with deterministic read-first navigation."
summary: "Ordinary commit logs list modified files without recording which physical assumptions tightened or which hypotheses narrowed. Separating active sprints from future horizons, splitting changelogs into ideas versus code, and honoring pinned SHA-256 receipts keeps multi-repository research legible without breaking reproducibility."
---

When a research program spans more than a dozen coupled repositories, ordinary version-control logs quietly stop answering the questions a scientist actually asks. A standard commit history lists modified files, not which physical assumption tightened or which hypothesis was narrowed; a flat roadmap conflates today's sprint obligations with speculative ideas six months away. Worse, if an assistant tries to bridge that gap from memory, it invents task identifiers or mistakes a passing test for a settled derivation.

Addressing that navigation failure required three additive planning contracts—and immediately ran into a cryptographic check on its own ambitions.

The initial plan was to modify the repository's planning-records validator directly alongside the new templates. Inspecting the release test receipt caught the trap before any edit landed: that receipt pinned the exact SHA-256 digest of the existing validator as part of the verified baseline. Silently editing the script would have broken reproducibility, while forcing a uniform rename would have churned established roadmap files across downstream repositories. Instead, logging the constraint in an **Adaptation Ledger**, leaving the hash-pinned validator untouched, and adding strictly additive templates preserved backward compatibility cleanly:

$$\begin{aligned}
\text{Orientation}
&\;=\; \underbrace{\texttt{HORIZON.md}}_{\text{H1 active}\;\prec\;\text{H2 ready}\;\prec\;\text{H3 deferred}} \\
&\qquad \;\oplus\; \underbrace{\texttt{CHANGELOG.md}}_{\text{Ideas/Contracts}\;\Vert\;\text{Code/Artifacts}}
\;\oplus\; \underbrace{\texttt{project-navigator}}_{\text{deterministic query first}}.
\end{aligned}$$

Each layer eliminates a specific class of drift:

1. **Three-tier milestone horizon (`HORIZON.md`):** Separates `Horizon 1` (the single active sprint bound to machine state and an explicit Definition of Done), `Horizon 2` (ordered ready milestones that explicitly forbid preallocating task identifiers `T1..TN` or implying automatic sprint authorization), and `Horizon 3` (strategic deferrals kept apart from raw `IDEA` sparks in the backlog). Completed history explicitly warns that passing software checks never certify general mathematical truth.
2. **Dual-section changelog (`CHANGELOG.md`):** Requires every recorded work unit to separate **Ideas & Contracts Evolved** (assumptions, definitions, tolerances, pivots) from **Code & Artifacts Changed** (exact files and verification outcomes), preserving scientific meaning alongside file diffs.
3. **Deterministic read-first navigation and privacy hygiene:** Replaces ad-hoc status summaries with four deterministic read queries—`status`, `timeline`, `hypothesis --explain`, and `query`—explicitly structured into the *Context of Discovery*, the *Context of Justification*, and empirical data receipts, while standardizing a privacy-preserving GitHub noreply commit identity across all repositories.

Verification passed cleanly without breaking a single pinned invariant. That same discipline—honoring frozen hashes while sharpening how past, present, and future work are read—mirrors locked core theorem modules in [bosonize-lean](bosonize-lean.html) and the separation of exploratory solver checkpoints from reviewed syntheses in [kitaev-mf](kitaev-mf.html).

*Previous:* [Lawful State Transitions in Research Repositories](log-2026-11-15-abstract-gov.html) · *Next:* [When Governance Rules Become Machine-Triggerable](log-2026-11-19-abstract-gov.html).
