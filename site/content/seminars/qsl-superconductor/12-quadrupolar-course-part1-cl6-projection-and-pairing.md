---
id: "quadrupolar-course-part1-cl6-projection-and-pairing"
topic_code: "KSL-SC-301"
track_id: "qsl-superconductor"
title: "Quadrupolar Bilayers (Part 1): Multipolar Algebra, Isometric Projection, and Odd-Frequency Pairing"
subtitle: "Why octupolar Kondo stitching turns Kitaev projection into an exact isometry, annihilates on-site composite order by bipartite parity, and generates exact odd-frequency triplet superconductivity without magnetic dipoles"
order: 120
visible: true
module_mode: "sequence"
sequence_group: "quadrupolar-spin32-bilayers"
sequence_title: "Quadrupolar Spin-3/2 Kitaev–Superconductor Bilayers"
sequence_index: 1
sequence_total: 2
evidence_status: "expository-synthesis"
revised_at: "2026-12-08"
prerequisites: "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
conventions: "Natural units $\\hbar = k_B = 1$. Quartet site $\\mathrm{Cl}(6)$ Majoranas $(\\eta_j^x,\\eta_j^y,\\eta_j^z;\\theta_j^x,\\theta_j^y,\\theta_j^z)$ with $D_j = +\\mathrm{i}\\eta_j^x\\eta_j^y\\eta_j^z\\theta_j^x\\theta_j^y\\theta_j^z = +1$; electronic $\\mathrm{SO}(4)$ Majoranas $(\\zeta_j^1,\\zeta_j^2,\\zeta_j^3,\\zeta_j^4)$; bond fluxes $\\hat{u}_{\\langle jl\\rangle_\\gamma} = -\\mathrm{i}\\eta_j^\\gamma\\eta_l^\\gamma$; local Kondo stitch $\\hat{v}_j(\\varphi_j) = -\\mathrm{i}(\\cos\\varphi_j\\,\\zeta_j^1 + \\sin\\varphi_j\\,\\zeta_j^2)\\theta_j^z$; BdG Fig. 7 units $\\Delta_{\\mathrm{Fig.\\,7}} = \\frac{1}{2}\\mathrm{eig}(\\mathcal{H}_{\\mathrm{Eq.34}})$."
tags:
  - "quadrupolar-spin-liquid"
  - "octupolar-kondo"
  - "majorana-projection"
  - "odd-frequency-superconductivity"
  - "seminar-course"
keywords:
  - "Cl(6) multipolar dictionary"
  - "Exact Isometric Projection Theorem"
  - "Physical Electron-Parity Restoration"
  - "bipartite Majorana selection rule"
  - "Matsubara Schur complement"
related_modules:
  - "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
  - "quadrupolar-course-part2-local-su2-woodbury-and-higgs"
source_links:
  - label: "de Farias, de Carvalho, Miranda & Pereira, Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Pedrocchi, Chesi & Loss, Phys. Rev. B 84, 165414 (2011)"
    url: "https://arxiv.org/abs/1105.4573"
figures:
  - src: "../../assets/img/seminars/quad-course-p1-projection-and-bipartite.svg"
    alt: "Two-panel Warm Vellum diagram illustrating the Exact Isometric Projection Theorem, electron-parity splitting, and the bipartite six-Majorana selection rule generating odd-frequency spin-triplet pairing."
    caption: "Left: local anticommutation $\\{D_k, \\hat{v}_k\\} = 0$ turns Kitaev projection from $50\\%$ annihilation ($J_K = 0$) into an exact scaled isometry ($J_K \\neq 0$), while total electron parity $(-1)^{N_e^{\\mathrm{tot}}}$ still splits the physical subspace $16/16$. Right: the bipartite itinerant coupling graph forces equal-time on-site $\\langle\\mathrm{i}\\zeta_j^2\\theta_j^y\\rangle \\equiv 0$ and locks intra-sublattice vs. inter-sublattice Matsubara parity."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 1 builds on the integrable spin-3/2 quartet bilayer to prove the exact multipolar Majorana dictionary, the Exact Isometric Projection Theorem and finite-torus Physical Electron-Parity Restoration, the bipartite selection rule annihilating on-site composite order, and exact Matsubara Schur-complement odd-frequency triplet pairing at zero local magnetic dipole."
---

Why does coupling an integrable $j_{\mathrm{eff}} = 3/2$ quadrupolar Kitaev spin liquid to a noncentrosymmetric superconductor generate time-reversal-broken odd-frequency triplet pairing without magnetic dipoles, and why does Gutzwiller projection behave completely differently here than in the bare spin-$1/2$ Kitaev honeycomb model? This first part of the sequence establishes every exact algebraic and Green-function theorem of the parent integrable bilayer introduced by de Farias, de Carvalho, Miranda, and Pereira (*Phys. Rev. B* **102**, 075110, 2020).

<div class="seminar-callout">
  <strong>Continuum context (Part 1 of the sequence):</strong> Assumes familiarity with the bare $\mathrm{Cl}(6)$ quartet construction from <em>QSL–SC Guided Mini-Course Part 4</em>. Companion discovery narrative in Feed: <a href="../../notes/feed/log-2026-12-02-qsl-quadrupolar-integrability.html">Exact Projection Isometry</a> and <a href="../../notes/feed/log-2026-12-03-qsl-odd-freq-bipartite-selection.html">Bipartite Odd-Frequency Pairing</a>.
</div>

## 1. Exact $\mathrm{Cl}(6)$ multipolar dictionary and physical subspace {#cl6-dictionary}

On each lattice site $j$, the $j_{\mathrm{eff}} = 3/2$ local quartet forms the fundamental four-dimensional representation of $\mathfrak{so}(6) \cong \mathfrak{su}(4)$ carved out of the eight-dimensional spinor module of six Majorana operators $(\eta_j^x, \eta_j^y, \eta_j^z; \theta_j^x, \theta_j^y, \theta_j^z)$ by the local gauge parity constraint:

$$
D_j \equiv +\mathrm{i}\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1, \qquad \mathcal{P} = \prod_{j=1}^{2N} \frac{\mathbf{1} + D_j}{2}.
$$

**[Exact on $\mathcal{H}_{\mathrm{ext}}$ &amp; Projected $D=+1$]** Expressing the six quartet pseudospins $(\mathbf{s}_j, \boldsymbol{\tau}_j)$ in quadratic Majorana pairs reveals a single universal operator identity across every bilinear product:

$$
-4 s_j^\alpha \tau_j^\beta = +\mathrm{i} D_j \eta_j^\alpha \theta_j^\beta \qquad (\alpha, \beta \in \{x, y, z\}).
$$

Because $D_j = +1$ acts identically on every physical state, all six spin-liquid Hamiltonian bilinears—the five electric quadrupoles $O_j^{3z^2-r^2}, O_j^{x^2-y^2}, O_j^{xy}, O_j^{yz}, O_j^{zx}$ and the $\mathcal{T}$-odd octupolar Kondo moment $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$—map verbatim onto quadratic spin-liquid terms free of mixed $\eta\theta$ strings. By contrast, dipole operators $\mathbf{J}_j$ and $\Gamma_4/\Gamma_5$ octupoles involve mixed $\eta\theta$ bilinears; inside any sector with fixed $\theta^z$ and bond variables $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$, every single-site dipole expectation value vanishes identically ($\langle \mathbf{J}_j \rangle \equiv 0$).

## 2. Exact Isometric Projection Theorem and Physical Electron Parity {#isometry-and-parity}

In the bare Kitaev model ($J_K = 0$), fixing all bond variables $\hat{u}_{\langle jl\rangle_\gamma} = \pm 1$ leaves $[D_j, Q_u] = 0$, so the global parity product $\prod_j D_j$ commutes with $Q_u$ and annihilates **half** of all free-Majorana eigenstates ($64/128$ states on a two-site cluster) whenever the BdG fermion parity disagrees with $\prod_{jl} \hat{u}_{jl}$.

**[Theorem: Exact Isometric Projection]** Coupling the conduction layer via the octupolar Kondo interaction $H_K = J_K \sum_j \zeta_j^1\zeta_j^2\theta_j^x\theta_j^z = \mathrm{i}J_K \sum_j \hat{v}_j(0)\,\zeta_j^2\theta_j^x$ fixes both bond fluxes $\{\hat{u}\}$ and *single-site* interlayer stitches $\hat{v}_j(\varphi_j) = -\mathrm{i}(\cos\varphi_j\,\zeta_j^1 + \sin\varphi_j\,\zeta_j^2)\theta_j^z = \pm 1$. Because every site gauge generator $D_k$ contains one $\theta_k^z$ operator while missing $\zeta_k^{1,2}$, it **anticommutes locally** with the stitch on that same site:

$$
\{D_k, \hat{v}_k(\varphi_k)\} = 0 \quad \forall k \quad \Longrightarrow \quad Q_{u,v} D_S Q_{u,v} = 0 \;\;\; (\emptyset \neq S \subseteq \{1,\dots,2N\}).
$$

Expanding $\mathcal{P} = 2^{-2N}\sum_S D_S$ kills every non-empty term cleanly, yielding the Exact Isometric Projection Theorem:

$$
Q_{u,v} \mathcal{P} Q_{u,v} = 2^{-2N} Q_{u,v} \qquad (J_K \neq 0).
$$

Every Bogoliubov eigenstate inside a fixed $(\{u\},\{v\})$ sector survives projection with equal norm $2^{-N}$ (verified on all $32/32$ eigenstates of a 1024-dimensional two-site Clifford oracle). Furthermore, on a finite periodic torus:

1. **Physical Electron-Parity Restoration:** Inserting a vison pair flips $\mathrm{sgn}(\mathrm{Pf}(A_{\eta,\theta}))$ just as in bare Kitaev, yet in the coupled $6N$ bilayer both $D_{\mathrm{global}}$ and the total conduction-electron parity $\Pi_{12} = (-1)^{N_e^{\mathrm{tot}}}$ flip $\hat{v}_j$, forcing $[D_{\mathrm{global}}\Pi_{12}, Q_{u,v}] = 0$ and locking physical electron parity automatically to $\mathrm{sgn}(\mathrm{Pf}(A_{6N}))$ with zero projection annihilation in an open superconductor.
2. **Closed Mesoscopic Islands:** Because $[Q_{u,v}, \Pi_{12}] \neq 0$, total electron parity splits every projected sector cleanly $16/16$ in two, governing closed finite-size charging plateaus and fermion-parity crossings between separated defects.

## 3. Bipartite Majorana selection rule and vanishing on-site Eq. (38) {#bipartite-selection}

In the bare integrable bilayer ($\delta H_c = 0$), the electronic $\zeta^{3,4}$ modes decouple cleanly while the six itinerant Majoranas per honeycomb unit cell, $(\theta_A^x, \theta_A^y, \theta_B^x, \theta_B^y, \zeta_A^2, \zeta_B^2)$, form a **strictly bipartite coupling graph**:

- **Color 1:** $\{\theta_A^x, \theta_B^y, \zeta_B^2\}$
- **Color 2:** $\{\theta_A^y, \theta_B^x, \zeta_A^2\}$

Every nonzero nearest-neighbor Kitaev matrix element, quadrupolar mixing $\lambda$, and Kondo link $J_K$ joins **Color 1** exclusively to **Color 2**. Consequently, on any given site $j$, the electronic stitch partner $\zeta_j^2$ and spin-liquid operator $\theta_j^y$ occupy the **same bipartite color** (graph distance two).

**[Theorem: Vanishing On-Site Composite Order]** By bipartite chiral symmetry, every equal-time expectation value linking same-color operators vanishes identically at every temperature and lattice size:

$$
\langle O_j^{x^2-y^2} \Psi_j^\dagger \sigma^y \Psi_j \rangle \propto \langle \hat{v}_j \rangle \langle \mathrm{i}\zeta_j^2 \theta_j^y \rangle \equiv 0.
$$

Instead of living on a single site, static time-reversal symmetry breaking manifests across **nearest-neighbor $A\text{–}B$ bonds** connecting opposite bipartite colors—simultaneously producing finite inter-sublattice composite spin–electron order and even-frequency inter-sublattice superconducting correlations.

## 4. Matsubara Schur complement and odd-frequency spin-triplet pairing {#matsubara-schur}

**[Theorem: Exact Odd-Frequency Triplet Generation]** Integrating out the four-component spin-liquid block $(\theta_A^x, \theta_A^y, \theta_B^x, \theta_B^y)$ inside each uniform ($\mathrm{F}$, $\hat{v}_A = \hat{v}_B = +1$) or staggered ($\mathrm{AF}$, $\hat{v}_A = -\hat{v}_B = +1$) sector gives the closed-form conduction-electron self-energy via exact $2 \times 2$ Matsubara Schur complement:

$$
\Sigma_{\mathrm{F}/\mathrm{AF}}(\mathbf{k}, \mathrm{i}\omega_n) = J_K^2\, \mathcal{V}_{\mathrm{F}/\mathrm{AF}}^\dagger \left[ \mathrm{i}\omega_n \mathbb{1}_4 - \mathcal{H}_{\mathrm{QSL}}(\mathbf{k}) \right]^{-1} \mathcal{V}_{\mathrm{F}/\mathrm{AF}},
$$

matching the full $6 \times 6$ Green-function resolvent to $8.88 \times 10^{-16}$. Because $\mathcal{H}_{\mathrm{QSL}}(\mathbf{k})$ couples only opposite bipartite colors:

1. **Diagonal intra-sublattice paths ($A \to A$, $B \to B$)** traverse an *even* number of spin-liquid hops, leaving strictly **odd** powers of $\mathrm{i}\omega_n$ and generating **odd-frequency spin-triplet pairing** $F_{\mathrm{intra}}(-\omega_n) = -F_{\mathrm{intra}}(\omega_n)$ that vanishes at $\omega_n = 0$ without any local magnetic dipole moment.
2. **Off-diagonal inter-sublattice paths ($A \leftrightarrow B$)** traverse an *odd* number of hops, generating **even-frequency** pairing whose matrix symmetry distinguishes uniform $\mathrm{F}$ ($+\mathrm{i}\tau_y$) from staggered $\mathrm{AF}$ ($+\tau_z$) hybridization.

*Next in the sequence (Part 2):* How local zero-energy $\mathrm{SU}(2)$ degeneracy competes with perturbative chiral gaps, how infinite-volume Woodbury $T$-matrices certify vison stability, and how static Kondo stitches confine isolated fluxes into $(1,1)$ gauge-Higgs composites.
