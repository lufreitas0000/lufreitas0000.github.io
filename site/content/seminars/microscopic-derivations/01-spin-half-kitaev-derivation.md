---
id: "microscopic-spin-half-derivation"
sequence_total: 4
sequence_index: 1
sequence_title: "From Correlated Electrons to Spins"
sequence_group: "microscopic-spin-models"
topic_code: "MIC-101"
track_id: "microscopic-derivations"
title: "Spin-1/2 Superexchange from Orbitals"
subtitle: "Deriving the extended Kitaev–Heisenberg–Gamma ($J, K, \\Gamma, \\Gamma'$) tensor from edge-sharing $d^5$ Hubbard–Kanamori octahedra, separating charge projection from finite spin–orbit fourth-order paths, proving the universal scalar-bias scaling law and $\\mathrm{SO}(3) \\to D_2$ Null-DM theorem, and exploring parameters live"
order: 10
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Natural units $\\hbar = 1$. Canonical QSL spin-$1/2$ bond Hamiltonian $H_{\\mathrm{bond}} = \\mathbf{S}_i^T \\mathbf{J}_\\gamma \\mathbf{S}_j$ with $S_i^a = \\sigma_i^a / 2$ (Pauli-unit conversion $\\mathbf{J}_\\gamma^{\\mathrm{Pauli}} = \\mathbf{J}_\\gamma / 4$), energies in eV or meV. Single-hole $d^5$ $t_{2g}$ representation under $H_{\\mathrm{SOC}} = +\\lambda_{\\mathrm{SOC}} \\mathbf{S}\\cdot\\mathbf{l}_{\\mathrm{eff}}$ ($j_{\\mathrm{eff}} = 1/2$ ground Kramers doublet at $-\\lambda_{\\mathrm{SOC}}$, $j_{\\mathrm{eff}} = 3/2$ excited quartet at $+\\lambda_{\\mathrm{SOC}}/2$, gap $\\Delta_{\\mathrm{SOC}} = 3\\lambda_{\\mathrm{SOC}}/2$). Hubbard–Kanamori two-hole $d^4$ gaps: $\\Delta_1 = U - 3J_H$ ($L=1$), $\\Delta_2 = U - J_H$ ($L=2$), $\\Delta_0 = U + 2J_H$ ($L=0$). Symmetrized scalar-bias denominators $R_L(\\delta) = \\Delta_L / (\\Delta_L^2 - \\delta^2)$ with $\\xi_L = \\delta / \\Delta_L$."
tags:
  - "kitaev-materials"
  - "hubbard-kanamori"
  - "schrieffer-wolff"
  - "superexchange"
  - "spin-orbit-coupling"
  - "quantum-spin-liquids"
keywords:
  - "Jackeli-Khaliullin mechanism"
  - "Rau-Lee-Kee exchange tensor"
  - "d4 multiplet projectors"
  - "finite spin-orbit coupling"
  - "scalar-biased superexchange"
  - "SO(3) to D2 Null-DM theorem"
  - "66-state Fock oracle"
related_modules:
  - "microscopic-charge-density-validity-and-ring-exchange"
  - "microscopic-spin-three-halves-quartets-and-materials"
  - "microscopic-qsl-sc-kondo-coupling"
source_links:
  - label: "Jackeli & Khaliullin (2009), Phys. Rev. Lett. 102, 017205"
    url: "https://arxiv.org/abs/0809.4658"
  - label: "Bravyi, DiVincenzo & Loss (2011), Ann. Phys. 326, 2793"
    url: "https://arxiv.org/abs/1105.0675"
  - label: "Rau, Lee & Kee (2014), Phys. Rev. Lett. 112, 077204"
    url: "https://arxiv.org/abs/1310.7940"
  - label: "Winter et al. (2016), Phys. Rev. B 93, 214431"
    url: "https://arxiv.org/abs/1603.02548"
  - label: "Pereira & Egger (2020), Phys. Rev. Lett. 125, 227202"
    url: "https://arxiv.org/abs/2008.05334"
  - label: "Freitas et al. (2024), npj Quantum Materials 9, 33"
    url: "https://arxiv.org/abs/2311.15750"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig05-octahedra.svg"
    alt: "Edge-sharing honeycomb transition-metal octahedra forming three mutually orthogonal 90-degree bond planes and two-path d-p-d superexchange interference."
    caption: "Edge-sharing $MX_6$ octahedra and two-path $90^\\circ$ superexchange interference: left, shared ligand edges form three mutually orthogonal bond planes along the $x, y, z$ Kitaev axes; right, destructive interference between the two symmetric $d\\text{–}p\\text{–}d$ ligand bridges cancels isotropic Heisenberg $J$ and isolates ferromagnetic Kitaev exchange $K_{\\mathrm{JK}} \\propto J_H$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/md-m1-t2g5-multiplets-bias-and-soc.png"
    alt: "Three-panel data figure showing (a) exact second-order t2g^5 exchange couplings J, K, Gamma, and Gamma-prime versus Hund ratio J_H/U for alpha-RuCl3 and pure Jackeli-Khaliullin limits, (b) universal scalar-bias enhancement factor and SO(3)-to-D2 Null-DM theorem, and (c) 66-state finite-SOC fourth-order exchange shifts on alpha-RuCl3 and Na2IrO3."
    caption: "Exact microscopic spin-$1/2$ superexchange structure: (a) analytic second-order $J, K, \\Gamma, \\Gamma'$ curves versus $J_H/U$ for idealized $\\alpha\\text{-}\\mathrm{RuCl}_3$ ($U = 3.0\\text{ eV}$, $t_1 = 0.05\\text{ eV}$, $t_2 = 0.16\\text{ eV}$, $t_3 = -0.19\\text{ eV}$, trigonal $t_4 = -0.02\\text{ eV}$) alongside pure ligand-mediated $K_{\\mathrm{JK}}$ at $t_2 = 0.16\\text{ eV}$ (which extends below the plotted window at larger $J_H/U$); (b) exact universal scalar-bias enhancement $(1+\\xi_1\\xi_2)/((1-\\xi_1^2)(1-\\xi_2^2))$ shared identically by $K, \\Gamma, \\Gamma'$—rising steeply toward the lowest $d^4$ multiplet gap boundary $|\\delta| \\to \\Delta_1 = U - 3J_H$ ($|\\delta|/U = 0.34$ at $J_H/U = 0.22$)—while $\\mathbf{D}(\\delta) \\equiv \\mathbf{0}$ for every real symmetric hopping matrix; (c) fourth-order $66$-state finite-SOC shifts on the $\\alpha\\text{-}\\mathrm{RuCl}_3$ (abbreviated $\\mathrm{RuCl}_3$ in the axis label) and $\\mathrm{Na}_2\\mathrm{IrO}_3$ reference sets, showing neutral $j_{\\mathrm{eff}} = 3/2$ virtual paths doubling $|J|$ in $\\alpha\\text{-}\\mathrm{RuCl}_3$ and reversing the sign of $J$ to $-1.65\\text{ meV}$ in $\\mathrm{Na}_2\\mathrm{IrO}_3$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "How edge-sharing $t_{2g}^5$ transition-metal octahedra generate bond-directional Kitaev exchange ($J, K, \\Gamma, \\Gamma'$): exact $d^4$ Hubbard–Kanamori multiplet projectors, Jackeli–Khaliullin path interference, finite spin–orbit fourth-order corrections, the universal electric-bias enhancement law and $\\mathrm{SO}(3) \\to D_2$ Null-DM theorem, and an interactive superexchange explorer."
glossary_terms:
  - "schrieffer-wolff"
  - "low-energy-projection"
  - "mott-insulators-local-moments"
  - "gamma8-quartet"
  - "su2-so3-representations"
  - "hubbard-kanamori-multiplets"
  - "tp-isomorphism-spin-orbit"
  - "kitaev-honeycomb-model"
---

Why does a strongly correlated honeycomb Mott insulator such as $\alpha\text{-}\mathrm{RuCl}_3$ or $\mathrm{Na}_2\mathrm{IrO}_3$ produce bond-directional Ising exchange $K S_i^\gamma S_j^\gamma$ instead of an ordinary isotropic Heisenberg magnet? The physical mechanism is **quantum interference across two-hole intermediate multiplets** (Jackeli and Khaliullin 2009; MIC-101-F01). In an edge-sharing ligand octahedron, strong cubic crystal fields and spin–orbit coupling trap a single $t_{2g}$ hole inside a spin–orbit-entangled $j_{\mathrm{eff}} = 1/2$ Kramers doublet. When that hole hops virtually onto a neighboring ion and returns across the two $90^\circ$ ligand bridges, the interfering $d^4$ multiplet pathways cancel isotropic spin exchange identically—leaving behind pure ferromagnetic Kitaev exchange proportional to Hund's coupling $J_H$, dressed in real crystals by direct $d$–$d$ overlap and trigonal distortions $(J, \Gamma, \Gamma')$ (Rau, Lee, and Kee 2014).

<details class="tufte-sidenote" id="sn-mic101-mott-moments" markdown="1">
<summary>Wiki · Mott insulators &amp; local moments</summary>

Large-$U$ charge freezing reduces correlated electrons to finite-dimensional local moments $\mathcal{H}_\Lambda = \bigotimes_v V_S$ whose operator algebra organizes by rotational rank even when lattice exchange breaks $\mathrm{SO}(3)$. <span class="glossary-wiki-planned" data-glossary-term="mott-insulators-local-moments" data-wiki-slug="mott-insulators-local-moments">Concept Wiki note planned</span>

</details>

Starting from the two-site Hubbard–Kanamori–spin–orbit Hamiltonian, canonical Schrieffer–Wolff projection connects orbital geometry directly to second-order multiplet closed forms, proves the scalar-bias enhancement and Null-Dzyaloshinskii–Moriya selection rule, and exposes how fourth-order neutral $j_{\mathrm{eff}} = 3/2$ intermediates reshape real Kitaev materials.

## 1. Octahedral $t_{2g}^5$ multiplets and exact $d^4$ projector algebra {#kanamori-multiplets}

Inside an ideal ligand octahedron, the three $t_{2g}$ orbitals $(yz, xz, xy)$ obey the $T$–$P$ isomorphism $\mathbf{L}_{t_{2g}} = -\mathbf{l}_{\mathrm{eff}}$ ($l_{\mathrm{eff}} = 1$). In the single-hole representation of $d^5$, on-site spin–orbit coupling $H_{\mathrm{SOC}} = +\lambda_{\mathrm{SOC}}\,\mathbf{S}\cdot\mathbf{l}_{\mathrm{eff}}$ splits the six single-hole states cleanly into the low-energy $j_{\mathrm{eff}} = 1/2$ Kramers doublet at $-\lambda_{\mathrm{SOC}}$ and the excited $j_{\mathrm{eff}} = 3/2$ quartet at $+\lambda_{\mathrm{SOC}}/2$, separated by $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$.

<details class="tufte-sidenote" id="sn-mic101-tp-isomorphism" markdown="1">
<summary>Wiki · T–P isomorphism &amp; spin–orbit coupling</summary>

Projecting atomic orbital angular momentum into the octahedral $t_{2g}$ triplet inverts its sign ($\mathcal{P}_{t_{2g}}\mathbf{L}\mathcal{P}_{t_{2g}} = -\mathbf{l}_{\mathrm{eff}}$), reversing the spin–orbit level order between $d^5$ holes ($j_{\mathrm{eff}} = 1/2$ doublet) and $d^1$ electrons ($j_{\mathrm{eff}} = 3/2$ quartet). <span class="glossary-wiki-planned" data-glossary-term="tp-isomorphism-spin-orbit" data-wiki-slug="tp-isomorphism-spin-orbit">Concept Wiki note planned</span>

</details>

A virtual hop from site $j$ to site $i$ creates a two-hole $d^4$ intermediate state spanning $\binom{6}{2} = 15$ configurations governed by the spherically symmetric Hubbard–Kanamori interaction

$$
\begin{aligned}
V_{\mathrm{HK}}
&= \sum_i \biggl[\frac{U - 3J_H}{2}(\bar{N}_i - \mathbf{1})^2 \\
&\qquad\qquad - 2J_H\,\mathbf{S}_i^2 - \frac{J_H}{2}\,\mathbf{L}_i^2\biggr],
\end{aligned}
$$

where $\bar{N}_i = \sum_{\alpha,\sigma} h_{i\alpha\sigma}^\dagger h_{i\alpha\sigma}$ counts $t_{2g}$ holes on site $i$. Exact diagonalization of $V_{\mathrm{HK}}$ partitions the $15$ two-hole states into three orthogonal multiplet projectors $P_{[L]}$ with exact excitation gaps (`[Exact]`):

- **$L = 1$ ($^3P$, $9$-fold Hund triplet):** $\Delta_1 = U - 3J_H$ (lowest charge-transfer intermediate).
- **$L = 2$ ($^1D$, $5$-fold singlet):** $\Delta_2 = U - J_H$.
- **$L = 0$ ($^1S$, $1$-fold singlet):** $\Delta_0 = U + 2J_H$.

<details class="tufte-sidenote" id="sn-mic101-kanamori-multiplets" markdown="1">
<summary>Wiki · Hubbard–Kanamori charge multiplets</summary>

Rotationally invariant Coulomb repulsion $U$ and Hund exchange $J_H$ split the $15$ two-hole ($d^4$) or two-electron ($d^2$) $t_{2g}$ virtual configurations into the exact $^3P$, $^1D$, and $^1S$ charge-transfer sectors governing superexchange denominators. <span class="glossary-wiki-planned" data-glossary-term="hubbard-kanamori-multiplets" data-wiki-slug="hubbard-kanamori-multiplets">Concept Wiki note planned</span>

</details>

Working in the canonical spin-$1/2$ bond convention $H_{\mathrm{bond}} = \mathbf{S}_i^T \mathbf{J}_\gamma \mathbf{S}_j$ ($S_i^a = \frac{1}{2}\sigma_i^a$, converting to Pauli-unit lattice models via $\mathbf{J}_\gamma^{\mathrm{Pauli}} = \mathbf{J}_\gamma/4$), second-order Schrieffer–Wolff projection onto the $j_{\mathrm{eff}} = 1/2$ manifold $P_0$ takes the multiplet-resolved form

$$
\begin{aligned}
H_{\mathrm{eff}}^{(2)}
&= -\sum_{\langle ij\rangle_\gamma}\sum_{L=0}^{2} \frac{1}{\Delta_L}\,P_0\,T_{-1} \\
&\qquad \times \Bigl(P_{i,[L]}^{(2)} + P_{j,[L]}^{(2)}\Bigr)T_1\,P_0,
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-mic101-schrieffer-wolff" markdown="1">
<summary>Wiki · Schrieffer–Wolff perturbation theory</summary>

Unitary block-diagonalization $H_{\mathrm{eff}} = P_0 e^S H e^{-S} P_0$ eliminates high-energy charge sectors systematically while requiring every low-energy observable to undergo the same rotation. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

where $T_1$ creates a doublon–holon pair and $T_{-1}$ restores single occupancy. Along a $z$-type bond between $t_{2g}$ orbitals $(yz, xz, xy)$, the symmetry-allowed real symmetric hopping matrix $\mathbf{T}_z$ and the resulting canonical bond exchange tensor $\mathbf{J}_z$ take the explicit $3 \times 3$ forms

$$
\mathbf{T}_z =
\begin{pmatrix}
t_1 & t_2 & t_4 \\
t_2 & t_1 & t_4 \\
t_4 & t_4 & t_3
\end{pmatrix},
\qquad
\mathbf{J}_z =
\begin{pmatrix}
J & \Gamma & \Gamma' \\
\Gamma & J & \Gamma' \\
\Gamma' & \Gamma' & J + K
\end{pmatrix},
$$

where $t_2$ is the $90^\circ$ ligand-mediated bridge, $t_1, t_3$ are direct $d$–$d$ overlaps, and $t_4$ captures trigonal distortion. Exact symbolic contraction (verified to $\le 1.04 \times 10^{-17}\text{ eV}$ against an independent $66$-state sparse Fock oracle) yields clean partial-fraction closed forms in terms of the inverse multiplet gaps $R_L \equiv 1/\Delta_L$ (MIC-101-F03, panel a):

$$
\begin{aligned}
J &= \frac{4(2t_1 + t_3)^2}{27} R_0
  + \frac{4(2t_1^2 + 4t_1 t_3 - 3t_4^2)}{9} R_1 \\
  &\quad + \frac{4(2t_1^2 - 4t_1 t_3 + 2t_3^2 + 9t_4^2)}{27} R_2, \\[4pt]
K &= \frac{4}{9}\Bigl((t_1 - t_3)^2 - 3t_2^2 + 3t_4^2\Bigr)\bigl(R_1 - R_2\bigr), \\[4pt]
\Gamma &= \frac{4}{9}\Bigl(2 t_2(t_1 - t_3) + 3t_4^2\Bigr)\bigl(R_1 - R_2\bigr), \\[4pt]
\Gamma' &= \frac{4}{9}\,t_4\bigl(3t_2 - t_1 + t_3\bigr)\bigl(R_1 - R_2\bigr).
\end{aligned}
$$

Notice immediately why the pure ligand-mediated limit ($t_1 = t_3 = t_4 = 0$) is so special: because $R_1 - R_2 = 2J_H / [(U - 3J_H)(U - J_H)]$, all of $J, \Gamma, \Gamma'$ vanish identically and only ferromagnetic Kitaev exchange survives, $K = -\frac{8 J_H t_2^2}{3(U - 3J_H)(U - J_H)}$. Setting $J_H = 0$ collapses $R_1 = R_2$ and annihilates all three anisotropic couplings $(K, \Gamma, \Gamma')$ identically!

## 2. Scalar-biased superexchange and the $\mathrm{SO}(3) \to D_2$ Null-DM theorem {#biased-null-dm}

Applying an electrostatic potential bias $H_E = \frac{\delta}{2}(\bar{N}_i - \bar{N}_j)$ ($\delta = \epsilon_i - \epsilon_j$, $|\delta| < \Delta_1$) across a bond shifts the forward and backward intermediate gaps to $\Delta_L \pm \delta$, replacing $1/\Delta_L$ everywhere by the symmetrized denominator $R_L(\delta) = \Delta_L / (\Delta_L^2 - \delta^2)$.

Because $K$, $\Gamma$, and $\Gamma'$ depend on the multiplet denominators **exclusively through the single difference $R_1(\delta) - R_2(\delta)$**, exact symbolic algebra proves that all three anisotropic exchanges obey the identical universal enhancement law (`[Exact theorem]`, MIC-101-F03, panel b):

$$
\frac{K(\delta)}{K(0)} = \frac{\Gamma(\delta)}{\Gamma(0)} = \frac{\Gamma'(\delta)}{\Gamma'(0)}
= \frac{1 + \xi_1 \xi_2}{(1 - \xi_1^2)(1 - \xi_2^2)},
\qquad
\xi_L \equiv \frac{\delta}{\Delta_L}.
$$

Does breaking bond inversion with a scalar voltage $\delta \neq 0$ induce an antisymmetric Dzyaloshinskii–Moriya (DM) vector $\mathbf{D}(\delta) \cdot (\mathbf{S}_i \times \mathbf{S}_j)$? **No—strictly zero identically** (`[Exact theorem]`):

<div class="seminar-callout callout-navy">
<p><strong>$\mathrm{SO}(3) \to D_2$ Null-DM Selection Rule:</strong> For <em>any</em> real symmetric orbital hopping matrix $\mathbf{T}_{ij} = \mathbf{T}_{ij}^T$ and arbitrary scalar bias $\delta$—under zero trigonal crystal-field splitting ($\Delta_{\mathrm{trig}} = 0$) and spherically symmetric Kanamori–SOC local terms—the antisymmetric DM vector vanishes identically on every directed doublon channel: $\mathbf{D}(\delta) \equiv \mathbf{0}$ (verified to $&lt; 10^{-14}$ against the $66$-state Fock oracle).</p>
</div>

The geometric proof takes one sentence: any real symmetric $\mathbf{T}_{ij}$ diagonalizes via a simultaneous $\mathrm{SO}(3)$ orbital–spin rotation $\mathbf{T}_{ij} = O \Lambda O^T$ that leaves $V_{\mathrm{HK}}$ and $H_{\mathrm{SOC}}$ invariant; in that principal-axis frame, each dihedral $\pi$-rotation $C_{2x}, C_{2y}, C_{2z} \in D_2$ fixes sites $i$ and $j$ (leaving $\delta$ invariant) while flipping off-diagonal spin bilinears $S_i^a S_j^b$ ($a \neq b$). Hence the exchange tensor is diagonal in the principal frame and strictly symmetric in the crystal frame. Generating $\mathbf{D} \neq \mathbf{0}$ requires genuinely asymmetric hopping $\mathbf{T}_{ij} \neq \mathbf{T}_{ij}^T$ or non-commuting site crystal fields.

## 3. Interactive $t_{2g}^5$ superexchange and scalar-bias explorer {#interactive-sw-explorer}

Sweep the Hund ratio $J_H / U$ and electrostatic bond bias $|\delta| / U$ below—or switch between pure Jackeli–Khaliullin, $\alpha\text{-}\mathrm{RuCl}_3$, $\mathrm{Na}_2\mathrm{IrO}_3$, and biased-bond presets—to inspect exact second-order $(J, K, \Gamma, \Gamma')$ curves and the universal scalar-bias enhancement factor live:

<figure class="kmf-island kmf-island--wide" id="kd-sw-explorer" aria-labelledby="kd-sw-explorer-caption">
<figcaption id="kd-sw-explorer-caption">Interactive t<sub>2g</sub><sup>5</sup> Hubbard–Kanamori superexchange and scalar-bias explorer</figcaption>
<p class="kmf-caption">Left: exact second-order canonical spin-1/2 couplings (J, K, &Gamma;, &Gamma;') in meV versus J<sub>H</sub>/U. Right: universal scalar-bias enhancement K(&delta;)/K(0) = &Gamma;(&delta;)/&Gamma;(0) = &Gamma;'(&delta;)/&Gamma;'(0) alongside the SO(3) &rarr; D<sub>2</sub> Null-DM theorem.</p>
<div class="kmf-viewport">
<img class="kd-sw-static" src="../../assets/img/islands/kd-sw-explorer-static.svg" alt="Static fallback diagram of exact second-order t2g^5 superexchange couplings J, K, Gamma, Gamma-prime versus Hund ratio J_H/U and universal scalar-bias enhancement." loading="lazy" decoding="async">
<canvas width="920" height="420" role="img" aria-label="Interactive t2g^5 superexchange and scalar-bias canvas" hidden></canvas>
</div>
<div class="kmf-controls kd-sw-controls" hidden>
<div class="kmf-relax-row">
<label for="kd-jh-ratio">Hund ratio J<sub>H</sub> / U: <output name="jh-ratio-out" for="kd-jh-ratio">0.16</output>
<input id="kd-jh-ratio" name="jh-ratio" type="range" min="0.02" max="0.24" step="0.01" value="0.16"></label>
<label for="kd-delta-ratio">Scalar bias |&delta;| / U: <output name="delta-ratio-out" for="kd-delta-ratio">0.00</output>
<input id="kd-delta-ratio" name="delta-ratio" type="range" min="0.00" max="0.28" step="0.01" value="0.00"></label>
</div>
<div class="kmf-relax-row">
<button type="button" data-preset="jackeli">Pure Jackeli–Khaliullin</button>
<button type="button" data-preset="rucl3">&alpha;-RuCl<sub>3</sub> ref</button>
<button type="button" data-preset="na2iro3">Na<sub>2</sub>IrO<sub>3</sub> ref</button>
<button type="button" data-preset="biased">Biased &alpha;-RuCl<sub>3</sub> (&delta;=0.10U)</button>
</div>
<p class="kmf-readout kd-sw-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">Exact closed-form multiplet-projector formulas verified to &lt; 10<sup>&minus;15</sup> eV against the 66-state sparse Fock oracle.</p>
</figure>

<script type="module" src="../../assets/js/kd_superexchange_explorer.mjs"></script>

## 4. Separating $34$-state charge projection from $66$-state finite-SOC fourth order {#finite-soc-fourth-order}

Textbook analytic formulas implicitly live inside a **$34$-state charge-denominator approximation** on a two-site bond: keeping the $4$-state $j_{\mathrm{eff}} = 1/2 \otimes 1/2$ ground manifold plus the $15 + 15$ doublon–holon states while neglecting SOC splittings inside $d^4$ and omitting the $32$ singly occupied neutral states involving $j_{\mathrm{eff}} = 3/2$ ($16$ in $\frac{1}{2} \otimes \frac{3}{2} \oplus \frac{3}{2} \otimes \frac{1}{2}$ and $16$ in $\frac{3}{2} \otimes \frac{3}{2}$). Physically, that approximation requires the scale window $t^2 / U \ll \frac{3}{2}\lambda_{\mathrm{SOC}} \ll U - 3J_H$, *not* a literal $\lambda_{\mathrm{SOC}} \to \infty$ limit.

<details class="tufte-sidenote" id="sn-mic101-low-energy-projection" markdown="1">
<summary>Wiki · Low-energy projection &amp; realizability</summary>

Compressing microscopic operators into a low-energy subspace does not preserve operator products; tracking which intermediate states are truncated clarifies what a projected effective Hamiltonian can and cannot represent. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

Retaining the full $\binom{12}{2} = 66$-state two-hole Fock space with explicit $+\lambda_{\mathrm{SOC}}\,\mathbf{S}\cdot\mathbf{l}_{\mathrm{eff}}$ activates neutral $j_{\mathrm{eff}} = 3/2$ intermediate pathways at fourth order in the Hermitian Bravyi–DiVincenzo–Loss (BDL) / Takahashi expansion (with $V_{PP} = 0$ for two-site bond hopping; Winter *et al.* 2016; MIC-101-F03, panel c):

$$
\begin{aligned}
H_{\mathrm{eff}}^{(4)}
&= -\underbrace{V_{PQ} R_Q V_{QQ} R_Q V_{QQ} R_Q V_{QP}}_{\text{intermediate-chain term}} \\[6pt]
&\quad + \frac{1}{2}\underbrace{\bigl\{V_{PQ} R_Q^2 V_{QP},\, V_{PQ} R_Q V_{QP}\bigr\}}
  _{\text{folded wavefunction renormalization}},
\end{aligned}
$$

where $R_Q = Q(H_0 - E_0)^{-1}Q$ is the **positive-definite** reduced resolvent on $Q = \mathbf{1} - P_0$. Comparing symbolic reductions and fourth-order expansions against three-point Richardson extrapolation of non-perturbative BDL direct rotation certifies parity to $\le 7.80 \times 10^{-10}\text{ eV}$ (`[Exact finite-cluster Fock]`) across four explicit reference parameter tuples (in eV): Trigonal $t_4$ uses $(U, J_H) = (4.0, 0.6)$ with $(t_1, t_2, t_3, t_4)$ $= (0.05, 0.25, -0.15, 0.04)$; $\alpha\text{-}\mathrm{RuCl}_3$ ref uses $(3.0, 0.48)$ with $(0.05, 0.16, -0.19, -0.02)$; and $\mathrm{Na}_2\mathrm{IrO}_3$ ref uses $(2.0, 0.30)$ with $(0.05, 0.25, -0.20, -0.01)$:

| Parameter Set & Mode | $\lambda_{\mathrm{SOC}}$ (eV) | $J_2$ (meV) | $K_2$ (meV) | $J_4$ (meV) | $K_4$ (meV) | Oracle Parity |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Pure $t_2 = 0.25$ ($U=4.0, J_H=0.6$, $34$-st) | — | `0.0000` | `-13.3690` | — | — | `6.94e-18` (2nd) |
| Trigonal $t_4 = 0.04$ ($34$-st proj) | — | `-1.8357` | `-10.1747` | — | — | `1.04e-17` (2nd) |
| $\alpha\text{-}\mathrm{RuCl}_3$ ref ($34$-st proj) | — | `-2.4564` | `-1.9536` | `+0.1523` | `+0.1441` | `3.10e-11` (4th) |
| $\alpha\text{-}\mathrm{RuCl}_3$ ref ($66$-st finite SOC) | `0.15` | `-1.6988` | `-1.5881` | `-1.7968` | `+0.9718` | `7.80e-10` (4th) |
| $\mathrm{Na}_2\mathrm{IrO}_3$ ref ($34$-st proj) | — | `-2.7211` | `-17.7825` | `+0.6860` | `+3.8582` | `3.15e-10` (4th) |
| $\mathrm{Na}_2\mathrm{IrO}_3$ ref ($66$-st finite SOC) | `0.40` | `+0.1397` | `-8.7021` | `-1.7869` | `-0.3449` | `9.14e-11` (4th) |

The finite-SOC lesson is striking: on $\alpha\text{-}\mathrm{RuCl}_3$ ($\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$), the fourth-order Heisenberg shift $J_4 = -1.7968\text{ meV}$ comes almost entirely from the intermediate-chain term passing through neutral $j_{\mathrm{eff}} = 3/2$ excited states (`-1.8857 meV`) rather than the folded wavefunction-renormalization term (`+0.0889 meV`), while on $\mathrm{Na}_2\mathrm{IrO}_3$ ($\lambda_{\mathrm{SOC}} = 0.40\text{ eV}$) that same $j_{\mathrm{eff}} = 3/2$ intermediate-chain pathway reverses the sign of $J$ from `+0.1397 meV` at second order to `-1.6472 meV` at fourth order! Checking whether these exact Taylor coefficients remain trustworthy at full physical hopping $g = 1$—and how they dress the local charge density—is the subject of the next module.

## 5. References {#references}

- Jackeli, G., and Khaliullin, G. (2009), *Mott insulators in the strong spin-orbit coupling limit: From Heisenberg to a quantum compass and Kitaev models*, Phys. Rev. Lett. **102**, 017205, [arXiv:0809.4658](https://arxiv.org/abs/0809.4658).
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826, [arXiv:1105.0675](https://arxiv.org/abs/1105.0675).
- Rau, J. G., Lee, E. K.-H., and Kee, H.-Y. (2014), *Generic spin model for the honeycomb iridates beyond the Kitaev limit*, Phys. Rev. Lett. **112**, 077204, [arXiv:1310.7940](https://arxiv.org/abs/1310.7940).
- Winter, S. M., Li, Y., Jeschke, H. O., and Valentí, R. (2016), *Challenges in design of Kitaev materials: Magnetic interactions from competing energy scales*, Phys. Rev. B **93**, 214431, [arXiv:1603.02548](https://arxiv.org/abs/1603.02548).
- Pereira, R. G., and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202, [arXiv:2008.05334](https://arxiv.org/abs/2008.05334).
- Freitas, L. R. D., Bauer, T., Egger, R., and Pereira, R. G. (2024), *Electric polarization near vortices in the extended Kitaev model*, npj Quantum Materials **9**, 33, [arXiv:2311.15750](https://arxiv.org/abs/2311.15750).
