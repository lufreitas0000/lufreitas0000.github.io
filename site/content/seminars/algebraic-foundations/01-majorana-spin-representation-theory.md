---
id: "majorana-spin-representation-theory"
sequence_total: 2
sequence_index: 1
sequence_title: "Parton & Spin-Representation Foundations"
sequence_group: "parton-representation-foundations"
topic_code: "FND-101"
track_id: "algebraic-foundations"
title: "Constructive Representation Theory of Spins in Majorana Fermions"
subtitle: "From local many-body spin Hamiltonians and $O_h$ multipoles to constructive $\\mathrm{Cl}_{4,0}$ and $\\mathrm{Cl}_{6,0}$ Majorana representations"
revised_at: "2026-12-08 15:45 UTC-3"
order: 10
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/Majorana-Spin-Representation-Course_v1.6.pdf"
prerequisites: ""
legacy_redirect_from: "seminars/non-integrable-kitaev-layer/majorana-spin-representation-theory.html"
conventions: "Natural units $\\hbar = k_B = 1$, Einstein summation on Cartesian indices when indicated, and condensed-matter Clifford signature $\\mathrm{Cl}_{M,0}(\\mathbb{R})$ with Hermitian Majoranas $\\gamma_p^\\dagger = \\gamma_p$, $\\{\\gamma_p, \\gamma_q\\} = 2\\delta_{pq}\\mathbf{1}$. Global chirality $D_{2m} = -i^m \\gamma_1\\cdots\\gamma_{2m}$ gives $D_4 = +b^x b^y b^z c$ and $D_6 = +i\\eta^x\\eta^y\\eta^z\\theta^x\\theta^y\\theta^z$. Quadrupole tuple $\\boldsymbol{\\gamma} = (\\eta^x,\\eta^y,\\eta^z,\\theta^x,\\theta^z,\\theta^y)$ satisfies $i\\gamma_1\\cdots\\gamma_6 = -D_6$."
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "scmft-part1-so4-spin-representations"
  - "microscopic-spin-three-halves-quartets-and-materials"
  - "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Chen, Pereira & Balents (2010), Phys. Rev. B 82, 174440"
    url: "https://arxiv.org/abs/1009.5115"
  - label: "Yamada, Oshikawa & Jackeli (2018), Phys. Rev. Lett. 121, 097201"
    url: "https://arxiv.org/abs/1709.05252"
  - label: "de Farias et al. (2020), Phys. Rev. B 102, 075110"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Jin, Natori, Pollmann & Knolle (2022), Nat. Commun. 13, 3813"
    url: "https://arxiv.org/abs/2107.13364"
  - label: "Schaden & Reuther (2023), Phys. Rev. Research 5, 023067"
    url: "https://arxiv.org/abs/2212.07837"
  - label: "Natori, Jin & Knolle (2023), Phys. Rev. B 108, 075111"
    url: "https://arxiv.org/abs/2304.13378"
tags:
  - "quantum-spin-liquids"
  - "representation-theory"
  - "clifford-algebras"
  - "spin-3-2-kitaev"
  - "cubic-symmetry"
keywords:
  - "spin-3/2 multipolar algebra"
  - "Kramers time-reversal Cl(5,0)"
  - "Schaden-Reuther uniqueness theorem"
  - "Dynkin embeddings in su(4)"
  - "Chen-Pereira-Balents hidden SU(2)"
  - "Yamada-Oshikawa-Jackeli SU(4) pi-flux"
  - "3+9+3=15 Master Box integrability"
  - "de Farias quadrupolar QSL and SC Kondo"
figures:
  - src: "../../assets/img/seminars/majorana-spin-cover-art.svg"
    alt: "Minimalist warm-parchment illustration of a single quantum spin on a lattice vertex fractionalizing into four-Majorana and six-Majorana geometric constellations."
    caption: "A localized quantum spin on a lattice vertex fractionalized into four ($S=1/2$) or six ($S=3/2$) Majorana partons."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/majorana-spin-clifford-tetrahedra.svg"
    alt: "Three-panel diagram showing graded slices of Cl(M,0), why adding one spin-singlet Majorana upgrades odd-M non-local algebras to even-M local Fock spaces, and the eight weights of M=6 splitting into two dual inscribed tetrahedra 4 and 4bar."
    caption: "Constructive Clifford architecture: (a) graded vector-space slices of $\\mathrm{Cl}_{M,0}(\\mathbb{R})$; (b) adding one spin-singlet Majorana upgrades non-local odd-$M$ spaces to tensor-product local Fock spaces with commuting chiral projectors $P_\\pm$; (c) the eight weights of $M = 6$ in our Cartan-aligned fermion basis $(d_1, d_2, d_3)$, splitting into two dual inscribed tetrahedra $\\mathbf{4}$ ($D_6 = +1$) and $\\overline{\\mathbf{4}}$ ($D_6 = -1$)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/majorana-spin32-oh-and-box15.svg"
    alt: "Three-panel diagram showing the spin-3/2 symmetry tower from SU(4) through Sp(2) and SU(2) to cubic O_h and D_3d, the 120-degree E_g Majorana triads u^a and v^a, and the 3+9+3=15 integrability master box of Lambda^2(R^6)."
    caption: "From continuous rotational symmetry to honeycomb integrability: (a) symmetry containment $\\mathrm{SU}(2)_{\\mathrm{prin}} \\subset \\mathrm{Sp}(2) \\simeq \\mathrm{Spin}(5) \\subset \\mathrm{SU}(4) \\simeq \\mathrm{Spin}(6)$ branching under $O_h \\supset D_{3d}$; (b) $120^\\circ$ $E_g$ triads $u_\\theta^a$ and $v_\\theta^a$; (c) the $3 + 9 + 3 = 15$ partition of $\\Lambda^2(\\mathbb{R}^6)$ governing pure dipolar, quadrupolar-Kondo, and dipole-octupole honeycomb models."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Constructive seven-chapter monograph progressing from local many-body spin Hamiltonians on a graph through SO(3)/Oh multipoles and t2g Mott origins to Cl(4,0)/Cl(6,0) Majorana representations and exact solvability."
glossary_terms:
  - "majorana-clifford"
  - "gamma8-quartet"
  - "gutzwiller-projection"
  - "low-energy-projection"
  - "schrieffer-wolff"
  - "z2-vison"
  - "octupolar-kondo"
---

A quantum many-body spin system is defined on a finite interaction graph $\Lambda = (V, E)$. To every vertex $v \in V$ we attach the same localized spin-$S$ degree of freedom acting in the fundamental $(2S+1)$-dimensional representation on $\mathcal{H}_v \cong \mathbb{C}^{2S+1}$, forming the global many-body Hilbert space $\mathcal{H}_\Lambda = \bigotimes_{v \in V} \mathcal{H}_v$ and its net of local observable algebras $\mathcal{A}_X = \bigotimes_{v \in X} \mathcal{B}(\mathcal{H}_v)$ for finite subsets $X \subset V$. Dynamics are generated by a local Hamiltonian summed over finite subsets of the graph,

$$
H = \sum_{X \subset V} h_X = \sum_{v \in V} h_v^{(1)} + \sum_{\langle u, v \rangle \in E} h_{uv}^{(2)} + \sum_{\langle u, v, w \rangle} h_{uvw}^{(3)} + \cdots,
$$

decomposing naturally into one-body terms (Zeeman fields and crystal-field anisotropies), two-body bond interactions (Heisenberg, Kitaev, and higher multipolar exchange), and three-body terms (chiral scalar spin products and ring exchange).

When frustrated two-body and three-body interactions prevent conventional magnetic ordering, solving $H$ directly in the physical spin basis becomes analytically intractable. To expose emergent quasiparticles and gauge fields, we *fractionalize* each spin operator into auxiliary **partons**—either bosonic or fermionic, and here Hermitian Majorana fermions. Viewed through general representation theory, fractionalization embeds the physical spin algebra into a more general representation acting on an auxiliary Hilbert space $\mathcal{H}_{\mathrm{ext}}$ distinct from $\mathcal{H}_\Lambda$, paired with a local projection back onto physical states.

Our goal is always the full many-body Hamiltonian $H$, never an isolated spin in vacuum. Yet because spin operators are the fundamental generators of spatial rotations, understanding the structure of one-body and two-body interactions immediately forces us to classify local operators under continuous $\mathrm{SO}(3)$ rotations and discrete crystal point groups such as the octahedral group $O_h$. We therefore proceed constructively from the ground up: beginning with a single spin site at a time, advancing to two-body bonds and three-body couplings, and finally assembling the full many-body lattice Hamiltonian.

## 1. Physical rotations and multipolar operator algebras {#rotations-multipoles}

Before introducing crystal lattices or partons, consider one isolated quantum spin-$S$ moment acting on $\mathbb{C}^{2S+1}$. Physical rotations act on states via unitary matrices $U(\boldsymbol{\theta}) = \exp(-\mathrm{i}\boldsymbol{\theta}\cdot\mathbf{J}) \in \mathrm{SU}(2)$ and on operators via adjoint $\mathrm{SO}(3)$ conjugation $U(\boldsymbol{\theta}) \mathcal{O} U(\boldsymbol{\theta})^\dagger$, generated infinitesimally by $\ell^a(\mathcal{O}) = -\mathrm{i}[J^a, \mathcal{O}]$.

By Clebsch–Gordan decomposition (**[Theorem]**), the full traceless Hermitian operator space $\mathrm{i}\mathfrak{su}(2S+1)$ of dimension $(2S+1)^2 - 1$ branches into integer-rank spherical tensor irreps:

$$
V_S \otimes \overline{V_S} = \bigoplus_{k=0}^{2S} V_k, \qquad \dim\bigl[\mathrm{i}\mathfrak{su}(2S+1)\bigr] = \sum_{k=1}^{2S} (2k+1).
$$

- **Spin-$1/2$ ($2S+1=2$):** $V_{1/2}\otimes \overline{V_{1/2}} = V_0 \oplus V_1$. All $2^2 - 1 = 3$ traceless observables are already exhausted by the three time-reversal-odd ($\mathcal{T}$-odd) magnetic dipoles $J^a = \frac{1}{2}\sigma^a$. No quadrupoles or octupoles can exist.
- **Spin-$3/2$ ($2S+1=4$):** $V_{3/2}\otimes \overline{V_{3/2}} = V_0 \oplus V_1 \oplus V_2 \oplus V_3$. The $4^2 - 1 = 15$ traceless Hermitian multipoles split by rank and antiunitary time reversal ($\mathcal{T}^2 = -\mathbf{1}_4$) into **three $\mathcal{T}$-odd dipoles** ($V_1$: $J^x, J^y, J^z$), **five $\mathcal{T}$-even electric quadrupoles** ($V_2$: $O_{yz}, O_{zx}, O_{xy}, O_{3z^2-r^2}, O_{x^2-y^2}$), and **seven $\mathcal{T}$-odd magnetic octupoles** ($V_3$: $T^{xyz}$, $\mathbf{T}_{\Gamma_4}$, $\mathbf{T}_{\Gamma_5}$).

Normalizing every multipole uniformly to $\mathrm{Tr}(\mathcal{O}^2) = 4$ (so $\hat{T}_{\Gamma_4}^a = \frac{2}{\sqrt{5}}T_{\Gamma_4}^a$ alongside $\mathrm{Tr}((J^a)^2)=5$, $\mathrm{Tr}(O_\mu^2)=\mathrm{Tr}((T^{xyz})^2)=\mathrm{Tr}((T_{\Gamma_5}^a)^2)=4$) makes two-site $\mathrm{SO}(3)$ Casimir invariants transparent (**[Theorem]**): any $\mathrm{SO}(3)$-symmetric bond Hamiltonian spans only $\mathbf{J}_i\cdot\mathbf{J}_j$, $(\mathbf{J}_i\cdot\mathbf{J}_j)^2$, and $(\mathbf{J}_i\cdot\mathbf{J}_j)^3$, whereas anisotropy allows quadratic cross-couplings between irreps of identical $O_h$ parity and matching $\mathcal{T}$-sign. A generic single-rank bond $K_1 J_i^z J_j^z$ or $K_2 T_{\Gamma_4,i}^z T_{\Gamma_4,j}^z$ already mixes multiple tensor sectors cleanly, yet still leaves interactions far away from free-fermion decoupling without crystal-field and microscopic guidance.

## 2. Octahedral symmetry and the physical $\Gamma_8^+$ quartet {#octahedral-symmetry}

Placing a spin-$3/2$ ion inside a regular octahedral ligand cage lowers continuous $\mathrm{SO}(3)$ symmetry to the proper cubic group $O$ ($|O|=24$) and double group $O^*$ ($|O^*|=48$, with spatial inversion $\mathcal{I}$ leaving axial multipoles $\mathcal{I}$-even so irreps acquire subscript $g$). Evaluating the $\SU(2)$ character formula $\chi_S(\alpha) = \frac{\sin((S+1/2)\alpha)}{\sin(\alpha/2)}$ across the eight conjugacy classes of $O^*$ verifies exact irreducibility (**[Theorem]**):

$$
\frac{1}{48}\sum_{g \in O^*} |\chi_{3/2}(g)|^2 = 1 \quad\Longrightarrow\quad \left.V_{3/2}\right|_{O_h^*} \simeq \Gamma_8^+ \;\text{ (faithful 4D quartet)}.
$$

Simultaneously, the $15$ multipoles branch under $\mathrm{SO}(3)\downarrow O_h$ via $\langle \chi, \chi_\mu\rangle_O = \frac{1}{24}\sum_C |C|\chi(C)\chi_\mu(C)$:

- $V_1 \to \Gamma_4$ ($3$ dipoles $J^a$, $C_{4z}(J^z)=+J^z$, $C_{4z}(J^x)=+J^y$);
- $V_2 \to \Gamma_3(E_g) \oplus \Gamma_5(T_{2g})$ ($2$ diagonal quadrupoles $O_{3z^2-r^2}, O_{x^2-y^2}$ plus $3$ off-diagonal quadrupoles $O_{yz}, O_{zx}, O_{xy}$ obeying $C_{4z}(O_{yz})=-O_{zx}, C_{4z}(O_{zx})=+O_{yz}, C_{4z}(O_{xy})=-O_{xy}$);
- $V_3 \to \Gamma_2 \oplus \Gamma_4 \oplus \Gamma_5$ (the $\Gamma_2$ scalar $T^{xyz} = \frac{4}{\sqrt{3}}\overline{J^x J^y J^z}$, $3$ $\Gamma_4$ octupoles $T_{\Gamma_4}^a = \frac{5}{3}(J^a)^3 - \frac{41}{12}J^a$, and $3$ $\Gamma_5$ octupoles $T_{\Gamma_5}^a$).

Notice that **even before touching Majorana fermions**, $O_h$ forces the $120^\circ$ $E_g$ structure directly on physical quadrupoles: cyclic $C_{3,[111]}$ permutation cycles $(J^x, J^y, J^z)$, rotating $(O_{3z^2-r^2}, O_{x^2-y^2})$ by $120^\circ$ inside the $E_g$ plane via $\mathbf{u}^z = (0,1)$, $\mathbf{u}^{x,y} = (\pm\frac{\sqrt{3}}{2}, -\frac{1}{2})$ so $(J^\gamma)^2 - \frac{5}{4}\mathbf{1}_4 = u_\gamma^1 O_{x^2-y^2} + u_\gamma^2 O_{3z^2-r^2}$. Separating point-group symmetries sharply avoids symmetry conflation: local cubic crystal fields preserve $O_h$; an ideal honeycomb plane perpendicular to $[111]$ lowers symmetry to $D_{3d}$; an individual $z$-bond shares a perpendicular $[1\bar{1}0]$ twofold axis ($C_{2h}$, reversing the $[111]$ normal while leaving dipolar $\Gamma' = J_i^x J_j^z + J_i^z J_j^x + J_i^y J_j^z + J_i^z J_j^y$ invariant); and a heterostructure substrate lowers $D_{3d} \to C_{3v}$. Crucially, a pure spin-$3/2$ ion ($\mathrm{Cr}^{3+}$ $d^3$) has a half-filled orbital-singlet $t_{2g}^3$ shell, whereas a $d^1$ spin-orbit-entangled $j_{\mathrm{eff}}=3/2$ quartet ($\Gamma_8^+$ from $T_{2g}\otimes\Gamma_6^+ = \Gamma_7^+ \oplus \Gamma_8^+$) mixes spin and orbital angular momenta strongly.

## 3. Microscopic origins in $t_{2g}$ Mott insulators {#microscopic-origins}

Inside an octahedral transition-metal $t_{2g}$ shell ($|yz\rangle, |zx\rangle, |xy\rangle$), projecting the $l=2$ orbital angular momentum obeys the celebrated **T–P isomorphism sign flip** $\mathcal{P}_{t_{2g}}\mathbf{L}\mathcal{P}_{t_{2g}} = -\mathbf{l}_{\mathrm{eff}}$ ($l_{\mathrm{eff}} = 1$). Consequently, the sign of spin–orbit coupling $H_{\mathrm{SOC}} = -\lambda_{\mathrm{SOC}}\,\mathbf{l}_{\mathrm{eff}}\cdot\mathbf{s}$ flips between electron counts (**[Theorem]**):

- **Heavy $d^5$ ($5$ electrons, $1$ hole, e.g. $\alpha\text{-}\mathrm{RuCl}_3$, $\mathrm{Na}_2\mathrm{IrO}_3$):** The effective hole doublet $j_{\mathrm{eff}}=1/2$ sits lowest ($E_{1/2} - E_{3/2} < 0$ in hole picture). Across $90^\circ$ edge-sharing octahedra, interference of the two ligand $d$–$p$–$d$ paths cancels isotropic Heisenberg exchange cleanly in the Jackeli–Khaliullin limit ($K \propto -J_H/U$).
- **Early $d^1$ ($1$ electron, e.g. $\mathrm{Ba}_2\mathrm{YMoO}_6$, $\mathrm{Ba}_2\mathrm{MgReO}_6$, $\alpha\text{-}\mathrm{ZrCl}_3$):** With $\lambda_{\mathrm{SOC}} > 0$, the **four-fold $j_{\mathrm{eff}}=3/2$ quartet** sits lower by $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$. Using the $6\times 4$ Clebsch–Gordan isometry $P_{3/2}: \mathbb{C}^4 \hookrightarrow \mathbb{C}^3_{l=1}\otimes\mathbb{C}^2_{s=1/2}$ yields $P_{3/2}^\dagger(\mathbf{1}_3\otimes\mathbf{s})P_{3/2} = \frac{1}{3}\mathbf{J}$ and $P_{3/2}^\dagger(\mathbf{l}_{\mathrm{eff}}\otimes\mathbf{1}_2)P_{3/2} = \frac{2}{3}\mathbf{J}$—causing the atomic magnetic dipole $\mathbf{M}_{\mathrm{at}} = -\mathbf{l}_{\mathrm{eff}} + 2\mathbf{s}$ to **vanish identically** ($P_{3/2}^\dagger\mathbf{M}_{\mathrm{at}}P_{3/2} = 0$) in an ideal cubic $d^1$ quartet!

Three complementary $d^1$ superexchange mechanisms follow directly from second-order Schrieffer–Wolff perturbation theory $H_{\mathrm{eff}} = -\mathcal{P} H_t \mathcal{Q} (H_0 - E_0)^{-1}\mathcal{Q} H_t \mathcal{P}$:

1. **Chen–Pereira–Balents ($d^1$ fcc double perovskites):** On an $xy$-bond with only $|xy\rangle$ orbital overlap, projecting $\mathbf{S}_{xy} = n_{xy}\otimes\mathbf{s}$ gives $P_{3/2}^\dagger S_{xy}^{x,y}P_{3/2} = -\tilde{n}_{xy}G^{x,y}$ and $P_{3/2}^\dagger S_{xy}^z P_{3/2} = +\tilde{n}_{xy}G^z$, exposing the hidden spin-$1/2$ $\mathrm{SU}(2)$ generator $G^\mu = \frac{7}{6}J^\mu - \frac{2}{3}(J^\mu)^3$ satisfying $[\tilde{n}_{\alpha\beta}, G^\mu]=0$ and global hidden symmetry $[\tilde{\mathcal{H}}_{\mathrm{ex}\text{-}1}, \sum_i G_i^\mu] = 0$.
2. **Yamada–Oshikawa–Jackeli ($\alpha\text{-}\mathrm{ZrCl}_3$ honeycomb edge-sharing $d^1$):** Ligand-mediated hopping across $x,y,z$ bonds projects to literally the negative $\Gamma_5$ quadrupoles $U^\alpha = (-O_{yz}, -O_{zx}, -O_{xy})$, which satisfy the Clifford anticommutators $\{U^\alpha, U^\beta\} = 2\delta^{\alpha\beta}\mathbf{1}_4$ and hexagonal $\pi$-flux identity $(U^x U^y U^z)^2 = -\mathbf{1}_4$. At $J_H = 0$, gauge-transforming away the bond matrices turns $H_{\mathrm{eff}}$ into the exact $\mathrm{SU}(4)$ Heisenberg Kugel–Khomskii model $H_{\mathrm{YOJ}} = \frac{2t^2}{3U}\sum_{\langle ij\rangle} P_{ij}^{\mathrm{SU}(4)}$.
3. **Hund's coupling $J_H$ and $\mathrm{SO}(5)$ reduction:** Projecting the $N=2$ atomic Hubbard–Kanamori interaction onto the $6$-dimensional antisymmetric pair space $(j_{\mathrm{eff}}=3/2)^2$ yields pair channels $U_0 = U + \frac{1}{3}J_H$ ($J_{\mathrm{pair}}=0$) and $U_2 = U - \frac{7}{3}J_H$ ($J_{\mathrm{pair}}=2$, splitting $U_0 - U_2 = \frac{8}{3}J_H$), lowering symmetry from $\mathrm{SU}(4)$ strictly to $\mathrm{SO}(5) \subset \mathrm{SU}(4)$.

Real transition-metal materials sit in an intermediate crystal-field/Hund window containing symmetry-allowed anisotropic dipoles and quadrupoles—never automatically at a free-Majorana fixed point.

## 4. Clifford algebras and constructive Majorana embeddings {#clifford-majoranas}

Why do only $S=1/2$ ($M=4$) and $S=3/2$ ($M=6$) embed cleanly into quadratic Majorana fermions $\mathcal{H}_{\mathrm{ext}} = \mathbb{C}^{2^{M/2}}$?

The key sits inside the local real Clifford algebra $\mathrm{Cl}_{M,0}(\mathbb{R})$ (not $\mathrm{Cl}_{0,M}$ of differential topology). Because inter-site Majoranas anticommute ($\{\gamma_{i,p}, \gamma_{j,q}\} = 0$), single-site spin observables must live in the **even subalgebra** $\mathrm{Cl}_{M,0}^0(\mathbb{R})$ of dimension $2^{M-1}$. Odd $M = 2m+1$ lacks a single-site Fock tensor-product lattice factorization because its central volume product $\tau_i = \mathrm{i}^m\gamma_{i,1}\cdots\gamma_{i,2m+1}$ anticommutes across distinct sites; adding one spin-singlet Majorana ($M=2m$) turns the parity operator $D_{2m} = -\mathrm{i}^m\gamma_1\cdots\gamma_{2m}$ ($D_4 = +b^x b^y b^z c$, $D_6 = +\mathrm{i}\eta^x\eta^y\eta^z\theta^x\theta^y\theta^z$) into a commuting local $\mathbb{Z}_2$ gauge constraint ($[D_i, D_j] = 0$, $D_i^2 = +\mathbf{1}$).

**Why $\mathrm{Cl}_{5,0}$ and $\mathrm{Cl}_{6,0}$ emerge without guesswork for $S=3/2$ (**[Theorem]**):** Any traceless Hermitian $4\times 4$ observable satisfies $\mathcal{T} \Gamma^a \mathcal{T}^{-1} = +\Gamma^a$ (for the $5$ quadrupoles) or $-\Gamma^\mu$ (for the $10$ dipoles+octupoles). Simply taking the anticommutator $\{Q_a, Q_b\}$ of two $\mathcal{T}$-even quadrupoles preserves $\mathcal{T}$ and must map to a symmetric $4\times 4$ matrix; because no nontrivial trace-free combination survives cubic/rotational covariance on the symmetric square of $V_2$, the five quadrupoles $Q_{1..5}$ satisfy $\{Q_a, Q_b\} = 2\delta_{ab}\mathbf{1}_4$ literally—generating $\mathrm{Cl}_{5,0}(\mathbb{R})$ with commutators $\Gamma^{ab}$ closing $\mathfrak{so}(5) \simeq \mathfrak{sp}(2)$! Lifting $Q_a \mapsto \mathrm{i}\xi_a\xi_6$ with one $\mathfrak{so}(5)$ singlet $\xi_6 = \theta^y$ produces $\mathrm{Cl}_{6,0}(\mathbb{R}) \simeq M_4(\mathbb{H})$ ($\dim_\mathbb{R} 64$), whose even subalgebra $\mathrm{Cl}_{6,0}^0(\mathbb{R}) \simeq M_4(\mathbb{C})$ ($\dim_\mathbb{R} 32$) splits upon complexification via $P_\pm = \frac{1}{2}(\mathbf{1}_8 \pm D_6)$ into two Weyl quartets $\mathbb{C}^8 = \mathbf{4} \oplus \overline{\mathbf{4}}$.

**Algebraic uniqueness across all spins (**[Theorem]**, Schaden & Reuther 2023):** Requiring every quadratic spin bilinear $S^a = \frac{\mathrm{i}}{4}\sum_{p,q=1}^M L^a_{pq}\gamma_p\gamma_q$ to furnish an intruder-free multiplet inside the chiral Fock sector $\mathcal{H}_+$ forces:
1. $L^a \in \mathfrak{so}(M)$ must transform the vector slice $\mathbb{R}^M$ as a single real integer-spin irrep $V_j$ plus at most one singlet $V_0$ (stacking two spinful blocks like $V_1 \oplus V_1$ triggers the quartic Casimir obstruction $\mathbf{S}_{\mathrm{diag}}^2 = \frac{3}{2}\mathbf{1}_8 + 2\mathbf{s}\cdot\boldsymbol{\tau}$ instead of a scalar Casimir!).
2. Supply vs. demand ($2^j = 2S_{\max} + 1 = \frac{j(j+1)}{2} + 1 \iff 2^{j+1} = j^2 + j + 2$) admits **only two integer solutions**: $j=1 \implies S=1/2$ ($M=4$, where semisimple $\mathfrak{so}(4)\simeq\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R$ gives the discrete parameter $\alpha\in\{+1, 0, -1\}$) and $j=2 \implies S=3/2$ ($M=6$, where simple $\mathfrak{so}(6)\simeq\mathfrak{su}(4)$ selects the unique Dynkin partition $(4)$ with zero continuous centralizer $\mathfrak{z}_{\mathfrak{so}(6)}(\mathfrak{su}(2))=0$). By induction, $2^{j+1} > j^2 + j + 2$ strictly for every $j \ge 3$!

Ordering $\boldsymbol{\gamma} = (\eta^x,\eta^y,\eta^z,\theta^x,\theta^z,\theta^y)$ ($\mathrm{i}\gamma_1\cdots\gamma_6 = -D_6$) splits $\mathbb{R}^6 = V_2 \oplus V_0 \xrightarrow{O_h} \Gamma_5(\vec{\eta}) \oplus \Gamma_3(\theta^x,\theta^z) \oplus \Gamma_1(\theta^y)$. Continuous $\mathrm{SO}(3)$ rotations such as $45^\circ$ around $\hat{\mathbf{z}}$ mix $\eta^z \leftrightarrow \theta^z$ via the $m_z=\pm 2$ off-diagonal block $L^z_{35} = +2$; only restricting to octahedral spinors $U_h \in O^*$ locks $\vec{\eta} \in T_{2g}$ strictly separate from $\vec{\theta} \in E_g \oplus A_{1g}$. Meanwhile, the de Farias–Natori two-spin-$1/2$ factorization $s^a = -\frac{\mathrm{i}}{4}\epsilon_{abc}\eta^b\eta^c$, $\tau^a = -\frac{\mathrm{i}}{4}\epsilon_{abc}\theta^b\theta^c$ ($\mathbf{4}\simeq\mathbb{C}^2_s\otimes\mathbb{C}^2_\tau$) builds constructively from the five physical quadrupoles ($\rho^x = Q_4, \rho^z = Q_5, \rho^y = +\mathrm{i}Q_4 Q_5, \sigma^a = -\frac{\mathrm{i}}{2}\epsilon_{abc}Q_b Q_c$) and connects to Majorana bilinears via $-4s^a\tau^b = +\mathrm{i}D_6\eta^a\theta^b$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**).

<details class="seminar-appendix-drawer" id="drawer-embeddings-m4-m6" markdown="1">
<summary>Chapter 4 Worked Tables — Spin-1/2 (M = 4) Funnel vs. Spin-3/2 (M = 6) Dynkin Uniqueness</summary>

### Three discrete realizations of spin-$1/2$ on $M = 4$ ($\mathfrak{so}(4) \simeq \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$)

With Majoranas $(b^x, b^y, b^z, c)$ and $D_4 = +b^x b^y b^z c$, set $\mathbf{S}(\alpha) = \mathbf{J}_L + \alpha\,\mathbf{J}_R$:

| Representation | $\alpha$ | Spin Generator | $\mathbb{C}^4 = P_+ \oplus P_-$ | $\mathbf{S}^2$ on $\mathbb{C}^4$ | Gauge Algebra in $\mathfrak{so}(4)$ |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{SO}(3)$ Majorana | $+1$ | $\mathbf{J}_L + \mathbf{J}_R$ | $V_{1/2} \oplus V_{1/2}$ | $\frac{3}{4}\mathbf{1}_4$ | $0$ ($c \in V_0$ spectator) |
| Abrikosov $\mathrm{SO}(4)$ | $0$ | $\mathbf{J}_L$ | $V_{1/2} \oplus 2V_0$ | $\frac{3}{4}P_+$ | $\mathfrak{su}(2)_R$ ($\dim 3$, continuous) |
| Kitaev | $-1$ | $\mathbf{J}_L - \mathbf{J}_R = D_4 \mathbf{S}_{\mathrm{SO}(3)}$ | $V_{1/2} \oplus \text{anti-}\mathfrak{su}(2)\text{ doublet}$ | $\frac{3}{4}\mathbf{1}_4$ | $\mathbb{Z}_2$ ($D_4=+1$ only) |

### Complete Dynkin classification of $\mathfrak{su}(2) \hookrightarrow \mathfrak{su}(4) \simeq \mathfrak{so}(6)$

| Partition | $j_{\mathrm{emb}}$ | $\mathbf{4}\downarrow\mathfrak{su}(2)$ | $\mathbf{6} = \Lambda^2\mathbf{4}$ | $\mathbf{15} = \mathrm{adj}$ | Centralizer $\mathfrak{z}_{\mathfrak{su}(4)}$ |
| --- | --- | --- | --- | --- | --- |
| $(4)$ Principal | $10$ | $V_{3/2}$ | $V_2 \oplus V_0$ | $V_3 \oplus V_2 \oplus V_1$ | $0$ ($\dim 0$) |
| $(3,1)$ | $4$ | $V_1 \oplus V_0$ | $2V_1$ | $V_2 \oplus 3V_1 \oplus V_0$ | $\mathfrak{u}(1)$ ($\dim 1$) |
| $(2,2)$ | $2$ | $2V_{1/2}$ | $V_1 \oplus 3V_0$ | $4V_1 \oplus 3V_0$ | $\mathfrak{su}(2)$ ($\dim 3$) |
| $(2,1,1)$ | $1$ | $V_{1/2} \oplus 2V_0$ | $2V_{1/2} \oplus 2V_0$ | $V_1 \oplus 4V_{1/2} \oplus 4V_0$ | $\mathfrak{u}(2)$ ($\dim 4$) |

</details>

<details class="seminar-appendix-drawer" id="drawer-fock-ladders-spin32" markdown="1">
<summary>Appendix C Reference Table — Complete 8-State Cartan-Aligned Fock Ladder for M = 6</summary>

Pairing $d_1 = (\eta^x + \mathrm{i}\eta^y)/2$, $d_2 = (\theta^x + \mathrm{i}\theta^y)/2$, and $d_3 = (\eta^z + \mathrm{i}\theta^z)/2$ diagonalizes $D_6 = (-1)^{n_1+n_2+n_3}$ and $S_{\mathrm{bilin}}^z = n_1 + 2n_3 - \frac{3}{2}$, with cubic Casimir $C_3 = +\frac{1}{8}D_6$ and unitary $\theta^y$ intertwiner $|m_S\rangle_- = (-\mathrm{i}\theta^y)|m_S\rangle_+$:

| State | Weight $(H_1,H_2,H_3)$ | $D_6$ | Sector | $m_S$ | Condon–Shortley Eigenstate and $S_+$ Action |
| --- | --- | --- | --- | --- | --- |
| $\|101\rangle$ | $(+\frac{1}{2},-\frac{1}{2},+\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $+\frac{3}{2}$ | $\|+\frac{3}{2}\rangle_+ = -\|101\rangle$, $S_+\|101\rangle = 0$ |
| $\|011\rangle$ | $(-\frac{1}{2},+\frac{1}{2},+\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $+\frac{1}{2}$ | $\|+\frac{1}{2}\rangle_+ = \mathrm{i}\|011\rangle$, $S_+\|011\rangle = \mathrm{i}\sqrt{3}\|101\rangle$ |
| $\|110\rangle$ | $(+\frac{1}{2},+\frac{1}{2},-\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $-\frac{1}{2}$ | $\|-\frac{1}{2}\rangle_+ = \mathrm{i}\|110\rangle$, $S_+\|110\rangle = 2\|011\rangle$ |
| $\|000\rangle$ | $(-\frac{1}{2},-\frac{1}{2},-\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $-\frac{3}{2}$ | $\|-\frac{3}{2}\rangle_+ = \|000\rangle$, $S_+\|000\rangle = \mathrm{i}\sqrt{3}\|110\rangle$ |
| $\|111\rangle$ | $(+\frac{1}{2},+\frac{1}{2},+\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $+\frac{3}{2}$ | $\|+\frac{3}{2}\rangle_- = \|111\rangle$, $S_+\|111\rangle = 0$ |
| $\|001\rangle$ | $(-\frac{1}{2},-\frac{1}{2},+\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $+\frac{1}{2}$ | $\|+\frac{1}{2}\rangle_- = -\mathrm{i}\|001\rangle$, $S_+\|001\rangle = \mathrm{i}\sqrt{3}\|111\rangle$ |
| $\|100\rangle$ | $(+\frac{1}{2},-\frac{1}{2},-\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $-\frac{1}{2}$ | $\|-\frac{1}{2}\rangle_- = \mathrm{i}\|100\rangle$, $S_+\|100\rangle = -2\|001\rangle$ |
| $\|010\rangle$ | $(-\frac{1}{2},+\frac{1}{2},-\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $-\frac{3}{2}$ | $\|-\frac{3}{2}\rangle_- = \|010\rangle$, $S_+\|010\rangle = \mathrm{i}\sqrt{3}\|100\rangle$ |

Notice also the gauge projection caveat (**[MF / Conjecture]**): operators equivalent on $D_6=+1$—such as $S_{\mathrm{bilin}}^a$ vs. $S_{\mathrm{Jin}}^a = \frac{\mathrm{i}}{2}\eta^a(\theta^{xyz} + 2u_\theta^a)$, or $(S_{\mathrm{bilin}}^z)^2 - \frac{5}{4} = -\mathrm{i}D_6\theta^x\theta^y$ vs. $-\mathrm{i}\theta^x\theta^y$—diverge in unprojected Wick mean-field decouplings whenever $|\langle D_6\rangle| < 1$.

</details>

## 5. Many-body algebras, $3+9+3=15$ classification, and obstructions {#many-body-solvability}

Across an $N$-site honeycomb lattice ($6N$ Majoranas), inter-site anticommutation yields a graded tensor product implemented on $\mathbb{C}^{8^N}$ via Jordan–Wigner strings $D_{6,1}\cdots D_{6,i-1}$. Link operators $\hat{u}_{ij}^a = -\mathrm{i}\eta_i^a\eta_j^a$ ($+\mathrm{i}b_i^a b_j^a$ for $S=1/2$) are **gauge-dependent**, whereas outward-leg $\pi$-rotations $R_k^a = \mathrm{e}^{\mathrm{i}\pi S_{\mathrm{bilin},k}^a} = +\eta_k^b\eta_k^c$ compose around any hexagon into the strictly gauge-invariant **Wilson loop** $W_p^S = -\prod_{k=1}^6 R_k^{a_{\mathrm{out}}(k)} = +\prod_{A\to B}\hat{u}_{ij}^a$, proving exact extinction of static dipole correlators beyond nearest neighbors whenever $[W_p^S, H]=0$.

Partitioning $\Lambda^2(\mathbb{R}^3_\eta \oplus \mathbb{R}^3_\theta)$ solves spin-$3/2$ honeycomb integrability at a glance (**[Theorem]**):
- **Box 1 ($\Lambda^2\mathbb{R}^3_\eta$, 3 gauge–gauge pairs $\mathrm{i}\eta^b\eta^c$):** Under $6-2=4$ Hodge duality on $D_6=+1$, $\frac{\mathrm{i}}{2}\eta^b\eta^c = +\frac{\mathrm{i}}{2}D_6\eta^a\theta^{xyz}$ ($\theta^{xyz} := -\mathrm{i}\theta^x\theta^y\theta^z$) turns into a **degree-$4$** fermion string! Standalone dipole bonds $J_i^z J_j^z$ and standalone $\Gamma_4$-octupole bonds $T_{\Gamma_4,i}^z T_{\Gamma_4,j}^z$ retain $\theta\theta^{xyz}$ and $\theta^{xyz}\theta^{xyz}$ interaction vertices ($\det\bigl(\begin{smallmatrix}2 & -2 \\ 1 & 4\end{smallmatrix}\bigr) = +10 \neq 0$ rules out any diagonal quadratic cancellation!). Only the dipole–octupole cross-combination $2J^a - T_{\Gamma_4}^a = \frac{5}{2}\mathrm{i}\eta^a u_\theta^a$ (Natori, Jin, and Knolle 2023) cancels Box 1 identically.
- **Box 2 ($\mathbb{R}^3_\eta \otimes \mathbb{R}^3_\theta$, 9 cross-bilinears $\mathrm{i}\eta^a\theta^\beta$):** Purely quadratic bond channels! Coupling $\mathcal{O}_i^a = \mathrm{i}\eta_i^a(\alpha\theta_i^y + \beta u_{\theta,i}^a + \gamma v_{\theta,i}^a)$ freezes static $\hat{u}_{ij}^a$ and yields free Majorana hopping $\hat{u}_{ij}^a(\mathrm{i}M_i^a M_j^a)$.
- **Box 3 ($\Lambda^2\mathbb{R}^3_\theta$, 3 pure-matter pairs $O_{3z^2-r^2}, O_{x^2-y^2}, T^{xyz}$):** Flux-preserving on-site fields commuting with all $\hat{u}_{ij}^a$ and $W_p^S$ (whereas $T_i^{xyz} T_j^{xyz} = 4\tau_i^y\tau_j^y$ on a bond is quartic in Majoranas yet acts as a trivially commuting classical Ising model—reminding us that failure of free-Majorana quadratic reduction does not establish general quantum nonintegrability!).

## 6. Quadrupolar quantum spin-orbital liquid {#quadrupolar-qsl}

Restricting to time-reversal-invariant Box-2 $\Gamma_5$ quadrupoles plus Box-3 $[001]$ crystal-field anisotropy defines de Farias *et al.*'s (2020) exact $j_{\mathrm{eff}}=3/2$ quadrupolar QSL (**[Projected $D=+1$]**):

$$
H_s = \sum_{\langle jl\rangle_\gamma} K_\gamma O_j^{\alpha\beta} O_l^{\alpha\beta} - \lambda \sum_j O_j^{3z^2-r^2} = \sum_{\langle jl\rangle_\gamma} K_\gamma \hat{u}_{jl}^\gamma \bigl(\mathrm{i}\theta_j^y\theta_l^y\bigr) + \mathrm{i}\lambda \sum_j \theta_j^x\theta_j^y.
$$

In the Lieb zero-flux sector ($u_{jl}^\gamma = +1$), Fourier-transforming yields a $4\times 4$ Bloch matrix for $(\theta_A^x,\theta_B^x,\theta_A^y,\theta_B^y)$ with exact positive branches $E_\pm(\mathbf{k}) = \frac{1}{2}\bigl(\sqrt{|g(\mathbf{k})|^2 + 4\lambda^2} \pm |g(\mathbf{k})|\bigr)$, where $g(\mathbf{k}) = K_x\mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_1} + K_y\mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_2} + K_z$. For $\lambda \neq 0$, both $(\theta^x,\theta^y)$ bands gap cleanly with minimum gap $E_-(\Gamma) \approx \lambda^2/(3|K|)$, while the Box-3 spectator flavor $\theta_j^z$ stays strictly dispersionless at $E=0$. Contrasting single-ion anisotropies illustrates Box separation directly: $[O_{3z^2-r^2, 1}, \hat{u}_{12}^z] = 0$ preserves all fluxes, whereas $[111]$ trigonal strain $(J_1^c)^2 - \frac{5}{4} = \frac{\mathrm{i}}{\sqrt{3}}(\eta_1^x+\eta_1^y+\eta_1^z)\theta_1^y$ satisfies $\bigl[(J_1^c)^2 - \frac{5}{4}, \hat{u}_{12}^z\bigr] = -\frac{2}{\sqrt{3}}\theta_1^y\eta_2^z \neq 0$ and flips plaquette fluxes dynamically.

## 7. Coupling the QSL to a superconductor via spectator Majoranas {#qsl-sc-kondo}

Can that untouched $\theta_j^z$ flat band couple to an itinerant superconducting layer while staying exactly solvable? Yes—provided the superconductor itself decouples two conduction Majoranas $(\zeta_j^1, \zeta_j^2)$ from its BdG gap (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**)!

In a generic $s$-wave BCS superconductor ($-t\sum c_\sigma^\dagger c_\sigma + \Delta c_\uparrow^\dagger c_\downarrow^\dagger + \mathrm{h.c.}$), hopping mixes $\zeta^1\leftrightarrow\zeta^3$ and $\zeta^2\leftrightarrow\zeta^4$ while pairing mixes $\zeta^1\leftrightarrow\zeta^4$ and $\zeta^2\leftrightarrow\zeta^3$, leaving every octupolar Kondo coupling quartic. By contrast, de Farias *et al.*'s noncentrosymmetric triplet/mixed BdG Hamiltonian $H_c$ gaps $(\zeta^3,\zeta^4)$ cleanly whenever $t,t'\neq 0$ while leaving $(\zeta^1,\zeta^2)$ at $E=0$ and filtering the low-energy Kondo coupling to purely Box-3 $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$:

$$
H_K = \frac{J_K}{2}\sum_j \Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j\,T_j^{xyz} = J_K\sum_j \zeta_j^1\zeta_j^2\theta_j^x\theta_j^z = +J_K\sum_j \hat{v}_j(\phi_j)\,\bigl(\mathrm{i}\tilde{\zeta}_j^\perp\theta_j^x\bigr).
$$

Because every orthogonal pairing $\hat{v}_j(\phi_j) = -\mathrm{i}(\cos\phi_j\,\zeta_j^1 + \sin\phi_j\,\zeta_j^2)\theta_j^z = \pm 1$ commutes with $H_{\mathrm{tot}}$ and $\hat{u}_{jl}^\gamma$ while shifting under time reversal as $\mathcal{T}\hat{v}_j(\phi_j)\mathcal{T}^{-1} = \hat{v}_j(\phi_j + \pi/2)$, selecting any $\hat{v}_j = \pm 1$ causes **thresholdless ($J_c = 0^+$) $\mathcal{T}$-breaking Kondo condensation** with identically zero local dipole magnetization ($\langle\mathbf{J}_j\rangle = \langle\mathbf{s}_{c,j}\rangle = 0$). Integrating out the gapped $(\theta^x,\theta^y)$ modes yields the closed-form Matsubara conduction self-energy $\Sigma_c(\mathrm{i}\omega_n,\mathbf{k}) = V(\mathrm{i}\omega_n\mathbf{1}_4 - \mathcal{H}_s(\mathbf{k}))^{-1}V^\dagger$, directly inducing odd-frequency ($\propto \mathrm{i}\omega_n$) spin-triplet pairing alongside even-frequency inter-sublattice hybridization before generic $\delta H_c$ perturbations select chiral $|C|=1$ or Bogoliubov-Fermi topological phases.

## References {#references}

- M. F. Atiyah, R. Bott, and A. Shapiro, *Clifford modules*, Topology **3** (Suppl. 1), 3–38 (1964), [doi:10.1016/0040-9383(64)90003-5](https://doi.org/10.1016/0040-9383(64)90003-5); H. B. Lawson, Jr. and M.-L. Michelsohn, *Spin Geometry* (Princeton, 1989); P. Lounesto, *Clifford Algebras and Spinors*, 2nd ed. (Cambridge, 2001).
- R. Shiina, H. Shiba, and P. Thalmeier, *Magnetic-field effects on quadrupolar ordering in a $\Gamma_8$-quartet system $\mathrm{CeB}_6$*, J. Phys. Soc. Jpn. **66**, 1741–1755 (1997), [doi:10.1143/JPSJ.66.1741](https://doi.org/10.1143/JPSJ.66.1741).
- E. B. Dynkin, *Semisimple subalgebras of semisimple Lie algebras*, Mat. Sb. **30**, 349–462 (1952); C. Wu, J.-p. Hu, and S.-c. Zhang, Phys. Rev. Lett. **91**, 186402 (2003).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006); G. Jackeli and G. Khaliullin, Phys. Rev. Lett. **102**, 017205 (2009); H. Yao, S.-C. Zhang, and S. A. Kivelson, Phys. Rev. Lett. **102**, 217202 (2009).
- G. Chen, R. Pereira, and L. Balents, *Exotic phases induced by strong spin-orbit coupling in ordered double perovskites*, Phys. Rev. B **82**, 174440 (2010), [arXiv:1009.5115](https://arxiv.org/abs/1009.5115); M. G. Yamada, M. Oshikawa, and G. Jackeli, *Emergent $\mathrm{SU}(4)$ symmetry in $\alpha\text{-}\mathrm{ZrCl}_3$ and crystalline spin-orbital liquids*, Phys. Rev. Lett. **121**, 097201 (2018), [arXiv:1709.05252](https://arxiv.org/abs/1709.05252).
- W. M. H. Natori, M. Daghofer, and R. G. Pereira, Phys. Rev. B **96**, 125109 (2017); C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [doi:10.1103/PhysRevB.102.075110](https://doi.org/10.1103/PhysRevB.102.075110).
- H.-K. Jin, W. M. H. Natori, F. Pollmann, and J. Knolle, *Unveiling the $S=3/2$ Kitaev honeycomb spin liquids*, Nat. Commun. **13**, 3813 (2022), [doi:10.1038/s41467-022-31503-0](https://doi.org/10.1038/s41467-022-31503-0); W. M. H. Natori, H.-K. Jin, and J. Knolle, Phys. Rev. B **108**, 075111 (2023).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes*, Phys. Rev. Research **5**, 023067 (2023), [doi:10.1103/PhysRevResearch.5.023067](https://doi.org/10.1103/PhysRevResearch.5.023067); H. Ma, Phys. Rev. Lett. **130**, 156701 (2023).
