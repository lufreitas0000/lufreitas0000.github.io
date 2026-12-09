---
id: "orthogonal-grassmannian-variational-manifold"
title: "Orthogonal Grassmannian Variational Manifold"
subtitle: "Why pure Gaussian Majorana states form a compact Riemannian manifold whose tangent projections and Skew-Schur decompositions govern self-consistent mean-field theory"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 231
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "grassmannian"
  - "scmft"
  - "majorana-mean-field"
keywords:
  - "orthogonal Grassmannian"
  - "Gaussian Majorana states"
  - "covariance matrix"
  - "Skew-Schur decomposition"
  - "Riemannian optimization"
summary: "Every pure Gaussian state of 4N Majorana fermions is uniquely represented by a real skew-symmetric orthogonal covariance matrix on the compact orthogonal Grassmannian manifold OGr(2N, 4N), giving self-consistent mean-field theory a clean geometric and variational structure."
---

A pure fermionic Gaussian (quasi-free) state on $N$ spin-$1/2$ sites—modeled by $4N$ real Majorana operators $\gamma_1, \dots, \gamma_{4N}$—is completely determined by its real skew-symmetric covariance matrix $\Omega_{ab} = +\frac{\mathrm{i}}{2}\langle [\gamma_a, \gamma_b] \rangle$. Requiring the state to be pure forces $\Omega^2 = -\mathbf{1}_{4N}$, confining every variational mean-field state to a smooth, compact Riemannian homogeneous space: the **orthogonal Grassmannian** $\mathrm{OGr}(2N, 4N) \cong \mathrm{O}(4N)/\mathrm{U}(2N)$.

Think of optimizing a marble rolling across the surface of a high-dimensional sphere rather than through flat Euclidean space: a naive straight-line step pushes the marble off the sphere (destroying purity), so self-consistent mean-field solvers must either project the gradient onto the tangent plane or purify back onto $\Omega^2 = -\mathbf{1}$ via Skew-Schur or Padé matrix-sign steps.

## Manifold constraints, tangent space, and stationarity {#grassmannian-geometry}

On $\mathrm{OGr}(2N, 4N)$, a pure covariance matrix $\Omega$, its Riemannian tangent space $T_\Omega \mathrm{OGr}$, and the stationarity condition for a Wick energy functional $E(\Omega)$ with real skew-symmetric generator $\mathbf{A}(\Omega) = 4\,\partial E / \partial \Omega$ ($\delta E = -\frac{1}{4}\operatorname{Tr}(\mathbf{A}\,\delta\Omega)$, single-particle matrix $h(\Omega) = +\mathrm{i}\mathbf{A}(\Omega)$) obey (**[Theorem / E1]**):

$$
\begin{aligned}
\mathrm{OGr}(2N, 4N)
  &= \bigl\{\Omega \in \mathbb{R}^{4N \times 4N} :
    \Omega^T = -\Omega,\; \Omega^2 = -\mathbf{1}_{4N}\bigr\}, \\
T_\Omega \mathrm{OGr}
  &= \bigl\{\Delta = [X, \Omega] : X^T = -X,\;
    \{\Delta, \Omega\} = 0\bigr\}, \\
[\mathbf{A}(\Omega), \Omega] &= 0
  \qquad (\text{Riemannian stationarity on }\mathrm{OGr}).
\end{aligned}
$$

- **Two disconnected parity sheets:** Because $\det \Omega = +1$ while $\operatorname{Pf}(\Omega) = \pm 1$, $\mathrm{OGr}(2N, 4N)$ splits into two disconnected topological components ($\mathrm{SO}(4N)/\mathrm{U}(2N)$) corresponding to even and odd total fermion parity—preventing any smooth path on the manifold from crossing between parity sectors (**[Theorem / E1]**).
- **Exact purification:** Given the quadratic mean-field Hamiltonian $\widehat{H}_{\mathrm{MF}} = \frac{\mathrm{i}}{4}\gamma^T \mathbf{A} \gamma + E_{\mathrm{const}}$ with real skew-symmetric $\mathbf{A}(\Omega)$ ($h(\Omega) = +\mathrm{i}\mathbf{A}$), the zero-temperature Gaussian ground-state covariance is $\Omega = -\mathbf{A}|\mathbf{A}|^{-1}$, computed either via canonical real Skew-Schur diagonalization (Track A) or quintic Padé matrix-sign purification with cold reset (Track B) (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: non-Gaussian entanglement and KKT faces {#boundary}

Restricting the variational ansatz to $\mathrm{OGr}(2N, 4N)$ captures arbitrary free-fermion pairings and spin-liquid mean fields, yet cannot directly represent non-Gaussian correlations such as Gutzwiller projection $P_G$ or multi-fermion bound states (**[Boundary / E3]**). At zero temperature, gap closings create singular boundary faces where $\Omega = -A|A|^{-1}$ becomes discontinuous and Karush–Kuhn–Tucker (`KKT`) subgradient conditions govern stationarity (**[Numerical / E2]**).

---

**Where this appears across the site:** [Gaussian Kinematics & 2PI Structure (`KMF-102`)](../../seminars/non-integrable-kitaev-layer/scmft-part2-hs-and-grassmannian.html) · [Self-Consistent Solvers & Convergence Certificates (`KMF-104`)](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · [Fixed-Point Relaxation & Fractal Basins (`KMF-105`)](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html).

**Related concepts:** [Gaussian States and Wick Energy](gaussian-wick-energy.html) · [Degenerate Zero-Temperature Projectors and KKT Kinks](degenerate-zero-temperature-projectors.html) · [Picard Iteration and Linear Mixing](picard-iteration-and-linear-mixing.html).

**Verified references:**

- S. G. Saheli, J. Lin, H. Hu, and F. Krüger, *Majorana-fermion mean field theories of Kitaev quantum spin liquids*, Phys. Rev. B **109**, 014407 (2024), [arXiv:2310.10230](https://arxiv.org/abs/2310.10230).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
