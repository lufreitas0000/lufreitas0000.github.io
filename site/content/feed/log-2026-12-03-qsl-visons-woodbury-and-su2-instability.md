---
id: "log-2026-12-03-qsl-visons-woodbury-and-su2-instability"
title: "Infinite-Volume Vison $T$-Matrices and a Hidden Local $\mathrm{SU}(2)$ Symmetry"
subtitle: "How an exact thermodynamic $T$-matrix ruled out a flux-crystal collapse—while unprojected exact diagonalization uncovered a zero-energy local $\mathrm{SU}(2)$ degeneracy missed by projected perturbation theory"
date: "2026-12-03"
revised_at: "2026-12-08"
event_date: "2026-12-03"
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
  - "vison-energetics"
  - "exact-diagonalization"
keywords:
  - "Woodbury T-matrix"
  - "vison-pair gap"
  - "local SU(2) symmetry"
  - "degenerate Schrieffer-Wolff"
  - "Bogoliubov Fermi surface"
figures:
  - src: "../../assets/img/daily-log/2026-12-03-qsl-visons-woodbury-and-su2-instability.svg"
    alt: "Two-panel parchment diagram showing the L=infinity Woodbury T-matrix anchoring Kitaev's 12-digit vison gap and proving AF Bogoliubov-FS vison positivity, paired with the exact local SU(2) tensor-product factorization and 32,768D ED crossover between tau^z-FM and chiral F."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Top: exact $L = \infty$ Woodbury $T$-matrix anchors the honeycomb Kitaev vison gap ($0.263371\,K$), removes $0.010\,K$ finite-torus aliasing, and shows `AF` Bogoliubov-FS vison gaps stay strictly positive ($\ge 0.0438\,K$). Bottom: exact local $\mathrm{SU}(2)$ factorization ($[H_0, \hat{\tau}_j^a] = 0$, $E_v \equiv 0$) exposes a pure-$\delta w'$ $\hat{\tau}^z$-FM instability and its stabilization by nearest-neighbor $\delta w$."
summary: "Auditing real-space vison stability and perturbative F-vs-AF energy competition in the spin-3/2 quadrupolar bilayer with an infinite-volume Woodbury T-matrix and unprojected 1024D/32,768D exact diagonalization overturned two naive expectations: AF Bogoliubov-FS vison gaps saturate strictly positive, while an exact $E_v = 0$ local $\\mathrm{SU}(2)$ symmetry turns pure NNN hopping into a $\\hat{\\tau}^z$-Ising ferromagnet unless stabilized by nearest-neighbor hopping."
---

Once you move from momentum-space Bloch bands to real-space $\mathbb{Z}_2$ visons on a finite honeycomb torus, two hard physics questions demand non-perturbative checks. First, in the staggered antiferromagnetic (`AF`) sector of the $j_{\mathrm{eff}} = 3/2$ quadrupolar spin-liquid bilayer (de Farias, de Carvalho, Miranda, and Pereira, *Phys. Rev. B* **102**, 075110, 2020), inflating the Dirac cones into a gapless Bogoliubov Fermi surface softens the vison-pair gap sharply—does that softening drive a spontaneous flux-crystal collapse in the thermodynamic limit? Second, when a conduction perturbation $\delta H_c$ breaks $[\hat{H}, \hat{v}_j] = 0$, does projecting onto static $\hat{v}_j = \pm 1$ sectors really capture the true low-energy phase diagram?

Both initial computational checks ran straight into trouble. On finite $L = 24\text{--}30$ tori, discrete $\mathbf{k}$-mesh aliasing around the `AF` Bogoliubov Fermi surface reached $0.010\,K$, obscuring whether the gap closes as $L \to \infty$. Worse still, when we tried to evaluate second-order Schrieffer–Wolff corrections for virtual $\hat{v}_j$-flips assuming an energy denominator $1/(2E_v)$, our imaginary-time integrals diverged and our unprojected 1024-dimensional exact-diagonalization test flagged an **exact zero-energy degeneracy** between $\hat{v}_j = +1$ and $\hat{v}_j = -1$!

To eliminate finite-size aliasing first, we implemented an infinite-volume ($L = \infty$) Brillouin-zone Woodbury $T$-matrix solver computing $\Delta E_{\mathrm{vis}} = -\frac{1}{\pi}\int_0^\infty d\omega\,\ln\det[\mathbb{1} - V G_0(\mathrm{i}\omega)]$ strictly on the two-site defect bond. Tested on finite tori, it matches full real-space $6N$ BdG diagonalization to $6.9 \times 10^{-14}\,K$; in the thermodynamic limit, it pins down Kitaev's 12-digit exact adjacent vison-pair gap ($0.263370749426\,K$) and sweeps the `AF` Bogoliubov Fermi surface cleanly through $\lambda/K = 1.50$. The verdict is clear: `AF` vison gaps soften strongly yet **saturate strictly positive** ($\min \ge 0.0438\,K$), ruling out a nearest-neighbor flux-crystal collapse within the controlled perturbative window.

To resolve the diverging Schrieffer–Wolff denominator, our exact 1024D and 32,768D Lanczos matrix checks revealed an exact operator symmetry missed by fixed-$\hat{v}_j$ projection. At $\delta H_c = 0$, the local Pauli triad $\hat{\tau}_j^x = -\mathrm{i}\zeta_j^1\theta_j^z$, $\hat{\tau}_j^y = -\mathrm{i}\zeta_j^2\theta_j^z$, and $\hat{\tau}_j^z = -\mathrm{i}\zeta_j^1\zeta_j^2$ defines an **exact gauge-invariant local $\mathrm{SU}(2)$ symmetry**:

$$\begin{aligned}
[H_0, \hat{\tau}_j^a] = 0, \qquad [\hat{\tau}_j^z, D_l] = 0
\quad\Longrightarrow\quad
E_v \equiv 0 \text{ identically}.
\end{aligned}$$

Every local $\hat{v}_j$-flip costs strictly zero unperturbed energy, factorizing the full $2^{5N}$-dimensional Hilbert space identically into $\mathcal{H}_{6N}(\theta^x, \theta^y, \tilde{\theta}^z) \otimes \mathcal{H}_{2^{2N}}(\hat{\boldsymbol{\tau}})$. Integrating out gapped $6N$ quasiparticles via degenerate Schrieffer–Wolff theory matches 1024D exact diagonalization to $\le 6.55 \times 10^{-17}\,K$—and exposes a stark surprise: for pure next-nearest-neighbor $\delta w'$ below $\lambda_c^{\mathrm{Ising}} \approx 1.60\,K$, the true ground state is **not** chiral `F` or `AF`, but an unhybridized out-of-plane $\hat{\tau}^z$-ferromagnet! Turning on a modest nearest-neighbor electronic hopping $\delta w > \delta w_c(\lambda)$ restores the chiral `F` phase cleanly, verified directly in 32,768D exact diagonalization as $\langle \hat{\tau}_i^z\hat{\tau}_j^z \rangle_{\mathrm{NNN}}$ drops from $0.932$ to $0.465$ while `F`-XY coherence $-\langle \hat{\tau}_i^x\hat{\tau}_j^x \rangle$ jumps to $0.808$.

**Cross-domain connection:** Projected variational ansatzes can silently hide exact local degeneracies; pairing infinite-volume $T$-matrices with small-cluster unprojected exact diagonalization catches both finite-size aliasing and broken-symmetry hazards before building full phase diagrams.

**Related concept notes:** [Vison Aharonov–Bohm Scattering and Hopping Interference](vison-aharonov-bohm-scattering-and-hopping.html) · [Jackiw–Rebbi Defect Modes and Woodbury $T$-Matrix](jackiw-rebbi-and-woodbury-defect-modes.html).
