---
id: "microscopic-spin-three-halves-quartets-and-materials"
sequence_total: 4
sequence_index: 3
sequence_title: "From Correlated Electrons to Spins"
sequence_group: "microscopic-spin-models"
topic_code: "MIC-103"
track_id: "microscopic-derivations"
title: "Spin-3/2 Quartets & Double Perovskites"
subtitle: "Extending strong-coupling perturbation theory from $d^5$ Kramers doublets to $t_{2g}^1$ $j_{\\mathrm{eff}} = 3/2$ quartets: vanishing bare magnetic dipoles, $1+3+5+7$ multipoles, fcc Chen–Pereira–Balents and edge-sharing twisted $\\mathrm{SU}(4)$ bonds, rival quadrupolar channels, and the $\\mathrm{Ba}_2\\mathrm{MgReO}_6$ testbed"
order: 30
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-09"
prerequisites: ""
conventions: "Single-electron $t_{2g}^1$ representation with effective orbital angular momentum $l = 1$ (physical orbital moment $\\mathbf{L} = -\\mathbf{l}$ inside $t_{2g}$, $\\hbar = 1$). Spin–orbit coupling $H_{\\mathrm{SOC}} = -\\lambda_{\\mathrm{SOC}} \\mathbf{l}\\cdot\\mathbf{S}$ ($\\lambda_{\\mathrm{SOC}} > 0$) stabilizes the $j_{\\mathrm{eff}} = 3/2$ quartet below the $j_{\\mathrm{eff}} = 1/2$ doublet by gap $\\Delta_{\\mathrm{SOC}} = 3\\lambda_{\\mathrm{SOC}}/2$. Ideal-ion isometry $W$ projects the $6$-state single-ion space into the $4$-state quartet. Two-electron $d^2$ Hubbard–Kanamori intermediates have dimensions $1 + 9 + 5$ ($^1S, {}^3P, {}^1D$) with gaps $U + 2J_H$, $U - 3J_H$, and $U - J_H$."
tags:
  - "spin-three-halves"
  - "multipolar-magnets"
  - "quadrupolar-order"
  - "superexchange"
  - "double-perovskites"
keywords:
  - "t2g^1 spin-orbit quartet"
  - "vanishing bare magnetic dipole"
  - "dipole quadrupole octupole exchange"
  - "Chen-Pereira-Balents fcc bond"
  - "twisted SU(4) permutation"
  - "de Farias quadrupolar spin liquid"
  - "Ba2MgReO6 double perovskite"
related_modules:
  - "microscopic-spin-half-derivation"
  - "microscopic-charge-density-validity-and-ring-exchange"
  - "microscopic-qsl-sc-kondo-coupling"
source_links:
  - label: "Chen, Pereira & Balents (2010), Phys. Rev. B 82, 174440"
    url: "https://arxiv.org/abs/1009.5115"
  - label: "Natori, Daghofer & Pereira (2017), Phys. Rev. B 96, 125109"
    url: "https://arxiv.org/abs/1704.06134"
  - label: "Yamada, Oshikawa & Jackeli (2018), Phys. Rev. Lett. 121, 097201"
    url: "https://arxiv.org/abs/1709.05252"
  - label: "Natori, Andrade & Pereira (2018), Phys. Rev. B 98, 195113"
    url: "https://arxiv.org/abs/1802.00044"
  - label: "Natori (2018), PhD Thesis, USP"
    url: "https://teses.usp.br/teses/disponiveis/76/76131/tde-25092018-161836/pt-br.html"
  - label: "de Farias et al. (2020), Phys. Rev. B 102, 075110"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Hirai et al. (2020), Phys. Rev. Research 2, 022063(R)"
    url: "https://arxiv.org/abs/2004.13928"
  - label: "Frontini et al. (2024), Phys. Rev. Lett. 133, 036501"
    url: "https://arxiv.org/abs/2311.01621"
  - label: "Soh, Merkel et al. (2024), Nat. Commun. 15, 10383"
    url: "https://arxiv.org/abs/2312.01767"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig02-t2g-soc.svg"
    alt: "Atomic spin-orbit level diagram comparing octahedral t2g^1 j_eff=3/2 spin-orbit quartets with vanishing bare magnetic dipole against t2g^5 j_eff=1/2 Kramers doublets."
    caption: "Octahedral $t_{2g}$ spin–orbit splitting comparing $d^1$ quartets and $d^5$ doublets: (a) a single $t_{2g}^1$ electron under $H_{\\mathrm{SOC}} = -\\lambda_{\\mathrm{SOC}}\\,\\mathbf{l}\\cdot\\mathbf{S}$ stabilizes the fourfold $j_{\\mathrm{eff}} = 3/2$ quartet ($\\Delta_{\\mathrm{SOC}} = \\frac{3}{2}\\lambda_{\\mathrm{SOC}}$) with identically zero bare magnetic dipole ($P(2\\mathbf{S} - \\mathbf{l})P = \\mathbf{0}$, $g_{\\mathrm{bare}} = 0$); (b) a single $t_{2g}^5$ hole reverses the multiplet order to yield the dipolar $j_{\\mathrm{eff}} = 1/2$ Kramers doublet ($g_{\\mathrm{eff}} = -2$)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/md-m3-spin32-quartet-multipolar-and-materials.png"
    alt: "Two-panel data figure showing (a) exact edge-sharing d^1 finite-Hund competition proving a rival channel beats the de Farias O^xy O^xy quadrupole across 0 < J_H < U/3, and (b) the Ba2MgReO6 5d^1 temperature phase hierarchy across T_m = 18 K and T_q = 33 K."
    caption: "Extending microscopic superexchange to $t_{2g}^1$ ($j_{\\mathrm{eff}} = 3/2$) spin–orbit quartets: (a) on an ideal edge-sharing $d^1$ bond, metal Hund coupling $0 < J_H < U/3$ splits the $J_H = 0$ twisted $\\mathrm{SU}(4)$ degeneracy yet leaves the rival Ising-like channel $|C_{\\sigma_s^z\\sigma_\\tau^z,\\,\\sigma_s^z\\sigma_\\tau^z}|$ strictly stronger than the target quadrupole $C_{O^{xy}, O^{xy}}$ by $10 J_H^2 U / D$ (in units of $t^2 / U$); (b) quantitative temperature phase hierarchy of the cubic double perovskite $\\mathrm{Ba}_2\\mathrm{MgReO}_6$ ($5d^1$) separating the quadrupolar transition ($T_q \\approx 33\\text{ K}$) from the canted antiferromagnetic transition ($T_m \\approx 18\\text{ K}$)."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Extending microscopic superexchange from $d^5$ Kramers doublets to $t_{2g}^1$ spin-$3/2$ ($j_{\\mathrm{eff}} = 3/2$) spin–orbit quartets: deriving exact fcc Chen–Pereira–Balents and edge-sharing twisted $\\mathrm{SU}(4)$ bond operators, proving why ideal orbital-swap hopping plus metal Hund coupling leaves a rival channel stronger than the de Farias quadrupole, and framing the $\\mathrm{Ba}_2\\mathrm{MgReO}_6$ double-perovskite testbed."
glossary_terms:
  - "schrieffer-wolff"
  - "gamma8-quartet"
  - "majorana-clifford"
  - "spherical-tensor-multipoles"
  - "spin-three-halves-clifford-dynkin"
  - "low-energy-projection"
  - "mott-insulators-local-moments"
  - "su2-so3-representations"
  - "hubbard-kanamori-multiplets"
  - "tp-isomorphism-spin-orbit"
---

Move from the right end of the $t_{2g}$ shell ($d^5$, one hole) to its left end ($d^1$, one electron), and the entire low-energy landscape transforms—even while the underlying two-particle Fock space stays **mathematically isomorphic in dimension** (MIC-103-F01; structural summary table in Section 1). Picture two neighboring $d^1$ ions sharing a crystal bridge: which orbital door opens for a virtual hop now depends intimately on a four-state spin–orbit-entangled wavefunction. When an electron passes through that door, the probability of finding the door open carries an electric **quadrupole**, while the spin transmitted through it mixes a magnetic **dipole** with a rank-3 **octupole**!

## 1. Bridging $d^5$ Kramers doublets to $d^1$ spin–orbit quartets {#doublet-to-quartet-bridge}

For a single $t_{2g}^1$ electron under octahedral spin–orbit coupling $H_{\mathrm{SOC}} = -\lambda_{\mathrm{SOC}}\,\mathbf{l}\cdot\mathbf{S}$ ($\lambda_{\mathrm{SOC}} > 0$, physical orbital moment $\mathbf{L} = -\mathbf{l}$), the ground manifold is no longer a $2$-state doublet—it is the **$4$-state $j_{\mathrm{eff}} = 3/2$ quartet** ($j = l + s = \frac{3}{2}$), separated from the excited $j_{\mathrm{eff}} = 1/2$ doublet by $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$.

Projecting onto the quartet through the exact $6 \times 4$ Clebsch–Gordan isometry $W$ ($W^\dagger W = \mathbf{1}_4$) yields a famous cancellation (`[Exact]`, Chen, Pereira, and Balents 2010):

$$
P\,\mathbf{S}\,P = \frac{1}{3}\,\mathbf{j},
\qquad
P\,\mathbf{l}\,P = \frac{2}{3}\,\mathbf{j},
\qquad
P\bigl(2\mathbf{S} - \mathbf{l}\bigr)P = \mathbf{0}.
$$

<details class="tufte-sidenote" id="sn-mic103-gamma8-quartet" markdown="1">
<summary>Wiki · Octahedral $\Gamma_8^+$ quartet &amp; multipoles</summary>

Under the cubic double group $O_h^*$, the four-dimensional $j_{\mathrm{eff}} = 3/2$ spin–orbit ground state transforms as the $\Gamma_8^+$ irrep, hosting dipole, quadrupole, and octupole moments even when its bare Landé dipole cancels. <span class="glossary-wiki-planned" data-glossary-term="gamma8-quartet" data-wiki-slug="octahedral-gamma8-quartets-and-multipoles">Concept Wiki note planned</span>

</details>

Because the physical magnetic dipole operator $\mathbf{M} \propto \mathbf{L} + 2\mathbf{S} = 2\mathbf{S} - \mathbf{l}$ **vanishes identically** inside the ideal-ion quartet (until ligand covalency or excited-state mixing restores a small moment), higher-rank multipoles take center stage! The $15$ traceless Hermitian generators of $\mathfrak{su}(4)$ acting on one site split cleanly under the $j = 3/2$ rotation Casimir $k(k+1)$ into **3 dipoles ($k = 1$), 5 quadrupoles ($k = 2$), and 7 octupoles ($k = 3$)**, turning every isolated two-site bond inside the same $\binom{12}{2} = 66$-state two-electron Fock space (with identical $1 + 9 + 5$ Kanamori $d^2$ multiplets $^1S, {}^3P, {}^1D$) into a **$16 \times 16$ multipolar exchange matrix**:

<details class="tufte-sidenote" id="sn-mic103-spherical-multipoles" markdown="1">
<summary>Wiki · Spherical tensor multipole algebra</summary>

Outer products on a spin-$S$ site decompose $\operatorname{End}(V_S) \cong \bigoplus_{k=0}^{2S} V_k$ into $(2S+1)^2 - 1$ traceless Hermitian multipoles with time-reversal parity $(-1)^k$: odd-rank magnetic dipoles/octupoles and even-rank electric quadrupoles. <span class="glossary-wiki-planned" data-glossary-term="spherical-tensor-multipoles" data-wiki-slug="spherical-tensor-multipoles">Concept Wiki note planned</span>

</details>

| Structural Feature | $t_{2g}^5$ ($j_{\mathrm{eff}} = 1/2$) | $t_{2g}^1$ ($j_{\mathrm{eff}} = 3/2$) |
| --- | --- | --- |
| Single-ion carrier & SOC sign | One $t_{2g}$ hole, $H_{\mathrm{SOC}} = +\lambda_{\mathrm{SOC}}\,\mathbf{S}\cdot\mathbf{l}_{\mathrm{eff}}$ | One $t_{2g}$ electron, $H_{\mathrm{SOC}} = -\lambda_{\mathrm{SOC}}\,\mathbf{l}\cdot\mathbf{S}$ |
| Ground manifold & splitting | $2$-state Kramers doublet ($-\lambda_{\mathrm{SOC}}$) | $4$-state spin–orbit quartet ($-\lambda_{\mathrm{SOC}}/2$, $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$) |
| Bare magnetic dipole projection | Nonzero effective moment $\propto \tilde{\mathbf{S}}$ | Identically zero: $P(2\mathbf{S} - \mathbf{l})P = \mathbf{0}$ |
| Single-site operator algebra | $3$ dipoles ($\mathfrak{su}(2)$) | $15$ multipoles ($3$ dipoles $+$ $5$ quadrupoles $+$ $7$ octupoles, $\mathfrak{su}(4)$) |
| Virtual two-particle Fock space | $66$-state two-hole space ($1 + 9 + 5$ multiplets) | $66$-state two-electron space ($1 + 9 + 5$ multiplets) |

## 2. Exact fcc $d^1$ bond: Chen–Pereira–Balents (2010) {#chen-pereira-balents}

On an $XY$-plane bond of a face-centered-cubic (fcc) double perovskite, only the $xy$ orbital ($n_{xy} = 1 - l_z^2$) hops directly with amplitude $t$. Exact projection into the $j_{\mathrm{eff}} = 3/2$ quartet yields (`[Exact]`, verified to `0` residual in SymPy):

$$
\begin{aligned}
\tilde{n}_{xy} &= \frac{3}{4}\mathbf{1}_4 - \frac{1}{3} j_z^2, \\[4pt]
\tilde{S}_{xy}^a &= c_a j_a - \frac{1}{3} j_z j_a j_z
\qquad \Bigl(c_{x,y} = \frac{1}{4},\; c_z = \frac{3}{4}\Bigr).
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-mic103-low-energy-projection" markdown="1">
<summary>Wiki · Low-energy projection &amp; realizability</summary>

Compressing orbital-selective operators $n_{xy}$ and $\mathbf{S}_{xy}$ through $W^\dagger (\cdot) W$ mixes multipolar ranks because subspace compression is not an algebra homomorphism—constraining which continuum couplings are microscopically realizable. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

Notice the immediate multipolar mixing: $\tilde{n}_{xy}$ is a rank-2 quadrupole, while $\tilde{S}_{xy}^a$ blends rank-1 dipoles and rank-3 octupoles. Writing $\tilde{n}_i \equiv \tilde{n}_{i,xy}$ and total projected spin $\tilde{\mathbf{S}}_j \equiv P\mathbf{S}_j P = \frac{1}{3}\mathbf{j}_j$, the normalized antiferromagnetic bond operator $A =$ $\tilde{\mathbf{S}}_{i,xy}\cdot\tilde{\mathbf{S}}_{j,xy} - \frac{1}{4}\tilde{n}_i \tilde{n}_j$ is strictly **rank 1** on the $16$-state bond, carrying a single nonzero eigenvalue **`-4/9`** and annihilating all `15` orthogonal two-site states!

In the charge-denominator regime $t^2 / U \ll \frac{3}{2}\lambda_{\mathrm{SOC}} \ll U - 3J_H$ (neglecting SOC splittings inside the virtual two-electron $d^2$ states), eliminating the full $66$-state Kanamori charge block ($^1S, {}^3P, {}^1D$ with bare charge gaps $U + 2J_H$, $U - 3J_H$, $U - J_H$) yields the exact metal-only second-order Hamiltonian (`[Exact in intermediate-SOC-neglect limit]`):

$$
\begin{aligned}
\frac{H_{\mathrm{fcc}}^{(2)}}{t^2}
&= 4\left[\frac{1}{3(U + 2J_H)} + \frac{2}{3(U - J_H)}\right] A \\
&\quad - \frac{\frac{3}{4}M + X}{U - 3J_H}
  - \frac{\frac{1}{4}M - X}{U - J_H}, \\[4pt]
M &= \tilde{n}_i(1 - \tilde{n}_j) + (1 - \tilde{n}_i)\tilde{n}_j, \\[4pt]
X &= \tilde{\mathbf{S}}_{i,xy}\cdot\bigl(\tilde{\mathbf{S}}_j - \tilde{\mathbf{S}}_{j,xy}\bigr)
  + (i \leftrightarrow j).
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-mic103-schrieffer-wolff" markdown="1">
<summary>Wiki · Schrieffer–Wolff perturbation theory</summary>

Eliminating the $1 + 9 + 5$ virtual two-electron $d^2$ states inside the $66$-state Fock block via second-order Schrieffer–Wolff projection fixes all multipolar bond coefficients simultaneously once hopping geometry is specified. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

Even in the common-$U$ limit ($J_H = 0$), the full electronic dimer gives $(4A - M)t^2/U$: whenever only one site occupies the active $xy$ orbital, that electron can still hop virtually onto a neighbor occupying $yz$ or $xz$, generating an extra orbital-density term $M$ beyond active-pair-only projections—reminding us that matching a phenomenological spin–orbital coefficient alone cannot distinguish metal-Hund, oxygen-Hund, and electrostatic mechanisms without keeping explicit ligand charge-transfer paths.

## 3. Edge-sharing $d^1$ honeycomb bonds: twisted $\mathrm{SU}(4)$ and the finite-$J_H$ obstruction {#edge-sharing-d1}

Now switch geometry from corner-sharing fcc double perovskites (Chen, Pereira, and Balents 2010; Natori, Daghofer, and Pereira 2017) to **edge-sharing $90^\circ$ tricoordinated/honeycomb bonds** (Yamada, Oshikawa, and Jackeli 2018; Natori, Andrade, and Pereira 2018; Natori 2018). On a $z$-bond normal to $xy$, ideal ligand-assisted hopping swaps $yz \leftrightarrow xz$ with spin conservation. Projecting into the quartet yields a remarkable Hermitian unitary link $W^\dagger T_\gamma W = \frac{t}{\sqrt{3}} L_\gamma$ ($L_\gamma^2 = \mathbf{1}_4$) obeying two exact geometric identities (`[Exact]`):

- **Central $\pi$-flux around every honeycomb hexagon:** Multiplying the six projected hopping links around an $xyzxyz$ plaquette gives **$L_x L_y L_z L_x L_y L_z = -\mathbf{1}_4$**—an exact central $\pi$-flux of the projected electronic hopping!
- **Twisted $\mathrm{SU}(4)$ permutation at $J_H = 0$:** Inside the **quartet-only Hubbard projection** at zero Hund coupling, second-order superexchange transmits every quartet state with equal amplitude magnitude, producing the twisted $\mathrm{SU}(4)$ swap Hamiltonian

$$
\begin{aligned}
H_{\mathrm{edge,quartet}}^{(2)}\bigl|_{J_H = 0}
&= \frac{2t^2}{3U}\Bigl[(\mathbf{1}_4 \otimes L_z)\operatorname{Swap} \\
&\qquad\qquad \times (\mathbf{1}_4 \otimes L_z^\dagger) - \mathbf{1}_{16}\Bigr].
\end{aligned}
$$

Eliminating charge in the **full $66$-state $t_{2g}$ Fock space** at $J_H = 0$ reproduces this exact same two-body twisted $\mathrm{SU}(4)$ swap plus a single-bond one-body quadrupole correction $-\frac{t^2}{U}[(\frac{2}{3}\mathbf{1}_4 - \tilde{n}_{i,xy}) + (\frac{2}{3}\mathbf{1}_4 - \tilde{n}_{j,xy})]$ (which sums to a scalar constant on any uniform tricoordinated lattice while leaving all 15 two-body Pauli-product channels unchanged).

How does this microscopic edge-sharing bond compare with the exactly solvable quadrupolar Kitaev spin liquid of de Farias, de Carvalho, Miranda, and Pereira (2020)? Factoring the four-dimensional $j_{\mathrm{eff}} = 3/2$ quartet into two commuting pseudospin-$\frac{1}{2}$ pairs $(\mathbf{s}, \boldsymbol{\tau})$ with Pauli matrices $\sigma_s^a = 2s^a$ and $\sigma_\tau^b = 2\tau^b$ ($a, b \in \{x, y, z\}$, where $\sigma_s^a \sigma_\tau^b$ spans the fifteen traceless $\mathfrak{su}(4)$ generators normalized to $\operatorname{Tr}(\sigma_s^a\sigma_\tau^b)^2 = 4$), the normalized $z$-bond quadrupole reads $O^{xy} = \frac{1}{\sqrt{3}}\{j_x, j_y\} = -4 s^z \tau^y = -\sigma_s^z \sigma_\tau^y$. Evaluating the exact $66$-state second-order bond tensor in the intermediate-$d^2$ charge-denominator window $t^2/U \ll \frac{3}{2}\lambda_{\mathrm{SOC}} \ll U - 3J_H$ exposes a sharp microscopic obstruction (`[Exact in intermediate-SOC-neglect limit]`, MIC-103-F02, panel a):

<details class="tufte-sidenote" id="sn-mic103-clifford-dynkin" markdown="1">
<summary>Wiki · Spin-$3/2$ Clifford &amp; Dynkin algebra</summary>

The five pairwise-anticommuting $j = 3/2$ quadrupoles generate the real Clifford algebra $\mathrm{Cl}(5,0)$, organizing the $15$ $\mathfrak{su}(4)$ multipoles into the $3 + 9 + 3$ integrability box underlying solvable spin-$3/2$ Kitaev models. <span class="glossary-wiki-planned" data-glossary-term="spin-three-halves-clifford-dynkin" data-wiki-slug="spin-three-halves-clifford-and-dynkin">Concept Wiki note planned</span>

</details>

1. In the declared physical axes, the hopping link equals $L_z = -O^{xy}$ identically, and all five quadrupoles square to $\mathbf{1}_4$ and anticommute pairwise. At $J_H = 0$, decomposing the two-body bond operator across the $15$ non-identity two-pseudospin Pauli products yields **fifteen equal-magnitude diagonal entries $\pm t^2/(6U)$**: the target quadrupole $O_i^{xy} O_j^{xy}$ is indeed present with $+t^2/(6U)$, yet shares exact degeneracy with fourteen rival channels!
2. Turning on metal Hund coupling $0 < J_H < U/3$ inside the $66$-state Kanamori resolvent splits that degeneracy analytically—with $D \equiv 6(U + 2J_H)(U - J_H)(U - 3J_H)$—between the target quadrupole and the orthogonal Ising-like diagonal spin–orbital pseudospin product $\sigma_s^z \sigma_\tau^z$:

$$
\begin{aligned}
\frac{C_{O^{xy}, O^{xy}}}{t^2}
&= \frac{U^2 + 3U J_H - 3J_H^2}{D}, \\[4pt]
\frac{C_{\sigma_s^z\sigma_\tau^z,\,\sigma_s^z\sigma_\tau^z}}{t^2}
&= -\frac{U^2 + 3U J_H + 7J_H^2}{D}.
\end{aligned}
$$

Because both local operators carry identical trace norm ($\operatorname{Tr} O^2 = 4$), **the rival channel strictly exceeds the target quadrupole across the entire physical Hund window $0 < J_H < U/3$ by an exact margin**

$$
\bigl|C_{\sigma_s^z\sigma_\tau^z}\bigr| - C_{O^{xy}, O^{xy}} = \frac{10 J_H^2 t^2}{D} > 0.
$$

Thus metal Hund coupling alone *cannot* select a pure de Farias quadrupolar Kitaev interaction out of ideal orbital-swap hopping! Stabilizing a dominant quadrupolar bond microscopically requires explicit direct $d$–$d$ overlaps, ligand charge-transfer pathways, or symmetry-lowering lattice perturbations—defining a crisp, falsifiable microscopic agenda (`[Open research direction]`).

## 4. Material testbed: cubic double perovskite $\mathrm{Ba}_2\mathrm{MgReO}_6$ ($5d^1$) {#ba2mgreo6-testbed}

Why must microscopic electronic quartet models always be benchmarked against real multipolar crystals? The $5d^1$ ($\mathrm{Re}^{6+}$) cubic double perovskite $\mathrm{Ba}_2\mathrm{MgReO}_6$ provides a flagship experimental proving ground (MIC-103-F02, panel b):

- **Two separated ordering transitions:** Synchrotron X-ray diffraction and resonant elastic X-ray scattering establish a cubic-to-tetragonal quadrupolar transition at **$T_q \approx 33\text{ K}$**—identifying staggered $x^2 - y^2$ quadrupolar order at wavevector $[001]$ coexisting with uniform $3z^2 - r^2$ order—well above the canted antiferromagnetic transition at **$T_m \approx 18\text{ K}$** (Hirai *et al.* 2020; Soh, Merkel *et al.* 2024).
- **Electronic exchange vs. dynamic Jahn–Teller lattice coupling:** Resonant inelastic X-ray scattering (RIXS) at the Re $L_3$ edge reveals strongly asymmetric, temperature-dependent spin–orbit excitation lineshapes accounted for by a dynamic Jahn–Teller vibronic model (Frontini *et al.* 2024), while resonant X-ray modeling indicates that elastic lattice coupling plays a decisive role in selecting the staggered $x^2 - y^2$ channel over competing uniform electronic instabilities.

Taken together, exact strong-coupling bond algebra and RIXS/X-ray constraints on $d^1$ double perovskites show that metal-only orbital-swap superexchange sits right on a twisted $\mathrm{SU}(4)$ manifold where fifteen multipolar channels compete nearly equally. Resolving how direct $d$–$d$ overlaps, ligand charge-transfer intermediates, and Jahn–Teller lattice coupling tip that balance—and how a $d^1$ quartet couples across an interface to a proximate superconductor—sets the stage for the interfacial Kondo derivation next.

<div class="seminar-callout callout-navy">
<p><strong>Epistemic scope &amp; open questions:</strong> All fcc Chen–Pereira–Balents and edge-sharing $66$-state second-order operator formulas above are exact algebraic identities in the $t^2/U \ll \frac{3}{2}\lambda_{\mathrm{SOC}} \ll U - 3J_H$ charge-denominator window, cross-checked symbolically and numerically in the $66$-state two-electron Fock space. Selecting realistic ligand charge-transfer parameters and quantifying coupled spin–vibronic orders in $5d^1$ crystals remain open research problems.</p>
</div>

## 5. References {#references}

- Chen, G., Pereira, R., and Balents, L. (2010), *Exotic phases induced by strong spin-orbit coupling in ordered double perovskites*, Phys. Rev. B **82**, 174440, [arXiv:1009.5115](https://arxiv.org/abs/1009.5115).
- Natori, W. M. H., Daghofer, M., and Pereira, R. G. (2017), *Dynamics of a $j = 3/2$ quantum spin liquid* (fcc double perovskites), Phys. Rev. B **96**, 125109, [arXiv:1704.06134](https://arxiv.org/abs/1704.06134).
- Yamada, M. G., Oshikawa, M., and Jackeli, G. (2018), *Emergent $\mathrm{SU}(4)$ symmetry in $\alpha\text{-}\mathrm{ZrCl}_3$ and crystalline spin-orbital liquids*, Phys. Rev. Lett. **121**, 097201, [arXiv:1709.05252](https://arxiv.org/abs/1709.05252).
- Natori, W. M. H., Andrade, E. C., and Pereira, R. G. (2018), *$\mathrm{SU}(4)$-symmetric spin-orbital liquids on the hyperhoneycomb lattice* (tricoordinated edge-sharing $d^1$ superexchange), Phys. Rev. B **98**, 195113, [arXiv:1802.00044](https://arxiv.org/abs/1802.00044).
- Natori, W. M. H. (2018), *$j = 3/2$ Quantum spin-orbital liquids*, PhD thesis, Universidade de São Paulo (USP), [USP TEDE](https://teses.usp.br/teses/disponiveis/76/76131/tde-25092018-161836/pt-br.html).
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110, [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- Hirai, D., Sagayama, H., Gao, S., Ohsumi, H., Chen, G., Arima, T., and Hiroi, Z. (2020), *Detection of multipolar orders in the spin-orbit-coupled $5d$ Mott insulator $\mathrm{Ba}_2\mathrm{MgReO}_6$*, Phys. Rev. Research **2**, 022063(R), [arXiv:2004.13928](https://arxiv.org/abs/2004.13928).
- Frontini, F. I., Johnstone, G. H. J., Iwahara, N., Bhattacharyya, P., Bogdanov, N. A., Hozoi, L., Upton, M. H., Casa, D. M., Hirai, D., and Kim, Y.-J. (2024), *Spin-orbit-lattice entangled state in $A_2\mathrm{MgReO}_6$ ($A = \mathrm{Ca}, \mathrm{Sr}, \mathrm{Ba}$) revealed by resonant inelastic X-ray scattering*, Phys. Rev. Lett. **133**, 036501, [arXiv:2311.01621](https://arxiv.org/abs/2311.01621).
- Soh, J.-R., Merkel, M. E., Pourovskii, L. V., Živković, I., Malanyuk, O., Pásztorová, J., Francoual, S., Hirai, D., Urru, A., Tolj, D., Fiore Mosca, D., Yazyev, O. V., Spaldin, N. A., Ederer, C., and Rønnow, H. M. (2024), *Spectroscopic signatures and origin of hidden order in $\mathrm{Ba}_2\mathrm{MgReO}_6$*, Nature Communications **15**, 10383, [arXiv:2312.01767](https://arxiv.org/abs/2312.01767).
