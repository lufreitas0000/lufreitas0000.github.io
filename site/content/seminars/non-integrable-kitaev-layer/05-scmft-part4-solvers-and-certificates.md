---
id: "scmft-part4-solvers-and-certificates"
topic_code: "KMF-104"
track_id: "non-integrable-kitaev-layer"
title: "Self-Consistent Solvers & Convergence Certificates"
subtitle: "Real skew-Schur vs. matrix-sign purification trade-offs, why naive warm starts freeze, primal–dual acceleration, and the four-gate certification protocol"
revised_at: "2026-12-08"
order: 40
module_mode: "sequence"
sequence_group: "majorana-scmft-foundations"
sequence_title: "Majorana Mean-Field Foundations"
sequence_index: 4
sequence_total: 4
legacy_redirect_from: "notes/feed/scmft-part4-solvers-and-certificates.html"
related_modules:
  - "fixed-point-dynamics-and-basins"
  - "bulk-phases-projection-and-rpa"
  - "vortex-properties-ldos-and-interactions"
  - "exact-sum-rules-and-topological-constraints"
visible: true
evidence_status: "expository-synthesis"
prerequisites: ""
conventions: "Zero-temperature ($T = 0$) spin-$1/2$ lattice; real skew-symmetric kernel $A \\in \\mathfrak{so}(4N)$; ground-state correlation matrix $\\Omega = i\\,\\mathrm{sgn}(iA) = -A|A|^{-1}$; dual residual $g_i^a = \\langle\\hat{R}_i^a\\rangle = \\frac{1}{4}\\langle R^a, V_i\\rangle$; state vector $x = (\\mathrm{vec}(U), \\mathrm{vec}(V), \\lambda)$; $N_k \\times N_k$ momentum grids."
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
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Wimmer (2012), ACM Trans. Math. Softw. 38, 30"
    url: "https://arxiv.org/abs/1102.3440"
  - label: "Pedrocchi, Chesi & Loss (2011), Phys. Rev. B 84, 165414"
    url: "https://arxiv.org/abs/1105.4573"
  - label: "Saheli, Lin, Hu & Krüger (2024), Phys. Rev. B 109, 014407"
    url: "https://arxiv.org/abs/2310.10230"
figures:
  - src: "../../assets/img/gallery/feed/scmft-loop-and-certificates.svg"
    alt: "Zero-temperature self-consistent primal-dual fixed-point loop paired with the deterministic four-gate certification funnel covering rebuilt stationarity, returned-Omega KKT feasibility, quantum representability, and intended Pfaffian parity and flux"
    caption: "Methodological blueprint for zero-temperature Majorana sc-MFT: real skew-symmetric covariance extraction (Track A skew-Schur vs. Track B Newton–Schulz or principal Padé $g_5$ purification) and frozen-Lehmann-preconditioned primal–dual acceleration feed into four independent algebraic and physical certification gates."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "How to solve and certify zero-temperature Majorana mean-field equations reliably: distinguishing step increments from true residuals, comparing real skew-Schur diagonalization against Newton–Schulz and quintic Padé ($g_5$) matrix-sign purification, explaining why naive warm starts freeze, and setting out a four-gate certification protocol."
glossary_terms:
  - "picard-mixing"
  - "diis-anderson"
  - "good-broyden"
  - "newton-basins"
  - "kkt-kinks"
  - "gaussian-wick"
  - "orthogonal-grassmannian"
  - "majorana-clifford"
  - "z2-vison"
  - "kitaev-honeycomb-model"
---

A small iteration **step increment** $\|x^{(k+1)} - x^{(k)}\|_\infty$ never certifies a converged mean-field solution: heavy damping can shrink the step arbitrarily far from any root while leaving the **equation residual** $\|R(x)\|_\infty = \|\Phi(x) - x\|_\infty$ and rebuilt Grassmannian commutator $\|[\mathbf{A}(\Phi(x)), \Omega]\|_F$ large. Solving the zero-temperature Majorana mean-field equations reliably on both Brillouin-zone meshes and large real-space torus clusters requires respecting the underlying real skew-symmetric and primal–dual geometry—and certifying every output against independent algebraic and physical gates.

## 1. The primal–dual fixed-point map $\Phi$ {#fixed-point-map}

Stack all independent edge static correlations (covariances), vertex static correlations, and Lagrange multipliers into a real state vector $x = (\operatorname{vec}(\mathsf{U}), \operatorname{vec}(\mathsf{V}), \boldsymbol{\lambda}) \in \mathbb{R}^D$, applying the orthogonal skew retraction $\mathsf{V}_i \leftarrow \frac{1}{2}(\mathsf{V}_i - \mathsf{V}_i^T)$ after every update so floating-point roundoff cannot leak into the symmetric sector. One evaluation $x \mapsto \Phi(x) = (\tilde{\mathsf{U}}, \tilde{\mathsf{V}}, \tilde{\boldsymbol{\lambda}})$ executes three deterministic stages (summarized in the left loop of KMF-104-F01):

1. **Real skew assembly:** Construct $\mathbf{A}(x) \in \mathfrak{so}(4N)$ in real space, or the $8\times 8$ (or $4 n_{\mathrm{sub}} \times 4 n_{\mathrm{sub}}$) Hermitian momentum fibers $\mathcal{H}(\mathbf{k}; x)$ on an inversion-symmetric $N_k \times N_k$ Brillouin-zone mesh.
2. **Zero-temperature covariance extraction:** Compute $\Omega = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A})$ (handling exact zero modes via either the symmetry-preserving limit $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ or a designated pure parity face $\mathrm{Gr}(m, 2m)$ from Part 2) and read off $\tilde{\mathsf{V}}_i = \Omega_{ii}$ and $\tilde{\mathsf{U}}_{ij} = \Omega_{ij}$. In momentum space, assigning symmetric weight $\frac{1}{2}$ to exact zero modes enforces the canonical anticommutation sum rule via $\Pi^-(-\mathbf{k}) = \mathbf{1} - (\Pi^-(\mathbf{k}))^*$.
3. **Dual residual update:** Evaluate local gauge violations $g_i^a(\tilde{\mathsf{V}}) = \langle\hat{R}_i^a\rangle = \frac{1}{4}\langle\mathsf{R}^a, \tilde{\mathsf{V}}_i\rangle$ and advance $\boldsymbol{\lambda}$ toward $\mathbf{g} = \mathbf{0}$.

## 2. Covariance extraction: Track A vs. Track B pros, cons, and recommendations {#covariance-extraction}

<details class="tufte-sidenote" id="sn-kmf104-projectors-ogr" markdown="1">
<summary>Wiki · Zero-mode projectors &amp; Grassmannian manifold</summary>

Exact zero-mode projector handling at $T = 0$ and the real orthogonal Grassmannian geometry underlying Track A skew-Schur and Track B matrix-sign purification. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Degenerate $T = 0$ projectors →</a> · <span class="glossary-wiki-planned" data-glossary-term="orthogonal-grassmannian" data-wiki-slug="orthogonal-grassmannian-variational-manifold">Concept Wiki note planned</span>

</details>

On large real-space clusters, keeping all linear algebra strictly real halves memory immediately relative to complex Hermitian diagonalization. Two complementary real-arithmetic tracks solve $\mathbf{A} \mapsto \Omega$ without ever squaring the matrix into $-\mathbf{A}^2$:

- **Track A (Canonical real skew-Schur decomposition):** Factor $\mathbf{A} = Q\bigl(\bigoplus_k \varepsilon_k J_2\bigr)Q^T$ ($Q \in \mathrm{O}(4N)$, $\varepsilon_k \ge 0$, $J_2 = \begin{pmatrix}0 & 1 \\ -1 & 0\end{pmatrix}$), pairing any separated $1\times 1$ zero blocks before assembling $\Omega = Q\bigl(\bigoplus_k [-\operatorname{sgn}(\varepsilon_k)J_2]\bigr)Q^T$ (or $-\tanh(\beta\varepsilon_k/2)J_2$ whenever finite-$T$ smoothing is enabled).
- **Track B (Eigenvector-free matrix-sign purification at $T = 0$):** Compute $\Omega = -\mathbf{A}|\mathbf{A}|^{-1}$ exclusively through cache-blocked BLAS-3 matrix products (`dgemm`). Initializing with an $\mathcal{O}(M^2)$ Gershgorin/Frobenius bound $\alpha > \|\mathbf{A}\|_2$ via $\mathbf{Y}_0 = -\mathbf{A}/\alpha$ ($\|\mathbf{Y}_0\|_2 < 1$), either the **Newton–Schulz cubic polynomial map** (which achieves **quadratic** local convergence, since near $\xi = 1 - e$ its scalar error obeys $1 - \frac{1}{2}(1-e)[3 - (1-e)^2] = \frac{3}{2}e^2 - \frac{1}{2}e^3$) or Kenney and Laub's **fifth-order principal Padé map $g_5$** (a $[2/2]$ Padé approximant in the squared residual $z = \mathbf{1} + \mathbf{Y}_k^2$, achieving **quintic** local convergence $\mathcal{O}(e^5)$) maps every nonzero imaginary eigenvalue $\pm\mathrm{i}\xi$ ($0 < \xi < 1$) monotonically to $\pm\mathrm{i}$:

$$
\begin{aligned}
\mathbf{Y}_{k+1}^{\mathrm{NS}}
  &= \frac{1}{2}\mathbf{Y}_k\bigl(3\mathbf{1} + \mathbf{Y}_k^2\bigr)
     \qquad (\text{cubic map, quadratic conv.}), \\[4pt]
\mathbf{Y}_{k+1}^{g_5}
  &= \mathbf{Y}_k\bigl(5\mathbf{1} - 10\mathbf{Y}_k^2 + \mathbf{Y}_k^4\bigr)
     \bigl(\mathbf{1} - 10\mathbf{Y}_k^2 + 5\mathbf{Y}_k^4\bigr)^{-1} \\
  &\qquad (\text{Kenney–Laub } [2/2]\text{ Padé in } z,\; \text{quintic conv.}).
\end{aligned}
$$

Because $\mathbf{Y}_k^2 \preceq 0$ for skew-symmetric $\mathbf{Y}_k$, the Padé denominator $\mathbf{1} - 10\mathbf{Y}_k^2 + 5\mathbf{Y}_k^4$ is strictly symmetric positive definite (condition number $\le 16$), preserving exact skew-symmetry at every step. (Near exact zero modes $\xi \to 0$, both maps fix $0 \mapsto 0$ in exact arithmetic, though tiny floating-point perturbations of exact zeros can slowly amplify unless Track A or explicit zero-mode projection is used.)

| Algorithm | Key Strengths | Key Limitations | Recommended Regime |
| --- | --- | --- | --- |
| **Track A: Real Skew-Schur** | Gap-independent; yields exact $\{\varepsilon_k\}$, $\ker\mathbf{A}$, frozen $\mathbf{H}_{\lambda\lambda}$, finite-$T$ smoothing, and exact $\operatorname{Pf}(\Omega)$ natively. | Lower BLAS-3 arithmetic intensity during QR/Hessenberg reduction on very large dense real-space matrices and GPUs. | **Default** for all Bloch-space runs, small-to-moderate real-space clusters, gapless/near-critical regimes, and any run requiring Lehmann preconditioning or exact zero-mode/parity diagnostics. |
| **Track B1: Newton–Schulz (quadratic conv.)** | Pure `dgemm` (zero linear solves); high BLAS-3/GPU throughput; trivial to implement. | Iteration count grows as $\mathcal{O}(\ln(1/\Delta_{\min}))$ for small relative gaps $\Delta_{\min}$; returns $\Omega$ only (no $\{\varepsilon_k\}$ or $\mathbf{H}_{\lambda\lambda}$). | Large, well-gapped real-space clusters on GPU or high-core-count nodes where only $\Omega$ is needed per step. |
| **Track B2: Principal Padé $g_5$ ($[2/2]$, quintic)** | Quintic convergence ($\mathcal{O}(e^5)$) cuts iteration count sharply at narrower gaps; SPD denominator ($\kappa \le 16$) stays stable via Cholesky. | Adds one SPD Cholesky solve per iteration; still requires nonzero gap (or explicit zero-mode projection) and returns no eigenvectors for $\mathbf{H}_{\lambda\lambda}$. | Large gapped real-space clusters with narrower relative gaps where Newton–Schulz stalls yet full Schur is expensive. |

**Why naive inner warm-starting freezes identically:** One might try to warm-start Track B at outer iteration $t$ by setting $\mathbf{Y}_0 = \Omega^{(t-1)}$. Because any pure covariance obeys $(\Omega^{(t-1)})^2 = -\mathbf{1}$, substituting $\mathbf{Y}_0 = \Omega^{(t-1)}$ immediately gives

$$
\begin{aligned}
\mathbf{Y}_1
  &= \frac{1}{2}\Omega^{(t-1)}\bigl(3\mathbf{1} + (\Omega^{(t-1)})^2\bigr) \\
  &= \frac{1}{2}\Omega^{(t-1)}(3\mathbf{1} - \mathbf{1})
  = \Omega^{(t-1)},
\end{aligned}
$$

and identically in principal Padé $g_5$ since $(5 + 10 + 1)/(1 + 10 + 5) = 1$. Every polynomial or rational sign filter treats an idempotent projector as an exact fixed point and **completely ignores the updated Hamiltonian $\mathbf{A}^{(t)}$**. Exact self-consistency mandates cold-resetting $\mathbf{Y}_0 = -\mathbf{A}^{(t)}/\alpha$ inside every outer step, while warm-starting the *outer* state vector $x^{(t)}$.

## 3. Primal–dual fixed-point acceleration {#acceleration}

<details class="tufte-sidenote" id="sn-kmf104-picard-diis-broyden" markdown="1">
<summary>Wiki · Picard mixing, DIIS &amp; Good Broyden</summary>

Compare linear mixing against residual-history extrapolation and secant updates: <a class="glossary-wiki-link" data-glossary-term="picard-mixing" href="../../notes/feed/picard-iteration-and-linear-mixing.html">Picard &amp; mixing →</a> · <a class="glossary-wiki-link" data-glossary-term="diis-anderson" href="../../notes/feed/diis-and-anderson-acceleration.html">DIIS / Anderson →</a> · <a class="glossary-wiki-link" data-glossary-term="good-broyden" href="../../notes/feed/good-broyden-quasi-newton.html">Good Broyden →</a>

</details>

Solving $R(x) \equiv \Phi(x) - x = \mathbf{0}$ by damped Picard iteration converges only linearly and stalls near phase transitions or KKT kinks. Production solvers therefore combine matrix-free quasi-Newton acceleration with dual preconditioning:

- **Joint DIIS / Anderson acceleration (Pulay 1980; Walker & Ni 2011):** Minimizes the linearized residual norm over an affine combination of the last $m$ iterates via an $(m+1)\times(m+1)$ Tikhonov-regularized Gram system in $\mathcal{O}(mD)$ memory.
- **Good Broyden and damped L-Broyden (Broyden 1965):** Builds rank-one inverse-Jacobian secant updates in $\mathcal{O}(D^2)$ (full Broyden for small Bloch cells) or $\mathcal{O}(mD)$ (limited-memory Broyden for large real-space clusters, using linear mixing $\eta_{\mathrm{mix}} < 1$ to stabilize the $(D-m)$-dimensional orthogonal complement, distinct from the Frobenius spectral bound $\alpha > \|\mathbf{A}\|_2$ above).
- **SPD-floored frozen-Lehmann dual preconditioning:** Preconditions the KKT multiplier update with the **frozen-background** static Lehmann dual Hessian $\mathbf{H}_{\lambda\lambda} = -(\partial\mathbf{g}/\partial\boldsymbol{\lambda})|_{\mathsf{U},\mathsf{V}} \succeq 0$ from Part 3 (used as a local preconditioner rather than equating it to the full interacting branch susceptibility $\chi^{\mathrm{branch}}$), floored to strictly positive eigenvalues with damped subgradient fallback near $T = 0$ gap-closing kinks or spinodals.

### Interactive phase portrait: pure-Kitaev 2-parameter relaxation {#relaxation-animation}

<details class="tufte-sidenote" id="sn-kmf104-basins-kmf105" markdown="1">
<summary>Wiki &amp; Companion · Newton-type basins &amp; KMF-105</summary>

Full stability theorems, pixel-exact fractal basin atlases, and weak-$[111]$-field bifurcation analysis live in [Fixed-Point Relaxation &amp; Fractal Basins (KMF-105)](fixed-point-dynamics-and-basins.html). <a class="glossary-wiki-link" data-glossary-term="newton-basins" href="../../notes/feed/newton-type-basins-of-attraction.html">Newton-type basins Wiki →</a>

</details>

Before trusting any solver in high-dimensional parameter spaces, watch how all four fixed-point algorithms behave on the **exact zero-field, zero-multiplier pure-Kitaev honeycomb reduction** ($K = -1$, $\mathbf{h} = \mathbf{0}$, $\boldsymbol{\lambda} = \mathbf{0}$, $C_3$-symmetric uniform ansatz). Here the gauge constraint vanishes identically and only **two real static correlations** remain: the bond gauge pairing $\chi_b \equiv \mathsf{U}_c^{cc} = \mathrm{i}\langle\gamma_A^c\gamma_B^c\rangle$ and the itinerant matter hopping $\chi_0 \equiv \mathsf{U}_c^{00} = \mathrm{i}\langle\gamma_A^0\gamma_B^0\rangle$, with variational energy $E_{\mathrm{var}}(\chi_b, \chi_0)/N = +\frac{3}{8}|K|\,\chi_b\chi_0$. Exploiting the exact $\mathbb{Z}_2$ gauge symmetry $(\chi_b, \chi_0) \mapsto (-\chi_b, -\chi_0)$, the compact preview below probes initial seeds across the right half-plane $\chi_b > 0$ (KMF-104-F02):

<figure class="kmf-island kmf-island--wide" id="kmf-relaxation" aria-labelledby="kmf-relaxation-caption">
<figcaption id="kmf-relaxation-caption">Mean-field relaxation phase portrait: Plain Picard vs. Damped Picard vs. DIIS vs. Good Broyden</figcaption>
<p class="kmf-caption">Exact 2-parameter pure-Kitaev map Φ(χ<sub>b</sub>, χ<sub>0</sub>) starting at step k = 0 from a uniform ensemble in the Z<sub>2</sub>-reduced half-plane χ<sub>b</sub> &gt; 0. Toggle between smooth finite temperature (T = 0.1|K|, β = 10) and the discontinuous T = 0 spectral projector, or switch to single-solver view and click the canvas to drop a custom seed.</p>
<div class="kmf-viewport">
<img src="../../assets/img/islands/scmft-relaxation-static.svg" alt="Static 2x2 phase portrait at T = 0.1|K| showing Plain Picard period-2 trapping, Damped Picard 100% convergence to the two Z2-equivalent QSL minima, and DIIS/Broyden fast convergence alongside substantial capture onto the unstable trivial saddle (0, 0)." loading="lazy" decoding="async">
<canvas width="760" height="680" role="img" aria-label="Interactive pure-Kitaev 2-parameter mean-field relaxation phase portrait" hidden></canvas>
</div>
<div class="kmf-controls" hidden>
<div class="kmf-relax-row">
<button type="button" id="kmf-rel-play">Play</button>
<button type="button" id="kmf-rel-prev">Step −1</button>
<button type="button" id="kmf-rel-next">Step +1</button>
<button type="button" id="kmf-rel-reset">Reset</button>
<label for="kmf-rel-step">Step k: <output for="kmf-rel-step">0</output> <input id="kmf-rel-step" type="range" min="0" max="40" step="1" value="0"></label>
</div>
<div class="kmf-relax-row">
<label for="kmf-rel-regime">Regime:
<select id="kmf-rel-regime">
<option value="smooth" selected>Smooth T = 0.1|K| (β = 10, saddle at 0)</option>
<option value="t0">Exact T = 0 (discontinuous projector)</option>
</select></label>
<label for="kmf-rel-view">View:
<select id="kmf-rel-view">
<option value="race" selected>2×2 All-Solvers Race</option>
<option value="picard_plain">Single: Plain Picard (η<sub>mix</sub> = 1)</option>
<option value="picard_damped">Single: Damped Picard</option>
<option value="diis">Single: DIIS / Anderson (m = 3)</option>
<option value="broyden">Single: Good Broyden</option>
</select></label>
<label for="kmf-rel-alpha">Mixing η<sub>mix</sub>: <output for="kmf-rel-alpha">0.50</output> <input id="kmf-rel-alpha" type="range" min="0.10" max="1.00" step="0.05" value="0.50"></label>
<label><input id="kmf-rel-trails" type="checkbox" checked> Trails</label>
</div>
<p class="kmf-readout" id="kmf-relaxation-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">Key lesson: at smooth T = 0.1|K|, Damped Picard avoids the unstable (0, 0) saddle completely, whereas fast quasi-Newton root-finders (DIIS and Broyden) finish ~4× faster yet capture substantial fractions of Quadrant I and small-amplitude Quadrant IV seeds onto (0, 0). Full stability proofs and pixel-exact basin atlases are developed in KMF-105; solving R(x) = 0 is never sufficient without energy and stability certification.</p>
</figure>
<script type="module" src="../../assets/js/kitaev_relaxation_flow.mjs"></script>

## 4. The Four-Gate Convergence and Admissibility Protocol {#certificates}

<details class="tufte-sidenote" id="sn-kmf104-gaussian-wick" markdown="1">
<summary>Wiki · Gaussian states &amp; Wick Pfaffian identity</summary>

Why exact Pfaffian factorization underpins the 12-Majorana plaquette flux certificate $\mathcal{W}_p(\Omega) = +\operatorname{Pf}(\Omega|_{\partial p})$ and Grassmannian purity check. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a>

</details>

A tiny step increment $\|x^{(k+1)} - x^{(k)}\|_\infty \le \epsilon_{\mathrm{fp}}$ is necessary but never sufficient. Every candidate solution must clear four independent deterministic gates (right funnel of KMF-104-F01):

| Gate | Mathematical Certificate | Failure Mode Caught |
| --- | --- | --- |
| **Gate 1: Stationarity** | $\|R(x)\|_\infty \le \epsilon_{\mathrm{fp}}$ and **rebuilt** commutator $\|[\mathbf{A}(\Phi(x)), \Omega_{\mathrm{out}}]\|_F \le \epsilon_{\mathrm{c}}$ | Slow-damping false stops; verifies true Grassmannian tangency rather than the trivial identity $[\mathbf{A}(x), \Omega_{\mathrm{out}}] \equiv 0$. |
| **Gate 2: KKT Dual** | Returned-$\Omega$ gauge neutrality $\max_{i,a}|\langle\hat{R}_i^a\rangle_{\Omega_{\mathrm{out}}}| \le \epsilon_g$, plus frozen $\mathbf{H}_{\lambda\lambda} \succeq 0$ diagnostic (or $\mathbf{0} \in \partial d_{\mathrm{quad}}$ at a zero-mode kink) | Unconverged off-ridge iterates producing fake sub-variational dips; does not conflate local frozen curvature with global smooth concavity across branch crossings. |
| **Gate 3: Representability** | $\|\Omega + \Omega^T\|_\infty \le \epsilon_{\mathrm{skew}}$, $\mathbf{1} + \mathrm{i}\Omega \succeq 0$, $\|\Omega^2 + \mathbf{1}\|_F/\sqrt{4N} \le \epsilon_{\mathrm{pur}}$ (gapped $T=0$), Bloch–gauge sphere $\|2\mathbf{m}_i\|_2^2 + \|2\mathbf{g}_i\|_2^2 \le 1$, two-site positivity $\mathcal{C}_{ij} \succeq 0$ | Fermionic positivity violations, unphysical $|2\mathbf{m}_i| > 1$ magnetization, or unintended loss of Gaussian purity. |
| **Gate 4: Parity & Flux** | Intended global parity $\operatorname{Pf}(\Omega) = \sigma_{\mathrm{target}} \in \{+1,-1\}$, smallest singular value $\varepsilon_{\min}$, and 12-Majorana plaquette $\mathcal{W}_p(\Omega) = +\operatorname{Pf}(\Omega|_{\partial p})$ | Unintended parity flips across gap closings (or zero-projection finite-torus states with $\operatorname{Pf}(\Omega) = -1$); divergence between naive $\prod u_b$ and exact Gaussian flux under hybridization. |

Four subtle diagnostic rules anchor this checklist in practice:

1. **Rebuilt vs. trivial commutator (Gate 1):** Because $\Omega_{\mathrm{out}} = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}(x))$ shares the eigenbasis of $\mathbf{A}(x)$, $[\mathbf{A}(x), \Omega_{\mathrm{out}}] \equiv 0$ holds identically even on iteration one. True Grassmannian stationarity requires *rebuilding* $\mathbf{A}(\Phi(x))$ from the output state and testing $\|[\mathbf{A}(\Phi(x)), \Omega_{\mathrm{out}}]\|_F$.
2. **Exact 12-Majorana plaquette Pfaffian (Gate 4):** Ordering the 12 bond Majoranas around hexagon $p$ as $(\gamma_{i_1}^{a_1}, \gamma_{j_1}^{a_1}, \dots, \gamma_{i_6}^{a_6}, \gamma_{j_6}^{a_6})$, Wick's theorem gives the exact Gaussian plaquette expectation

$$
\begin{aligned}
\mathcal{W}_p(\Omega)
  &\equiv \left\langle\prod_{r=1}^6
     \bigl(\mathrm{i}\gamma_{i_r}^{a_r}\gamma_{j_r}^{a_r}\bigr)\right\rangle_\Omega \\
  &= \mathrm{i}^6(-\mathrm{i})^6 \operatorname{Pf}\bigl(\Omega|_{\partial p}\bigr)
  = +\operatorname{Pf}\bigl(\Omega|_{\partial p}\bigr),
\end{aligned}
$$

evaluated stably via Parlett–Reid $LTL^T$ elimination (Wimmer 2012). Under finite fields or non-Kitaev exchange, cross-bond contractions distinguish $\mathcal{W}_p(\Omega)$ sharply from the naive product $\prod_{r=1}^6 u_r$.
3. **The $3 \mid N_k$ Dirac-node conditioning pitfall:** Whenever an $N_k \times N_k$ honeycomb reciprocal mesh satisfies $N_k \equiv 0 \pmod 3$, the grid lands directly on the gapless Dirac corners $\pm\mathbf{K}$, driving $\kappa(\mathbf{A}) \sim \epsilon_{\mathrm{mach}}^{-1}$. Forming $-\mathbf{A}^2$ squares the condition number and destroys half the double-precision mantissa bits; both direct real skew-Schur and matrix-sign purification avoid squaring the operator.
4. **Multi-basin continuation, vison seeding, and the torus Gauss law:** Because $\mathcal{E}(\Omega)$ on $\mathrm{OGr}(2N, 4N)$ is non-convex, certifying a phase diagram demands bidirectional continuation (exposing hysteresis and spinodals), independent random seeds, and dual branch cuts that insert visons in pairs obeying the exact **operator** torus Gauss law $\prod_p W_p \equiv +\mathbf{1}$ (noting carefully that once non-Kitaev hybridization drives $|\mathcal{W}_p(\Omega)| < 1$, the product of Gaussian flux expectations $\prod_p \mathcal{W}_p(\Omega)$ need not equal $+1$ even though the underlying operator product identity remains exact).

## 5. References {#references}

- Broyden, C. G. (1965), *A class of methods for solving nonlinear simultaneous equations*, Math. Comp. **19**, 577–593.
- Pulay, P. (1980), *Convergence acceleration of iterative sequences: The case of SCF iteration*, Chem. Phys. Lett. **73**, 393–398.
- Kenney, C., and Laub, A. J. (1991), *Rational iterative methods for the matrix sign function*, SIAM J. Matrix Anal. Appl. **12**, 273–291.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414, [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
- Walker, H. F., and Ni, P. (2011), *Anderson acceleration for fixed-point iterations*, SIAM J. Numer. Anal. **49**, 1715–1735.
- Wimmer, M. (2012), *Algorithm 923: Efficient numerical computation of the Pfaffian for dense and banded skew-symmetric matrices*, ACM Trans. Math. Softw. **38**, 30, [arXiv:1102.3440](https://arxiv.org/abs/1102.3440).
- Saheli, S. G., Lin, J., Hu, H., and Krüger, F. (2024), *Majorana-fermion mean field theories of Kitaev quantum spin liquids*, Phys. Rev. B **109**, 014407, [arXiv:2310.10230](https://arxiv.org/abs/2310.10230).
