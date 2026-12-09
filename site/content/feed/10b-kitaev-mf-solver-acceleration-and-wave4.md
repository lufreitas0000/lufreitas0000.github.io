---
id: "kitaev-mf-solver-acceleration-and-wave4"
title: "DIIS, Anderson, Broyden, and Newton–Krylov Solvers Under Paired Map-Evaluation Budgets"
subtitle: "Comparing plain fixed point, damped Picard, Joint Anderson/DIIS, Good Broyden, and matrix-free JFNK across 5,250 bit-identical paired Kitaev trials with spinodal exclusion and held-out interpolation checks"
date: "2026-12-07"
revised_at: "2026-12-07"
order: 88
visible: true
kind: "note"
domain: "qsl"
evidence_status: "verified-note"
external_url: "https://github.com/lufreitas0000/kitaev-mf"
tags:
  - "kitaev-model"
  - "nonlinear-solvers"
  - "diis-anderson"
  - "good-broyden"
  - "newton-krylov"
  - "wave4-benchmark"
keywords:
  - "paired nonlinear solver benchmark"
  - "Joint Anderson DIIS"
  - "Good Broyden quasi-Newton"
  - "Jacobian-free Newton-Krylov budget"
  - "Wilson confidence interval"
summary: "Audited Wave 4 empirical comparison of fixed-point, Picard, DIIS/Anderson, Good Broyden, and JFNK solvers across 5,250 paired trials on the componentwise [111] Kitaev honeycomb model: why equal Φ-evaluation budgets reverse naive iteration-count rankings and isolate Broyden and DIIS as the leading accelerators."
figures:
  - src: "../../assets/img/gallery/feed/kmf-wave4-paired-solver-scorecard.png"
    alt: "Three-panel Refined Warm Vellum chart of the 5,250-run Wave 4 paired solver scorecard comparing convergence rates with 95% Wilson CIs, actual map evaluations up to the 200 cap, and held-out segment interpolation errors."
    caption: "Reviewed Wave 4 paired-solver benchmark ($5{,}250$ runs, $50$ bit-identical seeds $\\times$ $21$ fields $\\times$ $5$ solvers, $\\mathrm{tol}=10^{-10}$, cap $\\le 200$ $\\Phi$-evaluations): (a) convergence probability with $95\\%$ Wilson confidence intervals showing `JFNK` budget saturation in the polarized regime; (b) median actual $\\Phi$-evaluations including nonconvergent runs; (c) held-out interior interpolation errors separated by the excluded spinodal band."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
---

<div class="seminar-callout callout-navy">
<p><strong>Canonical conventions and equal-work accounting:</strong> All runs use the canonical <code>kitaev-mf</code> Majorana basis $\sigma_i^\gamma = i \gamma_i^0 \gamma_i^\gamma$, $U_b^{\mu\nu} = i\langle \gamma_i^\mu \gamma_j^\nu\rangle$, ferromagnetic bond coupling $K = -1.0$, componentwise $[111]$ field $\mathbf{h} = (h, h, h)$ in units of $|K| = 1$ ($\|\mathbf{h}\|_2 = \sqrt{3}\,h$), a periodic $16\times 16$ Brillouin-zone mesh with orthogonal skew retraction, and simultaneous stopping criteria $\max(\|\Delta U\|_\infty, \|\Delta V\|_\infty) &lt; 10^{-10}$ and $\|g\|_\infty &lt; 10^{-10}$ capped identically at $\le 200$ evaluations of the self-consistency map $\Phi$.</p>
</div>

Comparing iterative mean-field solvers reliably is impossible when different algorithms receive different random perturbations, count outer Newton iterations alongside single-step Picard sweeps, or pad failed trajectories with synthetic penalty integers. Once all three confounders are eliminated under a paired protocol with strict $\Phi$-evaluation metering, a sharp separation emerges between quasi-Newton / multi-secant acceleration (`broyden`, `diis`) and Jacobian-free Newton–Krylov (`jfnk`) under finite computational budgets.

## Why Paired Snapshots and Actual $\Phi$-Evaluation Caps Matter {#why-paired-eval-budgets}

Earlier exploratory solver scorecards in the labbook suffered from three documented methodology defects uncovered during source reconciliation: a continuous single random stream drew *different* starting perturbations for each solver arm, header comments misreported $N_{\mathrm{trials}} = 30$ as $40$, and non-convergent trajectories appended a synthetic cost of `60` regardless of actual map work [Codebase audit]. Under those conditions, outer iteration counts made `jfnk` appear artificially cheap while masking dozens of inner finite-difference directional evaluations per Newton step.

The reviewed **Wave 4** benchmark removes all three artifacts at the contract layer [Exact protocol]. At every primary field $h \in \{0.00, 0.05, \ldots, 1.00\}$ ($21$ values) and every seed index $s \in \{0, \ldots, 49\}$ ($50$ independent seeds, deterministic per-$(h, s)$ `SeedSequence`), a Gaussian perturbation of amplitude $\delta = 0.15$ around the segment reference state is serialized once into an immutable `PairedCase` and verified by SHA-256 checksum. Every solver receives bit-identical double-precision `(U, V, lambdas)` initial arrays, and `solve_self_consistent_mean_field` enforces the hard ceiling `max_map_evaluations = 200` across both outer steps and inner GMRES / backtracking callbacks.

## How the Five Tested Accelerators Behave Near Fixed Points {#acceleration-mechanics}

Each of the five tested solvers evaluates the exact same Bloch map $\Phi(X) = (\tilde{U}, \tilde{V}, \tilde{\boldsymbol{\lambda}})$ and residual $R(X) = \Phi(X) - X$ on $\mathbb{R}^{D}$:

- **Plain fixed point (`fp`) and damped Picard (`picard`, $\alpha = 0.5$):** Single-step affine updates $X_{k+1} = (1 - \alpha)X_k + \alpha\Phi(X_k)$. As shown in KM-05, scalar damping suppresses oscillatory eigenmodes ($\operatorname{Re}\lambda < 1$) at the price of slowing slow dual-multiplier modes ($\lambda = 1 - \delta \mapsto 1 - \alpha\delta$) cleanly visible near $10^{-10}$ tight tolerances.
- **Joint Anderson / DIIS (`diis`, depth $M = 6$, $\beta = 0.5$, Tikhonov $\epsilon = 10^{-12}$):** Minimizes the regularized $L^2$ norm of linear combinations of the past six joint $(U, V, \boldsymbol{\lambda})$ residuals, mitigating primal–dual timescale separation without forming a Jacobian.
- **Good Broyden (`broyden`, $\alpha = 0.5$):** Maintains a rank-1 secant inverse-Jacobian approximation $H_k$ capturing coupled dual Hessian and bond-response directions directly from accepted steps.
- **Jacobian-free Newton–Krylov (`jfnk`, GMRES relative tol $10^{-4}$, `maxiter = 15`, finite-difference $\varepsilon = 10^{-7}$):** Approximates $J_R(X_k)\mathbf{v} \approx (R(X_k + \varepsilon\mathbf{v}) - R(X_k))/\varepsilon$ inside an Armijo-safeguarded Krylov loop; each outer step consumes up to $15$–$20$ $\Phi$-evaluations before taking a Newton update.

## Reviewed Wave 4 Scorecard Across Segments (`5,250` Paired Runs) {#wave4-reviewed-results}

Partitioning $h \in [0, 1]$ along componentwise $[111]$ into the **QSL ground-state regime** ($[0.00, 0.15]$, below the first-order level crossing $h_c \approx 0.192$), the **excluded transition/spinodal band** ($\{0.20, 0.25\}$, straddling the crossing and metastable QSL spinodal near $h \approx 0.24$), and the **polarized regime** ($[0.30, 1.00]$) yields the following reviewed scorecard with 95% Wilson binomial confidence intervals (Figure 1a–b) [Exact numerical campaign]:

| Regime ($N$ paired trials) | Solver | Converged ($p_{\mathrm{conv}}$, 95% Wilson CI) | Target branch | Median $\Phi$-evals (all runs) |
| :--- | :--- | :--- | :---: | :---: |
| **`qsl_ground_state`** ($h \in [0, 0.15], N=200$) | `broyden` | `200/200` (**`1.0000`**, `[0.9812, 1.0000]`) | `200` | **`50.0`** |
| | `diis` | `200/200` (**`1.0000`**, `[0.9812, 1.0000]`) | `200` | `62.0` |
| | `picard` | `200/200` (**`1.0000`**, `[0.9812, 1.0000]`) | `200` | `174.0` |
| | `fp` | `199/200` (`0.9950`, `[0.9722, 0.9991]`) | `199` | `93.0` |
| | `jfnk` | `197/200` (`0.9850`, `[0.9568, 0.9949]`) | `196` | `71.0` |
| **`transition_spinodal_excluded`** ($h \in \{0.20, 0.25\}, N=100$) | `broyden` | `100/100` (**`1.0000`**, `[0.9630, 1.0000]`) | `100` | **`59.0`** |
| | `diis` | `97/100` (`0.9700`, `[0.9155, 0.9897]`) | `97` | `69.5` |
| | `fp` | `76/100` (`0.7600`, `[0.6677, 0.8331]`) | `76` | `123.5` |
| | `picard` | `47/100` (`0.4700`, `[0.3751, 0.5671]`) | `47` | `200.0` |
| | `jfnk` | `47/100` (`0.4700`, `[0.3751, 0.5671]`) | `47` | `200.0` |
| **`polarized_ground_state`** ($h \in [0.30, 1.00], N=750$) | `broyden` | `749/750` (**`0.9987`**, `[0.9925, 0.9998]`) | `749` | `35.0` |
| | `diis` | `748/750` (**`0.9973`**, `[0.9903, 0.9993]`) | `748` | **`31.0`** |
| | `fp` | `729/750` (`0.9720`, `[0.9576, 0.9816]`) | `729` | `65.0` |
| | `picard` | `508/750` (`0.6773`, `[0.6430, 0.7098]`) | `508` | `155.0` |
| | `jfnk` | `4/750` (`0.0053`, `[0.0021, 0.0136]`) | `4` | `200.0` |

Two sharp empirical conclusions hold directly from the paired data. First, **Good Broyden achieves `100%` recovery across both QSL (`200/200`) and spinodal transition (`100/100`) cohorts and `99.87%` (`749/750`) in the polarized phase**, while `diis` stays within one Wilson bar (`97.0%`–`100%`) at `31`–`69.5` median evaluations. Second, under an **equal `200` $\Phi$-evaluation budget**, `jfnk` drops to **`0.53%` (`4/750`) in the polarized regime**: each outer Newton step burns its `15`-iteration inner GMRES Krylov allowance, hitting the hard $200$-evaluation budget in ~10 outer updates before residuals cross $10^{-10}$—quantitatively proving why iteration counts alone cannot benchmark Krylov methods fairly.

## Held-Out Interior Interpolation Bounds and Spinodal Exclusion {#heldout-interpolation-bounds}

Evaluating linear interpolation strictly *within* converged target-branch primary grid points—never across the excluded spinodal band `(0.18, 0.26)`—against independent unperturbed equilibrium references at five held-out interior fields confirms smooth $O(\Delta h^2)$ fidelity in QSL and exact linearity in Polarized (Figure 1c) [Exact numerical campaign]:

- **QSL segment (`qsl_ground_state`):** $|dE| = 7.110\times 10^{-4}$ ($|dm| = 2.013\times 10^{-4}$) at $h = 0.025$; $|dE| = 7.499\times 10^{-4}$ ($|dm| = 7.489\times 10^{-4}$) at $h = 0.075$; $|dE| = 8.594\times 10^{-4}$ ($|dm| = 1.983\times 10^{-3}$) at $h = 0.125$—all below the M3.4 reviewed bounds ($\le 10^{-3}$ in energy, $\le 5\times 10^{-3}$ in magnetization).
- **Polarized segment (`polarized_ground_state`):** $|dE| = 5.107\times 10^{-15}$ ($|dm| = 2.887\times 10^{-15}$) at $h = 0.425$ and $|dE| = 2.220\times 10^{-15}$ ($|dm| = 8.882\times 10^{-16}$) at $h = 0.725$, reflecting the exact linear Zeeman slope $-h - |K|/2$ on the site-factorized branch.

<details class="kmf-claim-ledger">
<summary>Claims, status, and independent verification</summary>
<table>
<thead><tr><th scope="col">Statement</th><th scope="col">Status</th><th scope="col">Independent check</th></tr></thead>
<tbody>
<tr><td>Paired 5,250-run M3.4 scorecard (21 fields × 50 bit-identical seeds × 5 solvers, cap &le; 200 evals)</td><td>Reviewed empirical campaign (<code>validate_kmf_solver_grid.py</code> passed)</td><td>SHA-256-locked <code>PairedCase</code> inputs, unpadded <code>residual_history</code>, and reviewed dataset manifest in <code>kitaev-mf</code>.</td></tr>
<tr><td>Broyden (100% QSL/spinodal, 99.87% polarized) and DIIS (100% QSL, 97.0% spinodal, 99.73% polarized) lead equal-eval recovery</td><td>Statistical estimate with 95% Wilson CIs</td><td>Exact binomial Wilson intervals across $N=200$, $100$, and $750$ paired trials per segment.</td></tr>
<tr><td>JFNK falls to 0.53% (4/750) in the polarized segment under <code>max_map_evaluations = 200</code></td><td>Exact budget-metered outcome</td><td>Verified hard <code>max_map_evaluations</code> enforcement across inner GMRES callbacks in <code>test_m34_wave4_runner.py</code>.</td></tr>
<tr><td>Segment-filtered held-out linear interpolation errors ($\le 8.594\times 10^{-4}$ QSL, $\le 5.107\times 10^{-15}$ polarized)</td><td>Reviewed held-out verification</td><td>Evaluated on 5 interior fields (0.025, 0.075, 0.125, 0.425, 0.725) against independent DIIS references.</td></tr>
</tbody>
</table>
</details>

**Sources and references:** Pulay (1980), *Chem. Phys. Lett.* **73**, 393 (DIIS) · Anderson (1965), *J. ACM* **12**, 547 · Broyden (1965), *Math. Comp.* **19**, 577 · Knoll and Keyes (2004), *J. Comput. Phys.* **193**, 357 (JFNK) · [`kitaev-mf` Wave 4 runner](https://github.com/lufreitas0000/kitaev-mf/blob/main/scripts/m1_6/run_wave4_paired_campaign.py) · [reviewed Wave 4 scorecard `.dat`](https://github.com/lufreitas0000/kitaev-mf/blob/main/data/processed/benchmarks/m1_6/wave4_paired_scorecard.dat) · [locked Wave 4 protocol](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/rnd/phase_1/m1_6_t11_wave4_protocol_locked.md) · [`Ch. M1.6` source](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/labbook/chapters/ch_m1_6_solvers_and_basins.tex).
