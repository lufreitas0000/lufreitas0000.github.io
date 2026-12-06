---
id: "log-2026-11-07-abstract-gov"
title: "Pre-Registering Refutation: Adding Jeffreys, Popper, and ACID Provenance to Rule 08"
subtitle: "Why automated numerical research needs owner-locked thresholds, effective sample sizes, and Bayesian Occam penalties"
date: "2026-11-07"
revised_at: "2026-12-06"
event_date: "2026-11-07"
publish_after: "2026-11-07"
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
  - "hypothesis-contracts"
  - "bayesian-selection"
  - "metrology"
keywords:
  - "Rule 08"
  - "living hypothesis contract"
  - "BIC and AICc"
  - "effective sample size"
  - "ACID provenance"
figures:
  - src: "../../assets/img/daily-log/2026-11-07-abstract-gov-hypothesis-metrology.svg"
    alt: "Two-panel schematic illustrating the Rule 08 living hypothesis contract lifecycle from owner-locked pre-registration through F1/F2 anti-vacuity gates to supported, refuted, or spawned outcomes, paired with three quantitative metrology pillars for Bayesian model selection, uncertainty and finite-size scaling, and ACID benchmark provenance"
    kind: "labeled-svg"
    caption: "Top: the Living Hypothesis Contract separates human-owned falsification criteria from agent execution and treats refutation as a first-class discovery. Bottom: the three operational metrology pillars covering Bayesian model selection, calibrated uncertainty with finite-size holdouts, and atomic benchmark provenance."
summary: "Left unchecked, coding agents testing a numerical conjecture will politely loosen tolerances or overfit until tests go green. Pre-registered Living Hypothesis Contracts, autocorrelation-aware Bayesian Occam penalties, two-sided finite-size holdouts, and atomic provenance headers turn automated sweeps back into falsifiable science."
---

Code hygiene and independent peer review catch sign errors and sloppy prose (the focus of my [November 5 governance baseline](log-2026-11-05-abstract-gov.html)), yet they say almost nothing about how an automated numerical workflow decides whether a conjectured scaling law actually holds or breaks. Ask an AI coding agent to test a conjectured power law against lattice simulation data, and left unchecked it will politely commit **computational $p$-hacking**: loosening tolerances until tests pass, adding free fitting parameters without complexity penalty, treating correlated lattice points as independent statistical draws, or quietly rewriting a failed conjecture as if a refutation were a bug.

To close that loophole inside my multi-repository rule suite (`project-governance`), I added a fifth epistemological pillar—**Harold Jeffreys and Karl Popper**—implemented as **Rule 08 (Living Hypothesis Contracts)** together with numerical metrology standards for Python and Julia calculations.

The centerpiece is a version-controlled **Living Hypothesis Contract** (a structured YAML file per conjecture). Every physical conjecture, phase-boundary claim, or theorem target carries pre-registered `support_if` and `refute_if` decision thresholds that remain locked to the human Principal Investigator. Autonomous agents are forbidden to invent or relax thresholds to manufacture a passing check. Crucially, refutation is promoted to a first-class scientific discovery: a falsified contract transitions cleanly to `refuted` and records its mechanism in the project's discovery log, while intermediate constraints accumulate and revised daughter conjectures branch explicitly from their parent. Before any proof or numerical sweep begins, two anti-vacuity gates apply uniformly: **F1** checks that the formal specification matches the intended physical identity, and **F2** demands a non-degeneracy witness or exact solvable limit so tautological tests cannot masquerade as confirmation.

To give Popperian falsification quantitative teeth, numerical benchmarks pair linear-algebra conditioning checks—condition numbers $\kappa(\mathbf{A})$, Karush–Kuhn–Tucker (KKT) stationarity residuals, and spectral-projector idempotency $\|\mathbf{P}^2 - \mathbf{P}\|_F / \sqrt{N}$—with Jeffreys-style Bayesian model comparison using autocorrelation-corrected effective sample sizes:

$$\begin{aligned}
\mathrm{BIC}(\mathcal{M}_k) &= n_{\mathrm{eff}} \ln\!\left(\frac{\mathrm{RSS}_k}{n_{\mathrm{eff}}}\right) + k \ln n_{\mathrm{eff}}, \qquad n_{\mathrm{eff}} = \frac{n}{1 + 2\sum_{j=1}^{\infty}\rho(j)}, \\
\Delta\mathrm{BIC}_{01} &= \mathrm{BIC}(\mathcal{M}_0) - \mathrm{BIC}(\mathcal{M}_1) > 10 \quad \bigl(B_{10} = e^{\Delta\mathrm{BIC}_{01}/2} > 148\bigr).
\end{aligned}$$

Here $\mathrm{RSS}_k$ is the residual sum of squares, $k$ counts fitted parameters, and $\rho(j)$ is the sample autocorrelation at lag $j$; requiring $\Delta\mathrm{BIC} > 10$ prevents a more complex curve from winning by overfitting noise. When $n_{\mathrm{eff}}/k < 40$, the small-sample corrected Akaike criterion ($\mathrm{AICc}$) is reported alongside $\mathrm{BIC}$. Discrete success rates (such as solver basin survival) report 95% Wilson score intervals; continuous observables use non-parametric bootstrap 95% intervals ($N_{\mathrm{samples}} \ge 50$, $B \ge 1{,}000$); finite-size extrapolations must survive two-sided holdouts (dropping the smallest lattice $L_{\min}$ and dropping the largest lattice $L_{\max}$) plus exact-diagonalization calibration; and every ASCII benchmark table is written atomically (write-then-replace, guaranteeing no half-written data files—an ACID durability habit) with machine-parseable provenance headers recording code revision, configuration digest, and random seed.

Nothing in this protocol arrived from abstract dogma. The F1/F2 anti-vacuity gates grew directly out of Lean 4 theorem-locking work in [bosonize-lean](bosonize-lean.html) (finite-lattice bosonization); two-sided finite-size holdouts and matrix conditioning bounds distilled lessons from Kitaev finite-torus numerics in [kitaev-mf](kitaev-mf.html) (Majorana mean-field theory) and `kitaev-walk-geometry` (honeycomb spectral geometry and random walks); and insisting on explicit finite-size counterexamples echoes a trap uncovered in `jw-and-gauge-field` (my paused study of lattice Jordan–Wigner gauge mappings, where an identity that looks exact on larger rings fails on a minimal $L = 2$ lattice). Pre-registering what would prove you wrong is what turns fast computation back into science.

<details class="kmf-figure-provenance">
<summary>Repository provenance and related entries</summary>
<p><strong>Origin:</strong> Enacted in <code>project-governance</code> (commit <code>68a74f3</code>: <code>08_living_hypothesis_contracts.md</code>, <code>pack_python_numerics.md</code>, <code>pack_julia_numerics.md</code>, <code>doc/hypotheses/HC-XX.yaml</code>).</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-05-abstract-gov.html">Why Research Repositories Need Epistemology</a> · Next: <a href="log-2026-11-09-abstract-gov.html">Risk Is Not File Size</a>.</p>
</details>
