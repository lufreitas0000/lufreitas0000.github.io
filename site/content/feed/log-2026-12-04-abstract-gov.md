---
id: "log-2026-12-04-abstract-gov"
title: "Three Separated Powers and Deterministic Evidence: Ratifying Governance v4.2.0 Under UBD-017"
subtitle: "Splitting Executive, Inspector, and Board authority while replacing informal review assurances with Git-blob provenance, citation audits, and 2×2 PDF layout checks"
date: "2026-12-04"
revised_at: "2026-12-07"
event_date: "2026-12-04"
publish_after: "2026-12-04"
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
  - "governance-v4-2"
  - "separation-of-powers"
  - "epistemic-auditing"
keywords:
  - "Governance v4.2.0 ratification"
  - "UBD-017 LEG-2026-001 through LEG-2026-006"
  - "Executive Inspector Board separation"
  - "SC-26 SC-27 SC-28 bias controls"
  - "deterministic LaTeX citation audit"
  - "pdf_grid_qa layout-only invariance"
figures:
  - src: "../../assets/img/daily-log/2026-12-04-abstract-gov-three-powers-and-epistemic-qa.svg"
    alt: "Two-panel parchment diagram illustrating Governance v4.2.0 ratified under UBD-017 in project-governance PR #34 (8d33615, commit c5c722c) and PR #35 (f3060f7, commit 8850fb9) on 2026-12-04: top panel shows the three separated institutional powers—Union Executive (continuous operations, queues, and lease recovery), Inspector (continuous law audit and S0–S3 corrective actions with direct PI escalation for Union-implicated findings), and Board (on-demand or weekly legislation with independent Red critique and sovereign PI signature for constitutional amendments)—alongside the non-voting Secretary briefing from redacted information across 20 named seats; bottom panel maps the deterministic v4.2.0 epistemic machinery including Rule 09 SC-26..SC-28 bias and provenance controls, Rule 08 §1.4 pre-lock diagnostics, latex_citation_audit.py (440 LOC), pdf_grid_qa.py 2x2 contact sheets and check-layout-only invariance (366 LOC), review_evidence.py (181 LOC), and claim_controls.py (325 LOC)."
    kind: "labeled-svg"
    caption: "Top: three-power constitutional split (`LEG-2026-001`–`006`, `UBD-017`, `project-governance` PR `#34`, `8d33615`) separating continuous execution, continuous inspection, and batched legislation under sovereign `PI` ratification. Bottom: zero-LLM audit gates and `SC-26`–`SC-28` bias controls binding review claims to Git blobs, `.bib` definitions, and `2×2` compiled PDF contact sheets."
summary: "Merging PR #34 (8d33615, commit c5c722c) and PR #35 (f3060f7, commit 8850fb9) in project-governance ratified Constitution v4.2.0 under UBD-017—separating Executive, Inspector, and Board responsibilities across six bundled motions while anchoring scientific reviews in order-swapped bias checks, deterministic LaTeX citation audits, and 2×2 PDF layout-invariance verification."
---
Once a multi-repository research observatory earns a signed constitution, a subtler organizational failure emerges: operational urgency quietly re-merges the powers that the charter meant to divide. When the same office dispatches shifts, audits its own compliance, and rewrites rules on the fly—while scientific reviews rely on unverified prose summaries—constitutional boundaries erode long before anyone breaks a cryptographic signature.

Ratifying Governance `v4.2.0` under `UBD-017` in `project-governance` (`PR #34`, `8d33615` merging `c5c722c`, prepared by isolated CI prerequisites in `PR #35`, `f3060f7` merging `8850fb9`) confronted three concrete failure modes uncovered across our live research repositories. First, bundling operational coordination, rule enforcement, and legislative rulemaking blurred accountability whenever an operational defect implicated the coordinator itself. Second, autonomous reviewers suffered predictable evaluation biases—order effects during candidate comparisons, silent assumptions about undocumented repository conventions, and prose claims detached from exact file blobs or compiled visual artifacts. Third, manuscript citations and "layout-only" LaTeX polishing lacked deterministic checks, letting undefined keys, unverified claims, or subtle equation edits slip past visual inspection while burning excessive vision-model tokens page by page.

Bundling motions `LEG-2026-001` through `LEG-2026-006` into a `33`-file signed `constitution_manifest.json` resolves these vulnerabilities through two orthogonal separations—an institutional division of authority paired with a deterministic evidence layer:

$$\begin{aligned}
\text{Governance v4.2.0} &\;=\; \text{Executive } (\text{ops}) \;\oplus\; \text{Inspector } (\text{S0–S3 audit}) \;\oplus\; \text{Board } (\text{legislation}), \\[4pt]
\text{W5 Review Evidence} &\;=\; \text{Order-Swap } (\text{SC-26}) \;\wedge\; \text{Cold-Start } (\text{SC-27}) \;\wedge\; \text{Blob + PDF QA } (\text{SC-28}).
\end{aligned}$$

Under `docs/CONSTITUTIONAL_AND_LEGISLATIVE_PROTOCOL.md`, the Union Executive runs continuous operations, bounded queues, and lease recovery (`scripts/gate_core/claim_controls.py`, `325` LOC); the Inspector audits active law continuously, routing Union-implicated findings directly to the Principal Investigator and policy questions to the Board; the Board reviews motions in batches with a mandatory independent Red critique covering compression, threat model, prior art, and institutional parity—still reserving constitutional amendments for the sovereign PI signature (`pi-auth-code` and `ubd-resolve` namespaces). A non-voting Secretary briefs the PI strictly from redacted summaries, while `20` named registry seats clarify responsibilities without substituting for actual session, lineage, and scope checks. On the scientific side, `v4.2.0` enacts `SC-26`–`SC-28` in Rule 09 (`scripts/gate_core/review_evidence.py`, `181` LOC, schema `v3`), forbids blind `TODO(owner)` threshold guessing before decisive diagnostics in Rule 08 §1.4, and adds two zero-LLM manuscript gates alongside `templates/W0_PRIOR_ART_SEARCH.md.tmpl`: `latex_citation_audit.py` (`440` LOC), which hard-fails undefined `\cite*` keys everywhere and `% SOURCE [UNVERIFIED]` in `doc/manuscript/` on `release_main` while keeping `% SOURCE [METADATA-ONLY]` in exploratory escrow, and `pdf_grid_qa.py` (`366` LOC), which renders `2×2` PNG contact sheets cutting visual-QA image tokens roughly fourfold and runs `check-layout-only` to verify that spacing tweaks alter zero prose, equations, signs, prefactors, or citations.

Even the ratification docket itself exemplified this discipline: an independent cross-vendor re-review (`codex-author` audited by `gemini-independent-reviewer` across four Git trees) verified every digest before PI signing, and Rule 09 states candidly that structured records expose process and provenance without proving mathematical truth. That same refusal to conflate ceremony with proof links our entire research stack—from Lean 4 kernel witnesses in `finite-QMB` to exact spin-ED anchors in `kitaev-mf`.

<details class="kmf-figure-provenance">
<summary>Repository provenance and series navigation</summary>
<p><strong>Origin:</strong> Ratified in <code>project-governance</code> PR <code>#34</code> / <code>v4.2.0</code> (<code>8d33615</code> merging <code>c5c722c</code>, <code>UBD-017</code> bundling <code>LEG-2026-001</code>–<code>006</code> across a <code>33</code>-file signed <code>constitution_manifest.json</code>) and PR <code>#35</code> (<code>f3060f7</code> merging <code>8850fb9</code>).</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-29-abstract-gov.html">Why an Observatory Needs a Constitution</a> · Back to start: <a href="log-2026-11-05-abstract-gov.html">Why Research Repositories Need Epistemology</a>.</p>
</details>
