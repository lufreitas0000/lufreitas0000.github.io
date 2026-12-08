---
id: "scmft-part2-hs-and-grassmannian"
topic_code: "KMF-102"
track_id: "non-integrable-kitaev-layer"
title: "Gaussian Kinematics & 2PI Structure"
subtitle: "From a two-spin Heisenberg dimer to lattice gauge cochains $(V_i, U_{ij})$, multi-index spin Hamiltonians, constructive Grassmannian optimization with dual multipliers, and 1PI vs. 2PI Luttinger–Ward diagrams"
revised_at: "2026-12-08"
order: 20
module_mode: "sequence"
sequence_group: "majorana-scmft-foundations"
sequence_title: "Majorana Mean-Field Foundations"
sequence_index: 2
sequence_total: 4
legacy_redirect_from: "notes/feed/scmft-part2-hs-and-grassmannian.html"
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "fixed-point-dynamics-and-basins"
visible: true
evidence_status: "expository-synthesis"
prerequisites: ""
conventions: "Zero-temperature ($T = 0$) spin-$1/2$ units; global real skew static correlation matrix $\\Omega_{pq} = i\\langle\\gamma^p\\gamma^q - \\delta_{pq}\\mathbf{1}\\rangle$; vertex $0$-cochain $V_i = \\Omega_{ii}$ and edge $1$-cochain $U_{ij} = \\Omega_{ij}$; multi-index $I = (i, a) \\in V \\times \\{x, y, z\\}$; inner product $\\langle A, B\\rangle = \\mathrm{Tr}(A^T B)$; Majorana Green's function $G(i\\omega_m) = 2(i\\omega_m\\mathbf{1} - iA)^{-1}$."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "grassmannian"
  - "luttinger-ward"
  - "hubbard-stratonovich"
  - "variational-methods"
keywords:
  - "lattice gauge cochains"
  - "multi-index spin Hamiltonian"
  - "quasi-free states"
  - "real orthogonal Grassmannian"
  - "universal Euler double-counting"
  - "Lagrange multiplier susceptibility"
  - "Fierz ambiguity"
  - "1PI and 2PI effective action"
  - "Luttinger-Ward functional"
  - "zero-mode degeneracy"
source_links:
  - label: "Bach, Lieb & Solovej (1994), J. Stat. Phys. 76, 3"
    url: "https://arxiv.org/abs/cond-mat/9312044"
  - label: "van Hees & Knoll (2002), Phys. Rev. D 65, 025010"
    url: "https://arxiv.org/abs/hep-ph/0107200"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Saheli, Lin, Hu & Krüger (2024), Phys. Rev. B 109, 014407"
    url: "https://arxiv.org/abs/2310.10230"
figures:
  - src: "../../assets/img/gallery/feed/scmft-dimer-state-space.svg"
    alt: "Concrete two-spin antiferromagnetic Heisenberg dimer embedding into 16-dimensional Majorana Fock space alongside the convex space of all density matrices containing the exact singlet strictly outside the non-convex Gaussian manifold"
    caption: "Concrete two-spin dimer geometry: the exact singlet ground state ($E_0 = -3J/4$) sits inside the convex density-matrix space $\\mathcal{S}$ with vanishing covariance ($\\Omega = 0$, $\\kappa_4 = -1$), strictly outside the non-convex Gaussian manifold $\\mathcal{M}_{\\mathrm{QF}}$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/feed/scmft-hs-grassmannian-duality.svg"
    alt: "Zero-temperature non-convex Gaussian manifold inside convex state space bracketed by the 2-RDM SDP relaxation, paired with the Grassmannian variational core and complementary Lagrangian Hubbard-Stratonovich path integral"
    caption: "Zero-temperature geometric and functional structure: the Fierz-free Grassmannian variational core (keeping global dual $d(\\boldsymbol{\\lambda})$, smooth branch response $\\chi^{\\mathrm{branch}}$, and fixed-$\\phi$ bare bubble $\\Pi^{RR}(0)$ distinct) connects to the Euclidean Hubbard–Stratonovich path integral on matched-kernel saddles via the two-way bridge $\\Omega(\\phi, \\boldsymbol{\\lambda}) \\leftrightarrow \\phi_I$ and compact $\\mathrm{SU}(2)_R$ Haar projection (Section 3)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/gallery/feed/scmft-1pi-2pi-fierz-channels.svg"
    alt: "Left panel: three exact four-Majorana Fierz channels Direct D, Parallel Fock F1, and Crossed Fock F2 showing why static 1PI Hubbard-Stratonovich decoupling biases phase boundaries. Right panel: 2PI Luttinger-Ward vacuum skeletons (double-bubble, oyster, higher rings, and 2-vertex sunset) generating Hartree tadpole and Fock exchange arc self-energies with exact unit weight."
    caption: "Diagrammatic resolution of the Fierz ambiguity: static 1PI auxiliary-field decoupling forces a budget $\\alpha_D + \\alpha_{F1} + \\alpha_{F2} = 1$ (with a proved dimer lower envelope giving $h_c^{\\mathrm{1PI,sym}} = K/4$, artificial QSL/Néel splitting for $\\alpha_D \\neq 1/2$, channel-pure boundary sweeps as $\\alpha_D/(1-\\alpha_D)$, and variational bound violation), whereas 2PI Luttinger–Ward skeletons generate all channels with exact unit weight $(1, 1, 1)$ and reproduce the universal Euler counterterm as a Legendre remainder."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Building Gaussian Majorana mean-field theory from a concrete two-spin dimer: lattice gauge cochains $(V_i, U_{ij})$ on the orthogonal Grassmannian, multi-index spin Hamiltonians $I = (i, a)$, constructive derivation of the effective kernel $A(\\Omega, \\lambda)$ and Lagrange multipliers, and resolving Fierz decoupling ambiguity through the 2PI Luttinger–Ward hierarchy."
glossary_terms:
  - "gaussian-wick"
  - "orthogonal-grassmannian"
  - "two-pi-luttinger-ward"
  - "majorana-clifford"
  - "kkt-kinks"
  - "gutzwiller-projection"
  - "kitaev-honeycomb-model"
---

Mean-field decoupling is often introduced with the shorthand $O_1 O_2 \approx \langle O_1\rangle O_2 + O_1\langle O_2\rangle - \langle O_1\rangle\langle O_2\rangle$, as though four operators could be approximated directly by two. That shorthand is algebraically false. What zero-temperature self-consistent mean-field theory (sc-MFT) actually does is restrict the Rayleigh–Ritz variational search from the **full convex space of density matrices** $\mathcal{S}$ to the strictly smaller, **non-convex manifold of Gaussian (Wick-factorizing) states** $\mathcal{M}_{\mathrm{QF}}$.

A concrete two-spin model makes this picture unmistakable (KMF-102-F01). Take the antiferromagnetic Heisenberg dimer on $\mathcal{H}_{\mathrm{spin}} = \mathbb{C}^2\otimes\mathbb{C}^2$ with $H_{\mathrm{dimer}} = J\,\mathbf{S}_1\cdot\mathbf{S}_2$ ($J > 0$). Its unique exact ground state is the spin singlet $|\psi_{\mathrm{s}}\rangle = \frac{1}{\sqrt{2}}(|\,\uparrow\downarrow\rangle - |\,\downarrow\uparrow\rangle)$ at energy $E_0 = -\frac{3}{4}J$. Embedded via $\iota = \iota_1\otimes\iota_2$ into the $16$-dimensional $8$-Majorana Fock space $\mathcal{F}_1\otimes\mathcal{F}_2$ ($D_1 = D_2 = +1$), every inter-site bilinear $\gamma_1^\mu\gamma_2^\nu$ flips $(D_1,D_2) = (+1,+1)\to(-1,-1)$, every on-site $\hat{\mathbf{L}}_i$ vanishes by singlet invariance, and every $\hat{\mathbf{R}}_i$ annihilates $D_i=+1$. Hence **every two-point Majorana static correlation vanishes identically**, $\Omega_{pq} \equiv 0$, so Gaussian Wick contraction predicts $\langle\sigma_1^z\sigma_2^z\rangle_{\mathrm{Wick}} = 0$ while the exact singlet gives $-1$ (connected fourth cumulant $\kappa_4 = -1$). The exact ground state $\rho_{\mathrm{singlet}}$ lies strictly outside $\mathcal{M}_{\mathrm{QF}}$.

## 1. Quasi-free states, the covariance matrix $\Omega$, and lattice gauge cochains {#covariance-cochains}

<details class="tufte-sidenote" id="sn-kmf102-gaussian-wick" markdown="1">
<summary>Wiki · Gaussian (quasi-free) states &amp; Wick energy</summary>

Why mean-field decoupling is a variational restriction onto Pfaffian-factorizing states $\omega_\Omega$ rather than an operator identity, and where the double-counting counterterm originates. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a>

</details>

Before specifying any Hamiltonian, collect all $4N$ Hermitian Majorana operators on a finite lattice $\Lambda = (\mathcal{V}, \mathcal{E})$ ($N = |\mathcal{V}|$) into a single vector $\gamma = (\gamma^1, \dots, \gamma^{4N})^T$. Every quantum state carries a global $4N\times 4N$ real skew-symmetric **Majorana covariance matrix**:

$$
\Omega_{pq} \equiv \mathrm{i}\,\omega\bigl(\gamma^p\gamma^q - \delta_{pq}\mathbf{1}\bigr) \in \mathbb{R},
\qquad
\Omega^T = -\Omega \in \mathfrak{so}(4N),
\qquad
\omega(\gamma^p\gamma^q) = \delta_{pq} - \mathrm{i}\,\Omega_{pq}.
$$

Partitioning $\Omega$ into $4\times 4$ blocks indexed by vertices $i, j \in \mathcal{V}$ separates two physically distinct objects: on-site skew blocks $\mathsf{V}_i^{\mu\nu} \equiv \Omega_{ii}^{\mu\nu} = \mathrm{i}\langle\gamma_i^\mu\gamma_i^\nu - \delta^{\mu\nu}\mathbf{1}\rangle \in \mathfrak{so}(4)$ (6 real local parameters) and directed inter-site blocks $\mathsf{U}_{ij}^{\mu\nu} \equiv \Omega_{ij}^{\mu\nu} = \mathrm{i}\langle\gamma_i^\mu\gamma_j^\nu\rangle \in \mathbb{R}^{4\times 4}$ ($\mathsf{U}_{ji} = -\mathsf{U}_{ij}^T$). In lattice gauge theory and algebraic topology, a vertex is a $0$-simplex and a directed edge $(i,j)$ is a $1$-simplex, so $\mathsf{V}_i$ is a **vertex $0$-cochain** and $\mathsf{U}_{ij}$ is an antisymmetric **edge $1$-cochain**. Under local orthogonal gauge rotations $\gamma_i \mapsto O_i\gamma_i$ ($O_i \in \mathrm{SO}(4)$), they transform differently:

$$
\mathsf{V}_i \;\longmapsto\; O_i\,\mathsf{V}_i\,O_i^T \quad (\text{adjoint } 0\text{-cochain}),
\qquad
\mathsf{U}_{ij} \;\longmapsto\; O_i\,\mathsf{U}_{ij}\,O_j^T \quad (\text{bifundamental } 1\text{-cochain}),
$$

so $\mathsf{V}_i$ holds local invariants ($\|\mathsf{V}_i\|_F^2$ and local parity $\omega_\Omega(D_i) = +\operatorname{Pf}(\mathsf{V}_i)$) while ordered products of $\mathsf{U}_{ij}$ around closed plaquettes form gauge-invariant Wilson loops.

A **quasi-free (Gaussian) state** $\omega_\Omega$ on $\mathcal{A}_{\mathrm{CAR}}(\mathbb{R}^{4N})$ (Araki 1970; Bach–Lieb–Solovej 1994) is a state in which **Wick's theorem holds exactly**: odd products vanish, and every even product of **distinct** Majorana generators evaluates to a Pfaffian $\omega_\Omega(\gamma^{p_1}\cdots\gamma^{p_{2k}}) = (-\mathrm{i})^k\operatorname{Pf}[\Omega_{p_r p_s}]$ ($p_1, \dots, p_{2k}$ pairwise distinct; repeated indices are first reduced via $(\gamma^p)^2 = \mathbf{1}$). In particular, the global parity product obeys $\omega_\Omega(\prod_{i\in\mathcal{V}} D_i) = (-1)^N(-\mathrm{i})^{2N}\operatorname{Pf}(\Omega) = +\operatorname{Pf}(\Omega)$. Quantum positivity requires $\mathbf{1} + \mathrm{i}\Omega \succeq 0 \iff \|\Omega\|_2 \le 1$, and pure Gaussian states satisfy $\Omega^2 = -\mathbf{1}$, forming the **isotropic orthogonal Grassmannian** $\mathrm{OGr}(2N, 4N) \cong \mathrm{O}(4N)/\mathrm{U}(2N)$ (real dimension $2N(2N-1)$, abbreviated $\mathrm{Gr}(2N, 4N)$) with tangent space $T_\Omega\mathrm{Gr} = \{\Xi \in \mathfrak{so}(4N) : \Xi\Omega + \Omega\Xi = 0\}$. Naming this manifold solves three problems at once: tangent-space stationarity reduces nonlinear optimization to $[\mathbf{A}, \Omega] = 0$; its global topology splits into two disconnected fermion-parity islands $\operatorname{Pf}(\Omega) = \pm 1$ directly governing global parity $\prod_i D_i$; and every pure $\Omega$ defines a real orthogonal complex structure guiding skew-Schur and matrix-sign solvers (Part 4).

## 2. Capital multi-index spin Hamiltonians and AQFT ideal anatomy {#general-hamiltonian}

Rather than juggling nested vertex and spin-component indices, we pair each vertex $i \in \mathcal{V}$ and Cartesian spin axis $a \in \{x, y, z\}$ into a single capital Latin **multi-index**:

$$
I \equiv (i, a) \in \mathcal{V} \times \{x, y, z\},
\qquad
J \equiv (j, b) \in \mathcal{V} \times \{x, y, z\},
\qquad
S_I \equiv S_i^a,
\qquad
\hat{O}_I \equiv \frac{\mathrm{i}}{4}\gamma^T \mathsf{W}_I \gamma \in \mathcal{B}_{\mathrm{inv}},
$$

where $\mathsf{W}_{(i,a)} \in \mathfrak{so}(4N)$ places Kitaev's generator $\mathsf{L}^a - \mathsf{R}^a$ on vertex $i$'s $4\times 4$ diagonal block (so $\hat{O}_{(i,a)} = \hat{L}_i^a - \hat{R}_i^a = \frac{\mathrm{i}}{2}\gamma_i^a\gamma_i^0$), and $\hat{R}_I \equiv \hat{R}_i^a$, $\lambda_I \equiv \lambda_i^a$. Any finite-range $R$-body spin-$1/2$ Hamiltonian and its Lagrange-augmented extended lift take the compact symmetric multi-index form from scratch:

$$
\begin{aligned}
H_\Lambda
  &= \sum_{r=1}^R \frac{1}{r!}\sum_{I_1,\dots,I_r}
     K^{(r)}_{I_1\cdots I_r}\,S_{I_1}\cdots S_{I_r}, \\[4pt]
\widehat{H}_\lambda
  &= \sum_{r=1}^R \frac{1}{r!}\sum_{I_1,\dots,I_r}
     K^{(r)}_{I_1\cdots I_r}\,\hat{O}_{I_1}\cdots\hat{O}_{I_r}
     + \sum_{I} \lambda_I\,\hat{R}_I,
\end{aligned}
$$

where $K^{(r)}_{I_1\cdots I_r}$ is **totally symmetric** under permuting $(I_1,\dots,I_r)$ (so $\frac{1}{r!}$ converts ordered sums to exact unordered hyperedges) and obeys the **distinct-site exclusion rule** ($K^{(r)}_{I_1\cdots I_r} = 0$ if any two multi-indices share a vertex, guaranteeing $[\hat{O}_{I_m}, \hat{O}_{I_n}] = 0$ and disjoint matrix supports). Our primary physical target is the general two-body plus Zeeman model ($R = 2$: $K^{(1)}_{(i,a)} = -h_i^a$, $K^{(2)}_{(i,a),(j,b)} = J_{ij}^{ab}$ with $J_{ii}^{ab} = 0$ and $\mathbf{J}_{ji} = \mathbf{J}_{ij}^T$), covering Heisenberg, Kitaev, $\Gamma, \Gamma'$, and Dzyaloshinskii–Moriya couplings in arbitrary fields. Expanding Kitaev's lift separates the sitewise chiral lift $\widehat{H}_{\mathbf{L}} \equiv \frac{1}{2}\sum_{ij}\hat{\mathbf{L}}_i^T\mathbf{J}_{ij}\hat{\mathbf{L}}_j - \sum_i\mathbf{h}_i^T\hat{\mathbf{L}}_i \in \pi_+(H) + \mathcal{I}_{\mathrm{unphys}}$ cleanly from the explicit $\hat{\mathbf{R}}$-dependent ideal terms, so $\widehat{H}_\lambda = \widehat{H}_{\mathbf{L}} + \widehat{H}_\perp \in \pi_+(H) + \mathcal{I}_{\mathrm{unphys}}$ ($\mathcal{I}_{\mathrm{unphys}} = \ker\mathcal{C}_\iota$).

## 3. Constructive Grassmannian derivation and dual multiplier determination {#grassmannian}

<details class="tufte-sidenote" id="sn-kmf102-ogr" markdown="1">
<summary>Wiki · Orthogonal Grassmannian variational manifold</summary>

Compact homogeneous geometry of pure Majorana states $\mathrm{OGr}(2N, 4N) = \{\Omega^T = -\Omega,\; \Omega^2 = -\mathbf{1}\}$, tangent-space stationarity $[\mathbf{A}, \Omega] = 0$, and Euler double-counting. <span class="glossary-wiki-planned" data-glossary-term="orthogonal-grassmannian" data-wiki-slug="orthogonal-grassmannian-variational-manifold">Concept Wiki note planned</span>

</details>

At $T = 0$, restricting the Rayleigh–Ritz energy $\mathcal{E}_\lambda(\Omega) \equiv \omega_\Omega(\widehat{H}_\lambda) = \sum_{r=1}^R E^{(r)}(\Omega) + \sum_I \lambda_I\langle\hat{R}_I\rangle_\Omega$ to $\mathcal{M}_{\mathrm{QF}}$ constructs the self-consistent equations in four direct steps (KMF-102-F02):

1. **Skew-gradient kernel:** Varying $\Omega \mapsto \Omega + \delta\Omega$ defines $\mathbf{A}(\Omega, \boldsymbol{\lambda}) \in \mathfrak{so}(4N)$ via $\delta\mathcal{E}_\lambda(\Omega) = -\frac{1}{4}\operatorname{Tr}(\mathbf{A}\,\delta\Omega) \iff \mathbf{A} = 4\,\nabla_\Omega\mathcal{E}_\lambda$.
2. **Euler scaling & counterterm:** Because $E^{(r)}(t\Omega) = t^r E^{(r)}(\Omega)$, differentiating at $t = 1$ yields $-\frac{1}{4}\operatorname{Tr}(\mathbf{A}^{(r)}\Omega) = r\,E^{(r)}(\Omega)$. Subtracting the **universal Euler counterterm** $E_{\mathrm{const}}(\Omega) = -\sum_{r=2}^R (r - 1)E^{(r)}(\Omega)$ builds the tangent Hamiltonian $\widehat{H}_{\mathrm{MF}} = \frac{\mathrm{i}}{4}\gamma^T\mathbf{A}\gamma + E_{\mathrm{const}}(\Omega)$ matching $\mathcal{E}_\lambda$ through first order, so the remainder vanishes quadratically in the Frobenius distance: $\mathcal{E}_\lambda(\Omega') - \omega_{\Omega'}(\widehat{H}_{\mathrm{MF}}) = \mathcal{O}(\|\Omega' - \Omega\|^2)$ (bounded by $C\|\Omega' - \Omega\|^2$ near $\Omega$).
3. **Geodesic stationarity:** Varying along $\Omega(t) = \mathrm{e}^{t\Xi}\Omega\mathrm{e}^{-t\Xi} \in \mathrm{Gr}(2N, 4N)$ ($\Xi \in T_\Omega\mathrm{Gr}$) yields $\left.\frac{\mathrm{d}}{\mathrm{d}t}\mathcal{E}_\lambda\right|_{t=0} = -\frac{1}{4}\operatorname{Tr}([\Omega, \mathbf{A}]\Xi)$. Because $[\Omega, \mathbf{A}] \in T_\Omega\mathrm{Gr}$, stationarity holds if and only if $[\mathbf{A}(\Omega, \boldsymbol{\lambda}), \Omega] = 0$.
4. **Canonical skew-Schur ground state:** In the skew-Schur basis $\mathbf{A} = Q(\bigoplus_k \varepsilon_k J_2)Q^T$ ($\varepsilon_k > 0$), minimizing $\omega_\Omega(\frac{\mathrm{i}}{4}\gamma^T\mathbf{A}\gamma) = +\frac{1}{2}\sum_k s_k \varepsilon_k$ ($s_k = \pm 1$) uniquely selects $s_k = -1$ on every mode:

$$
\begin{aligned}
\Omega
  &= \mathrm{i}\operatorname{sgn}\bigl(\mathrm{i}\mathbf{A}(\Omega, \boldsymbol{\lambda})\bigr)
  = -\mathbf{A}\,|\mathbf{A}|^{-1}, \\[4pt]
E_{\mathrm{MF}}(\Omega, \boldsymbol{\lambda})
  &= -\frac{1}{2}\sum_{k=1}^{2N}\varepsilon_k(\Omega, \boldsymbol{\lambda})
     + E_{\mathrm{const}}(\Omega)
  = \mathcal{E}_\lambda(\Omega).
\end{aligned}
$$

When a target fermion parity $\operatorname{Pf}(\Omega) = \sigma \in \{+1, -1\}$ is imposed on a finite system and the unconstrained ground state $\Omega_{\mathrm{unconstr}}$ lands in the opposite parity island ($\operatorname{Pf}(\Omega_{\mathrm{unconstr}}) = -\sigma$), the unique lowest-energy quadratic state in the required parity sector flips the single smallest positive mode pair ($s_{\min} = +1$), costing exact energy $+\varepsilon_{\min}$ (vanishing as $\mathcal{O}(1/L)$ in the thermodynamic limit, yet crucial on finite periodic tori in Part 3). When a gap closes ($\dim\ker\mathbf{A} = 2m > 0$), pure states span a degenerate Grassmannian face $\mathrm{OGr}(m, 2m)$ (supporting symmetry breaking or parity selection), whereas setting $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ yields the symmetry-preserving $T \to 0^+$ limit (entropy $m\ln 2$).

**How Lagrange multipliers $\boldsymbol{\lambda}$ are determined (global dual, smooth branch response, and path integral):** Because $\mathcal{M}_{\mathrm{QF}}$ is non-convex, three distinct dual objects must be kept carefully apart:

1. **Global concave dual $d(\boldsymbol{\lambda})$:** Defining $d(\boldsymbol{\lambda}) \equiv \inf_{\Omega \in \mathcal{M}_{\mathrm{QF}}} \mathcal{E}_\lambda(\Omega)$ as the pointwise infimum of affine functions in $\boldsymbol{\lambda}$ guarantees global concavity and weak duality $d(\boldsymbol{\lambda}) \le \inf_{\mathbf{g}(\Omega)=\mathbf{0}}\mathcal{E}(\Omega)$ everywhere, with equality whenever a KKT saddle $(\Omega^*, \boldsymbol{\lambda}^*)$ attains the global minimum of $\mathcal{E}_{\lambda^*}$ over $\mathcal{M}_{\mathrm{QF}}$. Crucially, even when every local self-consistent branch is strictly gapped ($\varepsilon_k > 0$), $d(\boldsymbol{\lambda})$ can exhibit **non-differentiable kinks at first-order branch crossings** where two competing gapped saddles swap global minimality (not solely at zero-mode gap closings).
2. **Smooth local branch susceptibility $\chi^{\mathrm{branch}}$:** Along any smooth, locally stable gapped self-consistent branch $\Omega^*(\boldsymbol{\lambda})$—where the reduced tangent-space Hessian $H \succ 0$ on $T_{\Omega^*}\mathrm{OGr}(2N, 4N)$ is strictly positive definite and $B$ encodes the tangent-space coupling to $\mathsf{R}_I$—differentiating the stationarity equation gives the exact negative-semidefinite **interacting branch susceptibility** (distinct from the frozen-background Lehmann matrix $-\mathbf{H}_{\lambda\lambda} = \nabla_{\boldsymbol{\lambda}}^2 d_{\mathrm{quad}}$ of Part 3):

$$
\begin{aligned}
\frac{\partial \mathcal{E}_\lambda(\Omega^*(\boldsymbol{\lambda}))}{\partial\lambda_I}
  &= \langle\hat{R}_I\rangle_{\Omega^*(\boldsymbol{\lambda})} = 0, \\[4pt]
\chi^{\mathrm{branch}}_{IJ}(\boldsymbol{\lambda})
  &\equiv \frac{\partial g_I(\Omega^*(\boldsymbol{\lambda}))}{\partial\lambda_J}
  = -\bigl(B^T H^{-1} B\bigr)_{IJ} \preceq 0.
\end{aligned}
$$

3. **Complementary Lagrangian Hubbard–Stratonovich path integral:** In the Euclidean time-sliced path integral ($\beta = M_\tau \Delta\tau$), introducing auxiliary fields $\phi_I(\tau_m)$ requires the dimensionless Fourier delta measure $\int\mathrm{d}\phi_I(\tau_m)\int\frac{\Delta\tau\,\mathrm{d}\tilde{\mu}_I(\tau_m)}{2\pi}\mathrm{e}^{-\mathrm{i}\Delta\tau\tilde{\mu}_I(\tau_m)(\hat{O}_I(\tau_m) - \phi_I(\tau_m))} = \mathbf{1}$, while exact projection onto the non-commuting $\mathrm{SU}(2)_R$-singlet subspace $\mathcal{F}_{+,i}$ is represented rigorously by the compact **$\mathrm{SU}(2)_R$ Haar integral** $P_{+,i} = \int_{\mathrm{SU}(2)_R}\mathrm{d}\mu_{\mathrm{Haar}}(g_i)\,\mathrm{e}^{-\mathrm{i}\boldsymbol{\theta}(g_i)\cdot\hat{\mathbf{R}}_i}$, so bare gauge couplings enter along the imaginary axis ($\mathrm{i}\tilde{\lambda}_I\hat{R}_I$). Locally around a gapped static saddle, analytically continuing $\lambda_I = \mathrm{i}\tilde{\lambda}_I \in \mathbb{R}$ multiplies the local Hessian by $(-\mathrm{i})^2 = -1$ into a real-axis local maximum with fixed-$\phi$ bare one-loop gauge bubble $\Pi^{RR}_{IJ}(0) \preceq 0$ (this explains local concavity without proving a global Lefschetz-thimble contour deformation). Whenever the HS kernel matches the full Fierz-free mean-field kernel ($\mathbf{A}_{\mathrm{HS}} = \mathbf{A}_{\mathrm{MF}}$) and the auxiliary-field Hessian $\mathbf{M}_{\phi\phi}$ is invertible, Schur-complement elimination of $\phi^*(\boldsymbol{\lambda})$ reproduces $\chi^{\mathrm{branch}}$, while $(\phi, \boldsymbol{\lambda})$ and $\Omega$ are locked by the explicit two-way map $\Omega(\phi,\boldsymbol{\lambda}) = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}_{\mathrm{HS}}) \leftrightarrow \phi_I = -\frac{1}{4}\operatorname{Tr}(\mathsf{W}_I\Omega)$.

## 4. Closed-form mean-field assembly for one- and two-body spin-$1/2$ models ($r = 1, 2$) {#assembly}

Writing $o_I(\Omega) \equiv \langle\hat{O}_I\rangle_\Omega = -\frac{1}{4}\operatorname{Tr}(\mathsf{W}_I\Omega) = +\frac{1}{4}\langle\mathsf{W}_I, \Omega\rangle$, evaluating the Pfaffian and skew-gradient for our target orders $r = 1, 2$ yields automatically skew-symmetric closed-form matrices:

$$
\begin{aligned}
\mathbf{A}^{(1)}
  &= \sum_{I} K^{(1)}_I\,\mathsf{W}_I
     \quad\bigl(+\sum_I \lambda_I\mathsf{R}_I\bigr), \\[4pt]
\mathbf{A}^{(2)}(\Omega)
  &= \underbrace{\sum_{I,J} K^{(2)}_{IJ}\,o_J(\Omega)\,\mathsf{W}_I}_{\text{Hartree (}1\text{-cycle)}} \\
  &\quad + \underbrace{\frac{1}{2}\sum_{I,J} K^{(2)}_{IJ}\,
     \mathsf{W}_I\,\Omega\,\mathsf{W}_J}_{\text{Fock (}2\text{-cycle)}}.
\end{aligned}
$$

Substituting $K^{(1)}_{(i,a)} = -h_i^a$, $K^{(2)}_{(i,a),(j,b)} = J_{ij}^{ab}$, and $\mathsf{W}_{(i,a)} = \mathsf{L}^a - \mathsf{R}^a$ into $\mathbf{A}^{(1)} + \mathbf{A}^{(2)}(\Omega)$ yields the concrete $4\times 4$ bond hopping blocks, on-site blocks, and two-body counterterm term by term:

$$
\begin{aligned}
\mathbf{A}_{ij}(\mathsf{U})
  &= +\frac{1}{2}\sum_{a,b} J_{ij}^{ab}\,(\mathsf{L}^a - \mathsf{R}^a)\,
     \mathsf{U}_{ij}\,(\mathsf{L}^b - \mathsf{R}^b), \\[4pt]
\mathbf{B}_i(\mathsf{V}, \boldsymbol{\lambda})
  &= -\sum_a h_{\mathrm{eff},i}^a\,\mathsf{L}^a
     + \sum_a \bigl(\lambda_i^a + h_{\mathrm{eff},i}^a\bigr)\mathsf{R}^a, \\
h_{\mathrm{eff},i}^a
  &\equiv h_i^a - \sum_{j,b} J_{ij}^{ab}\langle\hat{L}_j^b - \hat{R}_j^b\rangle_\Omega, \\[4pt]
E_{\mathrm{const}}(\mathsf{U}, \mathsf{V})
  &= -\frac{1}{2}\sum_{i,j,a,b} J_{ij}^{ab}\!\left[
     \frac{1}{16}\bigl\langle\mathsf{L}^a - \mathsf{R}^a, \mathsf{V}_i\bigr\rangle
     \bigl\langle\mathsf{L}^b - \mathsf{R}^b, \mathsf{V}_j\bigr\rangle \right. \\
  &\qquad\quad \left.
     + \frac{1}{8}\operatorname{Tr}\!\Bigl(
       \mathsf{U}_{ij}^T(\mathsf{L}^a - \mathsf{R}^a)
       \mathsf{U}_{ij}(\mathsf{L}^b - \mathsf{R}^b)\Bigr)\right].
\end{aligned}
$$

Each piece carries direct physical meaning: $\mathbf{B}_i$ shows that any nonzero Weiss field $\mathbf{h}_{\mathrm{eff},i}$ drives both the physical $\mathsf{L}^a$ and mirror $\mathsf{R}^a$ ideals (anchoring $\boldsymbol{\lambda}_i^* \approx -\mathbf{h}_{\mathrm{eff},i}$ to suppress gauge leakage); $\mathbf{A}_{ij}$ propagates bond entanglement via the edge $1$-cochain $\mathsf{U}_{ij}$ (coupling strictly $(0,0) \leftrightarrow (c,c)$ on a pure Kitaev bond while Heisenberg/$\Gamma$ terms turn on cross-flavor blocks); and $E_{\mathrm{const}} = -E_{\mathrm{int}}$ removes the exact factor-of-2 two-body overcounting.

## 5. Fierz channel ambiguity, 1PI vs. 2PI effective actions, and Majorana diagrams {#fierz-1pi-2pi}

<details class="tufte-sidenote" id="sn-kmf102-2pi-lw" markdown="1">
<summary>Wiki · 1PI vs. 2PI Luttinger–Ward functional</summary>

Why static single-channel Hubbard–Stratonovich decoupling depends on an arbitrary Fierz split, whereas 2PI skeleton diagrams retain Direct, Parallel Fock, and Crossed Fock channels symmetrically. <a class="glossary-wiki-link" data-glossary-term="two-pi-luttinger-ward" href="../../notes/feed/two-pi-luttinger-ward-functional.html">Read Wiki note →</a>

</details>

Why does standard textbook Hubbard–Stratonovich (HS) decoupling in the on-site basis $\{\hat{O}_I\}$ produce only Hartree matrices $\mathbf{B}_i$, missing the Fock hopping $\mathbf{A}_{ij}$? Isolate any quartic interaction of four distinct real Majoranas $A = \gamma_i^\mu$, $B = \gamma_i^\nu$, $C = \gamma_j^\rho$, $D = \gamma_j^\sigma$ ($i \neq j$). Because distinct Majoranas anticommute without a $\mathrm{U}(1)$ charge arrow, the *same* operator admits exactly $3!! = 3$ bilinear reorderings—unifying direct, exchange, and Cooper channels (KMF-102-F03):

$$
\begin{aligned}
V_{ij} &= g\,(\mathrm{i}AB)(\mathrm{i}CD) \\
  &= g\Bigl[\alpha_D\,(\mathrm{i}AB)(\mathrm{i}CD)
     - \alpha_{F_1}\,(\mathrm{i}AC)(\mathrm{i}BD)
     + \alpha_{F_2}\,(\mathrm{i}AD)(\mathrm{i}BC)\Bigr],
\end{aligned}
$$

with $\alpha_D + \alpha_{F_1} + \alpha_{F_2} = 1$.

On a Kitaev bond, $D$ is local magnetic Weiss exchange ($\mathsf{V}_i, \mathsf{V}_j$), $F_1$ is the Kitaev spin-liquid link channel ($\mathsf{U}_{ij}^{cc}, \mathsf{U}_{ij}^{00}$), and $F_2$ is cross-flavor hybridization ($\mathsf{U}_{ij}^{c0}, \mathsf{U}_{ij}^{0c}$). In the **exact path integral**, the exact partition function $Z$ and all exact fermion correlators are independent of $\boldsymbol{\alpha}$ (while bosonic auxiliary correlators $\langle\phi\phi\rangle$ depend on the split), because the missing channels sit inside one-boson-loop and higher $\delta\phi$-fluctuations of the **1PI effective action** $\Gamma_{1\mathrm{PI}}[\phi_{\mathrm{cl}}] = S_{\mathrm{eff}}[\phi_{\mathrm{cl}}; \boldsymbol{\alpha}] + \frac{1}{2}\operatorname{Tr}\ln(\delta^2 S_{\mathrm{eff}}/\delta\phi^2) + \cdots$. Truncating to the static tree-level saddle $\Gamma_{1\mathrm{PI}}^{(0)}$ drops those bosonic loops and freezes the weights at $(\alpha_D, \alpha_{F_1}, \alpha_{F_2})$ instead of the exact Gaussian Pfaffian weights $(1, 1, 1)$:

$$
\begin{aligned}
\omega_\Omega(V_{ij})
  &= g\bigl(\Omega_{AB}\Omega_{CD}
     - \Omega_{AC}\Omega_{BD}
     + \Omega_{AD}\Omega_{BC}\bigr), \\[4pt]
-\frac{1}{8}\operatorname{Tr}(\mathsf{W}_I\Omega\mathsf{W}_J\Omega)
  &= \frac{1}{4}\bigl(-\Omega_{AC}\Omega_{BD}
     + \Omega_{AD}\Omega_{BC}\bigr).
\end{aligned}
$$

Two proved exact diagnostics expose how severe static 1PI bias is:

- **Antiferromagnetic Kitaev–Zeeman dimer ($H = K S_1^z S_2^z - h(S_1^z + S_2^z)$, $K > 0$, global lower-envelope proof):** Parameterizing the four symmetry-allowed real covariance components as on-site spin/gauge polarizations $(x, y)$ ($x = \langle\mathrm{i}\gamma_1^z\gamma_1^0\rangle$, $y = \langle\mathrm{i}\gamma_2^z\gamma_2^0\rangle$ on the $(z,0)$ planes) and inter-site $F_1$/$F_2$ pairings $(u, v)$ ($u = \langle\mathrm{i}\gamma_1^z\gamma_2^z\rangle$, $v = \langle\mathrm{i}\gamma_1^0\gamma_2^0\rangle$) along any single-parameter static 1PI split $(\alpha_D, 1-\alpha_D, 0)$ with $\alpha_D \in [0, 1]$, every admissible $4\times 4$ covariance obeys $\sqrt{x^2+v^2} + \sqrt{y^2+u^2} \le 1$, proving an exact global lower envelope whose minimizers over all admissible states are strictly the three pure candidates—QSL ($F_1$), uniform polarized ($D$), and symmetry-broken Néel ($|\,\uparrow\downarrow\rangle$). Comparing the two site-exchange-symmetric branches (QSL at $-\frac{K}{4}$ vs. polarized at $+\frac{K}{4}-h$) gives $h_c^{\mathrm{2PI}} = h_c^{\mathrm{exact}} = \frac{K}{2}$, whereas static 1PI yields $E_{1\mathrm{PI}}^{\mathrm{QSL}} = -(1-\alpha_D)\frac{K}{4}$ and $E_{1\mathrm{PI}}^{\mathrm{pol}} = +\alpha_D\frac{K}{4} - h$, crossing at $h_c^{\mathrm{1PI,sym}} = \frac{K}{4}$ (**off by an exact factor of 2 regardless of $\alpha_D$!**). Allowing the Néel branch ($E_{1\mathrm{PI}}^{\text{Néel}} = -\alpha_D\frac{K}{4}$) exposes further bias: static 1PI artificially splits the exact QSL/Néel degeneracy for all $\alpha_D \neq \frac{1}{2}$ (with a continuous tie circle at $\alpha_D = \frac{1}{2}$), destroys the QSL for $\alpha_D > \frac{1}{2}$, shifts the overall lowest-branch transition to $h_c^{1\mathrm{PI}} = \max(\frac{1}{2}, \alpha_D)\frac{K}{2}$, and for every $\alpha_D < 1$ and $h > \frac{K}{2}$ drives $E_{1\mathrm{PI}}^{\mathrm{pol}} < E_0$, **violating the Rayleigh–Ritz variational bound**.
- **Channel-pure competing attractive orders ($E_{\mathrm{QSL}} < 0$ in $F_1$ vs. $E_{\mathrm{mag}} < 0$ in $D$):** Static 1PI shifts the first-order phase boundary to $E_{\mathrm{QSL}}/E_{\mathrm{mag}} = \alpha_D / (1 - \alpha_D)$, sweeping continuously from $0$ to $\infty$ as $\alpha_D \in (0, 1)$.

Quantum field theory resolves this completely by passing from a single-channel boson $\phi$ (**1PI**) to the full Euclidean Majorana Green's function $G_{pq}(\tau,\tau') = -\langle\mathcal{T}_\tau\gamma^p(\tau)\gamma^q(\tau')\rangle$ (**2PI Luttinger–Ward / Cornwall–Jackiw–Tomboulis effective action**), with Matsubara propagator $G(\mathrm{i}\omega_m) = 2(\mathrm{i}\omega_m\mathbf{1} - \mathrm{i}\mathbf{A})^{-1}$, antisymmetry $G(-\mathrm{i}\omega_m)^T = -G(\mathrm{i}\omega_m)$, equal-time jump $G(\tau,\tau^-) - G(\tau,\tau^+) = -2\mathbf{1}$, and symmetric bridge $G_{\mathrm{sym}} = \frac{1}{\beta}\sum_{\omega_m} G(\mathrm{i}\omega_m) = \mathrm{i}\Omega$:

$$
\begin{aligned}
\Gamma_{2\mathrm{PI}}[G]
  &= \frac{1}{2}\operatorname{Tr}\ln(-G)
     - \frac{1}{2}\operatorname{Tr}\bigl(G_0^{-1}G - \mathbf{1}\bigr)
     + \Phi_{\mathrm{LW}}[G], \\[4pt]
G^{-1} &= G_0^{-1} - \Sigma[G],
  \qquad
\delta\Phi_{\mathrm{LW}}[G]
  = \frac{1}{2}\operatorname{Tr}\bigl(\Sigma[G]\,\delta G\bigr).
\end{aligned}
$$

Keeping all one-vertex 2PI vacuum skeletons intact—the **double-bubble** ($D$) and the **unified oyster** ($F_1 + F_2$)—sets $\Phi_{\mathrm{LW}}^{\mathrm{HF}}[G] = \int_0^\beta\mathrm{d}\tau\sum_{r=2}^R E^{(r)}(\Omega[G(\tau)])$. Cutting one dressed $G$ line yields the exact Fierz-free 1PI self-energy $\Sigma_{\mathrm{HF}} = \frac{\mathrm{i}}{2}\mathbf{A}_{\mathrm{int}}(\Omega)$ (**Hartree tadpole** $\Sigma_D = \frac{\mathrm{i}}{2}\sum K^{(2)}_{IJ}o_J\mathsf{W}_I \to \mathbf{B}_i$ plus **Fock exchange arc** $\Sigma_F = \frac{\mathrm{i}}{4}\sum K^{(2)}_{IJ}\mathsf{W}_I\Omega\mathsf{W}_J \to \mathbf{A}_{ij}$), and the 2PI Legendre subtraction reproduces the universal Euler counterterm identically:

$$
\begin{aligned}
-\frac{1}{2\beta}\operatorname{Tr}\bigl(\Sigma_{\mathrm{HF}}\,G\bigr)
  + \frac{\Phi_{\mathrm{LW}}^{\mathrm{HF}}}{\beta}
  &= +\frac{1}{4}\operatorname{Tr}\bigl(\mathbf{A}_{\mathrm{int}}\,\Omega\bigr)
     + \sum_{r=2}^R E^{(r)}(\Omega) \\
  &= -\sum_{r=2}^R (r - 1)\,E^{(r)}(\Omega)
  = E_{\mathrm{const}}(\Omega),
\end{aligned}
$$

proving $\lim_{\beta\to\infty}\Gamma_{2\mathrm{PI}}^{\mathrm{HF}}[G]/\beta = \mathcal{E}_\lambda(\Omega)$! For three-spin ($r = 3$, six-Majorana) chiral or ring interactions, the complete $5!! = 15$-pairing Wick skeleton $E^{(3)}(\Omega)$ yields tangent generator $\mathbf{A}^{(3)}(\Omega) = 4\nabla_\Omega E^{(3)}(\Omega)$ and exact factor-of-two Euler counterterm $E_{\mathrm{const}}^{(3)}(\Omega) = -2\,E^{(3)}(\Omega)$. Beyond static sc-MFT, adding two-vertex 2PI sunset/basketball skeletons $\Phi_{\mathrm{LW}}^{(2)}[G]$ systematically introduces dynamical self-energies $\Sigma(\mathrm{i}\omega_m)$ (lifetimes, vison continuum) and connected cumulants $\kappa_4 \neq 0$ while guaranteeing **Baym–Kadanoff conservation laws** (noting carefully after van Hees & Knoll 2002 that finite 2PI truncations do not in general preserve all non-perturbative Ward identities or guarantee exact singlet recovery on a finite dimer).

## 6. References {#references}

- Araki, H. (1970), *On quasifree states of $\mathrm{CAR}$ and Bogoliubov automorphisms*, Publ. RIMS, Kyoto Univ. **6**, 385–442.
- Bach, V., Lieb, E. H., and Solovej, J. P. (1994), *Generalized Hartree–Fock theory and the Hubbard model*, J. Stat. Phys. **76**, 3–90, [arXiv:cond-mat/9312044](https://arxiv.org/abs/cond-mat/9312044).
- van Hees, H., and Knoll, J. (2002), *Renormalization in self-consistent approximation schemes at finite temperature*, Phys. Rev. D **65**, 025010, [arXiv:hep-ph/0107200](https://arxiv.org/abs/hep-ph/0107200).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Saheli, S. G., Lin, J., Hu, H., and Krüger, F. (2024), *Majorana-fermion mean field theories of Kitaev quantum spin liquids*, Phys. Rev. B **109**, 014407, [arXiv:2310.10230](https://arxiv.org/abs/2310.10230).
