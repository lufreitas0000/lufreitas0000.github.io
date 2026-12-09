---
id: "qsl-sc-bilayer-with-vortices"
topic_code: "KSL-SC-202"
track_id: "qsl-superconductor"
title: "Bilayers with Vortices & Four Energies"
subtitle: "Excised-spacetime $\\mathbb{Z}_2$ gauge EFT, Bogomol'nyi confinement string tension, four-energy binding-vs.-creation identity, perturbative vison imprints, and odd-parity Krylov spectroscopy"
order: 70
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-research-deep-dives"
sequence_title: "Bilayer Probes & Solvable Quartet Models"
sequence_index: 2
sequence_total: 4
legacy_redirect_from: "seminars/qsl-superconductor/qsl-sc-course-part3-spin-half-bilayer-and-defects.html"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: "qsl-sc-bilayer-bulk-phases"
conventions: "Natural units $\\hbar = k_B = 1$; $AA$-stacked honeycomb bilayer in ferromagnetic Pauli units $K_0 = |K_{\\mathrm{Pauli}}| = 1$ ($K_{\\mathrm{spin}} = -4$), electron hopping $t = 1$, chiral coupling $H_\\kappa = -\\kappa_{\\mathrm{Pauli}}\\sum\\sigma_i^a\\sigma_j^c\\sigma_k^b$ ($\\kappa_{\\mathrm{spin}} = 8\\kappa_{\\mathrm{Pauli}}$, $c_- = -\\frac{1}{2}\\operatorname{sgn}(\\kappa_{\\mathrm{Pauli}})$), and antiferromagnetic Kondo coupling $H_K = J_K\\sum_j\\boldsymbol{\\sigma}_j \\cdot \\mathbf{s}_j$ ($J_K > 0$). Topological defects carry index $(n_v, m_v)$ where $n_v \\in \\{0, 1\\}$ counts a Kitaev $\\mathbb{Z}_2$ vison ($W_p = -1$) and $m_v \\in \\mathbb{Z}$ counts superconducting $\\pi$-vortex winding $\\Delta_j = |\\Delta_j|e^{\\mathrm{i} m_v \\theta_j}$."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "superconductivity"
  - "effective-field-theory"
  - "vortices"
  - "spectroscopy"
keywords:
  - "spin-bundle-twisted Z2 gauge EFT"
  - "Bogomolnyi string tension"
  - "four matched energies"
  - "anyon condensation"
  - "zero-pi-flux obstruction"
  - "anticommuting C_2x C_2y doublets"
  - "Block Excitation-Krylov Lehmann spectroscopy"
  - "vison-vortex composite"
related_modules:
  - "qsl-sc-bilayer-bulk-phases"
  - "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
  - "qsl-sc-course-part5-electron-detection-and-host-parity"
source_links:
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Ivanov, Phys. Rev. Lett. 86, 268 (2001)"
    url: "https://arxiv.org/abs/cond-mat/0005069"
  - label: "Burnell, Annu. Rev. Condens. Matter Phys. 9, 307 (2018)"
    url: "https://arxiv.org/abs/1706.04940"
  - label: "Pereira & Egger, Phys. Rev. Lett. 125, 227202 (2020)"
    url: "https://arxiv.org/abs/2008.05334"
  - label: "Bauer et al., Phys. Rev. B 107, 054432 (2023)"
    url: "https://arxiv.org/abs/2209.12930"
  - label: "Hwang, Phys. Rev. B 109, 134412 (2024)"
    url: "https://arxiv.org/abs/2301.05721"
  - label: "Lin, Phys. Rev. Research 6, 023224 (2024)"
    url: "https://arxiv.org/abs/2210.06550"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-side3-vortex-vison.svg"
    alt: "Schematic of a co-centered (1, 1) vison-vortex composite inside an intact W_p = +1 far bulk, showing how a Kitaev vison and superconducting pi-vortex cancel double-cover spinor monodromy around a core Majorana zero mode."
    caption: "Mental image of the co-centered $(1,1)$ vison–vortex composite: inside an intact far bulk ($W_p \\to +1$), a Kitaev vison ($W_p = -1$) and an $s$-wave superconducting $\\pi$-vortex ($\\Delta \\propto e^{\\mathrm{i}\\theta}$) cancel their double-cover spinor monodromy $(-1)^{1+1} = +1$ around the localized core mode $\\gamma_0$, framing the macroscopic $L \\ge 20$ projected test."
    kind: "labeled-svg"
    max_width: "440px"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qs-m5-bilayer-vortex-eft-and-spectroscopy.png"
    alt: "Three-panel synthesis showing (a) perturbative vison imprint on a six-site SC hexagon at O(J_K^2) and O(J_K^3 kappa) alongside the kappa = 0 zero-pi-flux theorem, (b) Jackiw-Rossi Majorana zero-mode radial amplitude and (n_v, m_v) monodromy cancellation, and (c) exact N = 6 four-defect full-flux ED parity gaps."
    caption: "Vortex–vison physics across perturbation theory, EFT, and exact finite-cluster diagonalization: (a) Schrieffer–Wolff vison imprint lowers the $O(J_K^2)$ bond correlator ($0.5249 \\to 0.4839$) and $O(J_K^3\\kappa)$ chiral corner ($0.1119 \\to 0.0412$ at $\\kappa_{\\mathrm{Pauli}} = 0.10$), while $\\kappa = 0$ locks $\\Phi_{\\mathrm{eff}} \\equiv 0 \\pmod{2\\pi}$ identically; (b) core-regulated Jackiw–Rossi MZM envelope $u_{\\mathrm{reg}}(r)$ with localization length $\\xi_{\\mathrm{MZM}} = |K_{\\mathrm{Pauli}}|/(6|\\kappa_{\\mathrm{Pauli}}|)$ and double-cover monodromy $(-1)^{n_v + m_v}$ canceling cleanly for $(1,1)$ composites; (c) exact $N = 6$ full-flux ED four-sector parity gaps ($0.3344, 0.1646, 0.0973, 0.0731\\,K_0$) framing the open $L \\ge 20$ projected test separating $(1,1)$ from bare $(0,1)$ CdGM states."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/gallery/feed/kslsc-fig4-lehmann-doublets.svg"
    alt: "Level transition diagram showing an even ground state with commuting C_2x and C_2y connected via physical electron tunneling to an exact odd-parity doublet protected by anticommuting C_2x and C_2y."
    caption: "Exact physical tunneling spectroscopy beyond mean-field theory: anticommuting joint $\\pi$-spin rotations $C_{2x}, C_{2y}$ enforce exact odd-parity Lehmann doublets even when $\\kappa \\neq 0$ and complex vortices break time-reversal symmetry, enabling symmetry-closed Block Excitation-Krylov to achieve $\\le 0.00024\\%$ gap error and $\\le 0.00234\\%$ $Z_{\\mathrm{phys}}$ error inside $0.082\\%\\text{–}0.101\\%$ of the six-site physical Hilbert space."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig11-four-energies.svg"
    alt: "Four-configuration energy ladder contrasting attractive vortex-vison binding against positive vison creation cost."
    caption: "Four matched defect sectors separating attractive vortex–vison binding from spontaneous vison nucleation: negative interaction energy ($\\Delta E_{\\mathrm{int}} = E_{11} - E_{10} - E_{01} + E_{00} < 0$) shows an existing vison lowers energy inside a vortex core, yet vortex-conditioned creation ($\\Delta E_{m|v} = \\Delta E_{m|0} + \\Delta E_{\\mathrm{int}} > 0$) remains endothermic unless $|\\Delta E_{\\mathrm{int}}| > \\Delta E_{m|0}$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Determines how Abrikosov vortices interact with Kitaev visons on excised spacetime $M \\setminus L$: spin-bundle $\\mathbb{Z}_2$ gauge EFT, Bogomol'nyi Higgs string tension, four-energy binding-vs.-creation bookkeeping, perturbative $\\kappa = 0$ zero-$\\pi$-flux obstruction, and $C_{2x}/C_{2y}$-protected Krylov spectroscopy."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "majorana-clifford"
  - "z2-vison"
  - "anyon-condensation-higgs"
  - "mzm-cdgm"
  - "gutzwiller-projection"
  - "schrieffer-wolff"
---

When an Abrikosov $\pi$-vortex ($m_v = 1$) pierces a stacked Kitaev–superconductor bilayer, can it bind and confine a neutral $\mathbb{Z}_2$ vison ($n_v = 1$) into an electrically visible $(1,1)$ composite whose double-cover spinor monodromy cancels on excised spacetime $M \setminus L$ (KSL-SC-202-F01; Bauer, Freitas, Pereira and Egger 2023; Lin 2024)? Answering that question cleanly requires separating infrared topological field theory, confinement energetics, weak-coupling Schrieffer–Wolff selection rules, and exact finite-cluster spectroscopy from conditional mean-field trends.

<div class="seminar-callout callout-navy">
<p><strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for $d^5$ XXZ channels, KKT bifurcation curves, Equation Sheet 2, and the interactive Four-Energy Explorer sandbox.</p>
</div>

## 1. Spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT and Bogomol'nyi string tension {#spin-bundle-eft}

Attempting to model a chiral spin-$1/2$ Kitaev layer coupled to a superconductor via a purely Abelian $K$-matrix Chern–Simons–Higgs action fails structurally (`[Exact TQFT obstruction]`): non-Abelian Ising topological order carries quantum dimension $d_\sigma = \sqrt{2} \notin \mathbb{Z}$ and half-integer chiral central charge $c_- = \pm\frac{1}{2}$, and a single real $(2+1)\mathrm{D}$ Majorana $\chi$ satisfies $\bar{\chi}\gamma^\mu\chi \equiv 0$ identically and cannot couple minimally to a $U(1)$ vector current.

Instead, the dynamical $\mathbb{Z}_2$ gauge field $a$ shifts the real Majorana spin structure $\eta \mapsto \eta + a$ on excised spacetime $M \setminus L$ with prescribed meridional holonomy $\exp(\mathrm{i}\oint_{\mu_L} a) = -1$ enforced by the vison worldline $L$ (Kitaev 2006; Ivanov 2001):

$$
\begin{aligned}
Z_{\mathrm{EFT}}[M, L; \eta, g] &= \int \mathcal{D}a\,\mathcal{D}b\,\mathcal{D}\chi\;
  \exp\!\Bigl(\mathrm{i} S_{\mathrm{EFT}}[\chi, a, b, \omega; \eta] + \mathrm{i}\oint_L b\Bigr), \\
S_{\mathrm{EFT}} &= \int_M \left[
  \frac{\mathrm{i}}{2}\bar{\chi}\bigl(\gamma^\mu D_\mu^{(\eta+a)} + m_\chi\bigr)\chi
  + \frac{2}{2\pi} a \wedge \mathrm{d}b \right. \\
  &\qquad\quad \left. + \frac{c_-^{\mathrm{UV}}}{96\pi}\operatorname{Tr}\!\left(\omega \wedge \mathrm{d}\omega + \frac{2}{3}\omega^3\right)
\right].
\end{aligned}
$$

Inside this EFT (`[Exact EFT / TQFT framework]`), the gravitational framing $c_-^{\mathrm{UV}}$ sets the quantized thermal Hall response $c_- = -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ (flipping to $+\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ under the opposite cyclic bond orientation), while odd lattice Majorana Chern number $\nu_{\mathrm{BdG}} = \pm 1$ binds one Majorana zero mode to $L$ with continuum localization length $\xi_{\mathrm{MZM}} = |K_{\mathrm{Pauli}}|/(6|\kappa_{\mathrm{Pauli}}|)$ and core-regulated envelope $u_{\mathrm{reg}}(r) \propto \mathrm{e}^{-r/\xi_{\mathrm{MZM}}}/(r^2 + r_c^2)^{1/4}$ (KSL-SC-202-F02b).

<details class="tufte-sidenote" id="sn-kslsc202-vison" markdown="1">
<summary>Wiki · $\mathbb{Z}_2$ vison flux &amp; Wilson loops</summary>

In the spin-bundle EFT, an isolated lattice plaquette vison ($W_p = -1$) appears as the excised worldline $L$ carrying meridional $\mathbb{Z}_2$ holonomy $\exp(\mathrm{i}\oint_{\mu_L} a) = -1$. <span class="glossary-wiki-planned" data-glossary-term="z2-vison" data-wiki-slug="z2-vison-flux-and-wilson-loops">Concept Wiki note planned</span>

</details>

When interlayer hybridization condenses $b_{\mathrm{comp}} = \psi \boxtimes f$ (Fradkin and Shenker 1979; Burnell 2018; Hwang 2024), the superconducting half-phase branch cut $(-1)^{m_v}$ combines with the KSL vison cut $(-1)^{n_v}$ into the double-cover monodromy $\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v + m_v}\mathbf{1}_4$. Unpaired $(1,0)$ or $(0,1)$ defects drag a semi-infinite $\pi$ domain wall in the Kondo Higgs amplitude $\zeta(\mathbf{r})$ carrying the exact **Bogomol'nyi sine-Gordon string tension** (`[Exact EFT]`),

$$
\sigma_{\mathrm{str}} = 8|\zeta_0|^2 \sqrt{\kappa_\zeta\, g_{\mathrm{LG}}\,|\Delta_0|} > 0,
$$

where $|\zeta_0|$ is the bulk Kondo condensate amplitude, $\kappa_\zeta$ is its spatial gradient stiffness, and $g_{\mathrm{LG}}$ is the Landau–Ginzburg Josephson–Higgs phase-locking stiffness. Co-centered $(1,1)$ composites cancel both $\pi$ branch cuts identically ($\sigma_{(1,1)} = 0$, KSL-SC-202-F01), restoring bulk deconfinement exclusively for bound vison–vortex pairs—conditional on finite superconducting phase stiffness inside a bulk-gapped $\nu_{\mathrm{tot}} = \pm 1$ condensed window.

<details class="tufte-sidenote" id="sn-kslsc202-higgs" markdown="1">
<summary>Wiki · Anyon condensation &amp; Higgs confinement</summary>

Condensing $b_{\mathrm{comp}} = \psi \boxtimes f$ attaches a finite Bogomol'nyi string tension $\sigma_{\mathrm{str}} > 0$ to isolated visons or vortices while leaving neutral $(1,1)$ composites deconfined. <span class="glossary-wiki-planned" data-glossary-term="anyon-condensation-higgs" data-wiki-slug="anyon-condensation-and-higgs-confinement">Concept Wiki note planned</span>

</details>

## 2. Perturbative vison imprint and the exact $\kappa = 0$ zero-$\pi$-flux obstruction {#perturbative-vison}

Before strong-coupling condensation, placing a six-site $s$-wave superconducting hexagon ($\Phi_{\mathrm{ext}} = 0, t > 0, \Delta > 0$) atop an isolated vison ($W_{p_0} = -1$) in an infinite 2D Kitaev spin liquid at weak $J_K \ll \Delta_{2v}$ admits exact Schrieffer–Wolff expansion (Bravyi, DiVincenzo and Loss 2011; KSL-SC-202-F02a):

<details class="tufte-sidenote" id="sn-kslsc202-sw" markdown="1">
<summary>Wiki · Schrieffer–Wolff perturbation theory</summary>

Canonical block-diagonalization in powers of $J_K/\Delta_{2v}$ derives the exact $O(J_K^2)$, $O(J_K^3\kappa)$, and $O(J_K^6)$ vison imprints on the superconducting hexagon while preserving exact symmetries at every order. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

1. **$O(J_K^1)$ — Strictly zero:** Every $\sigma_m^\alpha$ creates two visons, giving $\langle\sigma_m^\alpha\rangle_{\mathrm{KSL}} = 0$.
2. **$O(J_K^2)$ — Vison-modulated spin exchange:** Virtual two-vison pairs imprint real, time-reversal-even exchange $H_{\mathrm{eff}}^{(2)} = -\sum_{\langle mn\rangle_\alpha\subset p_0} J_{\mathrm{eff},\alpha}(W_{p_0}) s_m^\alpha s_n^\alpha + \delta\mu^{(2)}(W_{p_0})\sum_m \mathbf{s}_m^2$, lowering the local bond correlator from $+0.52487$ to $+0.48387$ at $\kappa = 0$.
3. **$O(J_K^3)$ — Chiral Haldane flux at $\kappa \neq 0$:** Time reversal kills three-spin corners at $\kappa = 0$; turning on $\kappa_{\mathrm{Pauli}} = +0.10$ activates $\langle\sigma_i^\alpha\sigma_j^\gamma\sigma_k^\beta\rangle$ (`+0.11186` flux-free vs. `+0.04121` at a vison), imprinting an $O(J_K^3\kappa)$ chiral flux.
4. **$O(J_K^6)$ — Direct six-spin ring coupling to $W_{p_0}$:** Outward spin string $(x,y,z,x,y,z)$ generates $J_6 W_{p_0} s_0^x s_1^y s_2^z s_3^x s_4^y s_5^z$ ($J_6 \sim J_K^6/\Delta_{2v}^5$).

At $\kappa = 0$, **weak Kondo coupling never imprints a Peierls $\pi$-flux onto the SC electrons at any finite order in $J_K$** (`[Exact theorem]`): six-fold spin–orbit rotation $C_6^{\mathrm{so}}$ and physical Kramers time reversal $\mathcal{T}_{\mathrm{phys}}^2 = -1$ lock loop hopping $(t + \delta t)^6 > 0$ and force $\Phi_{\mathrm{eff}} \equiv 0 \pmod{2\pi}$ (confirmed to $< 10^{-12}$ in $4{,}096$-state Fock ED). Bypassing this theorem in mean-field theory via gauge-charged $\zeta \neq 0$ generates a $14.2\times$ LDOS peak (`[Conditional MF]`), underscoring why physical projected spectroscopy is essential.

## 3. Anticommuting $C_{2x}, C_{2y}$ doublets and Block Excitation-Krylov spectroscopy {#c2-doublets-and-krylov}

Scanning tunneling spectroscopy probes transitions between opposite fermion-parity manifolds inside $\mathcal{H}_{\mathrm{phys}}$ via parity gap $\Delta E_{\mathrm{phys}} = E_0^{\mathrm{odd}} - E_0^{\mathrm{even}}$ and spin-averaged Lehmann weight

$$
\begin{aligned}
Z_{\mathrm{phys}}(j) = \frac{1}{2\,d_{\mathrm{GS}}}
  \sum_{m \in \mathrm{GS}} \sum_{\sigma \in \{\uparrow,\downarrow\}}
  \sum_{n \in \mathrm{opp\,GS}} \Bigl(
    &\bigl|\langle n | f_{j\sigma}^\dagger | m \rangle\bigr|^2 \\
    &+ \bigl|\langle n | f_{j\sigma} | m \rangle\bigr|^2
  \Bigr).
\end{aligned}
$$

Even when $\kappa \neq 0$ and complex vortices break $\mathcal{T}$, every even-$N$ bilayer Hamiltonian commutes with **global joint $\pi$-spin rotations** $C_{2x}, C_{2y}$ acting on all Kitaev and electron spins simultaneously (`[Exact symmetry theorem]`):

$$
\begin{aligned}
\bigl[C_{2\alpha}, H_{\mathrm{phys}}\bigr] &= 0 \qquad (\alpha \in \{x, y\}), \\
C_{2x} C_{2y} &= (-1)^{N + N_e}\, C_{2y} C_{2x}.
\end{aligned}
$$

In odd electron parity ($N_e$ odd), $C_{2x}$ and $C_{2y}$ anticommute, enforcing an exact odd-parity doublet ($d_{\mathrm{odd}} \ge 2$) without time-reversal symmetry (verified to `6.0e-15`). Single-state even/odd `VAP + Jastrow` omits this degeneracy, incurring `44.1%–79.1%` $Z_{\mathrm{phys}}$ errors across `15/17` benchmarks. Closing **Block Projected Excitation-Krylov** under $\{I, C_{2x}, C_{2y}, C_{2x} C_{2y}\}$ captures exact `(even, odd)` degeneracies (`(2,4)`, `(2,2)`, `(1,2)`), achieves worst-case errors `0.0336%` ($\Delta E_{\mathrm{phys}}$) and `0.0231%` ($Z_{\mathrm{phys}}$) across `17/17` benchmarks, and reaches `0.00024%` gap error / `0.00234%` $Z_{\mathrm{phys}}$ error inside `108` / `132` states on $N = 6$ (KSL-SC-202-F03).

## 4. Four matched defect energies: binding vs. spontaneous creation {#vortex-vison-comparison}

A recurrent conceptual trap in heterostructure energetics is confusing **attraction between pre-existing defects** with **spontaneous vison nucleation**. Letting $n_m, n_v \in \{0,1\}$ label KSL vison and SC vortex occupation at strictly matched lattice size, boundary conditions, ensemble, and parity sector defines two exact energy combinations (KSL-SC-202-F04, `[Exact bookkeeping identity]`):

$$
\begin{aligned}
\Delta E_{\mathrm{int}} &\equiv E_{11} - E_{10} - E_{01} + E_{00}, \\
\Delta E_{m|v} &\equiv E_{11} - E_{01}
  = \underbrace{(E_{10} - E_{00})}_{\Delta E_{m|0} > 0} + \Delta E_{\mathrm{int}}.
\end{aligned}
$$

Attractive interaction ($\Delta E_{\mathrm{int}} < 0$) shows that placing an existing vison inside a vortex core lowers total energy relative to separating them, whereas spontaneous creation inside an isolated vortex remains **endothermic** ($\Delta E_{m|v} > 0$) unless $|\Delta E_{\mathrm{int}}| > \Delta E_{m|0}$. Comparing large-torus mean field against exact $N = 6$ ED separates both scales (KSL-SC-202-F02c):

- **Large-torus conditional mean field (`L = 20..33`, `[Conditional MF]`):** Pre-existing visons bind attractively to vortices ($E_{\mathrm{bind}}$ `-0.033` to `-0.085` $K_0$), while spontaneous vison creation remains endothermic across $T = 0$ and all `88` converged finite-$T$ solutions ($\Delta F_{\mathrm{create}\mid\mathrm{vortex}} \ge +0.4058\,K_0 > 0$).
- **Exact $N = 6$ full-flux sparse ED (`[Exact finite-N ED]`):** Threading an $m_v = +1$ vortex collapses $\Delta E_{\mathrm{phys}}$ by $5.7\times$ ($+0.3853 \to +0.0677\,K_0$ at $J_K = 0.8$). Under opposite plaquette pinning fields $h_W = \pm 0.3$ at $J_K = 1.0$, four-sector parity gaps step from `0.3344` $K_0$ at `(0,0)` through `0.1646` at `(1,0)` and `0.0973` at `(0,1)` down to `0.0731` $K_0$ at `(1,1)` with a `124x–493x` jump in $Z_{\mathrm{phys}}$. Subtracting explicit pin-field energy $-h_W\langle W_p\rangle$ leaves negative binding `-0.14507` $K_0$ in even parity and `+0.01821` $K_0$ in odd parity.

<div class="seminar-callout callout-navy">
<p><strong>Central open thermodynamic question:</strong> On a six-site hexagon every site lies inside the vortex core, so both $(1,1)$ and bare $(0,1)$ exhibit reduced gaps and large $Z_{\mathrm{phys}}$. Certifying whether a macroscopic $(1,1)$ composite isolates a zero-bias electronic pole ($\Delta E_{\mathrm{phys}} \to 0$, $Z_{\mathrm{phys}}(0) > 10^{-2}$) inside an intact topological bulk ($\langle W_p^{\mathrm{far}}\rangle > +0.90$) while bare $(0,1)$ vortices remain gapped at the Caroli–de Gennes–Matricon minigap requires scaling symmetry-closed VAP+Jastrow+Block-Krylov onto $L \ge 20$ defect tori.</p>
</div>

| Defect Question | Quantitative Anchor | Epistemic Status |
| --- | --- | --- |
| **Correct infrared EFT & string tension** | Spin-bundle $\mathbb{Z}_2$ EFT on $M \setminus L$; $\mathcal{H}_{\mathcal{C}} = (-1)^{n_v+m_v}\mathbf{1}_4$; $\sigma_{\mathrm{str}} = 8|\zeta_0|^2\sqrt{\kappa_\zeta g_{\mathrm{LG}}|\Delta_0|}$ | Exact EFT / TQFT framework |
| **Weak-$J_K$ vison imprint at $\kappa = 0$** | $\Phi_{\mathrm{eff}} \equiv 0 \pmod{2\pi}$ to all finite orders; bond drop `0.5249 -> 0.4839` | Proved exact theorem & $4{,}096$-state ED |
| **Odd-parity STM doublets at $\kappa \neq 0$** | $C_{2x} C_{2y} = (-1)^{N+N_e} C_{2y} C_{2x}$; Block Krylov `0.00024%` gap / `0.00234%` $Z_{\mathrm{phys}}$ error | Proved symmetry theorem & `17/17` variational bound |
| **Vortex–vison binding vs. creation** | $L = 20\text{–}33$ MF binding `-0.033` to `-0.085`, creation $\Delta F \ge +0.4058\,K_0$; $N=6$ ED $5.7\times$ collapse | Conditional MF + exact $N=6$ ED |
| **Macroscopic $(1,1)$ vs. $(0,1)$ separation** | Requires $L \ge 20$ projected defect torus separating $(1,1)$ ZBP from bare $(0,1)$ CdGM gap | Open thermodynamic conjecture |

## 5. References {#references}

- [Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309](https://doi.org/10.1016/0031-9163(64)90375-0).
- Fradkin, E. and Shenker, S. H. (1979), *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D **19**, 3682–3697.
- [Jackiw, R. and Rossi, P. (1981), *Zero modes of the vortex-fermion system*, Nucl. Phys. B **190**, 681–691](https://doi.org/10.1016/0550-3213(81)90044-4).
- [Read, N. and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297](https://arxiv.org/abs/cond-mat/9906453).
- [Ivanov, D. A. (2001), *Non-Abelian statistics of half-quantum vortices in $p$-wave superconductors*, Phys. Rev. Lett. **86**, 268–271](https://arxiv.org/abs/cond-mat/0005069).
- [Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111](https://arxiv.org/abs/cond-mat/0506438).
- [Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact results for spin dynamics and fractionalization in the Kitaev model*, Phys. Rev. Lett. **98**, 247201](https://arxiv.org/abs/cond-mat/0611547).
- [Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826](https://arxiv.org/abs/1105.0675).
- [Burnell, F. J. (2018), *Anyon condensation and its applications*, Annu. Rev. Condens. Matter Phys. **9**, 307–327](https://arxiv.org/abs/1706.04940).
- [Pereira, R. G. and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202](https://arxiv.org/abs/2008.05334).
- [Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118](https://arxiv.org/abs/2108.07722).
- [Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Scanning tunneling spectroscopy of Majorana zero modes in a Kitaev spin liquid*, Phys. Rev. B **107**, 054432](https://arxiv.org/abs/2209.12930).
- [Hwang, K. (2024), *Anyon condensation and confinement transition in a Kitaev spin liquid bilayer*, Phys. Rev. B **109**, 134412](https://arxiv.org/abs/2301.05721).
- [Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224](https://arxiv.org/abs/2210.06550).
