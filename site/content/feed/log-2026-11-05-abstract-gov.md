---
id: "log-2026-11-05-abstract-gov"
title: "Why Research Repositories Need Epistemology, Not Just Linters"
subtitle: "Consolidating hard-won habits from Kitaev spin liquids and Lean 4 formalization into a unified governance baseline"
date: "2026-11-05"
revised_at: "2026-12-06"
event_date: "2026-11-05"
publish_after: "2026-11-05"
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
  - "epistemology"
  - "governance"
  - "scientific-method"
keywords:
  - "Three-Front R&D"
  - "Potochnik idealization"
  - "Longino criticism"
  - "Thurston understanding"
  - "Kuhn pivot log"
figures:
  - src: "../../assets/img/daily-log/2026-11-05-abstract-gov-epistemology-to-mechanics.svg"
    alt: "Two-column mapping translating four epistemological principles from Potochnik, Longino, Thurston, and Kuhn into concrete repository governance mechanics"
    kind: "labeled-svg"
    caption: "Four philosophical lenses from the November 5 baseline mapped directly to operational repository mechanisms distilled across five active physics projects."
summary: "Standard software CI catches syntax errors, not scientific overclaiming or unreadable bloat. Translating four ideas from Potochnik, Longino, Thurston, and Kuhn into repository rules turns philosophy of science into concrete safeguards for AI-assisted physics research."
---

When you use fast AI coding assistants across multiple theoretical-physics projects, a surprising failure mode appears: **ordinary software engineering tools—linters, strict typing, unit tests, and continuous integration (CI)—are not enough to keep research scientifically honest.**

By early November, five of my active physics repositories had each evolved a different survival habit to fight that failure mode:

- **[kitaev-mf](kitaev-mf.html)** (my Python numerical solver for Majorana mean-field theory in Kitaev honeycomb magnets) separated dense exploratory notes from a pedagogical lab book and a clean manuscript while tracking numbered numerical invariants.
- **Honeycomb walk geometry &amp; resolvents** (a companion project studying random walks, spectral geometry, and Green's functions on the honeycomb lattice) standardized shared LaTeX macros and deterministic ASCII benchmark tables.
- **`Thouless-Bogoliubov`** (an analytical geometry study of Gaussian fermionic manifolds) required an explicit editorial question before every section and primary bibliographic locators on borrowed formulas.
- **[bosonize-lean](bosonize-lean.html)** and **`finite-QMB`** (my Lean 4 interactive theorem-proving libraries for finite-lattice bosonization and finite-volume quantum many-body physics) enforced cryptographic signature locks on theorem statements and non-vacuity witnesses before freezing proofs.

Collecting these scattered practices into a shared rule repository (`project-governance`) forced a sharper question: *what does scientific verification need that software CI misses?* Standard CI verifies syntactic health, not epistemic honesty. A Python solver can pass every `pytest` assertion while silently promoting a $36 \times 36$ finite-mesh check into an unqualified thermodynamic claim. A Lean 4 file can compile with zero errors while proving a subtly weakened surrogate of the physical statement. A single monolithic document trying to serve automated agents, my future self, and external referees turns into unreadable bloat. And a single AI session asked both to write a derivation and to declare it finished happily certifies its own blind spots.

To unify those habits without inventing arbitrary bureaucracy, I used four thinkers from philosophy of science and mathematics strictly as an engineering design lens—summarized in the diagram above:

- **Angela Potochnik (Explicit Idealization):** Science isolates causal patterns inside bounded regimes. Every exploratory note and solver contract therefore states upfront which physics is neglected and justifies numerical tolerances from matrix conditioning or truncation order, never from an arbitrary constant.
- **Helen Longino (Transformative Criticism):** Objectivity is social and procedural, not solitary. The author session never self-certifies a milestone; independent executable checks and an adversarial referee pass audit candidate work against explicit public standards.
- **William Thurston (Human Understanding):** Deductive or computational volume is not comprehension. Separating **Three Fronts**—machine-dense exploratory notes (`doc/rnd/`), a pedagogical lab book preserving failed paths alongside derivations (`doc/labbook/`), and a self-contained manuscript (`doc/manuscript/`)—keeps human mental images alive.
- **Thomas Kuhn (Normal Science vs. Anomalies):** Routine work runs inside frozen sign and basis conventions; when an identity breaks or a solver diverges, work halts to record the obstruction in a five-column discovery log (`LOG_DISCOVERY_AND_PIVOTS.md`) before any convention pivot is allowed.

The conceptual bridge is straightforward: philosophy of science stops feeling abstract the moment you translate each principle into a file layout, a cryptographic lock, or a review boundary. None of these rules was invented top-down—they were harvested directly from day-to-day friction across spin-liquid numerics ([kitaev-mf](kitaev-mf.html)), finite-lattice gauge-field audits (`jw-and-gauge-field`, a paused study of Jordan–Wigner gauge transformations), and Lean 4 formalization ([bosonize-lean](bosonize-lean.html)). Packaging them into one stack-agnostic baseline is the first step toward treating AI-assisted research methodology itself as an explicit, testable discipline.

<details class="kmf-figure-provenance">
<summary>Repository provenance and related entries</summary>
<p><strong>Origin:</strong> Initialized in <code>project-governance</code> (<code>38b48a2</code>, <code>c326f8f</code>; <code>MODERN_GOVERNANCE_AND_EPISTEMOLOGY.md</code>, tracking <code>kitaev-mf</code> invariants <code>K-001</code>–<code>K-006</code> and <code>PROJECT_STATE.yaml</code>).</p>
<p><strong>Next in this series:</strong> <a href="log-2026-11-07-abstract-gov.html">Pre-Registering Refutation: Adding Jeffreys, Popper, and ACID Provenance</a>.</p>
</details>
