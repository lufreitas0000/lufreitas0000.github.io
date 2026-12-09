---
id: "finite-lattice-rigor-and-benchmarks"
sequence_total: 3
sequence_index: 3
sequence_title: "Parton Gauge Theory & Effective Actions"
sequence_group: "parton-gauge-and-field-foundations"
topic_code: "FND-203"
track_id: "algebraic-foundations"
title: "Finite-Lattice Rigor & Physical Predictions"
subtitle: "Torus gauge-matter parity twists, Klein four-sublattice supercells, virtual vison stiffening, exact numerical benchmark anchors, and formal theorem targets"
revised_at: "2026-12-08"
order: 60
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/QSL-Algebraic-Projective-Foundations.pdf"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$; same-Hamiltonian conversion between canonical spin-$1/2$ operators $\\mathbf{S}_i$ and Pauli operators $\\boldsymbol{\\sigma}_i = 2\\mathbf{S}_i$ gives $K_{\\mathrm{spin}} = -4|K_{\\mathrm{Pauli}}|$; Borwein three-step walk constant $W_3(1) = 1.574597237551894\\dots$, single-bond amplitude $v = W_3(1)/3 \\approx 0.524866$."
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "gutzwiller-projection-and-2pi-actions"
  - "pure-kitaev-static-numerical-benchmarks"
  - "bulk-phases-projection-and-rpa"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Chaloupka, Jackeli & Khaliullin (2010), Phys. Rev. Lett. 105, 027204"
    url: "https://arxiv.org/abs/1004.2964"
  - label: "Pedrocchi, Chesi & Loss (2011), Phys. Rev. B 84, 165414"
    url: "https://arxiv.org/abs/1105.4573"
  - label: "Borwein et al. (2012), Canad. J. Math. 64, 961"
    url: "https://arxiv.org/abs/1103.2995"
  - label: "Zschocke & Vojta (2015), Phys. Rev. B 92, 014403"
    url: "https://arxiv.org/abs/1502.03063"
tags:
  - "quantum-spin-liquids"
  - "many-body-rigor"
  - "klein-duality"
  - "visons"
keywords:
  - "Tasaki-Oshikawa finite-volume rigor"
  - "Klein four-sublattice duality"
  - "finite-torus parity twist"
  - "virtual vison stiffening"
  - "Borwein constant W3(1)"
figures:
  - src: "../../assets/img/seminars/cover-fnd-parton-gauge.svg"
    alt: "Minimalist warm-vellum triptych showing periodic honeycomb torus Wilson loops, isometric Gutzwiller projection onto the physical spin sector, and a closed 2PI skeleton loop."
    caption: "Finite-lattice rigor on periodic tori: at left, the dashed oval encloses a finite honeycomb cluster threaded by solid sage and dashed cobalt non-contractible boundary holonomies that fix finite-torus parity twists; at center, the sage projection arrow maps the enlarged parton Fock disk into the exact physical spin sector (red, green, blue dots) while excising unphysical mirror ghosts (open dashed circles); at right, the closed sage ring with red, green, and blue rungs summarizes the variational $2\\mathrm{PI}$ benchmark functional."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/feed/kmf-klein-rpa-and-multicell-phases.svg"
    alt: "Two-panel benchmark diagram showing (a) the Kitaev-Heisenberg circle with four-sublattice Klein duality arcs pairing Neel with Zigzag and FM with Stripy plus supercell wavevector mapping, and (b) the alpha-RuCl3-inspired K-Gamma-Gamma' ray comparing static spin and full Hartree-Fock RPA softening against first-order Zigzag preemption and Gutzwiller projection energy lowering toward exact N=12 ED."
    caption: "Multi-cell duality and projection benchmarks: (a) four-sublattice Klein duality locks competing magnetic sectors across the Kitaev–Heisenberg circle (residual $\\le 6.7\\times 10^{-16}$) and maps ordering wavevectors onto minimal supercells ($2\\times 2$ at $\\mathbf{q}^*=M$); (b) along the $\\alpha\\text{-RuCl}_3$-inspired ray ($K = -1, \\Gamma' = -0.10$), first-order Zigzag preempts local $M$-point RPA at $\\Gamma = 0.40$, while exact Gutzwiller projection lowers the entangled $\\Gamma$-QSL by $-0.54$ to $-0.66$ per site toward exact $N = 12$ diagonalization."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Finite-torus gauge-matter parity twists, Klein four-sublattice supercell geometry, virtual two-vison softening versus rigid auxiliary dimers, six parameter-free predictions, and algebraic benchmark anchors."
glossary_terms:
  - "gutzwiller-projection"
  - "z2-vison"
  - "mzm-cdgm"
  - "kkt-kinks"
  - "klein-duality"
  - "pauli-sos-sdp-bounds"
  - "feshbach-schur-resolvent"
---

On a finite periodic torus of $N$ sites, global physical projection $\prod_{j\in V} D_j = +1$ ties the product of $\mathbb{Z}_2$ link signs directly to the fermion parity of the itinerant Majorana sea, while Khaliullin–Chaloupka–Jackeli four-sublattice Klein duality restricts translationally invariant magnetic supercells to index-$4$ lattices $2\mathcal{L}$. Checking these finite-volume laws alongside dynamical two-vison thresholds keeps analytical approximations anchored before running large-scale numerics.

## 1. Finite-torus parity twists, magnetic supercells, and virtual visons {#finite-lattices-and-predictions}

<details class="tufte-sidenote" id="sn-fnd203-klein-duality" markdown="1">
<summary>Wiki note · Klein four-sublattice duality</summary>

Site-dependent $\pi$-rotations $U_j = \exp(-\mathrm{i}\pi S_j^a)$ on four sublattices project honeycomb translations onto $K_4 \cong \mathbb{Z}_2 \times \mathbb{Z}_2$, fixing the invariant kernel $2\mathcal{L}$ ($8$-site $2\times 2$ supercell) that maps Zigzag and Stripy phases onto Néel and FM orders. <span class="glossary-wiki-planned" data-glossary-term="klein-duality" data-wiki-slug="klein-duality">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-fnd203-kkt-projectors" markdown="1">
<summary>Wiki note · Degenerate $T=0$ projectors &amp; KKT kinks</summary>

Enforcing average gauge neutrality at $T = 0$ via Karush–Kuhn–Tucker multipliers couples spectral projectors to gap closings and freezes auxiliary gauge modes into rigid dimers far stiffer than physical two-vison pairs. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

Following Tasaki and Oshikawa's insistence on honest finite lattices connects abstract representation constraints directly to concrete simulations and experiments:

- **Finite-torus parity twists:** On any periodic $L_1 \times L_2$ honeycomb torus, physical projection $\prod_j D_j = +1$ locks the product of all $\mathbb{Z}_2$ link signs directly to the fermionic parity of the itinerant Majorana sea. Changing boundary conditions flips which states survive projection: on an $8$-site $2\times 2$ periodic torus, the lowest naive periodic Majorana vacuum is unphysical ($P_G|\Psi_\Omega\rangle = 0$) and has zero physical overlap until boundary conditions are twisted, while true four-fold topological torus degeneracy only stabilizes exponentially as $L \to \infty$ (**[Theorem]**).
- **Unbiased magnetic supercells:** Khaliullin's four-sublattice spin rotation maps Zigzag and Stripy magnetic orders onto ordinary ferromagnets and Néel antiferromagnets. Because that duality maps lattice vectors onto the four-element Klein group $K_4 \cong \mathbb{Z}_2 \times \mathbb{Z}_2$, its invariant translation lattice is $2\mathcal{L}$—requiring at least an **$8$-site $2\times 2$ honeycomb supercell** so that $x$-, $y$-, and $z$-bond orders compete on equal footing (**[Theorem]**). A $4$-site rectangular supercell locks $x$ and $y$ bond parities together and distorts magnetic phase boundaries.
- **Soft physical two-vison pairs vs. rigid auxiliary gauge dimers:** In a weak $[111]$ magnetic field, flipping an actual physical spin creates two soft $\mathbb{Z}_2$ visons across an excitation threshold $\Delta_{2v} \approx 0.263\,|K_{\mathrm{Pauli}}|$ (in Pauli units $\boldsymbol{\sigma}_i = 2\mathbf{S}_i$). Unprojected Karush–Kuhn–Tucker self-consistent mean-field theory (KKT sc-MFT) freezes the gauge Majoranas into rigid, immobile bond dimers nearly eight times stiffer ($2E_g = 4|K_{\mathrm{Pauli}}|v \approx 2.100\,|K_{\mathrm{Pauli}}|$, where $v = \frac{1}{3}W_3(1) \approx 0.524866$ is the pure-Kitaev bond correlator)—artificially suppressing zero-field spin susceptibility by roughly a factor of $5$ and underestimating the cubic chiral Dirac gap $\propto |h_x h_y h_z|/K^2$ by two orders of magnitude relative to exact full-complement (full-$Q$) two-vison perturbation theory (**[Controlled numerical diagnosis]**).

<details class="tufte-sidenote" id="sn-fnd203-feshbach-schur" markdown="1">
<summary>Wiki note · Feshbach–Schur effective resolvent</summary>

Exact Schur-complement projection $H_{\mathrm{eff}}(z) = PHP + PHQ(z - QHQ)^{-1}QHP$ resolves virtual two-vison scattering across the soft threshold $\Delta_{2v} \approx 0.263\,|K_{\mathrm{Pauli}}|$, explaining the two-order-of-magnitude gap enhancement over rigid KKT dimers. <span class="glossary-wiki-planned" data-glossary-term="feshbach-schur-resolvent" data-wiki-slug="feshbach-schur-resolvent">Concept Wiki note planned</span>

</details>

Together, these finite-volume laws establish a concrete sanity check before running large-scale variational or tensor-network sweeps: any honest numerical benchmark must match exact torus parity selection, respect Klein supercell periodicity, and account explicitly for dynamical two-vison softening whenever fluxes are no longer conserved.

## 2. Six parameter-free predictions separated by epistemic status {#six-predictions}

<details class="tufte-sidenote" id="sn-fnd203-pauli-sos-sdp" markdown="1">
<summary>Wiki note · Pauli SOS SDP lower bounds</summary>

Dual-certified sum-of-squares semidefinite relaxations $H - E\mathbf{1} = \sum_k O_k^\dagger O_k \succeq 0$ provide wavefunction-free ground-state lower bounds $E_{\mathrm{SDP}} \le E_0 \le E_{\mathrm{var}}$ that bracket variational Gaussian energies on finite clusters. <span class="glossary-wiki-planned" data-glossary-term="pauli-sos-sdp-bounds" data-wiki-slug="pauli-sos-sdp-bounds">Concept Wiki note planned</span>

</details>

Combining representation theory, projection kinematics, and finite-volume constraints yields six parameter-free predictions, strictly tagged by epistemic warrant:

1. **No spurious local spin-$1$ dipoles in $M = 8$ symplectic spin-$3/2$ liquids ([Theorem]):** Because $m_1 = 0$ inside the $16$-state $W_{3/2}^{\mathbb{R}}$ module, unprojected gauge fluctuations cannot contaminate spin-$3/2$ mean-field states with fake local $S = 1$ dipolar triplets; leakage enters strictly as scalar spin singlets ($3\,V_0$).
2. **Half-integer vs. integer-$S$ spinon stability ([Theorem]):** In stacked $M = 8S$ parton constructions, half-integer-$S$ magnets host fermionic gauge-neutral spinons protected against direct condensation, whereas integer-$S$ counterparts yield commuting bosonic composites prone to Higgs confinement unless lattice projective symmetries ($\mathrm{PSG}$ cohomology) protect fractionalization.
3. **Topologically protected $E = 0$ core modes in vison–vortex hybrids ([Theorem]):** Coupling one unpaired Majorana mode $\gamma_v$ from an odd-$\nu$ chiral spin-liquid vison to $N_{\mathrm{core}}$ Caroli–de Gennes–Matricon vortex core states ($2N_{\mathrm{core}}$ real Majoranas) inside an adjacent conventional $s$-wave superconductor produces an *odd*-dimensional antisymmetric Hamiltonian matrix of size $2N_{\mathrm{core}} + 1$. Because every odd-dimensional skew-symmetric matrix has vanishing determinant, an exact zero-energy Majorana mode survives to all orders in coupling—unlike even-dimensional $2N_{\mathrm{core}} + 2$ chiral $p+\mathrm{i}p$ hybrids.
4. **Systematic stiffening of flux-violating perturbations in unprojected KKT sc-MFT ([Controlled numerical diagnosis]):** Whenever a perturbation creates $\mathbb{Z}_2$ visons across $\Delta_{2v} > 0$, replacing dynamical vison pairs with rigid static gauge dimers ($2E_g \gg \Delta_{2v}$) artificially stiffens the spin response, underestimating static spin susceptibility and weak-field cubic chiral Dirac gaps relative to Gutzwiller-projected and exact Feshbach theory.
5. **Channel completeness for thermodynamic spinodals ([Variational / RPA Theorem]):** Any RPA susceptibility or spinodal stability calculation that omits exchange (Fock) or pairing Fierz channels misplaces magnetic and spin-liquid transition boundaries relative to the true curvature of the variational free energy.
6. **Minimal $8$-site $2\times 2$ periodicity for isotropic Kitaev magnetism ([Theorem]):** Unbiased variational comparisons between $x$-, $y$-, and $z$-oriented Zigzag and Stripy orders require at least a $2\times 2$ ($8$-site) supercell; $4$-site rectangular unit cells violate Klein symmetry on $(x, y)$ bonds.

<details class="seminar-appendix-drawer" id="appendix-d-numerics-and-formalization" markdown="1">
<summary>Appendix D — Finite-Volume Proofs, Numerical Benchmark Anchors, and Algebraic Verification Targets</summary>

### D.1 Finite-torus gauge-matter parity and Klein four-sublattice cohomology

On an $L_1 \times L_2$ periodic honeycomb torus with bipartite links $\hat{u}_{ij}^\alpha = \mathrm{i}\gamma_i^\alpha\gamma_j^\alpha$ and non-local matter parity $\hat{\pi}_{\mathrm{matter}}$, reordering Majorana strings establishes the Pedrocchi–Chesi–Loss / Zschocke–Vojta parity identity

$$
\begin{aligned}
\prod_{j\in V} D_j
&= (-1)^{\theta(L_1, L_2)}\,\hat{\pi}_{\mathrm{matter}} \\
&\quad \times \prod_{\langle ij\rangle_\alpha \in E} \hat{u}_{ij}^\alpha,
\end{aligned}
$$

where $(-1)^{\theta(L_1, L_2)}$ counts finite-torus permutation inversions. Because $D_j = +1$ physically and $\prod_j D_j |\Psi_{\Omega}\rangle = \operatorname{Pf}(\Omega)|\Psi_{\Omega}\rangle$ on pure Gaussian states, switching torus holonomies flips the admissible matter parity and breaks finite-size spectral twin degeneracies until the $\mathcal{O}(\mathrm{e}^{-L/\xi})$ four-fold $\mathbb{Z}_2$ torus degeneracy emerges as $L \to \infty$.

For the Khaliullin–Chaloupka–Jackeli four-sublattice transformation $U_j = \exp(-\mathrm{i}\pi S_j^a)$ on $\Lambda_a$ ($a \in \{x, y, z\}$), Bravais translations $(\mathbf{a}_1, \mathbf{a}_2)$ project onto the Klein four-group $K_4 = \{0, x, y, z\} \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ via $\varphi(\mathbf{a}_1) = x$, $\varphi(\mathbf{a}_2) = y$, and $\varphi(\mathbf{a}_1 + \mathbf{a}_2) = z \neq 0$. Its invariant translation kernel is $\ker\varphi = 2\mathcal{L}$ (index $4$, minimally the $8$-site $2\times 2$ honeycomb supercell); an index-$2$ rectangular $4$-site cell generated by $(\mathbf{a}_1 + \mathbf{a}_2, \mathbf{a}_1 - \mathbf{a}_2)$ evaluates $\varphi(\mathbf{a}_1 \pm \mathbf{a}_2) = z$ and confines exact periodic Klein duality solely to the $O_Z$-block-diagonal ($z$-axis) sector.

### D.2 Exact finite-cluster and continuum numerical benchmark anchors

Strict epistemic status separation keeps analytical proofs cleanly separated from numerical checks:

- **Pure-Kitaev ground-state energy density ([Exact analytical]):** Using Borwein's $3$-step planar random-walk constant $W_3(1) = 1.574597237551894\dots$, the exact Kitaev energy density is $E_0/N = -\frac{1}{8}W_3(1)\,|K_{\mathrm{spin}}| \approx -0.196825\,|K_{\mathrm{spin}}|$ (or $-0.787299\,|K_{\mathrm{Pauli}}|$ in Pauli units $\boldsymbol{\sigma}_i = 2\mathbf{S}_i$).
- **Periodic $2 \times 2$ honeycomb torus ($N = 8$, isotropic $K_{\mathrm{spin}} = 1$, [Exact finite-cluster ED]):** Exact spin-space diagonalization gives $E_0(\mathbf{d} = +\mathbf{1}) = -\sqrt{3} \approx -1.73205$ in the physical parity sector versus $-1.57313$ with one flipped local parity ($d_0 = -1$), while the unconstrained uniform periodic Gaussian vacuum lies at $\operatorname{Pf}(\Omega) = -1$ and suffers $P_G|\Psi_\Omega\rangle = 0$ until physical parity selection or twisted boundary conditions are enforced.
- **Weak-$[111]$-field continuum elliptic benchmarks vs. many-body benchmarks ($|K_{\mathrm{Pauli}}| = 1$):** Auxiliary KKT sc-MFT freezes gauge Majoranas into rigid flat dimers at excitation energy $2E_g = 4|K|v \approx 2.099463\,|K|$ (**[Exact MF]**, versus the physical two-vison threshold $\Delta_{2v} \approx 0.2633\,|K|$). Exact continuum honeycomb elliptic integration gives auxiliary Pauli susceptibility $\chi_{\mathrm{MF}}^{\mathrm{Pauli}} = 0.753620\,|K|^{-1}$ (**[Exact MF]**, versus $3\times 3$, $N=18$ exact spin diagonalization $\chi_{\mathrm{ED}}^{[111]} = 3.343039\,|K|^{-1}$ **[Exact ED]** and finite-size extrapolation $\chi_{\mathrm{bulk}} \approx 4.11 \pm 0.02\,|K|^{-1}$ **[Finite-size extrapolation]**) and exact continuum auxiliary cubic Dirac gap slope $c_{\mathrm{MF}}^{\mathrm{cont}} = \Delta_{\mathrm{can}}/h^3 = 10.641800\,|K|^{-2}$ (canonical spin-$1/2$ units $21.283600$)—roughly $140\times$ to $320\times$ smaller than exact full-$Q$ two-vison perturbation theory ($1477\text{–}3430\,|K|^{-2}$, **[Controlled perturbative bracket]**).
- **Two-sided variational bracketing ([Exact convex bound]):** Pairing variational Gaussian upper bounds $E_{\mathrm{var}}$ on $\mathrm{OGr}(2N, 4N)$ with convex two-body reduced-density-matrix ($2$-RDM) / sum-of-squares semidefinite programming (SDP) relaxations gives rigorous finite-cluster brackets $E_{\mathrm{SDP}} \le E_0 \le E_{\mathrm{var}}$.

### D.3 Algebraic invariants for formal verification

Because all structural results in Appendices A–D.1 are finite-dimensional algebraic and combinatorial statements with explicit hypotheses, each maps directly onto an independent machine-checkable theorem with an explicit non-vacuity witness:

| Structural Result | Algebraic Setting | Core Identity & Non-Vacuity Witness |
| --- | --- | --- |
| Cartan weights (Appendix A.1) | $\mathfrak{su}(2) \to \mathfrak{so}(M)$ spinor weights | Prove $m_S = n_S - n_{S+1}$ and verify $W_{3/2}^{\mathbb{R}}$ ($M=8$) with $m_1 = m_{1/2} = 0$. |
| Composite partons (Appendix A.1) | $\mathrm{Cl}_{8S,0}(\mathbb{R})$ giant partons $\Gamma^\mu$ | Prove $(\Gamma^\mu)^2 = \mathbf{1}$ and $\Gamma^\mu\Gamma^\nu = (-1)^{2S}\Gamma^\nu\Gamma^\mu$ for all $2S \ge 1$. |
| Covering centers (Appendix A.2) | $\mathrm{SO}(M)$ vs. $\mathrm{PSO}(M)$ | Prove $Z(\mathrm{SO}(2n)) = \{\pm\mathbf{1}_{2n}\}$, $Z(\mathrm{PSO}(2n)) = \{1\}$ ($n \ge 2$), and $Z(\mathrm{SO}(2n+1)) = \{+\mathbf{1}\}$. |
| Compression sequence (Appendix B.1) | Split $*$-algebra compression | Verify $\iota^\dagger\iota = \mathbf{1}$, $P_G \in Z(\mathcal{B}_{\mathrm{inv}})$, $\mathcal{B}_{\mathrm{inv}}/\mathcal{I}_{\mathrm{unphys}} \cong \mathcal{A}_{\mathrm{spin}}$, and $\operatorname{cof}(C) = C$. |
| Ghost witness (Appendix B.2) | Grassmannian null norm | Construct explicit $\Omega \in \mathrm{OGr}(8,16)$ with $\Omega_{jj}=0$, $\operatorname{Pf}(\Omega)=+1$, and $P_G|\Psi_\Omega\rangle = 0$. |
| $2\mathrm{PI}$ Euler term (Appendix C.2) | Degree-$r$ Pfaffian homogeneity | Prove $-\frac{1}{4}\operatorname{Tr}(\mathbf{A}^{(r)}\Omega) = r E^{(r)}(\Omega) \implies E_{\mathrm{const}} = -\sum_{r\ge 2}(r-1)E^{(r)}$. |
| Torus parity & Klein (Appendix D.1) | Finite graph cohomology | Prove $\ker(\mathcal{L} \twoheadrightarrow K_4) = 2\mathcal{L}$ and finite-torus parity sign identity. |

</details>

## References {#references}

- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- J. Chaloupka, G. Jackeli, and G. Khaliullin, *Kitaev–Heisenberg model on a honeycomb lattice: Possible exotic phases in iridium oxides $A_2\mathrm{IrO}_3$*, Phys. Rev. Lett. **105**, 027204 (2010), [arXiv:1004.2964](https://arxiv.org/abs/1004.2964).
- F. L. Pedrocchi, S. Chesi, and D. Loss, *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414 (2011), [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
- J. M. Borwein, A. Straub, J. Wan, and W. Zudilin, *Densities of short uniform random walks*, Canad. J. Math. **64**(5), 961–990 (2012), [arXiv:1103.2995](https://arxiv.org/abs/1103.2995).
- F. Zschocke and M. Vojta, *Physical states and finite-size effects in Kitaev's honeycomb model: Bond disorder, spin vacancies, and NMR line shape*, Phys. Rev. B **92**, 014403 (2015), [arXiv:1502.03063](https://arxiv.org/abs/1502.03063).
