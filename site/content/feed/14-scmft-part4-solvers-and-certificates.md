---
id: "scmft-part4-solvers-and-certificates"
title: "Majorana Mean-Field Theory (Part 4): Self-Consistent Solvers and Convergence Certificates"
subtitle: "Real skew-Schur vs. matrix-sign purification trade-offs, why naive warm starts freeze, primal–dual acceleration, and the four-gate certification protocol"
date: "2026-12"
revised_at: "2026-12"
order: 94
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–7)"
prerequisites: "Parts 1–3: Real skew-symmetric Majorana mean-field equations, Grassmannian stationarity, and T=0 KKT min–max constraints."
conventions: "Zero-temperature (T=0) spin-1/2 lattice; real skew-symmetric A in so(4N); ground-state covariance Omega = i sgn(i A) = -A |A|^{-1}; dual residual g_i^a = <Rhat_i^a> = (1/4)<R^a, V_i> (denoted q_i^a in Parts 5–7); state vector x = (vec(U), vec(V), lambda); N_k x N_k momentum grids."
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
  - src: "../../assets/img/gallery/feed/scmft-loop-and-certificates.svg"
    alt: "Zero-temperature self-consistent primal-dual fixed-point loop paired with the deterministic four-gate certification funnel covering stationarity, KKT feasibility, quantum representability, and Pfaffian parity and flux"
    caption: "Methodological blueprint for zero-temperature Majorana sc-MFT: real skew-symmetric covariance extraction (Track A skew-Schur vs. Track B matrix-sign purification) and primal–dual acceleration feed into four independent algebraic and physical certification gates."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 4 of a self-contained seven-part theoretical review of Majorana sc-MFT (strictly methodology, zero empirical benchmarks): comparing Track A (real skew-Schur) against Track B (Newton–Schulz and Kenney–Laub Padé [3/2] matrix-sign purification) with concrete regime recommendations, explaining why naive inner warm-starting freezes identically, and detailing the four-gate certification checklist."
---

Once the zero-temperature Majorana mean-field equations from Parts 1–3 are written down, solving them reliably on both Brillouin-zone meshes and large real-space torus clusters requires respecting the underlying real skew-symmetric and primal–dual geometry. Equally important, a small iteration increment never certifies by itself that a converged iterate is a valid, stationary, gauge-neutral Gaussian state. This post summarizes the solver methodology and deterministic certification protocol—strictly at the level of mathematical algorithms—setting the stage for physical Gutzwiller projection and phase-diagram diagnostics in Parts 5–7.

## 1. The primal–dual fixed-point map $\Phi$ {#fixed-point-map}

Stack all independent edge covariances, vertex covariances, and Lagrange multipliers into a real state vector $x = (\operatorname{vec}(\mathsf{U}), \operatorname{vec}(\mathsf{V}), \boldsymbol{\lambda}) \in \mathbb{R}^D$, applying the orthogonal skew retraction $\mathsf{V}_i \leftarrow \frac{1}{2}(\mathsf{V}_i - \mathsf{V}_i^T)$ after every update so floating-point roundoff cannot leak into the symmetric sector. One evaluation $x \mapsto \Phi(x) = (\tilde{\mathsf{U}}, \tilde{\mathsf{V}}, \tilde{\boldsymbol{\lambda}})$ executes three deterministic stages:

1. **Real skew assembly:** Construct $\mathbf{A}(x) \in \mathfrak{so}(4N)$ in real space, or the $8\times 8$ (or $4 n_{\mathrm{sub}} \times 4 n_{\mathrm{sub}}$) Hermitian momentum fibers $\mathcal{H}(\mathbf{k}; x)$ on an inversion-symmetric $N_k \times N_k$ Brillouin-zone mesh.
2. **Zero-temperature covariance extraction:** Compute $\Omega = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A})$ (handling exact zero modes via either the symmetry-preserving limit $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ or a designated pure parity face $\mathrm{Gr}(m, 2m)$ from Part 2) and read off $\tilde{\mathsf{V}}_i = \Omega_{ii}$ and $\tilde{\mathsf{U}}_{ij} = \Omega_{ij}$. In momentum space, assigning symmetric weight $\frac{1}{2}$ to exact zero modes enforces the canonical anticommutation sum rule via $\Pi^-(-\mathbf{k}) = \mathbf{1} - (\Pi^-(\mathbf{k}))^*$.
3. **Dual residual update:** Evaluate local gauge violations $g_i^a(\tilde{\mathsf{V}}) = \langle\hat{R}_i^a\rangle = \frac{1}{4}\langle\mathsf{R}^a, \tilde{\mathsf{V}}_i\rangle$ and advance $\boldsymbol{\lambda}$ toward $\mathbf{g} = \mathbf{0}$.

## 2. Covariance extraction: Track A vs. Track B pros, cons, and recommendations {#covariance-extraction}

On large real-space clusters, keeping all linear algebra strictly real halves memory immediately relative to complex Hermitian diagonalization. Two complementary real-arithmetic tracks solve $\mathbf{A} \mapsto \Omega$ without ever squaring the matrix into $-\mathbf{A}^2$:

- **Track A (Canonical real skew-Schur decomposition):** Factor $\mathbf{A} = Q\bigl(\bigoplus_k \varepsilon_k J_2\bigr)Q^T$ ($Q \in \mathrm{O}(4N)$, $\varepsilon_k \ge 0$, $J_2 = \begin{pmatrix}0 & 1 \\ -1 & 0\end{pmatrix}$), pairing any separated $1\times 1$ zero blocks before assembling $\Omega = Q\bigl(\bigoplus_k [-\operatorname{sgn}(\varepsilon_k)J_2]\bigr)Q^T$ (or $-\tanh(\beta\varepsilon_k/2)J_2$ whenever finite-$T$ smoothing is enabled).
- **Track B (Eigenvector-free matrix-sign purification at $T = 0$):** Compute $\Omega = -\mathbf{A}|\mathbf{A}|^{-1}$ exclusively through cache-blocked BLAS-3 matrix products. Initializing with an $\mathcal{O}(M^2)$ Gershgorin/Frobenius bound $\alpha > \|\mathbf{A}\|_2$ via $\mathbf{Y}_0 = -\mathbf{A}/\alpha$ ($\|\mathbf{Y}_0\|_2 < 1$), either **cubic Newton–Schulz** or **quintic Kenney–Laub Padé $[3/2]$** maps every nonzero imaginary eigenvalue $\pm\mathrm{i}\xi$ monotonically to $\pm\mathrm{i}$:

$$
\begin{aligned}
\text{Newton–Schulz (order 3):}\quad \mathbf{Y}_{k+1} &= \frac{1}{2}\mathbf{Y}_k\bigl(3\mathbf{1} + \mathbf{Y}_k^2\bigr), \\
\text{Kenney–Laub Padé } [3/2] \text{ (order 5):}\quad \mathbf{Y}_{k+1} &= \mathbf{Y}_k\bigl(5\mathbf{1} - 10\mathbf{Y}_k^2 + \mathbf{Y}_k^4\bigr)\bigl(\mathbf{1} - 10\mathbf{Y}_k^2 + 5\mathbf{Y}_k^4\bigr)^{-1}.
\end{aligned}
$$

Because $\mathbf{Y}_k^2 \preceq 0$ for skew-symmetric $\mathbf{Y}_k$, the Padé denominator $\mathbf{1} - 10\mathbf{Y}_k^2 + 5\mathbf{Y}_k^4$ is strictly symmetric positive definite (condition number $\le 16$), preserving exact skew-symmetry at every step.

| Algorithm | Key Strengths | Key Limitations | Recommended Regime |
| --- | --- | --- | --- |
| **Track A: Real Skew-Schur** | Exact eigenvalues $\varepsilon_k$ and eigenvectors $Q$; handles exact zero modes, gapless Dirac points, finite-$T$ smoothing, and Lehmann Hessians natively; immune to $\kappa(\mathbf{A}) \to \infty$. | Higher constant prefactor (Householder/QR tridiagonalization is BLAS-2 memory-bound); slower on GPUs for $4N \gtrsim 10^3$. | **Default** for all $k$-space fibers, small/medium clusters ($4N \lesssim 1000$), gapless/near-critical regimes, finite-$T$ sweeps, and final certification passes. |
| **Track B1: Newton–Schulz (order 3)** | Pure GEMM (BLAS-3) with zero linear solves; trivial GPU acceleration; ideal when spectral gap $\Delta/\alpha$ is moderate. | Slow convergence when $\Delta/\alpha \ll 1$ ($\mathcal{O}(\log(\alpha/\Delta))$ iterations); gives $\Omega$ only (no explicit $\varepsilon_k$); does not handle finite $T$ directly. | Large gapped real-space clusters ($4N \gtrsim 1000$) on GPU/multi-core CPUs when the spectral gap is well open. |
| **Track B2: Kenney–Laub Padé $[3/2]$ (order 5)** | Quintic convergence cuts iteration count roughly in half vs. Newton–Schulz; SPD denominator ($\kappa \le 16$) stays rock-stable via Cholesky. | Adds one SPD Cholesky solve per iteration; still requires nonzero gap (or small shift) and yields $\Omega$ without individual $\varepsilon_k$. | Large real-space clusters with tighter spectral gaps ($\Delta/\alpha \sim 10^{-4}\text{--}10^{-2}$) where Newton–Schulz stalls yet full Schur is expensive. |

**Why naive inner warm-starting freezes identically:** One might try to warm-start Track B at outer iteration $t$ by setting $\mathbf{Y}_0 = \Omega^{(t-1)}$. Because any pure covariance obeys $(\Omega^{(t-1)})^2 = -\mathbf{1}$, substituting $\mathbf{Y}_0 = \Omega^{(t-1)}$ immediately gives

$$
\mathbf{Y}_1 = \frac{1}{2}\Omega^{(t-1)}\bigl(3\mathbf{1} + (\Omega^{(t-1)})^2\bigr) = \frac{1}{2}\Omega^{(t-1)}(3\mathbf{1} - \mathbf{1}) = \Omega^{(t-1)},
$$

and identically in Padé $[3/2]$ since $(5 + 10 + 1)/(1 + 10 + 5) = 1$. Every polynomial or rational sign filter treats an idempotent projector as an exact fixed point and **completely ignores the updated Hamiltonian $\mathbf{A}^{(t)}$**. Exact self-consistency mandates cold-resetting $\mathbf{Y}_0 = -\mathbf{A}^{(t)}/\alpha$ inside every outer step, while warm-starting the *outer* state vector $x^{(t)}$.

## 3. Primal–dual fixed-point acceleration {#acceleration}

Solving $R(x) \equiv \Phi(x) - x = \mathbf{0}$ by damped Picard iteration converges only linearly and stalls near phase transitions or KKT kinks. Production solvers therefore combine matrix-free quasi-Newton acceleration with dual preconditioning:

- **Joint DIIS / Anderson acceleration (Pulay 1980; Walker & Ni 2011):** Minimizes the linearized residual norm over an affine combination of the last $m$ iterates via an $(m+1)\times(m+1)$ Tikhonov-regularized Gram system in $\mathcal{O}(mD)$ memory.
- **Good Broyden and damped L-Broyden (Broyden 1965):** Builds rank-one inverse-Jacobian secant updates in $\mathcal{O}(D^2)$ (full Broyden for small Bloch cells) or $\mathcal{O}(mD)$ (limited-memory Broyden for large real-space clusters, using damping $\alpha < 1$ to stabilize the $(D-m)$-dimensional orthogonal complement).
- **SPD-floored Lehmann dual preconditioning:** Preconditions the KKT multiplier update with the static Lehmann dual Hessian $\mathbf{H}_{\lambda\lambda} = -\partial\mathbf{g}/\partial\boldsymbol{\lambda} \succeq 0$ from Part 3, floored to strictly positive eigenvalues to guard against indefinite spinodals and gap-closing kinks.

## 4. The Four-Gate Convergence and Admissibility Protocol {#certificates}

A tiny step difference $\|x^{(k+1)} - x^{(k)}\|_\infty \le \epsilon_{\mathrm{fp}}$ is necessary but never sufficient. Every candidate solution must clear four independent deterministic gates:

| Gate | Mathematical Certificate | Failure Mode Caught |
| --- | --- | --- |
| **Gate 1: Stationarity** | $\|R(x)\|_\infty \le \epsilon_{\mathrm{fp}}$ and **rebuilt** commutator $\|[\mathbf{A}(\Phi(x)), \Omega(x)]\|_F \le \epsilon_{\mathrm{c}}$ | Slow-damping false stops; verifies true Grassmannian tangency rather than the trivial identity $[\mathbf{A}(x), \Phi(x)] \equiv 0$. |
| **Gate 2: KKT Dual** | $\max_{i,a}|\langle\hat{R}_i^a\rangle| \le \epsilon_g$ and dual concavity $\mathbf{H}_{\lambda\lambda} \succeq 0$ (or $\mathbf{0} \in \partial d(\boldsymbol{\lambda}^*)$ at a kink) | Unconverged off-ridge iterates that produce fake sub-variational energy dips in the $T = 0$ min–max saddle. |
| **Gate 3: Representability** | $\|\Omega + \Omega^T\|_\infty \le \epsilon_{\mathrm{skew}}$, $\mathbf{1} + \mathrm{i}\Omega \succeq 0$, $\|\Omega^2 + \mathbf{1}\|_F/\sqrt{4N} \le \epsilon_{\mathrm{pur}}$ (gapped $T=0$), Bloch–gauge sphere $\|2\mathbf{m}_i\|_2^2 + \|2\mathbf{g}_i\|_2^2 \le 1$, two-site positivity $\mathcal{C}_{ij} \succeq 0$ | Fermionic positivity violations, unphysical $|2\mathbf{m}_i| > 1$ magnetization, or unintended loss of Gaussian purity. |
| **Gate 4: Parity & Flux** | Global parity $\operatorname{Pf}(\Omega) \in \{+1,-1\}$, smallest singular value $\varepsilon_{\min}$, and 12-Majorana plaquette $\mathcal{W}_p = +\operatorname{Pf}(\Omega|_{\partial p})$ | Unintended parity flips across gap closings; divergence between naive $\prod u_b$ and exact Gaussian flux under hybridization. |

Four subtle diagnostic rules anchor this checklist in practice:

1. **Rebuilt vs. trivial commutator (Gate 1):** Because $\Omega_{\mathrm{out}} = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}(x))$ shares the eigenbasis of $\mathbf{A}(x)$, $[\mathbf{A}(x), \Omega_{\mathrm{out}}] \equiv 0$ holds identically even on iteration one. True Grassmannian stationarity requires *rebuilding* $\mathbf{A}(\Phi(x))$ from the output state and testing $\|[\mathbf{A}(\Phi(x)), \Omega(x)]\|_F$.
2. **Exact 12-Majorana plaquette Pfaffian (Gate 4):** Ordering the 12 bond Majoranas around hexagon $p$ as $(\gamma_{i_1}^{a_1}, \gamma_{j_1}^{a_1}, \dots, \gamma_{i_6}^{a_6}, \gamma_{j_6}^{a_6})$, Wick's theorem gives the exact Gaussian plaquette expectation

$$
\mathcal{W}_p(\Omega) \equiv \left\langle\prod_{r=1}^6 (\mathrm{i} \gamma_{i_r}^{a_r} \gamma_{j_r}^{a_r})\right\rangle_\Omega = \mathrm{i}^6(-\mathrm{i})^6 \operatorname{Pf}\bigl(\Omega|_{\partial p}\bigr) = +\operatorname{Pf}\bigl(\Omega|_{\partial p}\bigr),
$$

evaluated stably via Parlett–Reid $LTL^T$ elimination (Wimmer 2012). Under finite fields or non-Kitaev exchange, cross-bond contractions distinguish $\mathcal{W}_p(\Omega)$ sharply from the naive product $\prod_{r=1}^6 u_r$.
3. **The $3 \mid N_k$ Dirac-node conditioning pitfall:** Whenever an $N_k \times N_k$ honeycomb reciprocal mesh satisfies $N_k \equiv 0 \pmod 3$, the grid lands directly on the gapless Dirac corners $\pm\mathbf{K}$, driving $\kappa(\mathbf{A}) \sim \epsilon_{\mathrm{mach}}^{-1}$. Forming $-\mathbf{A}^2$ squares the condition number and destroys half the double-precision mantissa bits; both direct real skew-Schur and matrix-sign purification avoid squaring the operator.
4. **Multi-basin continuation and vison seeding:** Because $\mathcal{E}(\Omega)$ on $\mathrm{Gr}(2N, 4N)$ is non-convex, certifying a phase diagram demands bidirectional continuation (exposing hysteresis and spinodals), independent random seeds, and Gauss-law-preserving dual branch cuts ($\prod_p W_p = +1$) when inserting vison pairs.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization](./scmft-part1-so4-spin-representations.html) · [Part 2: HS Path Integrals & Grassmannian](./scmft-part2-hs-and-grassmannian.html) · [Part 3: KKT Constraints & Lift Selection](./scmft-part3-kkt-constraints-and-models.html) · **Part 4 (this post)** · [Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · [Part 6: Klein Duality, RPA & Multi-Cell Phases](./kmf-foundations-part6-symmetry-rpa-and-multicell.html) · [Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
