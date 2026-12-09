---
id: "kitaev-mf"
title: "Majorana Mean-Field Theory for Kitaev Spin Liquids"
subtitle: ""
date: "2026-11-13"
revised_at: "2026-12-09"
order: 50
visible: true
kind: "project"
evidence_status: "expository-synthesis"
external_url: "https://github.com/lufreitas0000/kitaev-mf"
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "numerical-methods"
  - "exact-limits"
  - "fixed-point-solvers"
keywords:
  - "Kitaev quantum spin liquid"
  - "self-consistency"
  - "physical projection"
  - "Feshbach Schur"
  - "perturbation theory"
  - "DIIS"
  - "Broyden"
  - "vortices"
  - "Grassmannian"
figures:
  - src: "../../assets/img/gallery/feed/kitaev-mf-torus-geometry.svg"
    alt: "Honeycomb torus geometry used to define finite-size Majorana mean-field calculations"
    kind: "labeled-svg"
    max_width: "100%"
summary: "A research overview of Majorana mean-field theory: physical approximations, fixed-point numerics, exact-limit benchmarks, and open questions."
---

What survives of the exactly solvable Kitaev quantum spin liquid when a magnetic field, a crystal defect, or additional spin interactions prevent an exact solution? In an ordinary magnet, electron spins freeze into a repeating classical pattern such as ferromagnetism or antiferromagnetism as the temperature drops. In Alexei Kitaev's honeycomb model, competing bond-dependent interactions frustrate ordinary magnetic order completely: the spins stay strongly entangled down to zero temperature and fractionalize into two emergent excitations—mobile Majorana fermions and static $\mathbb{Z}_2$ magnetic fluxes called *visons*. That exact picture holds only at an idealized zero-field point.

The open-source Python project [**kitaev-mf**](https://github.com/lufreitas0000/kitaev-mf) investigates what happens away from that idealized point using a self-consistent Majorana mean-field approximation, pairing analytical derivations with reproducible numerical calculations and an accompanying [Living Lab Book](https://lufreitas0000.github.io/kitaev-mf/kitaev-mf-labbook.pdf) (a continuously compiled research notebook that records derivations, failed checks, and regime-specific numerical benchmarks side by side).

The first stage concentrates on the ferromagnetic Kitaev honeycomb model in a magnetic field along the $[111]$ spin direction: establishing the operator algebra, constructing Gaussian mean-field states, and determining when iterative fixed-point solvers can be trusted. From there, the program turns to low-energy excitations, vortices, dynamical response, and extended spin models whose microscopic couplings are derived separately in the companion symbolic-algebra project [kitaev-derivation](kitaev-derivation-jl.html). The distinction between **a converged calculation** and **a controlled physical approximation** guides the work throughout.

## From spins to a Majorana mean-field state {#majorana}

The honeycomb Kitaev interaction couples a different spin component on each bond. With Pauli operators $\sigma_i^\gamma$ and a choice of exchange-sign convention, the spin Hamiltonian can be written as

$$
H_K=\sum_{\langle ij\rangle_\gamma}K_\gamma\,\sigma_i^\gamma\sigma_j^\gamma,
\qquad
H=H_K-\sum_{i,\gamma}h_\gamma\sigma_i^\gamma .
$$

At each lattice site, the Kitaev parton representation introduces four Majorana operators $\gamma_i^\mu$ ($\mu \in \{0,x,y,z\}$), obeying $\{\gamma_i^\mu,\gamma_j^\nu\}=2\delta_{ij}\delta^{\mu\nu}$, with $\sigma_i^\gamma = i\gamma_i^0 \gamma_i^\gamma$ and the local parity constraint $D_i = \gamma_i^x \gamma_i^y \gamma_i^z \gamma_i^0 = +1$. This representation enlarges the local Hilbert space from $2$ to $4$ dimensions, so physical-state projection onto $D_i = +1$ is essential.

**The Hilbert-space big picture:** At zero field ($h = 0$), every hexagonal plaquette operator $W_p$ commutes with $H_K$, and the extended fermionic Hilbert space factorizes cleanly into a tensor product of itinerant matter fermions ($\gamma_i^0$) times static $\mathbb{Z}_2$ gauge variables ($u_{ij}^\gamma = i\gamma_i^\gamma\gamma_j^\gamma = \pm 1$). Fixing a static gauge sector reduces $H_K$ to an exact quadratic Hamiltonian for $\gamma_i^0$ alone. As soon as a generic magnetic field or non-Kitaev exchange spoils $[H, W_p] = 0$, the matter and gauge degrees of freedom hybridize across flux sectors, and that exact tensor-product factorization breaks down.

The mean-field approximation replaces the intractable interacting problem with a variational **quasifree (Gaussian) fermionic state** $|\Psi_{\mathrm{MF}}\rangle$ defined as the ground state of a quadratic Majorana Hamiltonian $H_{\mathrm{MF}}[X]$. Within any quasifree state, Wick's theorem expresses higher even correlations in terms of **static two-point correlations** (the covariance matrix). This is a property of the chosen variational ket $|\Psi_{\mathrm{MF}}\rangle$, *not* an operator identity for the original interacting Hamiltonian. The state is parametrized by directed-bond static correlations $U_{ij}^{\mu\nu}$, on-site static correlations $V_i^{\mu\nu}$, and Lagrange multipliers $\lambda_i^\gamma$ enforcing the local gauge constraints on average ($\langle \sigma_i^\gamma \rangle = V_i^{0\gamma}$):

$$
U_{ij}^{\mu\nu}=i\langle \Psi_{\mathrm{MF}}|\gamma_i^\mu \gamma_j^\nu|\Psi_{\mathrm{MF}}\rangle,
\qquad
V_i^{\mu\nu}=i\langle \Psi_{\mathrm{MF}}|\gamma_i^\mu \gamma_i^\nu|\Psi_{\mathrm{MF}}\rangle
\quad(\mu\ne\nu).
$$

**Bogoliubov diagonalization:** Any quadratic Majorana Hamiltonian $H_{\mathrm{MF}}[X] = \frac{i}{4}\boldsymbol{\gamma}^T A[X]\,\boldsymbol{\gamma}$ has a real skew-symmetric kernel $A[X] = -A[X]^T$ (equivalently a Hermitian single-particle operator $i A[X]$ with particle–hole paired spectrum $\pm \varepsilon_n$). An orthogonal transformation $O \in \mathrm{O}(4N)$ brings $A[X]$ into canonical $2\times 2$ blocks and defines complex Bogoliubov quasiparticles $d_n^\dagger$ ($n=1,\dots,2N$) with positive excitation energies $\varepsilon_n \ge 0$, so that $H_{\mathrm{MF}}[X] = \sum_n \varepsilon_n (d_n^\dagger d_n - \tfrac{1}{2})$ and the variational state $|\Psi_{\mathrm{MF}}\rangle$ is the Bogoliubov vacuum annihilated by every $d_n$. Bond orientation, the sign convention of the spin–Majorana representation, and exchange normalization must remain consistent when comparing calculations.

## Self-consistency as a nonlinear spectral problem {#fixed-point}

Collect the independent mean-field variables into $X=(U,V,\lambda)$. They determine the quadratic Hamiltonian $H_{\mathrm{MF}}[X]$, whose occupied single-particle states generate updated static correlations. Stationarity of the constrained mean-field energy functional $\mathcal{F}[X] = \langle H \rangle - \sum_{i,\gamma}\lambda_i^\gamma \langle \mathcal{G}_i^\gamma \rangle$ characterizes self-consistent states as **critical points** of $\mathcal{F}[X]$, which are equivalently fixed points of the nonlinear self-consistency map

$$
\Phi:\mathcal X\longrightarrow\mathcal X,
\qquad
R(X)=\Phi(X)-X,
\qquad
R(X_*)=0.
$$

For any gapped zero-temperature quadratic Hamiltonian $H_{\mathrm{MF}}[X]$ (whether on a finite real-space cluster with vortices or in a translation-invariant bulk), the covariance update is governed by its occupied spectral projector on the single-particle Hilbert space,

$$
\Pi_X^-
=\mathbf 1_{(-\infty,0)}
\bigl(H_{\mathrm{MF}}[X]\bigr),
$$

which block-diagonalizes in momentum space to $\Pi_X^-(\mathbf k) = \mathbf 1_{(-\infty,0)}(\mathcal H_{\mathrm{MF}}(\mathbf k; X))$ whenever lattice translation symmetry holds.

At zero modes or finite-size level crossings, occupations and physical parity require additional care. The simplest solver repeats $X_{n+1}=\Phi(X_n)$ (Picard iteration). Damping instead uses $X_{n+1}=X_n+\alpha R(X_n)$, where $0<\alpha\le1$. Local linear convergence is governed by the derivative of the iteration map; neither damping nor convergence is guaranteed throughout the full parameter space.


<figure class="kmf-island" id="kmf-jacobian" aria-labelledby="kmf-jacobian-caption">
<figcaption id="kmf-jacobian-caption">Why damping can stabilize a fixed-point iteration</figcaption>
<p class="kmf-caption">A deliberately simple, solver-independent linear example: Φ(x) = Ax, where A = diag(−1.5, 0.4). Damping produces eigenvalues λ<sub>α</sub> = 1 − α + αλ. The blue circle is |λ| = 1; a strict spectral radius below one gives convergence for this linear iteration.</p>
<div class="kmf-viewport">
<img src="../../assets/img/islands/kitaev-mf-jacobian-toy.svg" alt="Static eigenvalue diagram at damping alpha = 0.5: eigenvalues −0.25 and 0.70 both inside the unit circle." loading="lazy" decoding="async">
<canvas width="440" height="370" role="img" aria-label="Damped fixed-point Jacobian eigenvalues in the complex plane" hidden></canvas>
</div>
<div class="kmf-controls" hidden>
<label for="kmf-alpha">Damping α: <output for="kmf-alpha">0.50</output></label>
<input id="kmf-alpha" type="range" min="0.05" max="1" step="0.05" value="0.5" aria-describedby="kmf-jacobian-readout">
<p class="kmf-readout" id="kmf-jacobian-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">At α = 1, the eigenvalue −1.5 is outside the unit disc; for 0 &lt; α &lt; 0.8 both eigenvalues lie strictly inside it. This is a mathematical toy, not numerical evidence about a Kitaev mean-field Jacobian.</p>
</figure>
<script type="module" src="../../assets/js/kitaev_jacobian_toy.mjs"></script>


The code also investigates **Anderson acceleration / DIIS**, **Broyden updates**, and **Jacobian-free Newton–Krylov** methods. DIIS combines a history of residuals; Broyden approximates the inverse response of $R$; limited-memory variants avoid storing a dense Jacobian. In large real-space problems, evaluating $\Phi$ itself is expensive, motivating real skew-symmetric linear algebra and matrix-sign purification of Gaussian covariances. Near a vanishing spectral gap, these spectral algorithms need conditioning and zero-mode safeguards.

Finding $R(X_*)\simeq0$ does **not** prove that $X_*$ is the global minimum of the mean-field energy, that it satisfies every physical constraint, or that the Gaussian state accurately represents the interacting spin ground state. Multiple self-consistent solutions can coexist. Their energies, local stability, admissibility, and dependence on initial conditions must be examined separately.

## What can numerical benchmarks establish? {#benchmarks}

Three logically distinct questions must be tested.

**Is the calculation algebraically and numerically consistent?** The CAR normalization, antisymmetry of Majorana covariances, Hermiticity of the effective one-particle Hamiltonian, spectral sum rules, positivity constraints, and gauge/KKT residuals should survive changes in lattice size and solver. A small fixed-point residual alone is insufficient.

**Does the approximation reproduce a result known independently?** In the zero-field, flux-free isotropic Kitaev limit, the matter dispersion is controlled by $f(\mathbf k)=1+e^{2\pi i k_1}+e^{2\pi i k_2}$. An exact integral provides a particularly useful bond-covariance benchmark:

$$
\bar U
=\frac13\int_0^1\!\!dk_1\int_0^1\!\!dk_2\,
\left|1+e^{2\pi i k_1}+e^{2\pi i k_2}\right|
\simeq 0.5248657458506.
$$

In the labbook's ferromagnetic, flux-free gauge convention, $U_b^{00}=-\bar U$. Other exact checks include band folding, the anisotropic one-dimensional zigzag limit, and isolated-bond dimers. These constrain the implementation in special regimes; they do not establish the accuracy of an arbitrary finite-field mean-field solution.


<figure id="kmf-ubar" class="kmf-island" aria-labelledby="kmf-ubar-caption">
<figcaption id="kmf-ubar-caption">Exact-limit check: numerical quadrature for Ū</figcaption>
<p class="kmf-caption">The midpoint rule approximates the integral above on an N × N grid, with k<sub>a</sub> = (n<sub>a</sub> + 1/2)/N. It is a numerical approximation to a known exact-limit quantity, not a mean-field solver benchmark.</p>
<table>
<thead><tr><th scope="col">N</th><th scope="col">Midpoint Ū</th><th scope="col">Absolute difference</th></tr></thead>
<tbody>
<tr><td>8</td><td>0.5248951470</td><td>2.94 × 10<sup>−5</sup></td></tr>
<tr><td>16</td><td>0.5248532248</td><td>1.25 × 10<sup>−5</sup></td></tr>
<tr><td>32</td><td>0.5248651506</td><td>5.95 × 10<sup>−7</sup></td></tr>
<tr><td>64</td><td>0.5248656070</td><td>1.39 × 10<sup>−7</sup></td></tr>
<tr><td>128</td><td>0.5248657324</td><td>1.34 × 10<sup>−8</sup></td></tr>
</tbody>
</table>
<div class="kmf-ubar-controls" hidden>
<label for="kmf-ubar-N">Compute another midpoint approximation: </label>
<select id="kmf-ubar-N"><option>8</option><option>16</option><option>32</option><option selected>64</option><option>96</option><option>128</option><option>256</option></select>
<p class="kmf-ubar-result kmf-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">Reference Ū = 0.5248657458506. The error need not decrease monotonically with N; the integral has zeros where |f| is not smooth. The static table remains visible without JavaScript.</p>
</figure>
<script type="module" src="../../assets/js/kitaev_ubar.mjs"></script>


<figure id="kmf-dispersion" class="kmf-island" aria-labelledby="kmf-dispersion-caption">
<figcaption id="kmf-dispersion-caption">Zero-field structure factor: dimensionless r = |f(k)|</figcaption>
<p class="kmf-caption">J<sub>x</sub> = J<sub>y</sub> = J; vary 0 ≤ J<sub>z</sub> ≤ 2J. The static view shows J<sub>z</sub> = J. Colors share the fixed range r = 0–4.</p>
<div class="kmf-viewport">
<img src="../../assets/img/islands/kitaev-mf-dispersion-isotropic.svg" alt="Isotropic heatmap of r = |f| with Dirac zeros at (1/3, 2/3) and (2/3, 1/3)." decoding="async" loading="lazy">
<canvas width="510" height="495" role="img" aria-label="Dimensionless r = |f| heatmap" hidden></canvas>
</div>
<div class="kmf-controls" hidden>
<label for="kmf-jz-ratio">J<sub>z</sub>/J: <output for="kmf-jz-ratio">1.00</output></label>
<input id="kmf-jz-ratio" type="range" min="0" max="2" step="0.02" value="1" aria-describedby="kmf-dispersion-readout">
<p class="kmf-readout" id="kmf-dispersion-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">Exact zero-field flux-free structure factor, not the finite-field mean-field excitation energy.</p>
</figure>
<script type="module" src="../../assets/js/kitaev_dispersion.mjs"></script>


**Is a physical prediction robust?** Compare independent initial states and solver families, scan system size and boundary conditions, inspect competing stationary branches, and check observables against perturbation theory or exact diagonalization where possible. Spin-correlation sum rules and physically projected flux/parity sectors matter as much as convergence speed. An approximation without a uniform error bound remains uncontrolled even after excellent numerical validation.

The project's [Living Lab Book](https://lufreitas0000.github.io/kitaev-mf/kitaev-mf-labbook.pdf) develops these checks in detail, from covariance positivity and spectral projectors to fixed-point basins and real-space purification. Its numerical tables are *regime-specific evidence*, not universal solver rankings or proofs of physical accuracy.


<details class="kmf-claim-ledger">
<summary>Claims, evidence and reproducibility</summary>
<table>
<thead><tr><th scope="col">Statement</th><th scope="col">Status</th><th scope="col">Independent check or counterexample</th></tr></thead>
<tbody>
<tr><td>Zeros of the zero-field structure factor for the specified couplings</td><td>Exact mathematical result</td><td>Substitute the claimed momenta into f and check the relevant boundary cases.</td></tr>
<tr><td>Wick factorization for the chosen Gaussian state</td><td>Mathematical property of the ansatz</td><td>Check CAR and quasifree hypotheses; generic interacting states need not satisfy Wick factorization.</td></tr>
<tr><td>Finite-grid values approaching Ū</td><td>Numerical evidence</td><td>Recompute the specified midpoint rule; refine N or use independent quadrature. No certified error bound is claimed by the widget.</td></tr>
<tr><td>Finite-field Gaussian mean-field predictions</td><td>Uncontrolled approximation</td><td>Compare observable-specific results against exact limits, perturbative coefficients, system sizes, and competing stationary branches.</td></tr>
</tbody>
</table>
<p>The research workflow connects literature and hypotheses, laboratory checks, and published notes. A discrepancy can change any of these; self-consistency alone does not justify a physical prediction.</p>
</details>



<details class="kmf-figure-provenance">
<summary>Figure and calculation provenance</summary>
<p><strong>Dispersion:</strong> exact flux-free zero-field formula, J<sub>x</sub> = J<sub>y</sub> = J, 0 ≤ J<sub>z</sub>/J ≤ 2; no random seeds. <a href="https://github.com/lufreitas0000/lufreitas0000.github.io/blob/aa5dddc31f86fec607ebe095830c5ba95a2ccff7/site/assets/js/kitaev_dispersion.mjs">Source code</a> and <a href="https://github.com/lufreitas0000/lufreitas0000.github.io/blob/aa5dddc31f86fec607ebe095830c5ba95a2ccff7/test/js/kitaev_dispersion.test.mjs">reference tests</a>. The static SVG uses J<sub>z</sub> = J.</p>
<p><strong>Ū quadrature:</strong> exact isotropic benchmark; midpoint grid N × N, no seeds or fitted parameters. <a href="https://github.com/lufreitas0000/lufreitas0000.github.io/blob/a19dd702295698c37e089749942fc3ee98ed006c/site/assets/js/kitaev_ubar.mjs">Quadrature source</a> and <a href="https://github.com/lufreitas0000/lufreitas0000.github.io/blob/a19dd702295698c37e089749942fc3ee98ed006c/test/js/kitaev_ubar.test.mjs">deterministic tests</a>; <a href="../../assets/data/islands/kitaev-ubar-midpoint.csv" download>download midpoint data (CSV)</a>; reproduce with <code>node --test test/js/kitaev_ubar.test.mjs</code>.</p>
<p><strong>Jacobian:</strong> exact illustrative map A = diag(−1.5, 0.4), initial alpha 0.5; no Kitaev numerical data. <a href="https://github.com/lufreitas0000/lufreitas0000.github.io/blob/86f4ca92935e4e84b4b49634caf7c178c582c805/site/assets/js/kitaev_jacobian_toy.mjs">Visualization source</a> and <a href="https://github.com/lufreitas0000/lufreitas0000.github.io/blob/86f4ca92935e4e84b4b49634caf7c178c582c805/test/js/kitaev_jacobian_toy.test.mjs">mathematical checks</a>.</p>
</details>


## Physics beyond the integrable limit {#directions}

**Exact perturbation theory versus mean field.** A weak magnetic field generates an effective chiral interaction at third order, schematically of order $h_xh_yh_z$. In exact spin perturbation theory, intermediate states involve changed flux sectors and the physical Hilbert-space projection. In a Gaussian mean-field calculation, the intermediate excitations and self-consistent responses differ. Comparing coefficients therefore requires matching conventions, spectral thresholds, and the relevant resolvents; replacing a denominator by a single flux-gap estimate is not an exact derivation.

**Low-energy physics of the Kitaev spin liquid.** The zero-field matter sector has Dirac points. Weak fields, vortices, and boundaries introduce questions about induced gaps, bound modes, spin correlations, and their observable signatures. The project's longer-term dynamical program will compare exact gauge-quench spin correlators with their mean-field counterparts, including the tunneling response associated with vortex-bound Majorana modes.

**Other phases and solvable limits.** The anisotropic chains and decoupled dimers supply exact benchmark corners. High-field polarization supplies a different asymptotic reference, but a generic finite-field honeycomb model is not made exactly solvable by being close to that limit. Extending the method to other couplings and phases requires separate analysis of the relevant low-energy degrees of freedom and the validity of the Gaussian ansatz; a converged solution by itself cannot classify a phase.

**Numerical methods as a research question.** Beyond computing a phase diagram, the project asks which fixed-point algorithms remain reliable near competing phases, small gaps, vortices, disorder, or large real-space systems. One must separate iteration count from wall-clock cost, local convergence from basin reliability, and solver failure from a genuine physical instability.

## Further notes in this series {#series}

The topics below are planned as **separate, self-contained articles**. Links will be added when each article is written, checked, and published; no empty note pages are exposed.

| Theme | Planned article |
| --- | --- |
| Exact reference | Exact Kitaev spectra, physical parity, and perturbative resolvents |
| Low-energy theory | Dirac matter, field-induced masses, and vortex excitations |
| Other regimes | Anisotropic chains, dimers, and polarized limits |
| Validation | When a converged Majorana mean field can be trusted |
| Numerics I | Fixed-point iteration and the map $\Phi$ |
| Numerics II | DIIS, Anderson, Broyden, and Newton–Krylov methods |
| Numerics III | Matrix-sign purification and large real-space lattices |
| Dynamics | Spin correlations, gauge quenches, and tunneling spectroscopy |

**Further reading:** [project source code](https://github.com/lufreitas0000/kitaev-mf) · [Living Lab Book (PDF)](https://lufreitas0000.github.io/kitaev-mf/kitaev-mf-labbook.pdf) · [WIP research notes & compiled drafts](https://github.com/lufreitas0000/kitaev-mf/releases/tag/wip-notes) · [project roadmap](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/MILESTONE_ROADMAP.md) · [exact-perturbation research notes](https://github.com/lufreitas0000/kitaev-mf/tree/main/doc/rnd/exact-perturbation-theory).

**Related concept notes & Notes modules:** [Notes index](../../seminars/index.html) · [Gaussian (Quasi-Free) States and Wick Energy](gaussian-wick-energy.html) · [1PI vs. 2PI Effective Action and the Luttinger–Ward Functional](two-pi-luttinger-ward-functional.html) · [Picard Iteration and Linear Mixing](picard-iteration-and-linear-mixing.html) · [DIIS and Anderson Acceleration](diis-and-anderson-acceleration.html) · [Good Broyden Quasi-Newton Updates](good-broyden-quasi-newton.html) · [Newton-Type Basins of Attraction](newton-type-basins-of-attraction.html) · [Degenerate Zero-Temperature Spectral Projectors](degenerate-zero-temperature-projectors.html) · [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html).
