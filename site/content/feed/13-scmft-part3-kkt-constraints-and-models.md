---
id: "scmft-part3-kkt-constraints-and-models"
title: "Majorana Mean-Field Theory (Part 3): KKT Geometry, Exact Kitaev Solvability, Extended Magnets, and Lift Selection"
subtitle: "The Bloch–gauge hypersphere, T=0 KKT min–max saddles and gap-closing kinks, Majorana pairing on the honeycomb lattice, Plücker simple bivectors, and Whitney's line-graph geometry"
date: "2026-12"
revised_at: "2026-12"
order: 93
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–7)"
prerequisites: "Parts 1–2: Universal (L^a, R^a) ideals, Kitaev's single-pair lift Lhat^a - Rhat^a, and T=0 closed-form mean-field assembly."
conventions: "Zero-temperature (T=0) focus; spin-1/2 units; H_lambda includes +lambda_i . Rhat_i; magnetization m_i^a = <Lhat_i^a> = (1/4)<L^a, V_i>, gauge first moment g_i^a = <Rhat_i^a> = (1/4)<R^a, V_i> (equivalently denoted q_i^a in Parts 5–7)."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "kkt-conditions"
  - "gauge-constraints"
  - "frustration-graphs"
keywords:
  - "KKT min-max saddle"
  - "Bloch-gauge sphere bound"
  - "Danskin superdifferential"
  - "Majorana pairing"
  - "flat-band gauge neutrality"
  - "Plucker simple bivector"
  - "Whitney line graph theorem"
  - "Elitzur theorem"
figures:
  - src: "../../assets/img/gallery/feed/scmft-kkt-minmax-geometry.svg"
    alt: "Single-spin physical feasibility disks |lambda - eta h| < |h| for eta = -1, 0, +1 alongside the T=0 KKT min-max saddle geometry illustrating concavity in lambda and gap-closing kinks"
    caption: "Zero-temperature constraint geometry: (a) shifting the lift parameter $\\eta$ translates the single-spin feasibility ball in multiplier space (centered at $\\boldsymbol{\\lambda} = -\\mathbf{h}$ for Kitaev's lift); (b) on an interacting lattice, dual concavity turns every constrained solution into a primal–dual min–max saddle."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/feed/scmft-whitney-eta-geometry.svg"
    alt: "Whitney K_3 triangle versus K_{1,3} star frustration-graph dichotomy separating SO(3) (eta = +1) from Kitaev (eta = -1), paired with the non-expansive eta in [-1, +1] Fock-weight curve explaining why fixing eta = -1 anchors the variational phase diagram"
    caption: "Why lift selection matters: (a) Whitney's $K_3$ vs. $K_{1,3}$ graph exception separates the three-Majorana $\\mathrm{SO}(3)$ triangle from Kitaev's four-Majorana star (which maps honeycomb vertices to isolated dimers); (b) the non-expansive interval $\\eta \\in [-1, +1]$ shows how $\\eta = 0$ suppresses Kitaev bond weight by $4\\times$ relative to $\\eta = -1$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Part 3 of a self-contained seven-part theoretical review of zero-temperature Majorana sc-MFT: proving the Bloch–gauge hypersphere bound, analyzing T=0 KKT min–max saddles and gap-closing kinks, deriving exact Kitaev solvability via Majorana pairing and the extended honeycomb polarized stability law, and explaining lift selection via Plücker simple bivectors and Whitney's K_3 vs. K_{1,3} line-graph theorem."
---

Enforcing the local physical-space constraint $D_i = +1$ (equivalently $\hat{\mathbf{R}}_i = \mathbf{0}$) on every site is the central subtlety of parton mean-field theory. Any Gaussian wavefunction with nontrivial inter-site hopping anticommutes with $D_i$ and mixes $D_i = +1$ with $D_i = -1$, so $T = 0$ sc-MFT relaxes the operator identity to the site-resolved average constraint $\mathbf{g}_i \equiv \langle\hat{\mathbf{R}}_i\rangle_\Omega = \mathbf{0}$ via Lagrange multipliers $\boldsymbol{\lambda}_i$. Below we trace how these constraints shape $T = 0$ saddle geometry, why the pure Kitaev honeycomb model solves itself with zero projection gap, how non-Kitaev perturbations reshape stability, and why representation geometry singles out Kitaev's fixed lift.

## 1. The Bloch–gauge hypersphere and the single-spin Zeeman ball {#bloch-gauge-bound}

Because $\{\mathsf{L}^a, \mathsf{R}^a\}$ is an orthonormal basis of $\mathfrak{so}(4)$ under $\langle\mathsf{A},\mathsf{B}\rangle = \operatorname{Tr}(\mathsf{A}^T\mathsf{B})$, every real skew vertex covariance block $\mathsf{V}_i \in \mathfrak{so}(4)$ expands uniquely into physical spin magnetization $\mathbf{m}_i \equiv \langle\hat{\mathbf{L}}_i\rangle_\Omega$ and local gauge leakage $\mathbf{g}_i \equiv \langle\hat{\mathbf{R}}_i\rangle_\Omega$:

$$
\mathsf{V}_i = 4\sum_{a\in\{x,y,z\}}\bigl(m_i^a\,\mathsf{L}^a + g_i^a\,\mathsf{R}^a\bigr),
\qquad
m_i^a = \frac{1}{4}\langle\mathsf{L}^a, \mathsf{V}_i\rangle,
\qquad
g_i^a = \frac{1}{4}\langle\mathsf{R}^a, \mathsf{V}_i\rangle.
$$

Quantum admissibility ($\mathbf{1}_4 + \mathrm{i}\mathsf{V}_i \succeq 0$) bounds the eigenvalues of $\mathrm{i}\mathsf{V}_i$ inside $[-1, +1]$, yielding $\|\mathsf{V}_i\|_F^2 = 16(\|\mathbf{m}_i\|_2^2 + \|\mathbf{g}_i\|_2^2) \le 4$, and hence the exact **Bloch–gauge hypersphere bound**:

$$
\|2\mathbf{m}_i\|_2^2 + \|2\mathbf{g}_i\|_2^2 \le 1.
$$

On a gauge-neutral site ($\mathbf{g}_i = \mathbf{0}$), this recovers the physical spin-$1/2$ Bloch ball $\|2\mathbf{m}_i\|_2 \le 1$; any unphysical leakage $\mathbf{g}_i \neq \mathbf{0}$ strictly shrinks the admissible spin radius.

For a single isolated spin in a Zeeman field $H = -\mathbf{h}\cdot\mathbf{S}$, Kitaev's lift yields $\widehat{H}_\lambda = -\mathbf{h}\cdot(\hat{\mathbf{L}} - \hat{\mathbf{R}}) + \boldsymbol{\lambda}\cdot\hat{\mathbf{R}} = -\mathbf{h}\cdot\hat{\mathbf{L}} + (\boldsymbol{\lambda} + \mathbf{h})\cdot\hat{\mathbf{R}}$. The exact four-level spectrum is $E_+ = \pm\frac{1}{2}|\mathbf{h}|$ ($D = +1$) and $E_- = \pm\frac{1}{2}|\boldsymbol{\lambda} + \mathbf{h}|$ ($D = -1$), selecting the unique physical ground state if and only if $\boldsymbol{\lambda}$ sits inside the open feasibility ball

$$
|\boldsymbol{\lambda} + \mathbf{h}| < |\mathbf{h}|.
$$

Notice that $\boldsymbol{\lambda} = \mathbf{0}$ sits right on the degeneracy boundary, whereas $\boldsymbol{\lambda}^* = -\mathbf{h}$ centers the ball and quenches the unphysical splitting completely. (Replacing the linear term $\boldsymbol{\lambda}\cdot\hat{\mathbf{R}}$ by a scalar penalty $+\mu_G\hat{\mathbf{R}}^2 = \frac{3}{8}\mu_G(\mathbf{1} - D)$ works for one spin, but $\hat{\mathbf{R}}_i^2$ is *quartic* in Majoranas and would require Wick decoupling on a lattice—turning right back into linear $\hat{\mathbf{R}}_i$ bilinears.)

## 2. Zero-temperature KKT min–max saddles, kinks, and epistemic boundaries {#kkt-and-beyond}

On an interacting lattice where inter-site hopping breaks $[\widehat{H}_{\mathrm{MF}}, D_i] = 0$, the flat feasibility ball collapses to a $T = 0$ Karush–Kuhn–Tucker (KKT) saddle solving $\min_{\Omega\in\mathcal{M}_{\mathrm{QF}}} \max_{\boldsymbol{\lambda}\in\mathbb{R}^{3N}} \mathcal{L}(\Omega,\boldsymbol{\lambda})$, where $\mathcal{L}(\Omega,\boldsymbol{\lambda}) = \mathcal{E}(\Omega) + \sum_i \boldsymbol{\lambda}_i\cdot\mathbf{g}_i(\Omega)$. Holding $(\mathsf{U},\mathsf{V})$ fixed, the $T = 0$ quadratic ground-state energy $d(\boldsymbol{\lambda}) \equiv \inf_\Omega \omega_\Omega(\widehat{H}_{\mathrm{MF}}(\boldsymbol{\lambda})) = -\frac{1}{2}\sum_k \varepsilon_k(\boldsymbol{\lambda}) + E_{\mathrm{const}}$ is the pointwise infimum of affine functions of $\boldsymbol{\lambda}$ and is therefore **globally concave** everywhere:

- **Gapped regime ($\varepsilon_k > 0$):** $d(\boldsymbol{\lambda})$ is smooth with $\partial d/\partial\lambda_i^a = g_i^a(\boldsymbol{\lambda})$ and negative semidefinite curvature $\nabla_{\boldsymbol{\lambda}}^2 d = -\mathbf{H}_{\lambda\lambda} = \partial\mathbf{g}/\partial\boldsymbol{\lambda} \preceq 0$ (the static Lehmann dual susceptibility).
- **Gapless / zero-mode regime ($\dim\ker\mathbf{A} = 2m > 0$):** $d(\boldsymbol{\lambda})$ remains concave but can form a **non-differentiable kink** governed by Danskin's superdifferential $\partial d(\boldsymbol{\lambda}_0) = \operatorname{conv}\{\mathbf{g}(\Omega) : \Omega \text{ minimizes }\widehat{H}_{\mathrm{MF}}(\boldsymbol{\lambda}_0)\}$. The KKT condition becomes $\mathbf{0} \in \partial d(\boldsymbol{\lambda}^*)$, where symmetric $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ (or infinitesimal $T \to 0^+$ smoothing) prevents naive Newton iterations from oscillating across the cusp.

Because $\mathcal{L}$ is concave in $\boldsymbol{\lambda}$, every valid constrained solution sits at a **maximum along the $\mathbf{g} = \mathbf{0}$ ridge**: unconverged iterates off $\mathbf{g} = \mathbf{0}$ can drop artificially *below* the true constrained energy and must never be used to rank competing phases.

Three structural theorems bound what unprojected Gaussian states can claim:

1. **Elitzur's theorem (1975) and Projective Symmetry Groups (Wen 2002):** Local gauge symmetries cannot break spontaneously on $\mathcal{H}_{\mathrm{spin}}$, so bond covariances $\mathsf{U}_{ij}$ are gauge-fixed saddle coordinates and physical lattice/spin symmetries act projectively (up to local gauge transformations)—the lattice promotion of the projective tower from Part 1.
2. **Gutzwiller projection gap:** Because an unprojected Gaussian state $|\Psi_{\mathrm{G}}\rangle$ leaks into $D_i = -1$ sectors, unprojected $E_{\mathrm{MF}}$ is *not* an automatic variational upper bound on exact $E_0$; only the Gutzwiller-projected energy $E_{\mathrm{MF}}^{\mathrm{proj}} = \langle\Psi_{\mathrm{G}}|P_G H P_G|\Psi_{\mathrm{G}}\rangle / \langle\Psi_{\mathrm{G}}|P_G|\Psi_{\mathrm{G}}\rangle \ge E_0$ is strictly variational. (On an isolated 2-site dimer where all four modes pair across the bond, $D_1 D_2 = +1$ locks site parities to $50\%$ physical weight; on a trivalent Kitaev bond where $\langle D_1 D_2\rangle = 0$, the weight drops to $25\%$.)
3. **2-RDM SDP lower bounds:** Convex two-body reduced-density-matrix relaxations bracket the exact ground energy from below: $E_{\mathrm{SDP}}^{(2)} \le E_0 \le E_{\mathrm{MF}}^{\mathrm{proj}}$.

## 3. Exact Kitaev solvability via Majorana pairing and the extended honeycomb magnet {#honeycomb}

Putting the microscopic pure-Kitaev honeycomb Hamiltonian $H$ and its Kitaev lift $\widehat{H}$ side by side displays the exact reordering minus sign:

$$
H = \sum_{\langle ij\rangle_c} K_c\, S_i^c S_j^c \in \mathcal{A}_{\mathrm{spin}},
\qquad
\widehat{H} = \sum_{\langle ij\rangle_c} K_c\,(\hat{L}_i^c - \hat{R}_i^c)(\hat{L}_j^c - \hat{R}_j^c) = -\frac{1}{4}\sum_{\langle ij\rangle_c} K_c\,(\mathrm{i}\gamma_i^c\gamma_j^c)(\mathrm{i}\gamma_i^0\gamma_j^0),
$$

with ferromagnetic coupling corresponding to $K_c < 0$. Why does this quartic model solve itself inside $T = 0$ sc-MFT?

- **Majorana pairing and row-norm decoupling:** Pairing any two orthonormal modes into a complex fermion $f = \frac{1}{2}(\gamma^1 + \mathrm{i}\gamma^2)$ gives $\mathrm{i}\gamma^1\gamma^2 = (-1)^n \in \{+1,-1\}$. Because every row of an admissible covariance matrix obeys $\sum_q \Omega_{pq}^2 \le 1$, saturating $|\Omega_{12}| = 1$ (deterministically empty or full) forces $\Omega_{1q} = \Omega_{2q} = 0$ for *every other mode $q$*—completely decoupling that pair from the rest of the lattice!
- **Exact $8\times 8$ Bloch decoupling & Flat-Band Gauge Neutrality:** Plugging $J_{\langle ij\rangle_c}^{ab} = K\delta_{ac}\delta_{bc}$ into the general assembly equations of Part 2 collapses $(\mathbf{A}_{ij})_{00} = -\frac{K}{2}\mathsf{U}_{ij}^{cc}$ and $(\mathbf{A}_{ij})_{cc} = -\frac{K}{2}\mathsf{U}_{ij}^{00}$. Every bond mode $\gamma_i^c$ touches only *one* honeycomb edge and freezes into a deterministic dimer with $\mathsf{U}_c^{cc} = +1$ (Lieb's zero-flux theorem), while the itinerant $\gamma^0$ matter mode forms Dirac bands $\varepsilon_0(\mathbf{k}) = \pm\frac{|K|}{2}|f(\mathbf{k})|$ with exact Borwein integral $|\bar{u}_0| = \frac{1}{3}W_3(1) \approx 0.5248657$ and six flat gauge bands at $\pm\frac{|K|}{2}|\bar{u}_0|$. Because every dimer saturates its row norm, $\mathsf{V}_i \equiv \mathbf{0}$, enforcing **Flat-Band Gauge Neutrality** ($\boldsymbol{\lambda}_i^* \equiv \mathbf{0}$) automatically. Combining the band energy ($-\frac{3}{4}|K||\bar{u}_0|$) and Euler counterterm ($+\frac{3}{8}|K||\bar{u}_0|$) gives $E_{\mathrm{MF}}/N = -\frac{|K|}{8}W_3(1) \approx -0.19682465|K|$—matching Kitaev's exact physical energy with **zero Gutzwiller projection gap** because every $\widehat{H}_{\mathbf{d}}$ parity block is an exact spectral twin of $H$.
- **Perturbing away from integrability ($J\text{--}K\text{--}\Gamma\text{--}\Gamma'\text{--}D\text{--}\mathbf{h}$):** Turning on non-Kitaev couplings hybridizes $\gamma^c$ with $\gamma^0$, melting the flat gauge bands into dynamical visons and opening a finite Gutzwiller gap. In the analytical polarized limit ($\mathsf{U}_{ij} = \mathbf{0}$, summing the coordination tensor $\mathbb{J} \equiv \sum_c \mathbf{J}_c$ with eigenvalues $3J + K - \Gamma - 2\Gamma'$ twice and $3J + K + 2\Gamma + 4\Gamma'$ once), stationarity in $\mathbf{g}$ yields the exact KKT multiplier $\boldsymbol{\lambda}^* = -\mathbf{h} + \mathbb{J}\mathbf{m} = -\mathbf{h}_{\mathrm{eff}}$ and diagonally decouples the site energy into

$$
f(\mathbf{m}, \mathbf{g}; \boldsymbol{\lambda}^*) = \frac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m} - \mathbf{h}^T\mathbf{m} - \frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}.
$$

Two sharp stability rules follow immediately: (1) local gauge stability at $\mathbf{g} = \mathbf{0}$ requires **$-\mathbb{J} \succ 0$** (all three eigenvalues of $\mathbb{J}$ negative—strictly stronger than $\det\mathbb{J} < 0$, though from the ferromagnetic Kitaev point $K < 0, J = 0$, the top eigenvalue $K + 2\Gamma$ crosses zero first at $\Gamma = -K/2$); (2) whenever $\mathbb{J} \prec 0$, the physical curvature $+\mathbb{J}$ is negative definite, so the unconstrained stationary point $\mathbf{m} = \mathbb{J}^{-1}\mathbf{h}$ is a *maximum* and the physical minimum saturates onto the **Bloch-sphere boundary** $\|\mathbf{m}\|_2 = \frac{1}{2}$.

## 4. Lift selection: Plücker simple bivectors, Whitney's $K_3$ vs. $K_{1,3}$, and fixing $\eta = -1$ {#lift-selection}

Why did we fix Kitaev's lift $\hat{L}_i^a - \hat{R}_i^a$ instead of keeping a continuous gauge-admixture parameter $\mathsf{L}^a + \eta\mathsf{R}^a$ ($\eta \in \mathbb{R}$) inside the main equations? Three algebraic theorems close the question completely:

1. **Constructive reduction to $\eta \in [-1, +1]$:** Imposing local $\mathrm{SO}(3)$ isotropy collapses the 9-parameter matrix $C \in \mathbb{R}^{3\times 3}$ in $\mathsf{L}^a + \sum_b C^{ab}\mathsf{R}^b$ to the single scalar $\eta$, with singular values $\lambda_\pm = \frac{1}{2}|1 \mp \eta|$ and operator norm $\|\hat{\mathcal{O}}(\mathsf{L}^a + \eta\mathsf{R}^a)\|_{\mathrm{op}} = \frac{1}{2}\max(1, |\eta|)$. Choosing $|\eta| > 1$ makes the unphysical $D = -1$ sector *strictly exceed* the physical spin norm $\frac{1}{2}$, causing an unprojected variational solver to dump energy into unphysical states; non-expansiveness restricts physical lifts to **$\eta \in [-1, +1]$**.
2. **General-$M$ Plücker simple-bivector theorem:** A quadratic bilinear $2\hat{\mathcal{O}}(\mathsf{A})$ squares to $+\mathbf{1}$ (a Pauli involution that collapses a two-spin bond to a single quartic Majorana product) if and only if $\mathsf{A}$ is a **rank-$2$ simple bivector** ($u \wedge v$, obeying the Plücker relation $\mathsf{A}\wedge\mathsf{A} = 0$, which for $M = 4$ is simply $\operatorname{Pf}(\mathsf{A}) = 0$). Along $\mathsf{L}^a + \eta\mathsf{R}^a$, $\operatorname{Pf} = \frac{1}{4}(1 - \eta^2)$ vanishes uniquely at the two endpoints **$\eta = -1$** (Kitaev) and **$\eta = +1$** ($\mathrm{SO}(3)$ three-Majorana)!
3. **Whitney's graph theorem ($K_3$ vs. $K_{1,3}$) and Chapman–Flammia (2020):** Every Pauli-involution Hamiltonian defines an anticommutation *frustration graph* $\mathcal{G}$, which maps to a free-fermion model iff $\mathcal{G}$ is a *line graph* $\mathcal{L}(\mathcal{R})$ of a root graph $\mathcal{R}$ whose edges are Majorana pairings. Whitney's 1932 graph isomorphism theorem states that a connected line graph determines its root graph uniquely—with **one single exception in all of graph theory**: the triangle $K_3$ (three pairwise anticommuting spins on one site) is the line graph of *both* $K_3$ (the 3-Majorana $\mathrm{SO}(3)$ triangle at $\eta = +1$, which cannot decouple honeycomb vertices into isolated bond dimers!) and the claw $K_{1,3}$ (Kitaev's 4-Majorana star at $\eta = -1$, whose three leaves pair cleanly across trivalent honeycomb bonds!).
4. **Why we fix $\eta = -1$ rather than sweeping $\eta$:** Evaluating the exact Kitaev bond Fock superoperator across $\eta \in [-1, +1]$ shows that its spectral radius scales as $(1 - \eta)^2/4$ (falling from $1$ at $\eta = -1$ to $1/4$ at $\eta = 0$, where an unbiased solver collapses away from the spin liquid into a $C_3$-broken dimer solid carrying $50\%$ parity-locked weight). Moreover, $\eta$ changes the unphysical remainder $\widehat{H}_\perp \in \mathcal{I}_{\mathrm{unphys}}$ itself, so energies at different $\eta$ values belong to *different* extended Hamiltonians and cannot be minimized jointly over $\eta$. Fixing **$\eta = -1$ globally** anchors the entire phase diagram to the exact zero-gap Kitaev limit inside one consistent variational functional.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization](./scmft-part1-so4-spin-representations.html) · [Part 2: HS Path Integrals & Grassmannian](./scmft-part2-hs-and-grassmannian.html) · **Part 3 (this post)** · [Part 4: Solvers & Certificates](./scmft-part4-solvers-and-certificates.html) · [Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · [Part 6: Klein Duality, RPA & Multi-Cell Phases](./kmf-foundations-part6-symmetry-rpa-and-multicell.html) · [Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
