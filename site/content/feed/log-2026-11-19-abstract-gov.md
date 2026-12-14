---
id: "log-2026-11-19-abstract-gov"
title: "When Governance Rules Become Machine-Triggerable"
subtitle: "Separating invariant safety from file-scoped stack rules, wiring least-privilege subagents, and scrubbing local workstation paths"
date: "2026-11-19"
revised_at: "2026-12-13"
event_date: "2026-11-19"
publish_after: "2026-11-19"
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
  - "rule-triggers"
  - "subagent-routing"
  - "peer-review-protocol"
keywords:
  - "machine-triggerable rule frontmatter"
  - "always_on glob model_decision routing"
  - "least-privilege native subagents"
  - "privacy-preserving noreply commit identity"
  - "workstation path portability"
  - "multi-referee manuscript review gate"
figures:
  - src: "../../assets/img/daily-log/2026-11-19-abstract-gov-rule-triggers-and-portability.svg"
    alt: "Two-panel warm-vellum diagram showing three-tier machine-triggerable governance routing across 11 core rules and 9 stack packs (4 always-on safety invariants, 7 file-glob stack packs, and 9 task-intent rules) feeding three least-privilege subagents (read-only scout, sandboxed implementer, read-only adversarial referee), paired with safety walls, local-path cleanup, and a deferred multi-referee manuscript review gate."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Top: three-tier machine-triggerable rule routing (`always_on`, `glob`, and `model_decision` across 11 core rules and 9 domain packs) paired with three scoped subagents. Bottom: explicit safety and portability boundaries alongside a deferred multi-referee manuscript quality gate."
summary: "Loading twenty governance manuals into every session buries safety invariants in noise, while passive prose rules are easily skipped. Partitioning rules into always-on invariants, file-scoped stack packs, and task-triggered policies—backed by least-privilege subagents and portable path hygiene—turns policy manuals into enforceable routing."
---

Writing thorough governance rules solves only half the reliability problem in an AI-assisted research stack. If twenty policy manuals load unconditionally into every session, routine Python or LaTeX edits drown in irrelevant Lean and release-management conventions, burning context while encouraging assistants to skim past the few invariants that prevent silent damage. Conversely, if rules live solely as passive prose, an assistant editing a manuscript can forget citation hygiene or silently invoke a destructive version-control command.

Turning flat manuals into a selective, least-privilege routing architecture separates **invariant safety** from **contextual specialization** through explicit trigger metadata across all `11` core rules and `9` domain packs:

$$\begin{aligned}
\text{Active Context}(f, r)
&\;=\; \mathcal{R}_{\text{always\_on}}
\;\cup\; \mathcal{R}_{\text{glob}}(f)
\;\cup\; \mathcal{R}_{\text{model\_decision}}(r), \\[4pt]
\text{Subagent}
&\;\in\; \{\texttt{code-scout},\; \texttt{impl-worker},\; \texttt{physics-referee}\}.
\end{aligned}$$

Three operational boundaries tightened together:

1. **Three-tier rule loading and duplicate retirement:** Only `4` core safety and transition invariants—workspace hygiene, repository safety, test-driven verification, and atomic units of work, alongside workspace architecture—remain `always_on`. Stack conventions (`7` domain packs covering Python, Julia, Lean 4, LaTeX, and transcripts) trigger exclusively by file glob when matching sources are opened, while editorial, hypothesis, and risk-routing rules (`7` core rules and `2` coordination packs) load by task intent (`model_decision`). Two obsolete duplicate rule files were retired cleanly.
2. **Least-privilege subagents and explicit safety walls:** Three canonical subagent roles enforce tool and review separation directly: a read-only code scout with command execution disabled for compact `<40`-line repository maps, a sandboxed implementation worker bound to locked mathematical contracts, and an independent read-only physics referee hunting false claims, vacuous tests, and convention drift. Simultaneously, repository safety rules explicitly banned destructive Git and data-versioning commands, forbade reading or staging credential files, standardized a privacy-preserving noreply commit identity, and scrubbed legacy hardcoded workstation home-directory paths across `54` files.
3. **Turning monograph scars into a deferred review proposal:** Concrete bugs observed in earlier research builds—literal escape characters during parallel chapter edits, cross-chapter label collisions, and overlapping vector annotations—were distilled into a deferred multi-referee proposal rather than prematurely inflating core rules. The proposal pairs a multi-round, two-referee plus editor review loop with cropped per-figure visual collision checks, chapter-scoped labels, and isolated chapter builds following a clear physical narrative arc (*Physical Paradox $\to$ Small-Cluster Matrix $\to$ General Theorem*).

Binding each rule to the exact file type or decision role where it applies—while parking speculative manuscript protocols cleanly in the backlog—mirrors how [bosonize-lean](bosonize-lean.html) narrows submodule imports and [kitaev-mf](kitaev-mf.html) separates solver benchmarks from settled theoretical claims.

*Previous:* [Why a Commit Log Is Not a Scientific History](log-2026-11-18-abstract-gov.html) · *Next:* [Turning Debug Scars into Reusable Scientific Rules](log-2026-11-21-abstract-gov.html).
