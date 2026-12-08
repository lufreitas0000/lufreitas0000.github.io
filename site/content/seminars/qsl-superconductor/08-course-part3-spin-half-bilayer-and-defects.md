---
id: "qsl-sc-course-part3-spin-half-bilayer-and-defects"
topic_code: "KSL-SC-103"
track_id: "qsl-superconductor"
title: "QSL–SC Guided Mini-Course (Part 3): Spin-1/2 Bilayer Mean-Field Theory, Four Energies, and Gauge Crossings"
subtitle: "SO(4) bilayer symmetry, microscopic d5 Kondo origin, HS+lambda mean-field bottlenecks, the four-energy binding-vs.-creation identity, and sine-Gordon string tension"
order: 30
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "QSL–SC Guided Mini-Course"
sequence_index: 3
sequence_total: 5
evidence_status: "expository-synthesis"
revised_at: "2026-12"
prerequisites: "qsl-sc-course-part2-superconducting-vortices-and-proximity"
conventions: "Natural units $\\hbar = k_B = 1$. Coleman–Miranda–Tsvelik Majorana bijection $\\psi_{j\\uparrow} = \\frac{1}{2}(d_j^0 - \\mathrm{i}d_j^z)$, $\\psi_{j\\downarrow} = \\frac{1}{2}(d_j^y - \\mathrm{i}d_j^x)$ with real spin-singlet hopping matrix $2\\mathsf{R}^z$. KKT min–max saddle point over auxiliary decouplings $(\\chi, u, \\hat{\\zeta}, \\Delta)$."
tags:
  - "kondo-lattice"
  - "mean-field-theory"
  - "vortex-vison-binding"
  - "gauge-theory"
  - "seminar-course"
keywords:
  - "SO(4) bilayer decomposition"
  - "microscopic d5 Kondo"
  - "four matched energies"
  - "Higgs confinement string tension"
  - "gauge line crossing"
related_modules:
  - "qsl-sc-course-part2-superconducting-vortices-and-proximity"
  - "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
  - "qsl-sc-bilayer-bulk-phases"
source_links:
  - label: "Coleman, Miranda & Tsvelik, Phys. Rev. B 49, 8955 (1994)"
    url: "https://arxiv.org/abs/cond-mat/9305025"
  - label: "Seifert, Meng & Vojta, Phys. Rev. B 97, 085118 (2018)"
    url: "https://arxiv.org/abs/1710.09381"
  - label: "Hwang, Phys. Rev. B 109, 134412 (2024)"
    url: "https://arxiv.org/abs/2311.09280"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig11-four-energies.svg"
    alt: "Four-configuration energy ladder contrasting attractive vortex-vison binding against positive vison creation cost."
    caption: "Relevance: Separates attractive vortex–vison binding from spontaneous vison nucleation cleanly. Contrast: Negative interaction energy ($\\Delta E_{\\mathrm{int}} = E_{11} - E_{10} - E_{01} + E_{00} < 0$) shows an existing vison lowers energy inside a vortex core, yet vortex-conditioned creation ($\\Delta E_{m|v} = \\Delta E_{m|0} + \\Delta E_{\\mathrm{int}} > 0$) remains endothermic unless $|\\Delta E_{\\mathrm{int}}| > \\Delta E_{m|0}$. Notation: $E_{n_m n_v}$ labels matched sectors."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Part 3 works through the analytical theory of stacked spin-1/2 Kitaev–superconductor bilayers: the microscopic d5 origin of XXZ Kondo exchange, the dual SO(4) Majorana algebra and HS+lambda mean-field bottlenecks, the four-energy binding-vs.-creation identity, and gauge-line monodromy across stacked and lateral interfaces."
glossary_terms:
  - "z2-vison"
  - "gutzwiller-projection"
  - "gaussian-wick"
---

Even though dipolar Kondo coupling flips Kitaev plaquette fluxes dynamically, stacked spin-$1/2$ bilayers remain our closest bridge to real $d^5$ transition-metal heterostructures. Part 3 derives the exact microscopic origin and symmetry structure of the dipolar Kondo interface, explains why auxiliary mean-field theory faces rigid constraints, and establishes the universal four-energy bookkeeping identity.

<div class="seminar-callout">
  <strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for Beat 3 ($d^5$ XXZ channels, KKT curve, lateral seam crossings, Eq. Sheet 2, and the interactive Four-Energy Explorer sandbox).
</div>

## 1. Microscopic $d^5$ origin of interfacial Kondo exchange and $\mathrm{SO}(4)$ rooms {#d5-kondo-so4}

In a vertical $d^5$ Mott insulator coupled to metallic/superconducting electrons via local hybridization $H_V = \sum_{j,\alpha,\sigma}(V_{\alpha\sigma} d_{j\alpha\sigma}^\dagger \psi_{j\sigma} + \mathrm{H.c.})$, second-order charge elimination in the intermediate-SOC Kanamori-resolvent regime ($\lambda_{\mathrm{SOC}}, |\Delta_{\mathrm{trig}}| \ll \Delta_4$) gives an antiferromagnetic $[111]$ XXZ Kondo exchange $H_K = 2\sum_j (\tilde{J}_K^\perp \mathbf{S}_{j\perp}\cdot\mathbf{s}_{j\perp} + \tilde{J}_K^\parallel S_j^{[111]} s_j^{[111]})$:

$$
\tilde{J}_K^\perp = w_{a_{1g}}|v_0|^2\!\left(R_6 + \frac{2}{3}R_2 + \frac{1}{3}R_0\right) > 0,
\qquad
\tilde{J}_K^\parallel = \tilde{J}_K^\perp + \frac{(1-w_{a_{1g}})J_H|v_0|^2}{(\Delta_4 - 3J_H)(\Delta_4 - J_H)} \ge \tilde{J}_K^\perp,
$$

where $w_{a_{1g}}(\Delta_{\mathrm{trig}}/\lambda_{\mathrm{SOC}}) \in [0, 1]$ is the $[111]$ trigonal $a_{1g}$ orbital weight ($w_{a_{1g}} = 1/3$ in the cubic limit) and $R_6, R_{0,1,2}$ are the virtual $d^6$ and $d^4$ multiplet denominators (with additional Rashba/torsion terms $J_K^{xz}$ allowed once $C_3$ breaks).

Applying the Coleman–Miranda–Tsvelik bijection places both the Kitaev site ($\gamma_j^{0,x,y,z}$) and the superconducting electron ($d_j^{0,x,y,z}$) inside isomorphic $\mathrm{Cl}(4)$ Majorana spaces generating $\mathfrak{so}(4) \cong \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$:

$$
\psi_{j\uparrow} = \frac{1}{2}(d_j^0 - \mathrm{i}d_j^z),
\qquad
\psi_{j\downarrow} = \frac{1}{2}(d_j^y - \mathrm{i}d_j^x).
$$

- On the KSL side, self-dual vs. anti-self-dual ideals isolate the physical spin $\mathbf{S}_j$ ($D_j=+1$) from an unphysical gauge triplet $\mathbf{G}_j^{\mathrm{gauge}}$ ($D_j=-1$).
- On the SC side, both ideals are physical—forming electron spin $\mathbf{s}_j$ and Anderson's charge/pairing pseudospin $\mathbf{I}_j$, while nearest-neighbor spin-singlet hopping reads $(\mathrm{i}t/2)\,d_i^T (2\mathsf{R}^z) d_j$.

## 2. The `HS+lambda` mean-field architecture and its six structural difficulties {#mf-difficulties}

Decoupling the quartic spin–spin Kondo interaction $H_K$ in the `HS+$\lambda$` formalism splits the $16$ inter-layer Majorana bilinears into $\mathbf{4}_{\mathrm{singlet}} \oplus \mathbf{12}_{\mathrm{triplet}}$, yielding a Karush–Kuhn–Tucker min–max saddle point ($\min_{u,v,\hat{\zeta},\Delta}\max_{\boldsymbol{\lambda}} f_{\mathrm{HS}}$) with three key analytical cautions:

1. **Conditional first-order KKT transition:** Kitaev bond softening produces a negative fourth-order quartic coefficient $b_{\mathrm{eff}} < 0$ when $\Delta_0$ and $\mu$ sit inside the topological regime, giving a first-order transition $J_K^{\mathrm{1st}} < J_c^{\mathrm{bulk}}(\Delta_0)$ where local vortex-core Kondo condensation can trigger before the bulk melts.
2. **Gauge redundancy & $50\%$ Gaussian occupancy:** Unpolarized auxiliary saddles obey $\langle (\mathbf{1}-D_j)/2 \rangle = \frac{1}{2}$, pinning $50\%$ unphysical local amplitude prior to Gutzwiller projection $\mathcal{P}$ and distorting weak-field susceptibilities and bare Kitaev expectations.
3. **Missing $+\frac{J_K}{2}$ flux mixing and basis sensitivity:** Exact projection introduces dynamical vison mixing omitted at Gaussian saddle level, making independent projection oracles indispensable for small clusters while mean-field theory maps qualitative global trends.

## 3. Four matched defect energies: binding vs. creation {#four-energies}

A recurrent conceptual trap in heterostructure energetics is confusing **attraction between pre-existing defects** with **spontaneous defect nucleation**. Let $n_m, n_v \in \{0,1\}$ count the presence of a KSL vison (pair) and SC vortex at strictly matched lattice size, boundary conditions, ensemble, and parity sector, with energy $E_{n_m n_v}$. Two exact linear combinations govern the physics (Figure 1):

$$
\Delta E_{\mathrm{int}} \equiv E_{11} - E_{10} - E_{01} + E_{00},
\qquad
\Delta E_{m|v} \equiv E_{11} - E_{01} = \underbrace{(E_{10} - E_{00})}_{\Delta E_{m|0} > 0} + \Delta E_{\mathrm{int}}.
$$

Attractive interaction ($\Delta E_{\mathrm{int}} < 0$) means placing an existing vison inside a vortex core lowers the total energy relative to separating them. Yet creating that vison inside an isolated vortex ($\Delta E_{m|v}$) remains **endothermic** unless the attraction magnitude $|\Delta E_{\mathrm{int}}|$ exceeds the bare vison creation gap $\Delta E_{m|0} > 0$! Keeping $\Delta E_{\mathrm{int}}$ and $\Delta E_{m|v}$ explicitly separated eliminates premature claims of equilibrium vison nucleation.

## 4. Crossing a $\mathbb{Z}_2$ gauge line: stacked confinement vs. lateral seams {#gauge-line-crossing}

Finally, what happens physically when a $\mathbb{Z}_2$ gauge branch cut crosses an interface between the spin liquid and superconductor?

- **In a condensed stacked 2D bilayer:** The SC half-phase vortex cut $(-1)^{m_v}$ combines with the KSL vison cut $(-1)^{n_v}$ into $\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v + m_v}\mathbf{1}_4$. Unpaired $(1,0)$ or $(0,1)$ defects drag a semi-infinite $\pi$ domain wall in the Kondo Higgs order parameter $\zeta(\mathbf{r})$ costing the exact Bogomol'nyi sine-Gordon string tension:

$$
\sigma_{\mathrm{str}} = 8|\zeta_0|^2 \sqrt{\kappa_\zeta g_{\mathrm{LG}}|\Delta_0|} > 0,
$$

whereas co-centered $(1,1)$ composites cancel both discontinuities identically ($\sigma_{(1,1)} = 0$), restoring bulk deconfinement exclusively for bound vison–vortex pairs.
- **Along a 1D lateral seam:** Both 2D bulks remain deconfined ($\sigma_{\mathrm{lat}} = 0$). Away from fine-tuned longitudinal zippers, the Chern-matched lateral seam maps onto an unequal-velocity ($v_R \neq v_L$) Majorana field theory whose condensation threshold is controlled by the arithmetic mean velocity $\bar{v} = \frac{1}{2}(v_R + v_L)$ while its condensed spectral gap scales with the geometric mean $\sqrt{v_R v_L}$; crossing a vison cut induces a Jackiw–Rebbi kink when unmatched or transfers a Majorana zero mode smoothly when matched with an external vortex.

## 5. References {#references}

- Coleman, P., Miranda, E., & Tsvelik, A. M. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982.
- Seifert, U. F. P., Meng, T., & Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- Hwang, K. (2024), *Anyon condensation and confinement transition in a Kitaev spin liquid bilayer*, Phys. Rev. B **109**, 134412.
- Freitas, L. R. D., & Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104.
