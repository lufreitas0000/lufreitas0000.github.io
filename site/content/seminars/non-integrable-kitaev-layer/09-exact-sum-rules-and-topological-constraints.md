---
id: "exact-sum-rules-and-topological-constraints"
sequence_total: 5
sequence_index: 5
sequence_title: "Phases, Visons & Exact Bounds"
sequence_group: "kitaev-phase-dynamics-and-visons"
topic_code: "KMF-109"
track_id: "non-integrable-kitaev-layer"
title: "Exact Sum Rules & Topological Bounds"
subtitle: "A four-layer non-perturbative audit architecture for non-integrable Kitaev magnets: Parseval–Frobenius spectral sum rules, $8\\times 8$ CAR positivity LMIs and SDP bounds, Hellmann–Feynman and Klein duality invariants, and global torus parity and braiding constraints"
order: 90
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Pauli-unit $J\\text{–}K\\text{–}\\Gamma\\text{–}\\Gamma'\\text{–}\\mathbf{h}$ honeycomb Hamiltonian ($K_{\\mathrm{Pauli}} = -1 \\leftrightarrow K_{\\mathrm{spin}} = -4$) with real skew Majorana correlation matrix $\\Omega_{pq} = i\\langle\\gamma^p\\gamma^q - \\delta_{pq}\\mathbf{1}\\rangle$, Bloch BdG matrix $H_{\\mathrm{Bloch}}(\\mathbf{k}) = (i/4)M(\\mathbf{k})$, on-site blocks $B_s$, and bond blocks $A_b$. Local parity $D_j = \\gamma_j^x\\gamma_j^y\\gamma_j^z\\gamma_j^0 = +1$, Gutzwiller projector $P_G = \\prod_j (1 + D_j)/2$, and global torus parity $D = \\prod_j D_j = +1$."
tags:
  - "kitaev-model"
  - "sum-rules"
  - "sdp-bounds"
  - "klein-duality"
  - "global-parity"
  - "topology"
keywords:
  - "Parseval-Frobenius spectral sum rule"
  - "Borwein W3(1) exact bridge"
  - "8x8 CAR positivity LMI"
  - "Sum-of-Squares SDP lower bound"
  - "Hellmann-Feynman variational invariance"
  - "Pedrocchi-Chesi-Loss parity gate"
  - "improper O(4) Pfaffian sign law"
related_modules:
  - "bulk-phases-projection-and-rpa"
  - "vortex-properties-ldos-and-interactions"
  - "vortex-dynamics-mobility-and-scattering"
  - "scmft-part4-solvers-and-certificates"
source_links:
  - label: "Lieb (1994), Phys. Rev. Lett. 73, 2158"
    url: "https://arxiv.org/abs/cond-mat/9410025"
  - label: "Ivanov (2001), Phys. Rev. Lett. 86, 268"
    url: "https://arxiv.org/abs/cond-mat/0005069"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Pedrocchi, Chesi & Loss (2011), Phys. Rev. B 84, 165414"
    url: "https://arxiv.org/abs/1105.4573"
  - label: "Borwein et al. (2012), Canad. J. Math. 64, 961"
    url: "https://arxiv.org/abs/1103.2995"
  - label: "Kimchi & Vishwanath (2014), Phys. Rev. B 89, 014414"
    url: "https://arxiv.org/abs/1302.2639"
  - label: "Hastings & O'Donnell (2022), STOC 2022, 776"
    url: "https://arxiv.org/abs/2110.10701"
figures:
  - src: "../../assets/img/seminars/cover-kmf-bulk-phases-and-rpa.svg"
    alt: "Minimalist warm-vellum triptych showing a perturbed Kitaev honeycomb lattice, a four-sector duality phase wheel, and a holonomy torus paired with a conserved spectral sum-rule envelope."
    caption: "Exact sum rules and topological constraints: at left, dashed indigo non-Kitaev arcs dress the red–green–blue honeycomb bonds; at center, the four-sector Klein-duality wheel with rim fixed points protects the central spin-liquid sector; at right, the dashed ochre non-contractible holonomy loop on the indigo torus and the indigo spectral-weight area below encode global parity, Gauss-law closure, and non-perturbative spectral sum rules."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/nm-m9-spectral-lmi-and-solvable-sum-rules.png"
    alt: "Three-panel warm-parchment figure showing (a) machine-precision Parseval-Frobenius and Klein duality residuals alongside delta^2 Hellmann-Feynman and epsilon^3 O_Z-twist scaling, (b) the exact two-site 8x8 CAR positivity LMI quarter-disk bounding bond singular norm vs Pauli magnetization, and (c) the exact 1D zigzag to 2D isotropic Borwein W3(1) to dimer asymptote energy bridge"
    caption: "Analytical sum rules, positivity bounds, and solvable anchors: (a) machine-precision Parseval–Frobenius ($\\le 5.6\\times 10^{-17}$) and $2\\times 2$ Klein duality ($\\le 6.7\\times 10^{-16}$) residuals alongside exact $\\delta^{2.00}$ Hellmann–Feynman and $\\varepsilon^3$ rectangular-twist convergence; (b) the exact two-site $8\\times 8$ CAR positivity LMI quarter-disk $\\|\\mathsf{U}_{ij}\\|_2^2 + (2\\|\\mathbf{m}_s\\|_2)^2 \\le 1$; (c) exact ground energy bridge from the 1D zigzag chain ($-2/\\pi$) through 2D isotropic Kitaev ($-\\tfrac{1}{2}W_3(1)$) across the Toric Code transition ($K_z = 2$) to the dimer asymptote ($-K_z/2$)."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/nm-m9-global-parity-gauss-and-holonomy-map.png"
    alt: "Two-panel warm-parchment figure showing (a) exact Pedrocchi-Chesi-Loss finite-torus parity shifts V_proj - V_scMFT across L = 4 to 8 restoring Lieb positivity on resonant L = 6, and (b) exact improper O(4) Pfaffian sign law (-1)^N_act on even and odd active-site clusters."
    caption: "Global parity and topological constraints: (a) finite-torus parity shifts $V_{\\mathrm{proj}} - V_{\\mathrm{scMFT}}$ across $L = 4\\text{–}8$ showing the $+0.40$ to $+0.57|K|$ restoration of Lieb positivity on resonant $L = 6$ ($3\\mid L$); (b) exact improper $\\mathrm{O}(4)$ Pfaffian ratio $(-1)^{N_{\\mathrm{act}}}$ flipping sign on single-vacancy odd-site lattices ($N_{\\mathrm{act}} = 31, 71$)."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Which exact analytical laws every non-integrable Kitaev calculation must obey regardless of approximation: unifying Parseval–Frobenius spectral sum rules, canonical anticommutation representability bounds, variational and Klein duality invariants, and global torus parity, Gauss-law, and braiding constraints in a four-layer non-perturbative hierarchy."
glossary_terms:
  - "gutzwiller-projection"
  - "z2-vison"
  - "majorana-clifford"
  - "kkt-kinks"
  - "gaussian-wick"
  - "klein-duality"
  - "pauli-sos-sdp-bounds"
  - "dynamical-structure-factor-sum-rules"
  - "kitaev-honeycomb-model"
---

Mean-field calculations and numerical phase diagrams of frustrated quantum magnets are notoriously vulnerable to subtle convention drift, unphysical Hilbert-space leakage, and fragile solver minima. Yet the Kitaev honeycomb family—even when perturbed away from integrability by generic $J, \Gamma, \Gamma'$, and $\mathbf{h}$ interactions—obeys a remarkably tight web of **exact non-perturbative identities, positivity inequalities, and topological constraints**. Every valid theory or numerical solver must satisfy all of them simultaneously, with zero tunable parameters.

Organizing these parameter-free identities into a **four-layer constraint hierarchy** (KMF-109-F01 and the summary table below) keeps kinematic spectral sum rules, quantum $N$-representability and semidefinite bounds, variational and duality invariants, and global torus parity, Gauss-law, and topological holonomy constraints cleanly separated across approximations:

| Audit Layer | Scope | Key Exact Invariants & Certifiers |
| --- | --- | --- |
| **Layer 1 · Kinematic & Spectral Sum Rules** | Any translation-invariant state | Parseval–Frobenius ($\le 5.6\times 10^{-17}$), Borwein $W_3(1)$ energy bridge, dynamical $f$-sum rules |
| **Layer 2 · Quantum $N$-Representability & SDP** | Local bond & many-body convex bounds | $8\times 8$ CAR LMI $\mathsf{C}_{ij}\succeq 0$, $50\%$ parity leakage identity, Pauli SOS SDP lower bounds |
| **Layer 3 · Variational & Duality Invariants** | Converged KKT stationary points | Hellmann–Feynman $\mathcal{O}(\delta^2)$, polarized stability $-\mathbb{J}\succ 0$, $2\times 2$ Klein duality |
| **Layer 4 · Global Parity & Torus Gauss Law** | Periodic finite clusters & topology | $\prod_p W_p = +1$, Pedrocchi–Chesi–Loss $\mathbf{D} = +1$, improper $\mathrm{O}(4)$ Pfaffian $(-1)^{N_{\mathrm{act}}}$, $yz$ holonomy |

## 1. Layer 1: Kinematic sum rules and the exact 1D–2D–dimer bridge {#kinematic-sum-rules}

<details class="tufte-sidenote" id="sn-kmf109-wick-sum-rules" markdown="1">
<summary>Wiki · Gaussian Wick energy &amp; structure-factor sum rules</summary>

Exact equal-time static correlations, Bloch spectral trace conservation, and dynamical $f$-sum constraints on triangle-free honeycomb lattices. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Gaussian Wick energy →</a> · <span class="glossary-wiki-planned" data-glossary-term="dynamical-structure-factor-sum-rules" data-wiki-slug="dynamical-structure-factor-sum-rules">Concept Wiki note planned</span>

</details>

### Parseval–Frobenius Bloch spectral sum rule

For *any* translation-invariant $J\text{--}K\text{--}\Gamma\text{--}\Gamma'\text{--}\mathbf{h}$ mean-field state $\Omega$ on a periodic cell with $N_{\mathrm{sub}}$ sublattices and $N_{\mathrm{bond}}$ directed bonds—whether converged or far out of equilibrium, gapped or gapless—squaring the Bloch Bogoliubov–de Gennes matrix $\mathcal{H}_{\mathrm{Bloch}}(\mathbf{k}) = \frac{\mathrm{i}}{4}\mathcal{M}(\mathbf{k})$ and summing over any uniform Brillouin-zone grid of $N_k$ momenta cancels all off-diagonal Bloch phase interference identically by Parseval's theorem:

$$
\frac{1}{N_k}\sum_{\mathbf{k}} \operatorname{Tr}\!\left[\mathcal{H}_{\mathrm{Bloch}}(\mathbf{k})^2\right]
= \frac{1}{16}\sum_{s=1}^{N_{\mathrm{sub}}} \|\mathbf{B}_s\|_F^2
+ \frac{1}{8}\sum_{b=1}^{N_{\mathrm{bond}}} \|\mathbf{A}_b\|_F^2,
$$

where $\mathbf{B}_s$ are the real skew $4\times 4$ on-site blocks and $\mathbf{A}_b$ are the real $4\times 4$ bond hopping matrices. Because this identity holds for **arbitrary** $(J, K, \Gamma, \Gamma', \mathbf{h})$ and **every** finite $N_k \ge 2$ without any thermodynamic limit, it acts as a zero-false-positive check of every Fourier phase, sublattice indexing, and normalization factor. Evaluating it directly on random non-integrable parameters gives $\max|\mathrm{LHS} - \mathrm{RHS}| = 2.78 \times 10^{-17}$ across $N_k \in \{4, 6, 8, 12\}$ (benchmark table maximum $5.55 \times 10^{-17}$, KMF-109-F02a).

### Solvable 1D $\to$ 2D $\to$ dimer energy and $f$-sum anchor

Along the anisotropic zero-flux pure-Kitaev slice ($K_x = K_y = -1$, varying bond-anisotropy magnitude $K_z / |K| \ge 0$ in Pauli units), the exact ground-state energy per site is the Brillouin-zone average of the single-particle dispersion:

$$
\begin{aligned}
\frac{E_0(K_z)}{N}
  &= -\frac{1}{2}\int_{\mathrm{BZ}}
     \left|1 + \mathrm{e}^{-\mathrm{i}k_1}
     + K_z\,\mathrm{e}^{-\mathrm{i}k_2}\right|
     \frac{\mathrm{d}^2\mathbf{k}}{(2\pi)^2}.
\end{aligned}
$$

Sweeping $K_z$ locks three independent analytical limits onto one continuous curve (KMF-109-F02c):

- **1D zigzag chain ($K_z = 0$):** Decoupled 1D chains give $E_0(0)/N = -2/\pi = -0.636620$ and exact bond Majorana expectation $\bar{u}_0 = 2/\pi$.
- **2D isotropic Kitaev spin liquid ($K_z = 1$):** Borwein's closed Gamma-function identity for the three-step random-walk constant (Borwein et al. 2012) fixes $E_0(1)/N = -\frac{1}{2}W_3(1) = -0.787299$ and $\bar{u}_0 = W_3(1)/3 = 0.524866$ identically.
- **Toric Code transition ($K_z = 2$) and isolated dimer asymptote ($K_z \gg 2$):** At $K_z = 2$ the Dirac cones merge at $\mathbf{M}$ and open a gapped $\mathbb{Z}_2$ Toric Code phase, approaching the exact isolated $z$-dimer energy $-K_z/2$ asymptotically. In the dynamical sector, integrating the spin–spin structure factor $\mathcal{S}^{aa}(\mathbf{q}, \omega)$ against $\omega^0$ and $\omega^1$ ties every numerical spectrum directly to exact equal-time spin correlators and double-commutator $f$-sum rules.

Explicitly, Borwein's exact isotropic constant reads

$$
\begin{aligned}
W_3(1)
  &= \frac{3\cdot 2^{1/3}}{16\pi^4}\,\Gamma\!\left(\frac{1}{3}\right)^6
     + \frac{32\pi^2}{2^{1/3}\,\Gamma\!\left(\frac{1}{3}\right)^6} \\
  &= 1.574597237551894\dots
\end{aligned}
$$

## 2. Layer 2: Quantum $N$-representability, CAR LMI, and SOS SDP bounds {#representability-and-sdp}

<details class="tufte-sidenote" id="sn-kmf109-sdp-bounds" markdown="1">
<summary>Wiki · Pauli SOS SDP lower bounds</summary>

Dual-certified convex semidefinite relaxations over local Pauli-word moment matrices that produce wavefunction-free lower bounds $E_{\mathrm{SDP}} \le E_{\mathrm{ED}}$. <span class="glossary-wiki-planned" data-glossary-term="pauli-sos-sdp-bounds" data-wiki-slug="pauli-sos-sdp-bounds">Concept Wiki note planned</span>

</details>

Not every real skew matrix $\Omega$ represents a valid quantum state. With $\Omega_{pq} = \mathrm{i}\langle \gamma^p\gamma^q - \delta_{pq}\mathbf{1}\rangle$, canonical anticommutation relations (CAR) $\{\gamma^p, \gamma^q\} = 2\delta^{pq}\mathbf{1}$ enforce positivity of the hermitian correlation matrix $\mathsf{C}_{pq} = \langle \gamma^p\gamma^q\rangle = (\mathbf{1} - \mathrm{i}\Omega)_{pq} \succeq 0$ (equivalently $\mathbf{1} + \mathrm{i}\Omega = \mathsf{C}^T \succeq 0$ and $\|\Omega\|_2 \le 1$, with purity $\Omega^2 = -\mathbf{1}$).

Restricting $\mathsf{C} = \mathbf{1} - \mathrm{i}\Omega \succeq 0$ to any single nearest-neighbor bond $(i, j)$ gives an exact $8\times 8$ **Linear Matrix Inequality (LMI)** whose Schur complement produces a universal geometric bound linking physical spin magnetization $\mathbf{m}_s = \langle\hat{\mathbf{L}}_s\rangle$ ($\|\mathbf{m}_s\|_2 \le \frac{1}{2}$) and inter-site Majorana bond hybridization $\mathsf{U}_{ij}$ (KMF-109-F02b):

$$
\mathsf{C}_{ij} =
\begin{pmatrix}
\mathbf{1}_4 - \mathrm{i}\mathsf{V}_i & -\mathrm{i}\mathsf{U}_{ij} \\
+\mathrm{i}\mathsf{U}_{ij}^T & \mathbf{1}_4 - \mathrm{i}\mathsf{V}_j
\end{pmatrix} \succeq 0
\quad\Longrightarrow\quad
\|\mathsf{U}_{ij}\|_2^2 + \bigl(2\|\mathbf{m}_s\|_2\bigr)^2 \;\le\; 1
$$

(for uniform gauge-neutral $\mathbf{g}_s = \mathbf{0}$ states). Every valid quantum state lives inside this unit quarter-disk:

- **Factorized classical magnets** saturate the horizontal boundary $(2\|\mathbf{m}_s\|_2, \|\mathsf{U}_{ij}\|_2) = (1, 0)$ with zero unphysical leakage ($\ell_j = 0\%$).
- **Isolated dimers** saturate the vertical boundary $(0, 1)$ with maximal local parity leakage $\ell_j = 50\%$.
- **Entangled spin liquids** sit strictly inside the vertical axis—$0.6366$ for the 1D zigzag chain and $0.5249$ for the 2D isotropic Kitaev QSL—because **monogamy of Majorana entanglement** forces a single site to split its correlation budget across two or three bonds simultaneously.

Pairing this local representability bound with the exact local parity leakage identity $\ell_j = \frac{1}{2} - 2\|\mathbf{m}_j\|_2^2 + 2\|\mathbf{g}_j\|_2^2$ (verified to $2.22\times 10^{-16}$) and non-commutative **Sum-of-Squares (SOS) semidefinite programming** lower bounds (Hastings and O'Donnell 2022) establishes a rigorous two-sided **energy sandwich** around the unknown exact many-body ground state on every finite cluster:

$$
E_{\mathrm{SDP}} \;\le\; E_{\mathrm{ED}} \;\le\; E_{\mathrm{VAP}} \;\le\; E_{\mathrm{PAV}}.
$$

On the periodic $N = 12$ ($2\times 3$) pure-Kitaev torus in the physical $(-1, -1)$ boundary sector (Pauli units), exact finite-cluster SDP bounds and projected/unprojected mean-field benchmarks give:

| Field $h_{[111]}$ | $E_{\mathrm{SDP}}/N$ (Lower) | $E_{\mathrm{ED}}/N$ (Exact) | $E_{\mathrm{PAV}}/N$ (Upper) | Unprojected Bulk $E_{\mathrm{MF}}/N$ | Mechanism |
| --- | --- | --- | --- | --- | --- |
| **`0.00`** | `-0.866025` | **`-0.816690`** | **`-0.816690`** | `-0.787204` | Pure Kitaev commutes with $P_G$; bulk gap is momentum quantization |
| **`0.25`** | `-1.031028` | **`-0.934055`** | **`-0.896120`** | `-0.811771` | Finite-$h$ unphysical-sector mixing activates leakage penalty |

## 3. Layer 3: Variational Hellmann–Feynman and exact Klein duality invariants {#variational-and-duality}

<details class="tufte-sidenote" id="sn-kmf109-klein" markdown="1">
<summary>Wiki · Klein four-sublattice duality</summary>

Exact $\mathrm{SO}(4)$ sublattice rotations certifying spectral equivalence between $(K, J)$ and $(K + 2J, -J)$ across twist-free $2 \times 2$ honeycomb supercells. <span class="glossary-wiki-planned" data-glossary-term="klein-duality" data-wiki-slug="klein-duality">Concept Wiki note planned</span>

</details>

Once a candidate state satisfies kinematic sum rules and CAR positivity, **Layer 3** tests whether it is a genuine stationary point of the variational free energy and respects exact lattice-spin dualities:

1. **Exact Hellmann–Feynman stationarity:** At any converged KKT saddle ($\mathbf{g}_j = \mathbf{0}$), the derivative of the total energy with respect to any coupling parameter $\theta \in \{K, J, \Gamma, \Gamma', \mathbf{h}\}$ matches the bare operator expectation value $\partial_\theta E_{\mathrm{KKT}} = \langle \partial_\theta \widehat{H}\rangle$. Centered finite differences of step $\delta$ decay strictly as $\Delta_{\mathrm{HF}}(\delta) \propto \delta^{2.00}$ (KMF-109-F02a), instantaneously flagging hidden constraint drift or inconsistent Fock weights.
2. **Four-sublattice Klein duality ($\mathrm{SO}(4)$ lift) and boundary-twist scaling:** Lifting the four-sublattice spin rotations $\mathbf{O}_{\mathcal{T}}$ to $Q_{\mathcal{T}} = \operatorname{diag}(1, \mathbf{O}_{\mathcal{T}}) \in \mathrm{SO}(4)$ preserves every local parity $D_j$ and guarantees exact spectral equivalence between $(K, J)$ and $(K + 2J, -J)$ across the entire Kitaev–Heisenberg circle—holding to $\le 6.66 \times 10^{-16}$ on the twist-free $2\times 2$ cell, while breaking smoothly as $\mathcal{O}(\varepsilon^3)$ under a boundary-twist perturbation $\varepsilon$ on the $4$-site rectangular cell (KMF-109-F02a).
3. **Exact polarized KKT stability ($-\mathbb{J} \succ 0$):** As proved in the companion bulk-phases module, local gauge stability around a polarized saddle requires every eigenvalue of $-\mathbb{J}$ to be strictly positive—ruling out sign-indefinite saddles that still pass naive determinant tests.

## 4. Layer 4: Global torus parity, Gauss law, and topological holonomy {#topological-and-parity}

<details class="tufte-sidenote" id="sn-kmf109-degenerate-projectors" markdown="1">
<summary>Wiki · Finite-torus parity flips &amp; zero-mode projectors</summary>

How resonant $3 \mid L$ Dirac-point zero modes and global fermion parity flips control physical projection on periodic tori. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

Finally, **Layer 4** enforces global constraints that no local two-site inequality can ever detect (KMF-109-F01):

- **Torus Gauss law ($\prod_{p \in \Lambda} W_p \equiv +1$):** Multiplying every hexagonal plaquette operator on a closed torus uses each bond operator twice, yielding the exact identity $+1$. Consequently, visons can only be created or annihilated in pairs—governing both the dual branch-cut geometry of static vortex pairs and the universal $1/t$ binary recombination kinetics of mobile visons.
- **Pedrocchi–Chesi–Loss global parity gate ($\mathbf{D} = \prod_{j=1}^N D_j = +1$):** Projecting a free-fermion matter vacuum onto $\mathcal{H}_{\mathrm{spin}}$ demands even global fermion parity on the torus, determined by the exact sign of the $2N$-dimensional Pfaffian and the boundary-condition holonomy $(bc_1, bc_2)$ around the 1D $yz$-loops (Pedrocchi, Chesi, and Loss 2011). KMF-109-F03a compiles the exact finite-torus parity shifts $V_{\mathrm{proj}} - V_{\mathrm{scMFT}}$ across $L = 4\text{–}8$, highlighting how the $+0.40$ to $+0.57|K|$ parity correction on the resonant $L = 6$ ($3\mid L$) torus completely cures the unprojected Lieb violation.
- **Improper $\mathrm{O}(4)$ Pfaffian parity law for odd active-site lattices:** Under the site-wise improper reflection $\mathbf{P}_0 = \operatorname{diag}(-1, 1, 1, 1)$ ($\det\mathbf{P}_0 = -1$, flipping the matter flavor $\gamma_j^0$ in the quartet $(\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T$) acting on a cluster of $N_{\mathrm{act}}$ active spins, the skew-matrix Pfaffian transforms by the exact factor $(-1)^{N_{\mathrm{act}}}$. Verified directly on clean tori ($N_{\mathrm{act}} = 30, 32, 70, 72$: ratio $+1$) and single-vacancy lattices ($N_{\mathrm{act}} = 31, 71$: ratio $-1$, KMF-109-F03b), this exact sign flip distinguishes genuine odd-site unpaired zero modes from numerical gauge artifacts.
- **Continuum Ising-anyon $\pi$-holonomy vs. discrete braiding verification:** In the gapped chiral non-Abelian phase ($\nu = \pm 1$), adiabatically exchanging two well-separated visons implements the exact topological braiding unitary $U_{12} = \exp(\tfrac{\pi}{4}\gamma_1\gamma_2)$ (Ivanov 2001; Kitaev 2006), yielding an exact $\pi$ monodromy phase in the odd-parity fusion channel.

In block-diagonal matrix form, the odd-site Pfaffian sign law reads

$$
\begin{aligned}
\frac{\operatorname{Pf}\!\bigl(\mathbf{P}_0^{\oplus N_{\mathrm{act}}}\,
      \Omega\,\mathbf{P}_0^{\oplus N_{\mathrm{act}}}\bigr)}{\operatorname{Pf}(\Omega)}
  &= \det\!\left(\mathbf{P}_0^{\oplus N_{\mathrm{act}}}\right) \\
  &= (-1)^{N_{\mathrm{act}}}.
\end{aligned}
$$

<div class="seminar-callout callout-navy">
<p><strong>Transparent numerical honesty on discrete lattice braiding:</strong> While the continuum Ising-anyon $\pi$-holonomy theorem is exact for asymptotically separated chiral visons, a provisional 4-flavor discrete lattice braiding calculation returns a non-quantized holonomy of $0.5904\,\mathrm{rad}$ due to discrete gauge-connection and finite-size hybridization artifacts. Rather than loosening tolerances or tuning phases cosmetically, that provisional discrete holonomy is left out of certified lattice benchmarks until continuum-limit gauge connections are controlled—keeping proved continuum topology cleanly separated from finite-lattice numerics.</p>
</div>

## 5. References {#references}

- Lieb, E. H. (1994), *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158, [arXiv:cond-mat/9410025](https://arxiv.org/abs/cond-mat/9410025).
- Ivanov, D. A. (2001), *Non-Abelian statistics of half-quantum vortices in $p$-wave superconductors*, Phys. Rev. Lett. **86**, 268, [arXiv:cond-mat/0005069](https://arxiv.org/abs/cond-mat/0005069).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414, [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
- Borwein, J. M., Nuyens, D., Straub, A., and Wan, J. (2012), *Some arithmetic properties of short random walk integrals*, Ramanujan J. **26**, 109–132, [arXiv:1005.1582](https://arxiv.org/abs/1005.1582).
- Kimchi, I., and Vishwanath, A. (2014), *Kitaev–Heisenberg models for iridates on the triangular, hyperhoneycomb, kagome, fcc, and pyrochlore lattices*, Phys. Rev. B **89**, 014414, [arXiv:1302.2639](https://arxiv.org/abs/1302.2639).
- Hastings, M. B., and O'Donnell, R. (2022), *Optimizing strongly interacting fermionic Hamiltonians*, STOC 2022, 776–789, [arXiv:2110.10701](https://arxiv.org/abs/2110.10701).
