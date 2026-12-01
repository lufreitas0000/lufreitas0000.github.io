---
id: "scmft-part3-kkt-constraints-and-models"
title: "Majorana Mean-Field Theory (Part 3): Local Gauge Constraints, KKT Min–Max Geometry, and Analytical Models"
subtitle: "The Bloch–gauge hypersphere bound, single-spin feasibility balls, Elitzur's theorem, and worked instantiations for extended Kitaev magnets and KSL–SC bilayers"
date: "2026-12"
revised_at: "2026-12"
order: 93
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–4)"
prerequisites: "Parts 1–2: Unified SO(4) generators (L^alpha, R^alpha), M^(eta) spin family, and general mean-field assembly."
conventions: "conventions-v2.0: spin-1/2 units, H_lambda includes +lambda_i . G_i, g_i = <G_i> = (1/4)<R, V_i>_F, m_i = <S_i> = (1/4)<L, V_i>_F."
external_url: "https://github.com/lufreitas0000/kitaev-mf"
source_links:
  - label: "kitaev-mf repository"
    url: "https://github.com/lufreitas0000/kitaev-mf"
  - label: "ksl-sc-bilayer repository"
    url: "https://github.com/lufreitas0000/ksl-sc-bilayer"
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "kkt-conditions"
  - "gauge-constraints"
  - "kondo-bilayer"
keywords:
  - "KKT min-max saddle"
  - "Bloch-gauge sphere bound"
  - "Elitzur theorem"
  - "Gutzwiller projection gap"
  - "flat-band gauge neutrality"
  - "16-channel Casimir split"
figures:
  - src: "../../assets/img/gallery/feed/kitaev-mf-kkt-minmax-geometry.svg"
    alt: "Single-spin physical feasibility disks |lambda - eta h| < |h| for eta = -1, 0, +1 alongside the KKT min-max saddle geometry illustrating concavity in lambda"
    caption: "Local constraint geometry: (a) shifting the representation parameter eta translates the single-spin feasibility ball in multiplier space; (b) in many-body sc-MFT, dual concavity turns every constrained solution into a primal–dual min–max saddle."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 3 of a four-part theoretical review of Majorana sc-MFT: proving the exact Bloch–gauge hypersphere bound, solving the general-eta single-spin Zeeman model, explaining KKT min–max saddle concavity and Elitzur's theorem, and specializing the unified theory analytically to both the extended Kitaev honeycomb model and the KSL–SC Kondo bilayer."
---

Enforcing the local physical-space constraint $D_i = +1$ (equivalently $\mathbf{G}_i = \mathbf{0}$) on every site is the central subtlety of parton mean-field theory. Any Gaussian wavefunction with nontrivial inter-site hopping mixes $D_i = +1$ and $D_i = -1$, so sc-MFT relaxes the operator identity to the site-resolved average constraint $\mathbf{g}_i \equiv \langle\mathbf{G}_i\rangle_\Omega = \mathbf{0}$ via Lagrange multipliers $\boldsymbol{\lambda}_i$. In this post we examine the exact geometry of those constraints, the epistemic boundaries of unprojected Gaussian states, and two purely analytical applications of the general assembly equations from [Part 2](./scmft-part2-hs-and-grassmannian.html).

## 1. The exact Bloch–gauge hypersphere bound {#bloch-gauge-bound}

Because $\{\mathsf{L}^\alpha, \mathsf{R}^\alpha\}$ is an orthonormal basis of $\mathfrak{so}(4)$ under the Frobenius inner product, every real skew-symmetric on-site covariance block $\mathsf{V}_i \in \mathfrak{so}(4)$ expands uniquely into physical spin magnetization $\mathbf{m}_i = \langle\mathbf{S}_i\rangle_\Omega$ and gauge leakage $\mathbf{g}_i = \langle\mathbf{G}_i\rangle_\Omega$:

$$
\mathsf{V}_i = 4\sum_{\alpha\in\{x,y,z\}}\bigl(m_i^\alpha\,\mathsf{L}^\alpha + g_i^\alpha\,\mathsf{R}^\alpha\bigr).
$$

Quantum admissibility ($\mathbf{1}_4 + \mathrm{i}\mathsf{V}_i \succeq 0$) bounds the eigenvalues of $\mathrm{i}\mathsf{V}_i$ inside $[-1, +1]$, forcing $\|\mathsf{V}_i\|_F^2 = 16(\|\mathbf{m}_i\|_2^2 + \|\mathbf{g}_i\|_2^2) \le 4$, and hence the **Bloch–gauge hypersphere bound**:

$$
\|2\mathbf{m}_i\|_2^2 + \|2\mathbf{g}_i\|_2^2 \le 1.
$$

On a gauge-neutral site ($\mathbf{g}_i = \mathbf{0}$), this recovers the familiar spin-$1/2$ Bloch ball $\|2\mathbf{m}_i\|_2 \le 1$; any unphysical gauge leakage $\mathbf{g}_i \neq \mathbf{0}$ strictly shrinks the admissible spin magnetization radius.

## 2. Exact single-spin Zeeman model and KKT min–max concavity {#single-spin-and-kkt}

Before touching a lattice, consider one spin in a field under the general-$\eta$ representation $\hat{\mathbf{S}}^{(\eta)} = \mathbf{S} + \eta\,\mathbf{G}$:

$$
H_\lambda^{(\eta)} = -\mathbf{h}\cdot(\mathbf{S} + \eta\,\mathbf{G}) + \boldsymbol{\lambda}\cdot\mathbf{G} = -\mathbf{h}\cdot\mathbf{S} + (\boldsymbol{\lambda} - \eta\,\mathbf{h})\cdot\mathbf{G}.
$$

Because $\mathbf{S}$ acts solely on $D = +1$ and $\mathbf{G}$ solely on $D = -1$, the exact four-level spectrum is $E_+ = \pm\frac{1}{2}|\mathbf{h}|$ ($D = +1$) and $E_- = \pm\frac{1}{2}|\boldsymbol{\lambda} - \eta\mathbf{h}|$ ($D = -1$). Therefore, the physical spin-$1/2$ ground state is uniquely selected if and only if $\boldsymbol{\lambda}$ lies inside the open ball

$$
|\boldsymbol{\lambda} - \eta\,\mathbf{h}| < |\mathbf{h}|.
$$

- At **$\eta = 0$ (chiral $\mathrm{SO}(4)$)**, the feasibility ball is centered at $\boldsymbol{\lambda} = \mathbf{0}$: no counter-field is needed.
- At **$\eta = -1$ (Kitaev)**, the ball shifts to $|\boldsymbol{\lambda} + \mathbf{h}| < |\mathbf{h}|$, centered at $\boldsymbol{\lambda} = -\mathbf{h}$, placing $\boldsymbol{\lambda} = \mathbf{0}$ on the degeneracy boundary.
- At **$\eta = +1$ ($\mathrm{SO}(3)$)**, it shifts to $|\boldsymbol{\lambda} - \mathbf{h}| < |\mathbf{h}|$.

(Note that for a single spin, a quartic penalty $+\mu_G\mathbf{G}^2 = \frac{3}{8}\mu_G(\mathbf{1} - D)$ lifts both unphysical levels cleanly with one scalar parameter; in many-body sc-MFT, however, $\mathbf{G}_i^2$ is quartic and would itself require Wick decoupling, which is why linear bilinears $\boldsymbol{\lambda}_i\cdot\mathbf{G}_i$ are used instead.)

On an interacting lattice where inter-site hopping breaks $[H_{\mathrm{MF}}, D_i] = 0$, the flat feasibility ball shrinks to an isolated Karush–Kuhn–Tucker (KKT) stationarity point of $\mathcal{L}(\Omega,\boldsymbol{\lambda}) = \mathcal{E}(\Omega) - T S[\rho_\Omega] + \sum_i \boldsymbol{\lambda}_i\cdot\mathbf{g}_i(\Omega)$. At fixed $(\mathsf{U},\mathsf{V})$, the quadratic ground-state free energy $F_{\mathrm{quad}}(\boldsymbol{\lambda})$ is the infimum of functions affine in $\boldsymbol{\lambda}$ and is therefore **globally concave**:

$$
\frac{\partial F_{\mathrm{quad}}}{\partial\lambda_i^\alpha} = g_i^\alpha(\boldsymbol{\lambda}),
\qquad
\bigl(\mathbf{H}_{\lambda\lambda}\bigr)_{i\alpha, j\beta} \equiv -\frac{\partial^2 F_{\mathrm{quad}}}{\partial\lambda_i^\alpha\,\partial\lambda_j^\beta} = -\frac{\partial g_i^\alpha}{\partial\lambda_j^\beta} \succeq 0.
$$

Consequently, every valid constrained sc-MFT solution is a **min–max saddle** ($\min_\Omega \max_{\boldsymbol{\lambda}}\mathcal{L}$): stepping off the $\mathbf{g} = \mathbf{0}$ ridge into an unconverged iterate can lower the raw Lagrangian *artificially below* the true constrained variational energy!

## 3. Epistemic boundaries: Elitzur's theorem and the Gutzwiller gap {#beyond-mf}

Three structural theorems keep mean-field interpretations honest:

1. **Elitzur's theorem (1975):** Local gauge symmetries cannot break spontaneously on the exact spin Hilbert space, so $\langle\mathrm{i} b_i^\alpha b_j^\alpha\rangle_{\mathrm{exact}} = 0$. Nonzero bond covariances $\mathsf{U}_{ij}$ are gauge-fixed saddle coordinates; physical observables must be gauge-invariant (spin correlators, closed plaquette fluxes $W_p$).
2. **Gutzwiller projection gap:** Because an unprojected Gaussian ground state $|\Psi_{\mathrm{G}}\rangle$ has nonzero amplitude in $D_i = -1$ sectors, unprojected $E_{\mathrm{MF}}$ is *not* an automatic upper bound on the physical spin ground energy $E_0$; only the Gutzwiller-projected energy $E_{\mathrm{MF}}^{\mathrm{proj}} = \langle\Psi_{\mathrm{G}}|P_G H P_G|\Psi_{\mathrm{G}}\rangle / \langle\Psi_{\mathrm{G}}|P_G|\Psi_{\mathrm{G}}\rangle \ge E_0$ carries strict upper-bound status.
3. **2-RDM SDP lower bounds:** Relaxing the exact problem to two-body reduced density matrices obeying $D, Q, G$ positivity brackets the exact ground energy from below: $E_{\mathrm{SDP}}^{(2)} \le E_0 \le E_{\mathrm{MF}}^{\mathrm{proj}}$.

## 4. Analytical Instantiation A: Extended Kitaev honeycomb model (`kitaev-mf`) {#extended-kitaev}

On the bipartite honeycomb lattice with five-parameter bond exchange tensor $\mathbf{J}_\gamma$ ($J, K, \Gamma, \Gamma', D$, obeying $\mathbf{J}_{ji} = \mathbf{J}_{ij}^T$ so $D \mapsto -D$ under reversal):

- **Pure Kitaev point ($\eta = -1$):** Setting $J=\Gamma=\Gamma'=D=0$, $\mathbf{h}=\mathbf{0}$, and $\mathsf{M}^\alpha = \mathsf{N}^\alpha = \mathsf{L}^\alpha - \mathsf{R}^\alpha$ collapses the bond hopping matrix to $(\mathbf{A}_{ij})_{00} = -\frac{K}{2}\mathsf{U}_{ij}^{\gamma\gamma}$ and $(\mathbf{A}_{ij})_{\gamma\gamma} = -\frac{K}{2}\mathsf{U}_{ij}^{00}$ ($K = 4K_{\mathrm{Pauli}}$). In the flux-free ground state ($\mathsf{U}_{ij}^{\gamma\gamma} = +1$), matter and gauge bands decouple completely with exact Borwein integral $|\bar{u}_0| = \frac{1}{3}W_3(1) \approx 0.5248657$ and $\mathsf{V}_i \equiv \mathbf{0}$, enforcing **Flat-Band Gauge Neutrality** ($\boldsymbol{\lambda}_i^* \equiv \mathbf{0}$) automatically.
- **Analytical polarized limit ($\mathsf{U}_{ij} = \mathbf{0}$, general $\eta$):** Summing $\mathbb{J} \equiv \sum_\gamma \mathbf{J}_\gamma$ (with eigenvalues $3J+K-\Gamma$ twice and $3J+K+2\Gamma$), stationarity in $\mathbf{g}$ yields the closed-form multiplier $\boldsymbol{\lambda}^* = \eta(\mathbf{h} - \mathbb{J}\mathbf{m}) = -\eta\mathbf{h}_{\mathrm{eff}}$ and exactly decouples the site energy into
$$
f(\mathbf{m}, \mathbf{g}; \boldsymbol{\lambda}^*) = \frac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m} - \mathbf{h}^T\mathbf{m} - \frac{\eta^2}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}.
$$
At $\eta = 0$, $\boldsymbol{\lambda}^* \equiv \mathbf{0}$ identically; at $\eta = -1$, $\mathbf{g} = \mathbf{0}$ is stabilized for ferromagnetic $\mathbb{J} \prec 0$ up to $\det\mathbb{J} = 0$ ($\Gamma = -\frac{K}{2} - \frac{3J}{2}$).
- **Bloch fibers vs. real-space vison pairs:** Translation invariance reduces $H_{\mathrm{MF}}$ to $8\times 8$ Hermitian fibers $\mathcal{H}(\mathbf{k})$ obeying $\mathcal{H}(-\mathbf{k}) = -\mathcal{H}^*(\mathbf{k})$; studying isolated $\mathbb{Z}_2$ vortices ($W_p = -1$) drops translation symmetry and inserts pairs along dual branch cuts honoring the torus Gauss law $\prod_p W_p \equiv +1$.

## 5. Analytical Instantiation B: Kitaev–superconductor Kondo bilayer (`ksl-sc-bilayer`) {#ksl-sc}

Coupling each Kitaev spin $\mathbf{S}_j$ via antiferromagnetic Kondo exchange $+2J_K\mathbf{S}_j\cdot\mathbf{s}_j$ to a spinful $s$-wave BCS superconductor $(f_{j\uparrow}, f_{j\downarrow})$ demonstrates why the exact same $(\mathsf{L}^\alpha, \mathsf{R}^\alpha)$ matrices bridge both repositories. Because a spinful electron site already has $4$ Fock states, applying the bijection of Part 1 defines four electronic Majoranas $d_j = (d_j^0, d_j^x, d_j^y, d_j^z)^T$ with **zero unphysical states**: $\mathsf{L}^\alpha$ generates electron spin $\mathbf{s}_j$, while $\mathsf{R}^\alpha$ generates physical Anderson–Yang–Zhang charge–pairing isospin $\mathbf{I}_j$ ($I_j^x + \mathrm{i} I_j^y = f_{j\downarrow}f_{j\uparrow}$, $2I_j^z = 1 - \sum_\sigma f_{j\sigma}^\dagger f_{j\sigma}$). The entire BCS Hamiltonian becomes strictly real skew-symmetric ($A_{\mathrm{SC,loc}}^{(j)} = -2\Delta_{j,1}\mathsf{R}^x - 2\Delta_{j,2}\mathsf{R}^y + 2\mu\mathsf{R}^z$, nearest-neighbor hopping $+2t\mathsf{R}^z$).

Crucially, decoupling the Kondo vertex requires **$\eta = 0$** ($\mathsf{M}_{\mathrm{KSL}}^\alpha = \mathsf{L}^\alpha$): using $\eta = -1$ would inject a spurious ferromagnetic mirror interaction $-2J_K\mathbf{G}_j\cdot\mathbf{s}_j$ inside $D_j = -1$! Plugging $J_{12}^{\alpha\beta} = 2J_K\delta_{\alpha\beta}$ and $\mathsf{M}_1 = \mathsf{M}_2 = \mathsf{L}$ straight into the general assembly formulas of Part 2 yields the Fock hybridization block on $\hat{\zeta}_j \equiv \Omega_{\gamma_j, d_j} \in \mathbb{R}^{4\times 4}$:

$$
\mathbf{A}_{F,j} = +J_K\,\mathcal{C}_L(\hat{\zeta}_j),
\qquad
\mathcal{C}_L(\hat{\zeta}) \equiv \sum_{\alpha\in\{x,y,z\}}\mathsf{L}^\alpha\,\hat{\zeta}\,\mathsf{L}^\alpha.
$$

Because $\sum_\alpha(\mathsf{L}^\alpha)^2 = -\frac{3}{4}\mathbf{1}_4$ ($j_L = \frac{1}{2}$), the 16-dimensional matrix space splits orthogonally into **4 attractive spin-singlet channels** ($\mathcal{V}_4^{(s)} = \operatorname{span}\{\frac{1}{2}\mathbf{1}_4, \mathsf{R}^x, \mathsf{R}^y, \mathsf{R}^z\}$, eigenvalue $-\frac{3}{4}$) and **12 repulsive spin-triplet channels** ($\mathcal{V}_{12}^{(t)} = \operatorname{span}\{\mathsf{L}^a, 2\mathsf{L}^a\mathsf{R}^b\}$, eigenvalue $+\frac{1}{4}$), with explicit inversion-free projectors $\hat{\zeta}^{(s)} = \frac{1}{4}\hat{\zeta} - \mathcal{C}_L(\hat{\zeta})$ and $\hat{\zeta}^{(t)} = \frac{3}{4}\hat{\zeta} + \mathcal{C}_L(\hat{\zeta})$.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization and SO(4) Algebra](./scmft-part1-so4-spin-representations.html) · [Part 2: Hubbard–Stratonovich vs. the Variational Grassmannian](./scmft-part2-hs-and-grassmannian.html) · **Part 3 (this post)** · [Part 4: Solvers and Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
