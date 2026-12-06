---
id: "good-broyden-quasi-newton"
title: "Good Broyden Quasi-Newton Updates"
subtitle: "Building a rank-one secant approximation to the inverse residual Jacobian—how it compares to DIIS, and where secant denominators become fragile"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 205
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "fixed-point-solvers"
  - "numerical-methods"
keywords:
  - "Good Broyden"
  - "quasi-Newton"
  - "secant update"
  - "limited-memory Broyden"
  - "inverse Jacobian"
summary: "Good Broyden's method solves R(x) = Phi(x) - x = 0 by maintaining a running approximation to the inverse Jacobian through minimum-Frobenius rank-1 secant updates. It achieves superlinear local convergence without analytic derivatives, but shares quasi-Newton saddle capture and can jump sharply when its secant denominator nears zero."
---

When solving a nonlinear system $\mathbf{R}(\mathbf{x}) \equiv \Phi(\mathbf{x}) - \mathbf{x} = \mathbf{0}$ in $D$ dimensions, exact Newton steps require computing and inverting the full $D \times D$ Jacobian matrix $J_R(\mathbf{x}_k)$ at every iteration—usually prohibitive when each evaluation of $\Phi$ diagonalizes a many-band Bloch or real-space Hamiltonian. **Broyden's "good" method** (C. G. Broyden, 1965) replaces exact differentiation with a running secant approximation updated cheaply by one rank-1 correction per step.

## The rank-one secant update {#formula}

Define the step and residual differences $\mathbf{s}_k = \mathbf{x}_k - \mathbf{x}_{k-1}$ and $\mathbf{y}_k = \mathbf{R}(\mathbf{x}_k) - \mathbf{R}(\mathbf{x}_{k-1})$. Broyden's first ("good") method updates the approximate Jacobian $B_k \approx J_R(\mathbf{x}_k)$ by the smallest Frobenius-norm perturbation satisfying the secant equation $B_{k+1}\mathbf{s}_k = \mathbf{y}_k$ while leaving $B_k$ unchanged orthogonal to $\mathbf{s}_k$. Applying the Sherman–Morrison formula gives the direct update for the **inverse Jacobian approximation** $H_k \equiv B_k^{-1} \approx [J_R(\mathbf{x}_k)]^{-1}$:

$$
H_{k+1} = H_k + \frac{(\mathbf{s}_k - H_k \mathbf{y}_k)\,\mathbf{s}_k^T H_k}{\mathbf{s}_k^T H_k \mathbf{y}_k},
\qquad
\mathbf{x}_{k+1} = \mathbf{x}_k - H_{k+1}\,\mathbf{R}(\mathbf{x}_k).
$$

Initializing $H_0 = -\eta_{\mathrm{mix}}\mathbf{1}$ makes step $0$ identical to damped Picard with mixing parameter $\eta_{\mathrm{mix}}$, before progressively learning off-diagonal couplings from subsequent steps.

- **Full Good Broyden ($\mathcal{O}(D^2)$ memory):** Ideal for compact translation-invariant Bloch cells ($D \sim 2\text{--}100$), where storing $H_k$ is negligible and local convergence is superlinear.
- **Limited-memory L-Broyden ($\mathcal{O}(mD)$ memory):** On large real-space lattices ($D \sim 10^4$), storing only the last $m$ rank-1 update vector pairs avoids dense $D \times D$ matrices while acting as damped mixing $\eta_{\mathrm{mix}} < 1$ on the $(D - m)$-dimensional orthogonal complement.

## How Good Broyden differs from DIIS, and its main failure modes {#tradeoffs}

Both DIIS/Anderson and Good Broyden are matrix-free secant accelerators, yet they use history differently: DIIS restarts an optimal affine least-squares fit over a short window of $m$ residuals at every step, whereas full Good Broyden accumulates curvature incrementally inside $H_k$ across the whole trajectory.

Two numerical pitfalls require explicit safeguards:

1. **Near-zero secant denominators:** Whenever $\mathbf{s}_k^T H_k \mathbf{y}_k \approx 0$—common near inflection lines, sharp zero-temperature projector kinks, or degenerate steps—the rank-1 update amplifies noise and can fling $\mathbf{x}_{k+1}$ across basin boundaries (producing intricate multi-petal basin patterns even on the 2-parameter pure-Kitaev map). Production solvers guard the denominator, cap step norms, and fall back to damped Picard or reset $H_k$ when conditioning degrades.
2. **Saddle capture and step-size illusions:** Just like DIIS, Good Broyden is a root-finder for $\mathbf{R}(\mathbf{x}) = \mathbf{0}$, not an energy minimizer, so it converges eagerly to unstable high-energy saddles with invertible $J_R$. Moreover, checking only $\|\mathbf{x}_{k+1} - \mathbf{x}_k\|_\infty$ is never sufficient—a solver must always verify the true equation residual $\|\mathbf{R}(\mathbf{x})\|_\infty$ and rebuilt Hamiltonian–covariance commutator $\|[\mathbf{A}(\Phi(\mathbf{x})), \Omega_{\mathrm{out}}]\|_F$.

---

**Where this appears across the site:** [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html) · [Majorana sc-MFT Foundations (Part 4)](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · [kitaev-mf: Majorana mean-field theory](kitaev-mf.html).

**Related concepts:** [Picard Iteration and Linear Mixing](picard-iteration-and-linear-mixing.html) · [DIIS and Anderson Acceleration](diis-and-anderson-acceleration.html) · [Newton-Type Basins of Attraction](newton-type-basins-of-attraction.html).

**Verified references:**
- C. G. Broyden, *A Class of Methods for Solving Nonlinear Simultaneous Equations*, Math. Comp. **19**(92), 577–593 (1965), [DOI: 10.1090/S0025-5718-1965-0198670-6](https://doi.org/10.1090/S0025-5718-1965-0198670-6).
- H. F. Walker and P. Ni, *Anderson Acceleration for Fixed-Point Iterations*, SIAM J. Numer. Anal. **49**(4), 1715–1735 (2011), [DOI: 10.1137/10078356X](https://doi.org/10.1137/10078356X).
