---
id: "log-2026-12-02-qsl-quadrupolar-integrability"
title: "When Fixing a Gauge Turns a 50% Projection Into an Exact Isometry"
subtitle: "Why octupolar Kondo stitching in a spin-$3/2$ Kitaev liquid preserves every Bogoliubov eigenstate—yet still enforces electron parity and bipartite selection rules"
date: "2026-12-02"
revised_at: "2026-12-08"
event_date: "2026-12-02"
publish_after: "2026-12-08"
embargo_days: 0
embargo_status: "published"
order: 100
visible: true
kind: "daily-log"
domain: "qsl"
thread_id: "quadrupolar-qsl-sc-bilayer"
lang: "en"
evidence_status: "expository-synthesis"
tags:
  - "daily-log"
  - "qsl"
  - "kitaev-spin-liquid"
  - "odd-frequency-superconductivity"
  - "majorana-projection"
keywords:
  - "quadrupolar spin liquid"
  - "octupolar Kondo coupling"
  - "Gutzwiller projection isometry"
  - "bipartite Majorana selection rule"
  - "odd-frequency pairing"
figures:
  - src: "../../assets/img/daily-log/2026-12-02-qsl-quadrupolar-integrability.svg"
    alt: "Two-panel parchment diagram illustrating the exact Gutzwiller projection isometry and bipartite Majorana selection rule in the integrable spin-3/2 quadrupolar spin-liquid bilayer verified on a 20-Majorana two-site Clifford oracle."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Top: local anticommutation $\{D_k, \hat{v}_k\} = 0$ converts Kitaev's 50%-annihilating projection ($64/128$ states at $J_K = 0$) into an exact scaled isometry ($32/32$ surviving states, split $16/16$ by total electron parity $(-1)^{N_e^{\mathrm{tot}}}$). Bottom: strictly bipartite Majorana coupling graph forcing equal-time on-site $\langle \mathrm{i}\zeta_j^2\theta_j^y\rangle \equiv 0$ while supporting inter-sublattice composite order and pairing."
summary: "Checking the exactly solvable spin-3/2 quadrupolar spin liquid coupled to a superconductor (de Farias et al., PRB 102, 075110, 2020) against a 1024-dimensional exact Clifford oracle refuted our initial spin-1/2 extrapolation: local single-site Kondo variables turn Kitaev's 50%-annihilating projection into an exact scaled isometry, while bipartite Majorana chiral symmetry annihilates the naive on-site composite order parameter."
---

Anyone who has diagonalized Kitaev's honeycomb model on a finite torus knows the classic Pedrocchi–Chesi–Loss trap: writing a spin-$1/2$ in terms of four Majorana fermions doubles the local Hilbert space, so after you fix all bond variables $\hat{u}_{\langle jl\rangle_\gamma} = \pm 1$, the global physical-subspace projector $\mathcal{P} = \prod_j (1 + D_j)/2$ still **annihilates exactly half** of the free-Majorana eigenstates. Miss the Bogoliubov–de Gennes (BdG) vacuum fermion parity by one state, and your projected wavefunction collapses to zero in the physical spin Hilbert space.

So what happens when we step up from $S=1/2$ to a $j_{\mathrm{eff}}=3/2$ quadrupolar spin liquid represented by six Majoranas $(\eta_j^\alpha, \theta_j^\alpha)$ with constraint $D_j = +\mathrm{i}\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1$, and couple it via an octupolar Kondo interaction $J_K$ to a noncentrosymmetric superconductor (de Farias, de Carvalho, Miranda, and Pereira, *Phys. Rev. B* **102**, 075110, 2020)? Because the Kondo interaction commutes with both the spin-liquid bond operators $\hat{u}_{\langle jl\rangle_\gamma}$ and single-site interlayer $\mathbb{Z}_2$ stitches $\hat{v}_j(\varphi_j) = -\mathrm{i}(\cos\varphi_j\,\zeta_j^1 + \sin\varphi_j\,\zeta_j^2)\theta_j^z$, our initial heuristic expectation went two conflicting ways: either exact integrability removes projection subtleties everywhere, or the global parity product $\prod_j D_j$ still kills half of each sector just like in the bare spin-$1/2$ layer.

Testing the full 20-Majorana ($2^{10} = 1024$-dimensional) two-site Clifford Fock space refuted both guesses and handed back a one-line **exact algebraic theorem**. Because the local gauge generator $D_k$ anticommutes with the single-site stitch $\hat{v}_k$ on **every individual site** ($\{D_k, \hat{v}_k\} = 0$), *every* non-empty subset product $D_S = \prod_{k \in S} D_k$ flips at least one $\hat{v}_k$ eigenvalue into an orthogonal sector. Inside any fixed $(\{u\}, \{v\})$ subspace with projector $Q_{u,v}$, every cross term $Q_{u,v} D_S Q_{u,v}$ vanishes identically for $S \neq \emptyset$, leaving an **exact scaled isometry**:

$$Q_{u,v}\mathcal{P}Q_{u,v} = 2^{-2N} Q_{u,v} \qquad (J_K \neq 0).$$

Zero Bogoliubov eigenstates are annihilated (all $32/32$ survive on the two-site cluster, compared to $64/128$ at $J_K = 0$). Even better, on a finite torus inserting a nearest-neighbor vison pair flips the bare spin-Majorana Pfaffian sign, yet in the coupled $6N$ bilayer the locked conduction-electron parity $\Pi_{12}$ automatically absorbs that sign flip—restoring physical projection with zero energy penalty in a grand-canonical open superconductor (`< 10^{-14}` matrix discrepancy). Projection still leaves an essential physical constraint, however: the total conduction-electron parity $(-1)^{N_e^{\mathrm{tot}}}$ fails to commute with $Q_{u,v}$ and splits the projected physical subspace cleanly in half ($16/16$), governing closed mesoscopic islands and parity crossings between defects.

The same exact Clifford oracle caught a second surprise in the spontaneous time-reversal-breaking order parameter itself. Every local magnetic dipole moment vanishes identically ($\langle\mathbf{J}_j\rangle = \langle\Psi_j^\dagger\boldsymbol{\sigma}\Psi_j\rangle = 0$), so time-reversal breaking must live in composite or nonlocal correlations. One might expect the on-site quadrupole-spin product $\langle O_j^{x^2-y^2}\Psi_j^\dagger\sigma^y\Psi_j\rangle \propto \langle\hat{v}_j\rangle\langle \mathrm{i}\zeta_j^2\theta_j^y\rangle$ to be finite, since spin-liquid coupling mixes $\theta_j^y$ with $\theta_j^x$ and Kondo coupling links $\theta_j^x$ to $\zeta_j^2$. Yet in the integrable bilayer, the Majorana coupling graph is **strictly bipartite** between $\{\theta_A^x, \theta_B^y, \zeta_B^2\}$ and $\{\theta_A^y, \theta_B^x, \zeta_A^2\}$. Because $\zeta_j^2$ and $\theta_j^y$ occupy the same bipartite color (graph distance two), their equal-time expectation value vanishes identically ($\equiv 0$) at every lattice size. The true nonzero order lives across the nearest-neighbor bond—connecting opposite colors into both a finite inter-sublattice composite correlation and the even-frequency inter-sublattice pairing paired with intra-sublattice odd-frequency triplet superconductivity.

**Cross-domain connection:** Building an exact finite-dimensional matrix oracle before launching large-lattice sweeps turned vague gauge-projection folklore into a sharp algebraic invariant and prevented us from chasing a symmetry-forbidden on-site order parameter.

**Related concept notes:** [Spin-3/2 $\mathrm{Cl}(5,0)$ Quadrupoles and the Integrability Box](spin-three-halves-clifford-and-dynkin.html) · [Low-Energy Projection and Operator Realizability](low-energy-projection-and-operator-realizability.html).
