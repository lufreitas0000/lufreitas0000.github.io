---
id: "degenerate-zero-temperature-projectors"
title: "Degenerate Zero-Temperature Spectral Projectors and KKT Kinks"
subtitle: "What happens when a single-particle gap closes at T = 0: ambiguous zero-mode occupations, finite-torus parity flips, Danskin kinks, and Dirac-node conditioning"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 207
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "spectral-projector"
  - "zero-modes"
  - "kkt-conditions"
keywords:
  - "zero-temperature spectral projector"
  - "matrix sign function"
  - "degenerate zero modes"
  - "Pfaffian fermion parity"
  - "Danskin superdifferential"
  - "Dirac-node mesh conditioning"
summary: "At strictly zero temperature, the occupied spectral projector jumps discontinuously whenever an eigenvalue crosses zero. Exact zero modes create a whole degenerate Grassmannian face of pure states, crease Lagrange-multiplier dual landscapes into non-differentiable kinks, and require explicit parity and mesh-conditioning safeguards."
---

In a gapped zero-temperature quadratic Majorana Hamiltonian $\widehat{H}_{\mathrm{MF}} = \frac{\mathrm{i}}{4}\gamma^T \mathbf{A} \gamma$, every positive mode energy $\varepsilon_k > 0$ sits strictly away from zero. The ground-state covariance matrix is therefore unique and smooth in $\mathbf{A}$:

$$
\Omega = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}) = -\mathbf{A}|\mathbf{A}|^{-1}
\qquad\Longleftrightarrow\qquad
\Pi_X^-(\mathbf{k}) = \mathbf{1}_{(-\infty, 0)}\bigl(\mathcal{H}_{\mathrm{MF}}(\mathbf{k}; X)\bigr)
$$

in real space and Bloch momentum space respectively. That clean uniqueness breaks down the instant one or more single-particle levels hit zero ($\dim\ker\mathbf{A} = 2m > 0$)—which happens routinely at Dirac cones, vortex-bound Majorana zero modes, and topological phase transitions.

## Pure degenerate faces versus the symmetric $T \to 0^+$ limit {#zero-modes}

When $\mathbf{A}$ has $2m$ exact zero eigenvalues, the step function $\operatorname{sgn}(0)$ is discontinuous, and **two genuinely different conventions** exist for the kernel block:

- **Pure-state Grassmannian face $\mathrm{OGr}(m, 2m)$:** Any orthogonal complex structure on $\ker\mathbf{A}$ ($\Omega|_{\ker\mathbf{A}}^2 = -\mathbf{1}_{2m}$) yields a distinct pure zero-temperature ground state with the exact same energy—supporting spontaneous symmetry breaking or selection of a prescribed global fermion parity $\operatorname{Pf}(\Omega) = \pm 1$.
- **Symmetry-preserving $T \to 0^+$ mixed limit ($\Omega|_{\ker\mathbf{A}} = \mathbf{0}$):** Replacing the step function by $\tanh(\beta\varepsilon_k/2)$ and letting $\beta \to \infty$ assigns equal occupation weight $\frac{1}{2}$ to every exact zero mode, preserving lattice symmetries (and the canonical anticommutation sum rule $\Pi^-(-\mathbf{k}) = \mathbf{1} - (\Pi^-(\mathbf{k}))^*$) at the cost of a finite zero-mode entropy $m\ln 2$.

Crucially, these two choices can disagree on gauge constraints! On a single isolated spin in a field at the multiplier boundary $|\boldsymbol{\lambda} + \mathbf{h}| = |\mathbf{h}|$, a pure physical ground state has zero gauge residual ($\mathbf{g} = \mathbf{0}$), whereas the symmetric half-filled average $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ carries a nonzero unphysical leakage ($g_\parallel = -\frac{1}{4}$).

## Three practical consequences in finite-size numerics {#consequences}

1. **Non-differentiable KKT kinks (Danskin's theorem):** When Lagrange multipliers $\boldsymbol{\lambda}$ enforce average gauge neutrality $\mathbf{g} = \mathbf{0}$, the frozen-background dual energy $d_{\mathrm{quad}}(\boldsymbol{\lambda}) = -\frac{1}{2}\sum_k \varepsilon_k(\boldsymbol{\lambda}) + E_{\mathrm{const}}$ stays concave, yet creases into a sharp kink whenever a level hits zero. Optimality becomes the set condition $\mathbf{0} \in \partial d_{\mathrm{quad}}(\boldsymbol{\lambda}^*)$, where $\partial d_{\mathrm{quad}}$ is the convex hull of residuals across all minimizing states on the degenerate face.
2. **Finite-torus fermion-parity flips:** On a finite periodic honeycomb torus, the unconstrained ground state of $\mathbf{A}$ can land in the wrong global parity island ($\operatorname{Pf}(\Omega) = -1$), which has *identically zero* physical projection onto the spin Hilbert space (Pedrocchi–Chesi–Loss 2011; Zschocke–Vojta 2015). Reaching the physical sector requires either flipping the smallest mode pair (costing $+\varepsilon_{\min} = \mathcal{O}(1/L)$) or shifting boundary twists.
3. **The $3 \mid N_k$ honeycomb Dirac-node pitfall:** On an $N_k \times N_k$ reciprocal grid with $N_k$ divisible by $3$, mesh points land directly on the gapless Dirac corners $\pm\mathbf{K}$, blowing up the condition number $\kappa(\mathbf{A})$. Forming $-\mathbf{A}^2$ squares $\kappa$ and destroys half of double precision; direct real skew-Schur decomposition avoids squaring and handles exact zero blocks explicitly, whereas matrix-sign purification (Newton–Schulz or Kenney–Laub Padé $g_5$) requires a nonzero gap or explicit kernel projection.

---

**Where this appears across the site:** [Majorana sc-MFT Foundations (Part 3): KKT Geometry](../../seminars/non-integrable-kitaev-layer/scmft-part3-kkt-constraints-and-models.html) · [Majorana sc-MFT Foundations (Part 4): Solvers and Certificates](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html) · [kitaev-mf: Majorana mean-field theory](kitaev-mf.html).

**Related concepts:** [Gaussian (Quasi-Free) States and Wick Energy](gaussian-wick-energy.html) · [Picard Iteration and Linear Mixing](picard-iteration-and-linear-mixing.html) · [Newton-Type Basins of Attraction](newton-type-basins-of-attraction.html).

**Verified references:**
- F. L. Pedrocchi, S. Chesi, and D. Loss, *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**(16), 165414 (2011), [DOI: 10.1103/PhysRevB.84.165414](https://doi.org/10.1103/PhysRevB.84.165414).
- F. Zschocke and M. Vojta, *Physical states and finite-size effects in Kitaev's honeycomb model: Bond disorder, spin excitations, and NMR line shape*, Phys. Rev. B **92**(1), 014403 (2015), [DOI: 10.1103/PhysRevB.92.014403](https://doi.org/10.1103/PhysRevB.92.014403).
- N. J. Higham, *Functions of Matrices: Theory and Computation* (SIAM, 2008), [DOI: 10.1137/1.9780898717778](https://doi.org/10.1137/1.9780898717778).
- C. Kenney and A. J. Laub, *Rational Iterative Methods for the Matrix Sign Function*, SIAM J. Matrix Anal. Appl. **12**(2), 273–291 (1991), [DOI: 10.1137/0612020](https://doi.org/10.1137/0612020).
