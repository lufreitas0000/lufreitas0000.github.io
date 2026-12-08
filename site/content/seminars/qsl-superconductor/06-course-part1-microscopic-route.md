---
id: "qsl-sc-course-part1-microscopic-route"
topic_code: "KSL-SC-101"
track_id: "qsl-superconductor"
title: "QSL–SC Guided Mini-Course (Part 1): From Correlated Electrons to Kitaev Exchange and Vison Fluxes"
subtitle: "Hubbard superexchange, $t_{2g}$ spin–orbit projection separating $d^5$ Kramers doublets from $d^1$ quartets, $90^\\circ$ orbital interference, and canonical Majorana chiral gaps"
order: 10
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "QSL–SC Guided Mini-Course"
sequence_index: 1
sequence_total: 5
evidence_status: "expository-synthesis"
revised_at: "2026-12"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$. Canonical spin-$1/2$ Majoranas $\\gamma_j^\\mu$ ($\\mu\\in\\{0,x,y,z\\}$, $\\{\\gamma_j^\\mu,\\gamma_k^\\nu\\}=2\\delta_{jk}\\delta^{\\mu\\nu}\\mathbf{1}$) with physical projector $\\mathcal{P} = \\prod_j (\\mathbf{1}+D_j)/2$, $D_j = \\gamma_j^x\\gamma_j^y\\gamma_j^z\\gamma_j^0 = +1$, $A\\to B$ link operators $\\hat{u}_{\\langle ij\\rangle_a} = \\mathrm{i}\\gamma_i^a\\gamma_j^a$, and normalized couplings $(K_a,\\kappa)$ absorbing the spin-$1/2$ prefactors via $\\sigma_i^a = 2S_i^a$."
tags:
  - "kitaev-model"
  - "mott-insulators"
  - "spin-orbit-coupling"
  - "majorana-fermions"
  - "seminar-course"
keywords:
  - "Hubbard superexchange"
  - "Jackeli-Khaliullin mechanism"
  - "t2g spin-orbit quartet"
  - "Majorana fractionalization"
  - "chiral Kitaev gap"
related_modules:
  - "qsl-sc-course-part2-superconducting-vortices-and-proximity"
  - "qsl-sc-problem-statement-and-geometries"
source_links:
  - label: "Jackeli & Khaliullin, Phys. Rev. Lett. 102, 017205 (2009)"
    url: "https://arxiv.org/abs/0809.4658"
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Chen, Pereira & Balents, Phys. Rev. B 82, 174440 (2010)"
    url: "https://arxiv.org/abs/1009.5115"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig02-t2g-soc.svg"
    alt: "Atomic spin-orbit splitting comparing dipolar d5 j=1/2 Kramers doublets against multipolar d1 j=3/2 quartets."
    caption: "Relevance: Shows how electron filling alone forks $t_{2g}$ Mott insulators into dipolar spin-$1/2$ versus multipolar spin-$3/2$ degrees of freedom. (a) $d^1$ ($t_{2g}^1$) yields a fourfold $j_{\\mathrm{eff}}=3/2$ quartet with zero bare dipole ($g_{\\mathrm{bare}}=0$). (b) $d^5$ ($t_{2g}^5$, one hole) yields a dipolar $j_{\\mathrm{eff}}=1/2$ Kramers doublet ($g_{\\mathrm{eff}}=-2$). Notation: $\\lambda_{\\mathrm{SOC}}$ is the atomic spin–orbit coupling."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig05-octahedra.svg"
    alt: "Edge-sharing honeycomb octahedra showing 90-degree bond planes and two-path superexchange interference."
    caption: "Relevance: Explains how lattice crystal geometry suppresses conventional Heisenberg exchange to isolate Kitaev couplings. Left: Edge-sharing $MX_6$ octahedra form three mutually orthogonal $90^\\circ$ exchange planes. Right: Destructive interference between symmetric $d$–$p$–$d$ paths cancels Heisenberg $J$, leaving ferromagnetic Kitaev $K_{\\mathrm{JK}} \\propto J_H$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig07-kitaev-visons.svg"
    alt: "Kitaev Majorana bond link decomposition and a string of flipped links connecting two plaquette visons."
    caption: "Relevance: Visualizes exact Kitaev fractionalization and topological $\\mathbb{Z}_2$ vison defects. (a) Each site spin splits into one matter Majorana $\\gamma_j^0$ and three bond Majoranas $\\gamma_j^{x,y,z}$ paired into oriented $A\\to B$ links $\\hat{u}_{\\langle ij\\rangle_a} = \\mathrm{i}\\gamma_i^a\\gamma_j^a = \\pm 1$. (b) Flipping a string of links switches $W_p = -1$ strictly at its two endpoint vison plaquettes."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Part 1 derives how localized Mott electrons with strong spin–orbit coupling generate either dipolar spin-1/2 Kitaev magnets or multipolar spin-3/2 quartets, and establishes the canonical Majorana fractionalization and chiral gap conventions used throughout Parts 2–5."
glossary_terms:
  - "schrieffer-wolff"
  - "majorana-clifford"
  - "z2-vison"
  - "gamma8-quartet"
---

Every heterostructure proposal between a quantum spin liquid (QSL) and a superconductor begins from a simple question of quantum many-body physics: **when charge motion freezes in a Mott insulator, what low-energy operators survive, and why can neutral Majorana quasiparticles appear?** This first module builds the theoretical minimum connecting a two-site Hubbard bond to the chiral Kitaev topological gap.

<div class="seminar-callout">
  <strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for Beats 1–2 (octahedral $t_{2g}$ projection diagrams, Kanamori multiplets, Eq. Sheet 1, and pure-Kitaev quench/control animations).
</div>

## 1. Mott superexchange and the $t_{2g}$ spin–orbit fork {#mott-soc-fork}

When on-site Coulomb repulsion $U$ far exceeds inter-site hopping $t$, real double occupancy is energetically suppressed and the low-energy subspace is governed by second-order virtual excursions through excited $d^{n\pm 1}$ multiplets. On a single two-site Hubbard bond, $H_t = -t\sum_\sigma (c_{1\sigma}^\dagger c_{2\sigma} + \mathrm{H.c.})$, Pauli exclusion annihilates hopping on spin triplets while fermion anticommutation interferes constructively on the spin singlet, yielding antiferromagnetic Heisenberg superexchange:

$$
\Delta E_{\mathrm{singlet}} = -\frac{4t^2}{U},
\qquad
H_{\mathrm{eff}}^{(2)} = \frac{4t^2}{U}\left(\mathbf{S}_1\cdot\mathbf{S}_2 - \frac{1}{4}\mathbf{1}\right).
$$

Inside transition-metal $MX_6$ octahedra, three active $t_{2g}$ orbitals $(yz, zx, xy)$ carry effective orbital angular momentum $l_{\mathrm{eff}} = 1$ ($\mathbf{L}_{t_{2g}} = -\mathbf{l}_{\mathrm{eff}}$). Atomic spin–orbit coupling $H_{\mathrm{SOC}} = -\lambda_{\mathrm{SOC}}\sum_i \mathbf{l}_i^{\mathrm{eff}}\cdot\mathbf{S}_i$ ($\lambda_{\mathrm{SOC}} > 0$ for electrons) immediately splits the two magnetic platforms studied in this course by electron count alone:

- **Five $t_{2g}$ electrons ($d^5$, one hole, e.g. $\mathrm{Ru}^{3+}, \mathrm{Ir}^{4+}$):** Particle–hole conjugation reverses the effective SOC sign to $+\lambda_{\mathrm{SOC}}\mathbf{l}_{\mathrm{eff}}\cdot\mathbf{S}$, locking a low-energy **dipolar $j_{\mathrm{eff}} = 1/2$ Kramers doublet** separated from the $j_{\mathrm{eff}} = 3/2$ quartet by $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$, with Landé factor $g_{\mathrm{eff}} = -2$ and magnetic dipole projection $P_{1/2}(2\mathbf{S}_h - \mathbf{l}_{\mathrm{eff}})P_{1/2} = -2\mathbf{S}_i$.
- **One $t_{2g}$ electron ($d^1$, e.g. $\mathrm{Re}^{6+}, \mathrm{Mo}^{5+}$):** The ground state is the fourfold **$j_{\mathrm{eff}} = 3/2$ ($\Gamma_8$) quartet**, where orbital and spin magnetic moments cancel identically in the dipole channel, $P_{3/2}(2\mathbf{S} - \mathbf{l}_{\mathrm{eff}})P_{3/2} = (\frac{2}{3} - \frac{2}{3})\mathbf{J} = \mathbf{0}$, elevating electric quadrupoles and magnetic octupoles to primary low-energy moments (Chen, Pereira, & Balents 2010).

## 2. Edge-sharing $90^\circ$ geometry and Kitaev exchange {#jackeli-khaliullin}

Along an edge-sharing $90^\circ$ $z$-bond $\langle ij\rangle_z$ parameterized by symmetry-allowed orbital hoppings $(t_1, t_2, t_3, t_4)$ and Hubbard–Kanamori denominators $\Delta_1({}^3P) = U - 3J_H$, $\Delta_2({}^1D) = U - J_H$, and $\Delta_0({}^1S) = U + 2J_H$ ($R_L \equiv 1/\Delta_L$), second-order Schrieffer–Wolff projection yields:

$$
H_{ij}^{(z)} = J\,\mathbf{S}_i\cdot\mathbf{S}_j + K\,S_i^z S_j^z + \Gamma\bigl(S_i^x S_j^y + S_i^y S_j^x\bigr) + \Gamma'\bigl(S_i^x S_j^z + S_i^z S_j^x + S_i^y S_j^z + S_i^z S_j^y\bigr),
$$

with bond-directional Kitaev coupling and Kanamori difference:

$$
K = \frac{4}{9}\Bigl((t_1 - t_3)^2 - 3t_2^2 + 3t_4^2\Bigr)(R_1 - R_2),
\qquad
R_1 - R_2 = \frac{2J_H}{(U - 3J_H)(U - J_H)}.
$$

In the ideal ligand-assisted $90^\circ$ limit ($t_1 = t_3 = t_4 = 0$), two equal-amplitude $d_{yz} \leftrightarrow p_z \leftrightarrow d_{zx}$ paths interfere destructively, setting $J = \Gamma = \Gamma' = 0$ identically and isolating pure ferromagnetic Kitaev exchange $K_{\mathrm{JK}} = -\frac{4}{3}t_2^2(R_1 - R_2) < 0$ driven solely by finite Hund's coupling $J_H > 0$. While real $d^5$ compounds retain non-Kitaev couplings producing magnetic order, this interference mechanism explains how $j_{\mathrm{eff}}=1/2$ doublets approach the pure Kitaev limit, whereas $d^1$ quartets leave multiple quadrupolar and octupolar bond channels competing at finite $J_H$.

## 3. Canonical Majorana fractionalization and oriented chiral sign {#kitaev-chiral-sign}

Representing each spin-$1/2$ site in four Hermitian Majoranas $\gamma_j^\mu$ ($\mu \in \{0, x, y, z\}$, $\{\gamma_j^\mu, \gamma_k^\nu\} = 2\delta_{jk}\delta^{\mu\nu}\mathbf{1}$) subject to the physical gauge constraint $D_j = \gamma_j^x \gamma_j^y \gamma_j^z \gamma_j^0 = +1$ (with projector $\mathcal{P} = \prod_j \frac{\mathbf{1} + D_j}{2}$ and $\sigma_j^a = \mathrm{i}\gamma_j^a \gamma_j^0$) maps the pure Kitaev Hamiltonian with $A \to B$ link variables $\hat{u}_{\langle ij\rangle_a} = \mathrm{i}\gamma_i^a \gamma_j^a = \pm 1$ onto free matter Majoranas coupled to static $\mathbb{Z}_2$ gauge fluxes:

$$
H_K = \sum_{a \in \{x,y,z\}}\sum_{\langle ij\rangle_a} K_a\,\sigma_i^a\sigma_j^a
    = -\mathrm{i}\sum_{\langle ij\rangle_a} K_a\,\hat{u}_{\langle ij\rangle_a}\,\gamma_i^0\gamma_j^0,
\qquad
W_p \equiv \sigma_1^x\sigma_2^y\sigma_3^z\sigma_4^x\sigma_5^y\sigma_6^z
    = +\prod_{\substack{\langle ij\rangle\in p\\ i\in A, j\in B}} \hat{u}_{ij} = \pm 1.
$$

Flipping a single link reverses two neighboring hexagonal plaquettes, creating a pair of $\mathbb{Z}_2$ visons ($W_p = -1$) at its endpoints while keeping the string itself gauge-dependent. Breaking time reversal with a weak Zeeman field generates an effective three-spin interaction along ordered two-bond paths $i \xrightarrow{a} j \xrightarrow{c} k$ with $(a,b,c)$ cyclic in $(x,y,z)$. Using $D_j = +1 \implies \gamma_j^b\gamma_j^0 = \gamma_j^a\gamma_j^c$ yields $\sigma_i^a\sigma_j^b\sigma_k^c = -\mathrm{i}\hat{u}_{ij}\hat{u}_{jk}\gamma_i^0\gamma_k^0$, fixing a positive sign along the ordered path:

$$
H_\kappa = -\kappa\sum_{i\xrightarrow{a}j\xrightarrow{c}k}\sigma_i^a\sigma_j^b\sigma_k^c
         = +\mathrm{i}\kappa\sum_{i\xrightarrow{a}j\xrightarrow{c}k}\hat{u}_{ij}\hat{u}_{jk}\,\gamma_i^0\gamma_k^0,
\qquad
E_+(\mathbf{K}) = 6\sqrt{3}|\kappa|,
\qquad
\Delta_{\mathrm{BdG}}(\mathbf{K}) = 12\sqrt{3}|\kappa|.
$$

With a right-handed Brillouin zone and unified Berry connection $\mathcal{A}_j = -\mathrm{i}\langle u|\partial_{k_j} u\rangle$ (Part 2), $H_\kappa$ opens a topological gap carrying Chern number $C = +\sgn(\kappa) = \pm 1$ and chiral central charge $c_- = +\frac{1}{2}\sgn(\kappa)$. Every well-separated vison ($W_p = -1$) binds one neutral unpaired Majorana zero mode $\gamma_v$, realizing non-Abelian Ising anyon statistics—yet sitting invisibly behind a Mott charge gap unless we couple it to a superconductor.

## 4. References {#references}

- Jackeli, G., & Khaliullin, G. (2009), *Mott insulators in the strong spin–orbit coupling limit*, Phys. Rev. Lett. **102**, 017205.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Chen, G., Pereira, R., & Balents, L. (2010), *Exotic phases induced by strong spin–orbit coupling in ordered double perovskites*, Phys. Rev. B **82**, 174440.
- Rau, J. G., Lee, E. K.-H., & Kee, H.-Y. (2014), *Generic spin model for the honeycomb iridates beyond the Kitaev limit*, Phys. Rev. Lett. **112**, 077204.
