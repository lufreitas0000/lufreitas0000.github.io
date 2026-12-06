---
id: "diis-and-anderson-acceleration"
title: "DIIS and Anderson Acceleration"
subtitle: "Accelerating fixed-point loops using residual history—how it differs from Newton's method, and why it is blind to energy maxima"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 204
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "fixed-point-solvers"
  - "numerical-methods"
keywords:
  - "DIIS"
  - "Anderson acceleration"
  - "Pulay mixing"
  - "residual minimization"
  - "saddle capture"
summary: "Direct Inversion in the Iterative Subspace (DIIS, mathematically equivalent to Anderson acceleration) accelerates self-consistent loops by finding the optimal affine combination of the last m residuals. It is fast and matrix-free, but it is a finite-history secant accelerator—not exact Newton—and can converge rapidly onto unstable high-energy saddles."
---

Linear mixing is safe against unstable saddles, yet its convergence rate is only linear—often taking dozens or hundreds of expensive Hamiltonian diagonalizations near a phase transition. **DIIS** (*Direct Inversion in the Iterative Subspace*, introduced by Péter Pulay for quantum chemistry SCF loops) and **Anderson acceleration** (the equivalent fixed-point formulation in numerical analysis) speed convergence up dramatically using only the last $m$ iterates and residuals, with no Jacobian matrix required.

## The affine residual-minimization step {#algorithm}

Given a fixed-point map $\Phi : \mathbb{R}^D \to \mathbb{R}^D$ and residuals $\mathbf{r}_j \equiv \Phi(\mathbf{x}_j) - \mathbf{x}_j$, keep a sliding window of the most recent $m$ pairs $\{(\mathbf{x}_{k-m+1}, \mathbf{r}_{k-m+1}), \dots, (\mathbf{x}_k, \mathbf{r}_k)\}$. DIIS chooses affine weights $c_1, \dots, c_m \in \mathbb{R}$ solving the tiny constrained least-squares problem

$$
\min_{c_1,\dots,c_m}\;\left\|\sum_{j=1}^m c_j\,\mathbf{r}_j\right\|_2^2
\qquad\text{subject to}\qquad
\sum_{j=1}^m c_j = 1,
$$

which reduces to an $(m + 1) \times (m + 1)$ symmetric linear system built from the residual Gram matrix $B_{ij} = \mathbf{r}_i^T \mathbf{r}_j$ (in practice regularized with a tiny Tikhonov shift when consecutive residuals become nearly collinear). The next iterate then combines the weighted states and weighted outputs using a mixing factor $\eta_{\mathrm{mix}} \in (0, 1]$:

$$
\mathbf{x}_{k+1} = (1 - \eta_{\mathrm{mix}})\sum_{j=1}^m c_j\,\mathbf{x}_j + \eta_{\mathrm{mix}}\sum_{j=1}^m c_j\,\Phi(\mathbf{x}_j).
$$

Memory scales only as $\mathcal{O}(mD)$—tiny even on large real-space lattices where forming a $D \times D$ Jacobian is impossible.

## Do not conflate DIIS with exact Newton's method {#not-newton}

Because DIIS can be interpreted as a *multi-secant quasi-Newton* update (minimizing a change to an approximate inverse Jacobian over the $m$-step subspace; Walker & Ni 2011), it is sometimes casually referred to as "Newton." Keep the distinction crisp:

- **Exact Newton's method** differentiates $\mathbf{R}(\mathbf{x}) = \Phi(\mathbf{x}) - \mathbf{x}$ directly at the current point $\mathbf{x}_k$ and solves $J_R(\mathbf{x}_k)\,\Delta\mathbf{x} = -\mathbf{R}(\mathbf{x}_k)$, achieving quadratic local convergence on smooth maps.
- **DIIS / Anderson acceleration** never computes $J_R(\mathbf{x}_k)$; it infers curvature strictly from the $m$-dimensional history span of past steps, behaves like a truncated Krylov/multi-secant method (and matches GMRES only on *linear* problems without truncation), and depends sensitively on the history depth $m$, regularization, and mixing factor $\eta_{\mathrm{mix}}$.

## The physical hazard: energy-blind saddle capture {#pitfall}

Like any root-finder attacking $\mathbf{R}(\mathbf{x}) = \mathbf{0}$ directly without tracking energy descent, DIIS cannot tell a ground-state minimum from an unstable high-energy saddle whenever $J_R(\mathbf{x}_*) = J_\Phi(\mathbf{x}_*) - \mathbf{1}$ is invertible. On the exact two-parameter pure-Kitaev map at smooth finite temperature ($T = 0.1|K|$), the trivial zero-energy saddle $(0, 0)$ has invertible $J_R$ eigenvalues $\{+1.5, -3.5\}$. While DIIS cuts median iteration counts by roughly $4\times$ relative to damped Picard, it actively steers a large fraction of initial seeds—including small-amplitude seeds inside the negative-energy quadrant—straight onto the unstable $(0, 0)$ saddle, and similarly captures mountain-pass barrier saddles in a weak $[111]$ magnetic field.

**Operational takeaway:** Never trust a DIIS-converged solution on residual alone. Pair damped-Picard warm-up (to move away from saddles) with DIIS polish, then rank competing converged branches by variational energy and verify local stability independently.

---

**Where this appears across the site:** [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html) · [Majorana sc-MFT Foundations (Part 4)](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · [kitaev-mf: Majorana mean-field theory](kitaev-mf.html).

**Related concepts:** [Picard Iteration and Linear Mixing](picard-iteration-and-linear-mixing.html) · [Good Broyden Quasi-Newton Updates](good-broyden-quasi-newton.html) · [Newton-Type Basins of Attraction](newton-type-basins-of-attraction.html).

**Verified references:**
- P. Pulay, *Convergence acceleration of iterative sequences. The case of SCF iteration*, Chem. Phys. Lett. **73**(2), 393–398 (1980), [DOI: 10.1016/0009-2614(80)80396-4](https://doi.org/10.1016/0009-2614(80)80396-4).
- H. F. Walker and P. Ni, *Anderson Acceleration for Fixed-Point Iterations*, SIAM J. Numer. Anal. **49**(4), 1715–1735 (2011), [DOI: 10.1137/10078356X](https://doi.org/10.1137/10078356X).
