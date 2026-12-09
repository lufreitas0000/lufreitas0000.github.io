---
id: "bulk-phases-projection-and-rpa"
sequence_total: 5
sequence_index: 2
sequence_title: "Phases, Visons & Exact Bounds"
sequence_group: "kitaev-phase-dynamics-and-visons"
topic_code: "KMF-106"
track_id: "non-integrable-kitaev-layer"
title: "Bulk Phases, Projection & Stability"
subtitle: "From auxiliary Majorana mean-field solutions to physical spin-$1/2$ phase diagrams: the $50\\%$ parity-leakage ceiling, zero-weight ghosts, exact Klein duality, static RPA supercell selection, and the weak-field cubic gap paradox"
order: 60
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Canonical spin-$1/2$ $J\\text{–}K\\text{–}\\Gamma\\text{–}\\Gamma'\\text{–}\\mathbf{h}$ honeycomb Hamiltonian $H_{\\mathrm{spin}} = \\sum_{\\langle ij\\rangle_c} \\mathbf{S}_i^T \\mathbf{J}_c^{\\mathrm{spin}} \\mathbf{S}_j - \\sum_i \\mathbf{h}_{\\mathrm{spin}} \\cdot \\mathbf{S}_i$ mapped identically to Pauli units via $\\mathbf{J}_c^{\\mathrm{spin}} = 4\\mathbf{J}_c^{\\mathrm{Pauli}}$ and $\\mathbf{h}_{\\mathrm{spin}} = 2\\mathbf{h}_{\\mathrm{Pauli}}$ (ferromagnetic $K_{\\mathrm{Pauli}} = -1 \\leftrightarrow K_{\\mathrm{spin}} = -4$). Local parity $D_j = \\gamma_j^x\\gamma_j^y\\gamma_j^z\\gamma_j^0 = +1$, Gutzwiller projector $P_G = \\prod_j (1 + D_j)/2$, physical spin expectation $\\mathbf{m}_j = \\langle\\hat{\\mathbf{L}}_j\\rangle$ ($\\|\\mathbf{m}_j\\|_2 \\le 1/2$), gauge moment $\\mathbf{g}_j = \\langle\\hat{\\mathbf{R}}_j\\rangle$ (unifying notation with KMF-101–KMF-105), and canonical BdG Hamiltonian $H_{\\mathrm{can}}(\\mathbf{k}) = 4 H_{\\mathrm{Bloch}}(\\mathbf{k})$ with $\\Delta_{\\mathrm{can}} = 4\\Delta_K^{\\mathrm{MF}} = 2|m_{\\mathrm{Dirac}}|$."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "gutzwiller-projection"
  - "klein-duality"
  - "rpa-susceptibility"
  - "perturbation-theory"
keywords:
  - "local parity leakage identity"
  - "zero-weight ghost state"
  - "Kekule-O ghost plaquette"
  - "projection-after-variation reversal"
  - "four-sublattice Klein duality"
  - "polarized gauge stability"
  - "momentum-resolved static RPA"
  - "weak-field cubic Dirac gap paradox"
related_modules:
  - "fixed-point-dynamics-and-basins"
  - "scmft-part3-kkt-constraints-and-models"
  - "scmft-part4-solvers-and-certificates"
  - "vortex-properties-ldos-and-interactions"
  - "exact-sum-rules-and-topological-constraints"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Rau, Lee & Kee (2014), Phys. Rev. Lett. 112, 077204"
    url: "https://arxiv.org/abs/1310.7940"
  - label: "Kimchi & Vishwanath (2014), Phys. Rev. B 89, 014414"
    url: "https://arxiv.org/abs/1302.2639"
  - label: "Chaloupka & Khaliullin (2015), Phys. Rev. B 92, 024413"
    url: "https://arxiv.org/abs/1502.02587"
  - label: "Wang, Normand & Liu (2019), Phys. Rev. Lett. 123, 197201"
    url: "https://arxiv.org/abs/1903.10026"
  - label: "Trebst & Hickey (2022), Phys. Rep. 950, 1"
    url: "https://arxiv.org/abs/1701.07056"
  - label: "Saheli, Lin, Hu & Krüger (2024), Phys. Rev. B 109, 014407"
    url: "https://arxiv.org/abs/2310.10230"
figures:
  - src: "../../assets/img/seminars/cover-kmf-bulk-phases-and-rpa.svg"
    alt: "Minimalist warm-vellum triptych showing a Kitaev honeycomb lattice with dashed indigo next-nearest-neighbor perturbation arcs, a four-sector Klein-duality phase wheel around a central spin-liquid core, and a holonomy torus above a spectral envelope."
    caption: "Non-integrable bulk phases and stability: at left, dashed indigo arcs overlaid on the red–green–blue Kitaev honeycomb denote symmetry-allowed non-Kitaev and chiral perturbations ($J, \\Gamma, \\Gamma', \\kappa$); at center, four colored phase wedges (indigo, sage, ochre, rose) with rim duality markers surround a central charcoal-ringed indigo Kitaev spin-liquid core; at right, a dashed ochre holonomy loop on an indigo torus sits above a conserved indigo spectral-weight envelope."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/feed/kmf-projection-leakage-and-ghosts.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the exact local gauge leakage parabola l_j = 1/2 - 2|m_j|^2 from the 50 percent spin-liquid ceiling to zero for factorized magnets alongside the six-site decoupled Kekule-O ghost plaquette with odd total parity, and (b) energy-level plots contrasting the ferromagnetic Heisenberg dimer zero-weight ghost (-3J below exact -J) and the positive-weight N=8 torus PAV ordering reversal at h_[111] = 0.38"
    caption: "Physical projection anatomy in Majorana sc-MFT: (a) enforcing $\\mathbf{g}_j = \\mathbf{0}$ still pins every zero-magnetization spin liquid to $50\\%$ local unphysical occupancy ($\\ell_j = 1/2$; plot label $q_j$ denotes $\\mathbf{g}_j$), while decoupled odd-parity clusters create zero-weight ghosts; (b) both zero-weight ghosts and positive-weight leakage asymmetry invert unprojected phase rankings relative to exact Gutzwiller projection."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/gallery/feed/kmf-klein-rpa-and-multicell-phases.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the Kitaev-Heisenberg circle with four-sublattice Klein duality arcs pairing Neel with Zigzag and FM with Stripy plus supercell wavevector mapping, and (b) the alpha-RuCl3-inspired K-Gamma-Gamma' ray comparing static spin and full Hartree-Fock RPA softening against first-order Zigzag preemption and the large Gutzwiller projection reversal separating product Zigzag from projected Gamma-QSL and exact N=12 ED"
    caption: "Multi-cell bulk phase competition beyond the two-site unit cell: (a) exact four-sublattice Klein duality locks competing magnetic sectors across the Kitaev–Heisenberg circle to $\\le 6.7\\times 10^{-16}$; (b) along the $\\alpha\\text{-RuCl}_3$-inspired ray ($K = -1, \\Gamma' = -0.10$), first-order Zigzag preempts local $M$-point RPA at $\\Gamma = 0.40$, yet exact Gutzwiller projection lowers the entangled $\\Gamma$-QSL by $-0.54$ to $-0.66$ per site upon removing unphysical occupancy."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/gallery/feed/kmf-weak-field-cubic-gap-paradox.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the third-order Feshbach-Schur virtual loop in auxiliary KKT sc-MFT connecting the matter Dirac cone through rigid flat b-Majorana dimers at +/-E_g via the unphysical KKT counter-field H_lambda along with exact 15-digit elliptic constants, and (b) quantitative bar charts comparing auxiliary sc-MFT against exact finite-torus spin-ED and full-Q many-body perturbation theory for both zero-field susceptibility (5.5x gap) and the cubic Dirac gap (~180x gap)"
    caption: "The weak-field cubic gap paradox in bulk zero-flux sc-MFT: (a) auxiliary KKT sc-MFT closes the third-order chiral loop strictly through rigid flat gauge dimers ($2E_g = 2.099|K|$) and the unphysical counter-field $H_\\lambda$ ($P_G H_\\lambda P_G = 0$), yielding exact continuum $c_{\\mathrm{MF}}^{\\mathrm{cont}} = 10.6418$; (b) exact spin-ED susceptibility and full-$Q$ virtual two-vison perturbation theory sit $4.4\\times$–$5.5\\times$ higher in $\\chi_0$ and $140\\times$–$320\\times$ higher in $\\Delta_K / h^3$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "When a vortex-free Majorana mean-field state represents a genuine spin-$1/2$ phase in extended $J\\text{–}K\\text{–}\\Gamma\\text{–}\\Gamma'\\text{–}\\mathbf{h}$ magnets: proving the exact $50\\%$ local parity-leakage law and positive-weight Gutzwiller gate against zero-weight ghosts, diagnosing competing multi-cell orders via four-sublattice Klein duality and static RPA, and exposing the auxiliary weak-field gap paradox."
glossary_terms:
  - "gutzwiller-projection"
  - "elitzur-gauge-redundancy"
  - "low-energy-projection"
  - "two-pi-luttinger-ward"
  - "schrieffer-wolff"
  - "gaussian-wick"
  - "kkt-kinks"
  - "majorana-clifford"
  - "klein-duality"
  - "feshbach-schur-resolvent"
  - "kitaev-honeycomb-model"
  - "z2-vison"
---

Mapping the bulk phase diagram of a generic non-integrable Kitaev magnet—perturbed by Heisenberg ($J$), symmetric off-diagonal ($\Gamma, \Gamma'$), and Zeeman ($\mathbf{h}$) couplings while remaining in the uniform or periodic **vortex-free** sector on the bond-directional honeycomb lattice (KMF-106-F01)—requires overcoming three structural traps of naive Majorana mean-field theory. First, an unprojected Gaussian wavefunction can satisfy every Karush–Kuhn–Tucker (KKT) gauge-neutrality equation to machine precision while having **literally zero overlap** with the physical spin-$1/2$ Hilbert space, or while suffering massive unphysical-sector energy penalties relative to factorized magnets. Second, restricting the calculation to a primitive two-site cell hides every finite-$\mathbf{q}$ magnetic or valence-bond phase (Zigzag, Stripy, $120^\circ$ spiral, Kekulé). Third, even at the exact zero-flux point in an infinitesimal $[111]$ field, auxiliary KKT sc-MFT generates its cubic Dirac gap through an unphysical flat-dimer mechanism that underestimates exact many-body spin physics by two orders of magnitude.

**Unit and symbol bridge from `KMF-101`–`KMF-105`:** To match standard Kitaev–Heisenberg phase-diagram conventions, `KMF-106`–`KMF-109` switch to Pauli-normalized couplings ($K_{\mathrm{Pauli}} = -1 \leftrightarrow K_{\mathrm{spin}} = -4$, $\mathbf{h}_{\mathrm{spin}} = 2\mathbf{h}_{\mathrm{Pauli}}$, exact zero-field energy density $E_0/N = -\frac{1}{2}W_3(1)|K_{\mathrm{Pauli}}|$) while keeping $\mathbf{g}_j = \langle\hat{\mathbf{R}}_j\rangle_\Omega$ as the unified gauge-moment symbol (matching `KMF-101`–`KMF-105` and replacing the legacy $\mathbf{q}_j$ label used in older plots).

## 1. Local parity leakage, zero-weight ghosts, and the positive-weight gate {#projection-and-ghosts}

<details class="tufte-sidenote" id="sn-kmf106-projection-elitzur" markdown="1">
<summary>Wiki · Operator projection &amp; Elitzur's theorem</summary>

Why compressing into the physical subspace exposes unphysical mirror artifacts, and why local gauge neutrality $\mathbf{g}_j = \mathbf{0}$ still leaves spin liquids at $50\%$ parity leakage. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Low-energy projection →</a> · <span class="glossary-wiki-planned" data-glossary-term="elitzur-gauge-redundancy" data-wiki-slug="elitzur-theorem-and-gauge-redundancy">Concept Wiki note planned</span>

</details>

Picture the enlarged $4^N$-dimensional Majorana Fock space $\mathcal{F}_\Lambda$ as a vast hall containing the true $2^N$-dimensional physical spin subspace $\mathcal{H}_{\mathrm{spin}} = \operatorname{Ran} P_G$ ($P_G = \prod_{j=1}^N (\mathbf{1} + D_j)/2$) as a lower-dimensional screen illuminated from above. On each site $j$, expanding the real skew-symmetric $4\times 4$ covariance block $\mathsf{V}_j = \Omega_{jj}$ in the orthonormal self-dual and anti-self-dual $\mathfrak{so}(4)$ bases $(\mathsf{L}^a, \mathsf{R}^a)$ gives $\mathsf{V}_j = 4\sum_a (m_j^a \mathsf{L}^a + g_j^a \mathsf{R}^a)$, where $\mathbf{m}_j = \langle\hat{\mathbf{L}}_j\rangle_\Omega$ is the spin-$1/2$ magnetization ($\|\mathbf{m}_j\|_2 \le \frac{1}{2}$) and $\mathbf{g}_j = \langle\hat{\mathbf{R}}_j\rangle_\Omega$ is the gauge first moment.

Evaluating $\langle D_j\rangle_\Omega = +\operatorname{Pf}(\mathsf{V}_j)$ via Wick's theorem yields an **exact proved identity** (verified to $2.22\times 10^{-16}$ across random pure and mixed Gaussian states) for the local unphysical $D_j = -1$ occupancy $\ell_j = \langle P_{-,j}\rangle_\Omega = \frac{1}{2}(1 - \langle D_j\rangle_\Omega)$ and the gauge Casimir:

$$
\ell_j = \frac{1}{2} - 2\|\mathbf{m}_j\|_2^2 + 2\|\mathbf{g}_j\|_2^2,
\qquad
\langle\hat{\mathbf{R}}_j^2\rangle_\Omega = \frac{3}{4}\,\ell_j.
$$

Enforcing $\mathbf{g}_j = \mathbf{0}$ drives a factorized classical magnet ($\|\mathbf{m}_j\|_2 = \frac{1}{2}$) to $\ell_j = 0$ ($100\%$ inside $\mathcal{H}_{\mathrm{spin}}$), yet leaves **every zero-magnetization spin liquid pinned at $\ell_j = 50\%$ local unphysical occupancy** (KMF-106-F02a). Although site-resolved KKT multipliers $\boldsymbol{\lambda}_j$ completely absorb arbitrary linear changes in the *Zeeman* lift ($\boldsymbol{\lambda}_j' = \boldsymbol{\lambda}_j - \Delta C_Z^T\mathbf{h}_j$, verified to $|\Delta E| < 10^{-12}$), no linear multiplier removes quartic exchange terms acting on that $50\%$ unphysical component.

Physical admissibility therefore requires certifying the **global Gutzwiller weight** $w(\Omega) = \langle\Phi(\Omega)|P_G|\Phi(\Omega)\rangle > 10^{-14}$—cross-locked to machine precision across three independent finite-cluster oracles ($2^{2N}$ Fock trace, $2^N$-term Pfaffian subset sum $w_{\mathrm{Pf}} = 2^{-N}\sum_S \operatorname{Pf}(\Omega|_S)$, and spin-aligned Thouless–Onishi contraction)—catching two severe failure modes (KMF-106-F02b):

1. **Zero-weight ghosts ($w = 0$):** Any Gaussian state factoring into a decoupled cluster $C$ with odd cluster parity $\prod_{j\in C} D_j = -1$ is annihilated identically by $P_G$, even when $\max|\mathbf{g}_j| < 10^{-14}$. Concrete witnesses include the **ferromagnetic Heisenberg dimer ghost** ($\mathsf{U}_{12} = \operatorname{diag}(-1, +1, +1, +1)$, unprojected $\eta = -1$ energy $-3J$ violating the exact triplet ground energy $-J$, and its $N = 4$ two-copy twin with *even* global parity yet $w = 0$ and energy $-6J < -2J$), and the **six-site decoupled Kekulé-O ghost plaquette** at $K_{\mathrm{Pauli}} = -1, \Gamma \ge +0.45$ ($w_{\mathrm{hex}} \le 1.1\times 10^{-16}$, artificially sitting $-0.041$ to $-0.073$ per site below the uniform spin liquid).
2. **Positive-weight projection-after-variation (PAV) ordering reversals:** Even when both branches satisfy $w > 10^{-14}$, leakage asymmetry biases unprojected energies strongly toward factorized magnets ($E_{\mathrm{PAV}} \equiv E_{\mathrm{MF}}$). On the $N = 8$ ($2\times 2$) periodic pure-Kitaev torus in the physical-parity $(-1,-1)$ sector at $h_{[111]} = 0.38$, the polarized product state wins unprojected ($-0.8800$ vs. $-0.8656$), yet exact Gutzwiller projection drops the entangled QSL to **$-0.9979$**—reversing the winner by **$-0.1179$ per site** and certifying the rigorous variational sandwich $E_{\mathrm{ED}} \le E_{\mathrm{VAP}} \le E_{\mathrm{PAV}}$.

## 2. Multi-cell symmetry oracles: Klein duality and polarized $-\mathbb{J} \succ 0$ stability {#klein-and-stability}

<details class="tufte-sidenote" id="sn-kmf106-klein" markdown="1">
<summary>Wiki · Klein four-sublattice duality</summary>

Site-dependent $\pi$ spin rotations on four sublattices $\Lambda_a$ map $(K, J) \mapsto (K + 2J, -J)$ across $8$-site $2 \times 2$ supercells while preserving every local parity $D_i$. <span class="glossary-wiki-planned" data-glossary-term="klein-duality" data-wiki-slug="klein-duality">Concept Wiki note planned</span>

</details>

Moving to the generic nearest-neighbor $J\text{--}K\text{--}\Gamma\text{--}\Gamma'\text{--}\mathbf{h}$ model (Rau–Lee–Kee 2014; Winter et al. 2017; Trebst & Hickey 2022), written in Pauli units on $z$-bonds as

$$
\mathbf{J}_z^{\mathrm{Pauli}} =
\begin{pmatrix}
J & \Gamma & \Gamma' \\
\Gamma & J & \Gamma' \\
\Gamma' & \Gamma' & J + K
\end{pmatrix},
\qquad
\mathbf{J}_c^{\mathrm{spin}} = 4\,\mathbf{J}_c^{\mathrm{Pauli}},
\qquad
\mathbf{h}_{\mathrm{spin}} = 2\,\mathbf{h}_{\mathrm{Pauli}},
$$

two exact analytical diagnostics govern multi-cell phase diagrams across $2$-, $4$-, $6$-, $8$-, and $18$-site honeycomb supercells (verified to match primitive two-site spectra to $\le 2.0\times 10^{-15}$):

### Four-sublattice Klein duality ($\mathrm{SO}(4)$ lift)

Partitioning the honeycomb into four sublattices $\mathcal{T} \in \{\mathrm{I}, \mathrm{X}, \mathrm{Y}, \mathrm{Z}\}$ and applying site-dependent $\pi$ spin rotations $\mathbf{O}_{\mathcal{T}}$ lifts directly to $Q_{\mathcal{T}} = \operatorname{diag}(1, \mathbf{O}_{\mathcal{T}}) \in \mathrm{SO}(4)$, preserving every local parity $D_i$ and mapping $\hat{H}_{\mathrm{KH}}(K, J)$ identically to $\hat{H}_{\mathrm{KH}}(K + 2J, -J)$ (Kimchi & Vishwanath 2014; Chaloupka & Khaliullin 2015). It pairs $\mathrm{FM} \leftrightarrow \mathrm{Stripy}$, $\text{Néel} \leftrightarrow \mathrm{Zigzag}$, and $\text{QSL} \leftrightarrow \text{QSL}$, holding to $\le 6.66\times 10^{-16}$ across all $40$ sampled angles in the twist-free $8$-site $2\times 2$ supercell (KMF-106-F03a). On the smaller $4$-site rectangular cell, translating by $\mathbf{A}_1$ introduces an exact $\mathbf{O}_Z$ boundary twist, so duality holds to machine precision only for $\mathbf{O}_Z$-block-diagonal states. At the hidden-$\mathrm{SU}(2)$ Stripy point ($\phi \approx 296.565^\circ$), the $4$-site Stripy product state achieves $E_{\mathrm{PAV}} = E_{\mathrm{VAP}} = E_{\mathrm{ED}} = -0.670820$/site identically on $N = 8$ and $12$—beating the two-site cell ($-0.554938$) by $0.116$/site.

### Exact polarized KKT gauge-stability criterion ($-\mathbb{J} \succ 0$)

Summing the three symmetric bond matrices at a vertex defines $\mathbb{J} = \sum_c \frac{1}{2}(\mathbf{J}_c + \mathbf{J}_c^T)$ with exact eigenvalues $3J + K + 2\Gamma + 4\Gamma'$ and $3J + K - \Gamma - 2\Gamma'$ (two-fold). Substituting the eliminated Hubbard–Stratonovich multiplier profile $\boldsymbol{\lambda}^*(\mathbf{g}) = -\mathbf{h} + \mathbb{J}(\mathbf{m} - \mathbf{g})$ into the polarized energy functional splits the eliminated quadratic energy cleanly into magnetic and gauge parts (whereas holding $\boldsymbol{\lambda}^* = -\mathbf{h} + \mathbb{J}\mathbf{m}$ fixed gives the opposite $+\frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}$ curvature, and the saturated boundary $2\|\mathbf{m}\|_2 + 2\|\mathbf{g}\|_2 \le 1$ couples $\delta\mathbf{m}$ and $\delta\mathbf{g}$):

$$
\begin{aligned}
f(\mathbf{m}, \mathbf{g}; \boldsymbol{\lambda})
  &= \tfrac{1}{2}(\mathbf{m} - \mathbf{g})^T\mathbb{J}(\mathbf{m} - \mathbf{g}) \\
  &\quad - \mathbf{h}^T(\mathbf{m} - \mathbf{g}) + \boldsymbol{\lambda}^T\mathbf{g}, \\[4pt]
f_{\mathrm{elim}}(\mathbf{m}, \mathbf{g})
  &\equiv f\!\bigl(\mathbf{m}, \mathbf{g}; \boldsymbol{\lambda}^*(\mathbf{g})\bigr) \\
  &= \tfrac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m}
     - \mathbf{h}^T\mathbf{m} - \tfrac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}.
\end{aligned}
$$

Local convexity of the eliminated profile against unphysical gauge fluctuations around $\mathbf{g} = \mathbf{0}$ therefore requires strict positive-definiteness of $-\mathbb{J}$—**not** merely $\det\mathbb{J} < 0$:

$$
-\mathbb{J} \succ 0
\;\Longleftrightarrow\;
3J + K < 0
\quad\text{and}\quad
(3J + K) - 2\Gamma' < \Gamma < -\frac{1}{2}(3J + K) - 2\Gamma'.
$$

At $K_{\mathrm{Pauli}} = -1, J = \Gamma' = 0$, the exact open gauge-stability window is $\Gamma \in (-1.0, +0.5)$: stepping to $\Gamma = -1.2$ gives $\operatorname{spec}(-\mathbb{J}_{\mathrm{Pauli}}) = \{+3.4, -0.2, -0.2\}$, which still satisfies $\det\mathbb{J} < 0$ while possessing two unstable negative gauge eigenvalues.

## 3. Static RPA supercell selection, first-order preemption, and $\alpha$-$\mathrm{RuCl}_3$ reversals {#rpa-and-multicell}

<details class="tufte-sidenote" id="sn-kmf106-2pi-rpa" markdown="1">
<summary>Wiki · 2PI Luttinger–Ward functional &amp; RPA</summary>

Why channel-complete 2PI skeleton functionals keep Hartree and Fock fluctuation kernels matched when linearizing sc-MFT into static RPA susceptibilities. <a class="glossary-wiki-link" data-glossary-term="two-pi-luttinger-ward" href="../../notes/feed/two-pi-luttinger-ward-functional.html">Read Wiki note →</a>

</details>

Linearizing the KKT self-consistency map around the converged two-site spin liquid yields the gauge-neutral static Kubo–Lehmann bubble $\chi_0^{\mathrm{KKT}}(\mathbf{q})$ and Hermitian fluctuation Hessian $\mathcal{H}_{\mathrm{fluct}}(\mathbf{q}) = \mathbf{1} + S(\mathbf{q})\mathcal{W}(\mathbf{q})S(\mathbf{q})$ (verified against direct finite differences to $2.11\times 10^{-8}$ at $\Gamma$ and $2.70\times 10^{-12}$ against folded four-site cells at $\mathbf{M}$). The softest wavevector $\mathbf{q}^*$ selects the minimal supercell ($\Gamma \to 2$-site, $\mathbf{M} \to 4$-site/$2\times 2$, $\mathbf{K} \to 6$-site $\sqrt{3}\times\sqrt{3}$/$3\times 3$).

Where continuous softening occurs—such as pure $K\text{--}\Gamma$ at $\Gamma \le -0.40$ where both spin-only and full RPA cross zero at $\mathbf{q}^* = \mathbf{K}$—commensurate $6$-site VAP strictly lowers the projected energy below the projected two-site QSL (`-1.3554` vs. `-1.3364` at $\Gamma = -0.40$; `-1.6780` vs. `-1.6713` at $\Gamma = -0.60$). Yet because static RPA probes only local curvature around the uniform saddle, **strongly first-order transitions routinely preempt the RPA zero** while $\lambda_{\min} > 0$ across the entire Brillouin zone:

| Extended Kitaev Slice ($K_{\mathrm{Pauli}} = -1$) | Unprojected First-Order Crossing vs. RPA | Exact Finite-Cluster Gutzwiller Outcome ($N = 8, 12$) |
| :--- | :--- | :--- |
| **Pure $K\text{--}\Gamma$ ($\Gamma < 0$)** | $[111]$ FM preempts QSL at $\Gamma = -0.35$ ($\lambda_{\min} = +0.076 > 0$); $\mathbf{K}$-RPA softens at $-0.40$ | $6$-site VAP beats projected 2-site QSL & FM across $\Gamma \in [-0.60, -0.40]$ |
| **$\alpha$-$\mathrm{RuCl}_3$ ray ($\Gamma' = -0.10, \Gamma > 0$)** | $4$-site Zigzag preempts QSL at $\Gamma = +0.40$ ahead of $\mathbf{M}$-RPA zero ($\approx 0.54$); $6$-site Kekulé-O ghost rejected ($w \le 1.1\times 10^{-16}$) | Removing $\sim 50\%$ QSL leakage drops $E_{\mathrm{VAP}}^{\mathrm{QSL}}$ by $-0.54\text{ to }-0.66$/site (`-1.5561` vs. product Zigzag `-1.0604` & ED `-1.6323` at $\Gamma = 0.65, N = 12$; KMF-106-F03b) |
| **Directional fields ($\mathbf{h} \parallel [111], [110], [001]$)** | Unprojected jump to FM near $h_c^{\mathrm{MF}} \approx 0.332$ while $\lambda_{\min} \ge +0.445$ | Projection shifts threshold $+30\text{–}40\%$ upward to $h_c^{\mathrm{proj}} \approx 0.45\text{–}0.50$; adding $\Gamma = 0.30, \Gamma' = -0.10$ penalizes $[111]$ by $+0.10$/site and softens $[110]$ RPA at $h = 0.38$ |

This large leakage-asymmetry swing proves an essential methodological rule: comparing an unentangled product Zigzag state against a projected QSL artificially favors the spin liquid, so physical Zigzag–QSL boundaries in $K\text{--}\Gamma\text{--}\Gamma'$ magnets require projecting *entangled* magnetically ordered ansätze on equal footing (Wang–Normand–Liu 2019).

## 4. Exact 15-digit weak-field limits and the cubic Dirac gap paradox {#weak-field-paradox}

<details class="tufte-sidenote" id="sn-kmf106-sw-perturbation" markdown="1">
<summary>Wiki · Schrieffer–Wolff &amp; third-order perturbation</summary>

How canonical block-diagonalization and virtual intermediate-sector denominators separate rigid flat-dimer sc-MFT loops from full-$Q$ two-vison perturbation theory. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

Closing the weak-$[111]$-field auxiliary KKT equations analytically at $K_{\mathrm{Pauli}} = -1$ ($K_{\mathrm{spin}} = -4$) removes every numerical ambiguity and exposes the sharpest quantitative boundary of unprojected sc-MFT (KMF-106-F04a). Using Borwein's exact three-step random-walk constant $W_3(1) = \langle |f(\mathbf{k})| \rangle_{\mathrm{BZ}}$ ($= 1.574597237551894\dots$, Borwein et al. 2012), the zero-field gauge dimer scale is $v = W_3(1)/3$ ($= 0.524865745850631\dots$) and $2E_g = 4|K|v$ ($= 2.099462983402525\dots\,|K|$). Pointwise cancellation of $\mathcal{O}(h)$ Fock matter–gauge mixing collapses linear response to one 1D elliptic integral over the honeycomb DOS $\rho_{\mathrm{hc}}(x)$:

$$
\begin{aligned}
\mathcal{J}_{\mathrm{mg}}
  &= \frac{1}{|K|}\!\left[\frac{1}{6}
     + \frac{3 - v}{6}\int_0^3 \frac{\rho_{\mathrm{hc}}(x)}{x + v}\,\mathrm{d}x\right] \\
  &= 0.391482393149785\dots\,|K|^{-1}, \\[4pt]
\chi_{\mathrm{MF}}^{\mathrm{Pauli}}
  &= \frac{2\mathcal{J}_{\mathrm{mg}}}{1 + 2|K|(2v - 1)\mathcal{J}_{\mathrm{mg}}}
  = 0.753620313431478\dots\,|K|^{-1}, \\[4pt]
c_{\mathrm{MF}}^{\mathrm{cont}}
  &= \lim_{h\to 0}\frac{\Delta_{\mathrm{can}}(h)}{h^3}
  = \frac{16\,\mathcal{J}_{\mathrm{mg}}}{|K|^2 v\,
     \bigl(1 + 2|K|(2v - 1)\mathcal{J}_{\mathrm{mg}}\bigr)^3} \\
  &= 10.641799801488216\dots\,|K|^{-2}.
\end{aligned}
$$

Two immediate checks anchor our spin-liquid benchmarks: the primitive-cell stacked multiplier norm ratio $\|\boldsymbol{\lambda}^*\|_2 / h = \sqrt{2}\,r_\lambda$ ($= 2.237565801496938\dots$) refutes the older empirical guess $\sqrt{5} = 2.236068$, and internal Bloch eigenvalues $\mathcal{H}_{\mathrm{Bloch}} = \frac{\mathrm{i}}{4}\mathcal{M}$ differ by an exact factor of $4$ from canonical particle–hole separation ($\Delta_K^{\mathrm{MF}}/h^3 = 2.660450$, single-particle $|m_{\mathrm{Dirac}}|/h^3 = 5.320900$, spin-$1/2$ $\Delta_{\mathrm{can}}/(h_{\mathrm{spin}}^3/K_{\mathrm{spin}}^2) = 21.283600$).

Comparing these exact 15-digit auxiliary constants directly against spin-$1/2$ exact diagonalization and full-$Q$ many-body perturbation theory reveals the **weak-field cubic gap paradox** (KMF-106-F04b):

- **Zero-field susceptibility ($4.44\times$ to $5.45\times$ deficit):** Exact $3\times 3$ ($N = 18$) zero-flux spin ED yields $\chi_{\mathrm{ED}}^{[111]} = 3.3430387$ (Pauli units), rising to $\chi_0^{\mathrm{Pauli}}(\infty) \approx 4.11$ in the thermodynamic limit—versus sc-MFT's exact $0.753620$.
- **Cubic Dirac gap ($140\times$ to $320\times$ deficit):** Inside unprojected sc-MFT, the third-order chiral loop propagates through rigid flat gauge dimers at $2E_g \approx 2.0995\,|K|$ and closes via the unphysical KKT counter-field $H_\lambda$ ($P_G H_\lambda P_G \equiv 0$). In the exact spin liquid, virtual single-bond flips excite pairs of $\mathbb{Z}_2$ visons across the $8\times$ softer threshold $\Delta_{2v} \approx 0.2633\,|K|$; evaluating the full-complement ($Q = \mathbf{1} - P_0$) third-order Feshbach perturbation theory on an $L = 16$ cluster yields a bracket of $1477\text{–}3430\,h^3$ (spanning the uniform two-vison approximation at the lower end and the bare matter–vison threshold at the upper end).

<div class="seminar-callout callout-navy">
<p><strong>Epistemic boundary:</strong> Every local leakage law, Klein duality, polarized stability boundary, and 15-digit auxiliary weak-field constant above is a proved analytical theorem inside Gaussian Majorana mean-field theory, while PAV/VAP energy rankings ($E_{\mathrm{ED}} \le E_{\mathrm{VAP}} \le E_{\mathrm{PAV}}$) are certified exact variational upper bounds on finite periodic clusters ($N \le 12$). Thermodynamic-limit variational Monte Carlo phase boundaries and projected entangled magnetic states remain active research; finite-cluster vortex spectra, vison mobility, and exact non-perturbative sum rules follow in the companion modules of this track.</p>
</div>

## 5. References {#references}

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Borwein, J. M., Nuyens, D., Straub, A., and Wan, J. (2012), *Some arithmetic properties of short random walk integrals*, Ramanujan J. **26**, 109–132, [arXiv:1005.1582](https://arxiv.org/abs/1005.1582); Borwein, J. M., Straub, A., Wan, J., and Zudilin, W. (2012), *Densities of short uniform random walks*, Canad. J. Math. **64**, 961–990, [arXiv:1103.2995](https://arxiv.org/abs/1103.2995).
- Wimmer, M. (2012), *Algorithm 923: Efficient numerical computation of the Pfaffian for dense and banded skew-symmetric matrices*, ACM Trans. Math. Softw. **38**, 30, [arXiv:1102.3440](https://arxiv.org/abs/1102.3440).
- Rau, J. G., Lee, E. K.-H., and Kee, H.-Y. (2014), *Generic spin model for the honeycomb iridates beyond the Kitaev limit*, Phys. Rev. Lett. **112**, 077204, [arXiv:1310.7940](https://arxiv.org/abs/1310.7940).
- Kimchi, I., and Vishwanath, A. (2014), *Kitaev–Heisenberg models for iridates on the triangular, hyperhoneycomb, kagome, fcc, and pyrochlore lattices*, Phys. Rev. B **89**, 014414, [arXiv:1302.2639](https://arxiv.org/abs/1302.2639).
- Chaloupka, J., and Khaliullin, G. (2015), *Hidden symmetries of the extended Kitaev–Heisenberg model*, Phys. Rev. B **92**, 024413, [arXiv:1502.02587](https://arxiv.org/abs/1502.02587).
- Winter, S. M., Tsirlin, A. A., Daghofer, M., van den Brink, J., Singh, Y., Gegenwart, P., and Valentí, R. (2017), *Models and materials for generalized Kitaev magnetism*, J. Phys.: Condens. Matter **29**, 493002, [arXiv:1706.06113](https://arxiv.org/abs/1706.06113).
- Fu, J., Knolle, J., and Perkins, N. B. (2018), *Three types of representation of spin in terms of Majorana fermions and an alternative solution of the Kitaev honeycomb model*, Phys. Rev. B **97**, 115142, [arXiv:1801.09713](https://arxiv.org/abs/1801.09713).
- Wang, J., Normand, B., and Liu, Z.-X. (2019), *One proximate Kitaev spin liquid in the $K$-$J$-$\Gamma$ model on the honeycomb lattice*, Phys. Rev. Lett. **123**, 197201, [arXiv:1903.10026](https://arxiv.org/abs/1903.10026).
- Trebst, S., and Hickey, C. (2022), *Kitaev materials*, Phys. Rep. **950**, 1–37, [arXiv:1701.07056](https://arxiv.org/abs/1701.07056).
- Saheli, S. G., Lin, J., Hu, H., and Krüger, F. (2024), *Majorana-fermion mean field theories of Kitaev quantum spin liquids*, Phys. Rev. B **109**, 014407, [arXiv:2310.10230](https://arxiv.org/abs/2310.10230).
