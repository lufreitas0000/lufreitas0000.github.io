---
id: "kmf-foundations-part6-symmetry-rpa-and-multicell"
title: "Majorana Mean-Field Theory (Part 6): Klein Duality, Static RPA, and Multi-Cell Phase Competition"
subtitle: "Why the primitive two-site cell misses finite-q order, exact four-sublattice Klein duality, the polarized -J > 0 gauge-stability surface, first-order RPA preemption, and projection reversals along the alpha-RuCl3 ray"
date: "2026-12-02"
revised_at: "2026-12-06"
order: 96
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–7)"
prerequisites: "Parts 1–5: Majorana sc-MFT equations, KKT min-max geometry, and the positive-weight Gutzwiller projection gate."
conventions: "Canonical spin-1/2 J-K-Gamma-Gamma'-h honeycomb Hamiltonian H_spin = sum_{<ij>_c} S_i^T J_c^spin S_j - sum_i h_spin . S_i bridged identically to internal Pauli units via J_c^spin = 4 J_c^Pauli and h_spin = 2 h_Pauli (FM pure Kitaev K_Pauli = -1 corresponds to K_spin = -4). Intensive energies per site E/N are identical in both descriptions; parameter rays below quote Pauli couplings alongside spin-1/2 equivalents."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "klein-duality"
  - "rpa-susceptibility"
  - "phase-diagrams"
  - "quantum-spin-liquids"
keywords:
  - "four-sublattice Klein duality"
  - "polarized gauge stability"
  - "momentum-resolved static RPA"
  - "multi-cell supercells"
  - "first-order RPA preemption"
  - "alpha-RuCl3 ray"
  - "leakage-asymmetry projection reversal"
figures:
  - src: "../../assets/img/gallery/feed/kmf-klein-rpa-and-multicell-phases.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the Kitaev-Heisenberg circle with four-sublattice Klein duality arcs pairing Neel with Zigzag and FM with Stripy plus supercell wavevector mapping, and (b) the alpha-RuCl3-inspired K-Gamma-Gamma' ray comparing static spin and full Hartree-Fock RPA softening against first-order Zigzag preemption and the large Gutzwiller projection reversal separating product Zigzag from projected Gamma-QSL and exact N=12 ED"
    caption: "Multi-cell phase diagnostics in extended Kitaev magnets: (a) exact four-sublattice Klein duality locks competing magnetic sectors across the Kitaev–Heisenberg circle to machine precision; (b) along the $\\alpha\\text{-RuCl}_3$-inspired ray ($K = -1$, $\\Gamma' = -0.10$), first-order Zigzag preempts local $M$-point RPA at $\\Gamma = 0.40$, yet exact Gutzwiller projection lowers the entangled $\\Gamma$-QSL by $-0.54$ to $-0.66$ per site upon removing unphysical occupancy ($-0.44$ to $-0.55$ per site below product Zigzag)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 6 of the Majorana sc-MFT series: moving beyond the two-site unit cell using three a priori diagnostics (exact four-sublattice Klein duality, the polarized -J > 0 gauge-stability criterion, and momentum-resolved static RPA), documenting first-order transitions that preempt local RPA, and quantifying multi-cell Gutzwiller projection reversals across Kitaev-Heisenberg, K-Gamma, alpha-RuCl3, and directional-field slices."
---

At the pure Kitaev point, Lieb's flux theorem pins the ground state into a uniform zero-flux sector that fits seamlessly inside a two-site primitive honeycomb cell. Once realistic Heisenberg ($J$) and symmetric off-diagonal ($\Gamma, \Gamma'$) exchanges enter, however, competing magnetic and valence-bond states prefer larger repeating tilings: alternating ferromagnetic chains (Zigzag, $4$ sites, wavevector $\mathbf{M}$), parallel ferromagnetic stripes (Stripy, $4$ sites, $\mathbf{M}$), or coplanar $120^\circ$ spirals and Kekulé hexagon patterns ($6$ sites, wavevector $\mathbf{K}$).

Forcing self-consistent mean-field theory onto a two-site cell is like inspecting a checkerboard through a keyhole that reveals only one black-and-white pair: every state that breaks primitive lattice translations is excluded by construction, artificially inflating the apparent stability window of the uniform spin liquid. To map extended $J\text{--}K\text{--}\Gamma\text{--}\Gamma'\text{--}\mathbf{h}$ phase diagrams systematically without blind brute-force searching, we combine five translationally invariant honeycomb supercells ($2$-, $4$-, $6$-, $8$-, and $18$-site, verified to match primitive two-site energies and folded Bloch spectra to $\le 2.0\times 10^{-15}$) with three *a priori* diagnostics and the positive-weight Gutzwiller gate from Part 5.

## 1. Exact four-sublattice Klein duality as a symmetry oracle {#klein-duality}

Consider the generic nearest-neighbor $J\text{--}K\text{--}\Gamma\text{--}\Gamma'\text{--}\mathbf{h}$ Hamiltonian on the honeycomb lattice (Rau–Lee–Kee 2014; Winter et al. 2017; Trebst & Hickey 2022), written in Pauli units on each $z$-bond as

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

with $x$- and $y$-bonds generated by cyclic permutations of $(x, y, z)$.

On the pure Kitaev–Heisenberg circle ($\Gamma = \Gamma' = 0$, $\mathbf{h} = \mathbf{0}$, parameterized by $J = \cos\phi$, $K = \sin\phi$), partitioning the honeycomb into four sublattices $\mathcal{T} \in \{\mathrm{I}, \mathrm{X}, \mathrm{Y}, \mathrm{Z}\}$ and applying site-dependent $\pi$ spin rotations $\mathbf{O}_{\mathrm{I}} = \mathbf{1}$, $\mathbf{O}_{\mathrm{X}} = \operatorname{diag}(1,-1,-1)$, $\mathbf{O}_{\mathrm{Y}} = \operatorname{diag}(-1,1,-1)$, $\mathbf{O}_{\mathrm{Z}} = \operatorname{diag}(-1,-1,1)$ produces an **exact unitary equivalence** (Kimchi & Vishwanath 2014; Chaloupka & Khaliullin 2015):

$$
\hat{H}_{\mathrm{KH}}(K, J) \;\longleftrightarrow\; \hat{H}_{\mathrm{KH}}(K + 2J, -J).
$$

In the four-Majorana quartet $\gamma_i = (\gamma_i^0, \gamma_i^x, \gamma_i^y, \gamma_i^z)^T$, this rotation lifts directly to $Q_{\mathcal{T}(i)} = \operatorname{diag}(1, \mathbf{O}_{\mathcal{T}(i)}) \in \mathrm{SO}(4)$, preserving every local parity $D_i$ and pairing phases across the entire circle:

$$
\mathrm{FM} \longleftrightarrow \mathrm{Stripy},
\qquad
\text{Néel} \longleftrightarrow \mathrm{Zigzag},
\qquad
\text{QSL} \longleftrightarrow \text{QSL}.
$$

In particular, the $\mathrm{SU}(2)$-symmetric Heisenberg points ($\phi = 0^\circ, 180^\circ$) map to two exact hidden-$\mathrm{SU}(2)$ points at $\phi_{\mathrm{Zigzag}} = \arctan(-2) \approx 116.565^\circ$ and $\phi_{\mathrm{Stripy}} = \pi + \arctan(-2) \approx 296.565^\circ$.

**A subtle geometric boundary effect:** Because the four-sublattice Klein tiling has lattice period $(2\mathbf{a}_1, 2\mathbf{a}_2)$, it fits with **zero boundary twist** inside the $8$-site $2\times 2$ supercell, where Klein duality holds to $\le 6.66\times 10^{-16}$ in energy and $\le 1.11\times 10^{-15}$ in Bloch spectrum for *arbitrary* spin orientations across all $40$ sampled circle angles. Inside the smaller $4$-site rectangular cell ($\mathbf{A}_1 = \mathbf{a}_1$, $\mathbf{A}_2 = 2\mathbf{a}_2 - \mathbf{a}_1$), translating by $\mathbf{A}_1$ permutes $\mathrm{I} \leftrightarrow \mathrm{Z}$ and $\mathrm{X} \leftrightarrow \mathrm{Y}$, introducing an exact $\mathbf{O}_Z$ quasi-periodic boundary twist. Duality on the $4$-site cell therefore holds to machine precision if and only if the state is $\mathbf{O}_Z$-block-diagonal (such as $z$-FM, $z$-Néel, $z$-Stripy, $z$-Zigzag, and uniform QSL), and incurs an $\mathcal{O}(1)$ twist mismatch on $[111]$-tilted states unless lifted to the $2\times 2$ supercell.

At the hidden-$\mathrm{SU}(2)$ Stripy anchor ($\phi = 296.565^\circ$), the $4$-site Stripy product state ($w = 1$) achieves $E_{\mathrm{PAV}} = E_{\mathrm{VAP}} = E_{\mathrm{ED}} = -0.670820$ per site identically on both $N = 8$ and $N = 12$ periodic tori—$0.116$ per site below the blind two-site cell ($-0.554938$) and well below the projected two-site spin liquid ($0.0000$ on $N = 8$, $-0.0071$ on $N = 12$).

## 2. Exact polarized KKT stability: why $-\mathbb{J} \succ 0$ beats $\det\mathbb{J} < 0$ {#polarized-stability}

For any uniform site-factorized polarized state ($\mathsf{U}_{ij} = \mathbf{0}$), summing the symmetric exchange tensors over the three bonds meeting a vertex defines the coordination matrix $\mathbb{J} = \sum_{c\in\{x,y,z\}} \frac{1}{2}(\mathbf{J}_c + \mathbf{J}_c^T)$. For isotropic $(J, K, \Gamma, \Gamma')$, its exact eigenvalues are

$$
\operatorname{spec}(\mathbb{J})
= \bigl\{\,3J + K + 2\Gamma + 4\Gamma',\;
3J + K - \Gamma - 2\Gamma'\;\text{(two-fold)}\,\bigr\}.
$$

At the KKT saddle ($\mathbf{g} = \mathbf{0}$), eliminating the Hubbard–Stratonovich gauge profile fixes $\boldsymbol{\lambda}^*(\mathbf{g}) = -\mathbf{h} + \mathbb{J}(\mathbf{m} - \mathbf{g})$ (reducing to $\boldsymbol{\lambda}_{\mathrm{pol}} = -\mathbf{h}_{\mathrm{eff}} = -\mathbf{h} + \mathbb{J}\mathbf{m}$ in canonical spin-$1/2$ units at $\mathbf{g} = \mathbf{0}$) and splits the quadratic energy cleanly between physical spin and unphysical gauge fluctuations (whereas holding $\boldsymbol{\lambda}_{\mathrm{pol}}$ fixed gives the opposite $+\frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}$ curvature):

$$
f_{\mathrm{elim}}(\mathbf{m}, \mathbf{g})
\equiv f\bigl(\mathbf{m}, \mathbf{g}; \boldsymbol{\lambda}^*(\mathbf{g})\bigr)
= \frac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m} - \mathbf{h}^T\mathbf{m}
  - \frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}.
$$

Local stability against unphysical gauge fluctuations around $\mathbf{g} = \mathbf{0}$ therefore requires strict positive-definiteness of $-\mathbb{J}$, not merely a negative determinant:

$$
-\mathbb{J} \succ 0
\;\Longleftrightarrow\;
3J + K < 0
\quad\text{and}\quad
(3J + K) - 2\Gamma' < \Gamma < -\frac{1}{2}(3J + K) - 2\Gamma'.
$$

This distinction is sharp and directly verifiable. At $K_{\mathrm{Pauli}} = -1, J = \Gamma' = 0$, the exact open gauge-stability window is $\Gamma \in (-1.0, +0.5)$: the $[111]$ eigenvalue $-(K_{\mathrm{spin}} + 2\Gamma_{\mathrm{spin}})$ hits $0.00000$ identically at $\Gamma = +0.50$ ($\Gamma_{\mathrm{spin}} = +2.0$) and turns negative above it ($-0.40$ at $0.55$, $-0.80$ at $0.60$). Stepping below the lower boundary to $\Gamma = -1.2$ ($\Gamma_{\mathrm{spin}} = -4.8$) gives $\operatorname{spec}(-\mathbb{J}_{\mathrm{spin}}) = \{+13.6, -0.8, -0.8\}$ ($\{+3.4, -0.2, -0.2\}$ in Pauli units), which still satisfies $\det\mathbb{J} < 0$ even though $-\mathbb{J}$ has **two unstable negative eigenvalues**—proving that testing $\det\mathbb{J} < 0$ alone is mathematically unsound. Equally important for solver hygiene, initializing $\boldsymbol{\lambda}_i = -\mathbf{h}_{\mathrm{eff},i}$ applies only to aligned local minima ($\mathbf{m}_i\cdot\mathbf{h}_{\mathrm{eff},i} > 0$); applying it to anti-aligned maxima drives iterates into an unphysical $D_i = -1$ runaway saddle.

## 3. Momentum-resolved static RPA $\chi_{\mathrm{MF}}(\mathbf{q})$ and first-order preemption {#static-rpa}

To predict which enlarged supercell is needed before running dense sweeps, we linearize the KKT self-consistency map around the converged two-site QSL state $\Omega^{(0)}(\mathbf{k})$. Projecting the bare static Kubo–Lehmann particle–hole bubble onto the gauge-neutral tangent plane gives $\chi_0^{\mathrm{KKT}}(\mathbf{q})$ and the Hermitian fluctuation Hessian

$$
\mathcal{H}_{\mathrm{fluct}}(\mathbf{q}) = \mathbf{1} + S(\mathbf{q})\,\mathcal{W}(\mathbf{q})\,S(\mathbf{q}),
$$

verified against direct finite-difference response calculations to $2.11\times 10^{-8}$ at $\Gamma$, $2.70\times 10^{-12}$ against folded four-site finite differences at $\mathbf{M}$, and $< 10^{-12}$ under $C_3$ and inversion symmetries. Splitting the interaction kernel $\mathcal{W}(\mathbf{q})$ into the **spin-only (Hartree + KKT)** channel versus the **full (Hartree + Fock + KKT)** channel cleanly separates magnetic ordering instabilities from valence-bond instabilities, mapping the softest wavevector $\mathbf{q}^* = \arg\min_{\mathbf{q}}\lambda_{\min}(\mathcal{H}_{\mathrm{fluct}}(\mathbf{q}))$ directly onto the minimal unit cell ($\Gamma \to 2$-site, $\mathbf{M} \to 4$-site/$2\times 2$, $\mathbf{K} \to 6$-site $\sqrt{3}\times\sqrt{3}$/$3\times 3$).

Where static RPA detects genuine continuous softening, enlarged supercells deliver verified projected energy gains. Along the pure $K$–$\Gamma$ slice ($K_{\mathrm{Pauli}} = -1, \Gamma' = 0$) at negative $\Gamma$, both spin and full RPA cross zero at $\mathbf{q}^* = \mathbf{K}$ near $\Gamma = -0.40$ ($\lambda_{\min}^{\mathrm{spin}} = -0.00357$, $\lambda_{\min}^{\mathrm{full}} = -0.00489$). Under exact Gutzwiller projection on the commensurate $N = 6$ ($\sqrt{3}\times\sqrt{3}$) cluster, six-site VAP states strictly beat the projected two-site spin liquid throughout the entire RPA-softened window:

- $\Gamma = -0.40$: $-1.3554$ (6-site VAP) vs. $-1.3364$ (projected 2-site QSL), vs. $-0.9000$ (classical FM);
- $\Gamma = -0.50$: $-1.5183$ vs. $-1.5064$, vs. $-1.0000$ (FM);
- $\Gamma = -0.60$: $-1.6780$ vs. $-1.6713$, vs. $-1.1000$ (FM).

**What static RPA structurally cannot see:** Because $\mathcal{H}_{\mathrm{fluct}}(\mathbf{q})$ measures only local second derivatives around the uniform spin-liquid saddle, **strongly first-order level crossings routinely preempt the RPA zero** while $\lambda_{\min} > 0$ everywhere in the Brillouin zone. Multi-cell sweeps expose three concrete instances:

1. **Pure $K$–$\Gamma$ ($\Gamma < 0$):** Uniform $[111]$ FM ($-0.8500$) drops below unprojected two-site QSL ($-0.8434$) at $\Gamma = -0.35$, while static RPA stays strictly positive ($\lambda_{\min} = +0.0758$).
2. **$\alpha$-$\mathrm{RuCl}_3$-inspired ray ($K = -1, \Gamma' = -0.10$):** Tilted $a\text{--}c$-plane Zigzag ($-0.8589$) crosses below unprojected two-site QSL ($-0.8408$) first-order at $\Gamma = +0.40$, well ahead of the $M$-point spin-RPA zero at $\Gamma \approx 0.54$.
3. **Pure Kitaev directional fields ($K = -1$):** Unprojected two-site sc-MFT jumps first-order to polarized FM near $h_c^{\mathrm{MF}} \approx 0.332$ along $[111]$, $[110]$, and $[001]$ even though static RPA stays strongly positive ($\lambda_{\min} \ge +0.445$ at $h = 0.38$).

Static RPA is therefore an essential supercell selector, never a standalone substitute for multi-basin enlarged-cell seeding.

## 4. Leakage-asymmetry reversals along the $\alpha$-$\mathrm{RuCl}_3$ ray and directional fields {#rucl3-reversals}

Combining enlarged supercells with the positive-weight Gutzwiller gate of Part 5 across $N = 6, 8, 12$ periodic clusters uncovers dramatic projection reversals wherever entangled spin liquids compete with factorized magnetic product states:

- **$\alpha$-$\mathrm{RuCl}_3$-inspired ray ($K_{\mathrm{Pauli}} = -1, \Gamma' = -0.10, \Gamma \in [0, +0.65]$):** At the unprojected level, $4$-site Zigzag overtakes the uniform spin liquid at $\Gamma = 0.40$, while at $\Gamma \ge 0.45$ the six-site Kekulé-O ghost plaquette from Part 5 appears and is rejected ($w_{\mathrm{hex}} \le 1.1\times 10^{-16}$). Once exact $P_G$ projection is applied, however, factorized Zigzag ($w = 1$) remains pinned at $E_{\mathrm{PAV}}^{\mathrm{ZZ}} = -0.9774$ ($\Gamma = 0.55$) and $-1.0604$ ($\Gamma = 0.65$), whereas removing the $\sim 50\%$ unphysical occupancy of the entangled $\Gamma$-QSL drops its energy by **$-0.54$ to $-0.66$ per site**:
  - At $\Gamma = 0.55$: $E_{\mathrm{VAP}}^{\mathrm{QSL}} = -1.4711$ ($N = 8$, exact ED $-1.5961$) and $-1.4163$ ($N = 12$, exact ED $-1.4981$).
  - At $\Gamma = 0.65$: $E_{\mathrm{VAP}}^{\mathrm{QSL}} = -1.6089$ ($N = 8$) and $-1.5561$ ($N = 12$, within $4.7\%$ of exact ED $-1.6323$).
  - Comparing an *unprojected* Zigzag or an unentangled product Zigzag against a *projected* QSL therefore inverts the physical phase balance; reliable Zigzag–QSL boundaries in $K\text{--}\Gamma\text{--}\Gamma'$ models require projecting *entangled* magnetically ordered ansätze alongside the spin liquid (Wang–Normand–Liu 2019).
- **Directional magnetic fields ($\mathbf{h} \parallel [111], [110], [001]$):** Across $48$ audited $N = 8$ points and $30$ audited $N = 12$ points, $100\%$ obey $E_{\mathrm{ED}} \le E_{\mathrm{VAP}} \le E_{\mathrm{PAV}}$ with $\max|\mathbf{q}_j| \le 9.99\times 10^{-11}$. For pure ferromagnetic Kitaev ($K = -1$), exact projection shifts the polarization threshold upward by $+30\text{--}40\%$ from $h_c^{\mathrm{MF}} \approx 0.332$ into $h_c^{\mathrm{proj}} \approx 0.45\text{--}0.50$ (for example, at $h = 0.38$ on $N = 12$, $E_{\mathrm{VAP}} = -1.0043$ along $[111]$, $-0.9849$ along $[110]$, and $-1.0020$ along $[001]$ vs. polarized FM $-0.8800$). Turning on $\Gamma = +0.30, \Gamma' = -0.10$ adds a $+\frac{1}{2}(2\Gamma + 4\Gamma') = +0.10/\text{site}$ penalty to $[111]$ polarization, keeping $[111]$ in the projected QSL up to $h = 0.60$ ($-1.1794$ vs. FM $-1.0000$) while making $[110]$ and $[001]$ easy-plane directions—including a soft $[110]$ static-RPA instability crossing zero at $h = 0.38$ ($\lambda_{\min} = -0.0219$).

| Diagnostic / Finding | Epistemic Status | Verified Anchor & Scope |
| --- | --- | --- |
| Multi-cell folding ($4, 6, 8, 18$-site) & 4-sublattice Klein duality | Proved exact algebraic/unitary theorems | $\le 2.0\times 10^{-15}$ folding; $\le 6.66\times 10^{-16}$ Klein across $40$ angles ($2\times 2$, $4$-site $\mathbf{O}_Z$, $N=8$ ED) |
| Polarized KKT multiplier & $-\mathbb{J} \succ 0$ vs. $\det\mathbb{J} < 0$ | Proved exact Gaussian stability law | Exact zero at $\Gamma = +0.50$; explicit $\det\mathbb{J} < 0$ indefinite witness at $(K=-1, \Gamma=-1.2)$ |
| Static RPA $\mathcal{H}_{\mathrm{fluct}}(\mathbf{q})$ softening & first-order preemption | Exact linear response within unprojected 2-site sc-MFT | FD match $2.1\times 10^{-8}$ ($\Gamma$), $2.7\times 10^{-12}$ ($M$); 1st-order preemptions on pure $K\text{--}\Gamma$, $\alpha\text{-}\mathrm{RuCl}_3$, and directional-field slices |
| Multi-cell PAV/VAP reversals ($N = 6, 8, 12$) | Exact finite-cluster variational upper bounds | $100\%$ $E_{\mathrm{ED}} \le E_{\mathrm{VAP}} \le E_{\mathrm{PAV}}$ sandwiches; thermodynamic-limit VMC remains open |

Even in the simplest limit of all—the pure Kitaev spin liquid in a *weak* $[111]$ magnetic field—auxiliary mean-field theory conceals a striking quantitative paradox. Part 7 solves the weak-field sc-MFT equations in exact closed form to 15 digits and exposes that paradox cleanly.

## References

- Rau, J. G., Lee, E. K.-H., and Kee, H.-Y. (2014), *Generic spin model for the honeycomb iridates beyond the Kitaev limit*, Phys. Rev. Lett. **112**, 077204.
- Kimchi, I., and Vishwanath, A. (2014), *Kitaev–Heisenberg models for iridates on the triangular, hyperkagome, kagome, fcc, and pyrochlore lattices*, Phys. Rev. B **89**, 014414.
- Chaloupka, J., and Khaliullin, G. (2015), *Hidden symmetries of the extended Kitaev–Heisenberg model*, Phys. Rev. B **92**, 024413.
- Winter, S. M., Tsirlin, A. A., Daghofer, M., van den Brink, J., Singh, Y., Gegenwart, P., and Valentí, R. (2017), *Models and materials for generalized Kitaev magnetism*, J. Phys.: Condens. Matter **29**, 493002.
- Wang, J., Normand, B., and Liu, Z.-X. (2019), *One proximate Kitaev spin liquid in the $K$-$J$-$\Gamma$ model on the honeycomb lattice*, Phys. Rev. Lett. **123**, 197201.
- Trebst, S., and Hickey, C. (2022), *Kitaev materials*, Phys. Rep. **950**, 1–37.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Part 2: HS Path Integrals & Grassmannian](../../seminars/non-integrable-kitaev-layer/scmft-part2-hs-and-grassmannian.html) · [Part 3: KKT Constraints & Lift Selection](../../seminars/non-integrable-kitaev-layer/scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers & Certificates](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · [Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · **Part 6 (this post)** · [Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).<br>**Related concept notes:** [Klein Four-Sublattice Duality](klein-duality.html) · [Plücker Simple Bivectors and Whitney $K_3 / K_{1,3}$ Graphs](plucker-simple-bivectors-and-whitney-graphs.html).
