---
id: "scmft-part4-solvers-and-certificates"
title: "Majorana Mean-Field Theory (Part 4): Self-Consistent Solvers and Convergence Certificates"
subtitle: "Real skew-symmetric covariance extraction, matrix-sign purification, why naive warm starts freeze, and a four-gate certification protocol"
date: "2026-12"
revised_at: "2026-12"
order: 94
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–4)"
prerequisites: "Parts 1–3: Real skew-symmetric Majorana mean-field equations, Grassmannian stationarity, and KKT min–max constraints."
conventions: "conventions-v2.0: real skew-symmetric A in so(M), ground-state covariance Omega = i sgn(i A) = -A |A|^{-1}, dual residual g_i = (1/4)<R, V_i>_F."
external_url: "https://github.com/lufreitas0000/kitaev-mf"
source_links:
  - label: "kitaev-mf repository"
    url: "https://github.com/lufreitas0000/kitaev-mf"
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "numerical-methods"
  - "matrix-sign"
  - "verification"
keywords:
  - "canonical real skew-Schur"
  - "Newton-Schulz purification"
  - "Kenney-Laub Pade sign"
  - "DIIS Anderson acceleration"
  - "rebuilt commutator residual"
  - "12-Majorana Pfaffian"
figures:
  - src: "../../assets/img/gallery/feed/kitaev-mf-scmft-loop-certificates.svg"
    alt: "Self-consistent primal-dual fixed-point loop paired with the deterministic four-gate certification funnel covering stationarity, KKT feasibility, quantum representability, and Pfaffian parity and flux"
    caption: "Methodological blueprint for Majorana sc-MFT: real skew-symmetric covariance extraction and primal–dual acceleration feed into four independent algebraic and physical certification gates."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 4 of a four-part theoretical review of Majorana sc-MFT (strictly methodology, zero empirical benchmarks): how real skew-Schur and BLAS-3 matrix-sign purification compute Gaussian covariances, why naive inner warm-starting freezes identically, how primal–dual quasi-Newton solvers navigate KKT saddles, and the four-gate checklist separating certified states from numerical artifacts."
---

Once the self-consistent Majorana mean-field equations from [Parts 1–3](./scmft-part1-so4-spin-representations.html) are written down, solving them reliably on both Brillouin-zone meshes and large real-space torus clusters requires respecting the underlying skew-symmetric and primal–dual geometry. Equally important, a small iteration increment never certifies by itself that a converged iterate is a valid, stationary, gauge-neutral Gaussian state. This closing post summarizes the solver methodology and deterministic certification protocol—strictly at the level of mathematical algorithms, with no empirical benchmark exposition.

## 1. The primal–dual fixed-point map $\Phi$ {#fixed-point-map}

Stack all independent covariances and Lagrange multipliers into a real vector $X = (\operatorname{vec}(\mathsf{U}), \operatorname{vec}(\mathsf{V}), \boldsymbol{\lambda}) \in \mathbb{R}^D$, enforcing orthogonal skew retraction $\mathsf{V}_i \leftarrow \frac{1}{2}(\mathsf{V}_i - \mathsf{V}_i^T)$ after every step so floating-point roundoff cannot contaminate the symmetric sector. One evaluation $X \mapsto \Phi(X) = (\tilde{\mathsf{U}}, \tilde{\mathsf{V}}, \tilde{\boldsymbol{\lambda}})$ executes three deterministic stages:

1. **Real skew assembly:** Construct $\mathbf{A}(X) \in \mathfrak{so}(M)$ ($M = 4N$ for a spin lattice, $8N$ for a bilayer) or the Hermitian momentum fibers $\mathcal{H}(\mathbf{k}; X)$ on an inversion-symmetric Brillouin-zone mesh.
2. **Covariance extraction:** Compute $\Omega = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A})$ at $T = 0$ (or $\Omega_T = \mathrm{i}\tanh(\frac{\beta}{2}\mathrm{i}\mathbf{A})$ at $T > 0$) and read off $\tilde{\mathsf{V}}_i = \Omega_{ii}$ and $\tilde{\mathsf{U}}_{ij} = \Omega_{ij}$. In momentum space, summing negative-energy spectral projectors with symmetric weight $\frac{1}{2}$ on exact zero modes guarantees the exact canonical anticommutation sum rule via $\Pi^-(-\mathbf{k}) = \mathbf{1} - (\Pi^-(\mathbf{k}))^*$.
3. **Dual update:** Evaluate local gauge residuals $g_i^\alpha(\tilde{\mathsf{V}}) = \frac{1}{4}\langle\mathsf{R}^\alpha, \tilde{\mathsf{V}}_i\rangle_F$ and advance $\boldsymbol{\lambda}$ toward $\mathbf{g} = \mathbf{0}$.

## 2. Covariance extraction: Real skew-Schur vs. matrix-sign purification {#covariance-extraction}

On large real-space clusters, keeping all linear algebra strictly real halves memory immediately relative to complex Hermitian diagonalization. Two complementary real-arithmetic tracks avoid unnecessary complex overhead:

- **Track A (Canonical real skew-Schur decomposition):** Factor $\mathbf{A} = Q\bigl(\bigoplus_k \varepsilon_k J_2\bigr)Q^T$ ($Q \in \mathrm{O}(M)$, $\varepsilon_k \ge 0$, $J_2 = \begin{pmatrix}0 & 1 \\ -1 & 0\end{pmatrix}$), grouping separated $1\times 1$ null columns into zero-energy $2\times 2$ pairs before assembling $\Omega = Q\bigl(\bigoplus_k [-\operatorname{sgn}(\varepsilon_k)J_2]\bigr)Q^T$ (or $-\tanh(\beta\varepsilon_k/2)J_2$ at finite $T$). Crucially, this never forms the squared matrix $-\mathbf{A}^2$.
- **Track B (Eigenvector-free matrix-sign purification at $T = 0$):** Compute $\Omega = -\mathbf{A}|\mathbf{A}|^{-1}$ exclusively through cache-blocked BLAS-3 matrix multiplications. Initializing with an $\mathcal{O}(M^2)$ Gershgorin/Frobenius bound $\alpha > \|\mathbf{A}\|_2$ via $\mathbf{Y}_0 = -\mathbf{A}/\alpha$ ($\|\mathbf{Y}_0\|_2 < 1$), either **cubic Newton–Schulz** or **quintic Kenney–Laub Padé $[3/2]$** maps every nonzero imaginary eigenvalue $\pm\mathrm{i}x$ monotonically to $\pm\mathrm{i}$:

$$
\begin{aligned}
\text{Newton–Schulz (order 3):}\quad \mathbf{Y}_{k+1} &= \frac{1}{2}\mathbf{Y}_k\bigl(3\mathbf{1} + \mathbf{Y}_k^2\bigr), \\
\text{Kenney–Laub Padé } [3/2] \text{ (order 5):}\quad \mathbf{Y}_{k+1} &= \mathbf{Y}_k\bigl(5\mathbf{1} - 10\mathbf{Y}_k^2 + \mathbf{Y}_k^4\bigr)\bigl(\mathbf{1} - 10\mathbf{Y}_k^2 + 5\mathbf{Y}_k^4\bigr)^{-1}.
\end{aligned}
$$

Because $\mathbf{Y}_k^2 \preceq 0$ for skew-symmetric $\mathbf{Y}_k$, the Padé denominator $\mathbf{1} - 10\mathbf{Y}_k^2 + 5\mathbf{Y}_k^4$ is strictly symmetric positive definite (condition number $\le 16$), preserving exact skew-symmetry throughout.

**Why naive inner warm-starting freezes identically:** One might attempt to warm-start purification at outer iteration $t$ by setting $\mathbf{Y}_0 = \Omega^{(t-1)}$. Because any pure covariance obeys $(\Omega^{(t-1)})^2 = -\mathbf{1}$, substituting $\mathbf{Y}_0 = \Omega^{(t-1)}$ yields

$$
\mathbf{Y}_1 = \frac{1}{2}\Omega^{(t-1)}\bigl(3\mathbf{1} + (\Omega^{(t-1)})^2\bigr) = \frac{1}{2}\Omega^{(t-1)}(3\mathbf{1} - \mathbf{1}) = \Omega^{(t-1)},
$$

and identically in Padé $[3/2]$ since $(5 + 10 + 1)/(1 + 10 + 5) = 1$. Every polynomial or rational sign filter treats an idempotent projector as an exact fixed point and **completely ignores the updated Hamiltonian $\mathbf{A}^{(t)}$**. Exact self-consistency mandates cold-resetting $\mathbf{Y}_0 = -\mathbf{A}^{(t)}/\alpha$ inside each outer step, while warm-starting the *outer* parameter vector $X^{(t)}$.

## 3. Primal–dual fixed-point acceleration {#acceleration}

Solving $R(X) \equiv \Phi(X) - X = \mathbf{0}$ by damped Picard iteration converges only linearly and stalls near phase transitions. Explicit Newton–Raphson requires $\mathcal{O}(D)$ calls to $\Phi$ per Jacobian assembly and is prohibitive in real space. Production solvers therefore pair matrix-free quasi-Newton methods with dual preconditioning:

- **Joint DIIS / Anderson acceleration (Pulay 1980; Walker & Ni 2011):** Minimizes the linearized residual norm over an affine combination of the last $m$ iterates via an $(m+1)\times(m+1)$ Tikhonov-regularized Gram system in $\mathcal{O}(mD)$ memory.
- **Good Broyden and damped L-Broyden (Broyden 1965):** Builds rank-one inverse-Jacobian secant updates in $\mathcal{O}(D^2)$ (full Broyden for compact Bloch cells) or $\mathcal{O}(mD)$ (limited-memory Broyden for large real-space clusters, using damping $\alpha < 1$ to stabilize the $(D-m)$-dimensional orthogonal complement).
- **SPD-floored Lehmann dual preconditioning:** Preconditions the KKT multiplier step with the static Lehmann dual Hessian $\mathbf{H}_{\lambda\lambda} = -\partial\mathbf{g}/\partial\boldsymbol{\lambda} \succeq 0$ from [Part 3](./scmft-part3-kkt-constraints-and-models.html), floored to strictly positive eigenvalues to guard against indefinite spinodals.

## 4. The Four-Gate Convergence and Admissibility Protocol {#certificates}

A tiny step difference $\|X^{(k+1)} - X^{(k)}\|_\infty \le \epsilon_{\mathrm{fp}}$ is necessary but never sufficient. Every candidate solution must clear four independent deterministic gates:

| Gate | Mathematical Certificate | Failure Mode Caught |
| --- | --- | --- |
| **Gate 1: Stationarity** | $\|R(X)\|_\infty \le \epsilon_{\mathrm{fp}}$ and **rebuilt** commutator $\|[\mathbf{A}(\Phi(X)), \Omega(X)]\|_F \le \epsilon_{\mathrm{c}}$ | Slow-damping false stops; verifies true Grassmannian tangency instead of the trivial identity $[\mathbf{A}(X), \Phi(X)] \equiv 0$. |
| **Gate 2: KKT Dual** | $\max_{i,\alpha}|g_i^\alpha| \le \epsilon_g$ and dual concavity $\mathbf{H}_{\lambda\lambda} \succeq 0$ | Unconverged off-ridge iterates that produce fake sub-variational energy dips in the min–max saddle. |
| **Gate 3: Representability** | $\|\Omega + \Omega^T\|_\infty \le \epsilon_{\mathrm{skew}}$, $\mathbf{1} + \mathrm{i}\Omega \succeq 0$, $\|\Omega^2 + \mathbf{1}\|_F/\sqrt{M} \le \epsilon_{\mathrm{pur}}$ ($T=0$), Bloch–gauge sphere $\|2\mathbf{m}_i\|_2^2 + \|2\mathbf{g}_i\|_2^2 \le 1$, two-site positivity $\mathcal{C}_{ij} \succeq 0$ | Fermionic positivity violations, unphysical $|m| > 1$ magnetization, or loss of Gaussian purity. |
| **Gate 4: Parity & Flux** | Global parity $\operatorname{Pf}(\Omega) \in \{+1,-1\}$ and 12-Majorana plaquette $\mathcal{W}_p = +\operatorname{Pf}(\Omega|_{\partial p})$ | Unintended parity flips along continuation; divergence between factored $\prod u_b$ and true Gaussian flux under hybridization. |

Four subtle diagnostic rules anchor this checklist in practice:

1. **Rebuilt vs. trivial commutator (Gate 1):** Because $\Omega_{\mathrm{out}} = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}(X))$ shares the eigenbasis of $\mathbf{A}(X)$, $[\mathbf{A}(X), \Omega_{\mathrm{out}}] \equiv 0$ holds identically even on iteration one. True Grassmannian stationarity requires *rebuilding* $\mathbf{A}(\Phi(X))$ from the output state and testing $\|[\mathbf{A}(\Phi(X)), \Omega(X)]\|_F$.
2. **Exact 12-Majorana plaquette Pfaffian (Gate 4):** Ordering the 12 bond Majoranas around hexagon $p$ as $(b_{i_1}^{\alpha_1}, b_{j_1}^{\alpha_1}, \dots, b_{i_6}^{\alpha_6}, b_{j_6}^{\alpha_6})$, Wick's theorem gives the exact Gaussian plaquette expectation
$$
\mathcal{W}_p(\Omega) \equiv \left\langle\prod_{r=1}^6 (\mathrm{i} b_{i_r}^{\alpha_r} b_{j_r}^{\alpha_r})\right\rangle_\Omega = \mathrm{i}^6(-\mathrm{i})^6 \operatorname{Pf}\bigl(\Omega|_{\partial p}\bigr) = +\operatorname{Pf}\bigl(\Omega|_{\partial p}\bigr),
$$
evaluated stably via Parlett–Reid $LTL^T$ elimination (Wimmer 2012). Under finite fields or non-Kitaev exchange, cross-bond contractions distinguish $\mathcal{W}_p(\Omega)$ sharply from the naive product $\prod_{r=1}^6 u_r$.
3. **The $3 \mid L$ Dirac-node conditioning pitfall:** Whenever an $L\times L$ honeycomb torus has $L \equiv 0 \pmod 3$, the reciprocal grid hits the gapless Dirac point $\mathbf{K}$, pushing $\kappa(\mathbf{A}) \sim \epsilon_{\mathrm{mach}}^{-1}$. Forming $-\mathbf{A}^2$ squares the condition number and destroys half the double-precision mantissa bits; both direct real skew-Schur and matrix-sign purification avoid squaring the operator.
4. **Multi-basin continuation and vortex seeding:** Because $\mathcal{E}(\Omega)$ on $\mathrm{Gr}(2N, 4N)$ is non-convex, certifying a phase diagram demands bidirectional continuation (exposing hysteresis and spinodals), independent seed trials, and Gauss-law-preserving dual branch cuts ($\prod_p W_p = +1$) when probing vison pairs.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization and SO(4) Algebra](./scmft-part1-so4-spin-representations.html) · [Part 2: Hubbard–Stratonovich vs. the Variational Grassmannian](./scmft-part2-hs-and-grassmannian.html) · [Part 3: Local Gauge Constraints, KKT Geometry, and Analytical Models](./scmft-part3-kkt-constraints-and-models.html) · **Part 4 (this post)**.
