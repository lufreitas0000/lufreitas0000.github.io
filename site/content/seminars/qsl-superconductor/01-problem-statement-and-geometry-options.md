---
id: "qsl-sc-problem-statement-and-geometries"
topic_code: "KSL-SC-101"
track_id: "qsl-superconductor"
title: "Heterostructure Problem Statement & Geometries"
subtitle: "Detecting neutral Ising visons electrically: 1D line defects, lateral seams, stacked bilayers, and dipolar spin-1/2 vs. multipolar spin-3/2 hosts"
order: 10
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "Spin Liquid–Superconductor Mini-Course"
sequence_index: 1
sequence_total: 4
legacy_redirect_from: "seminars/qsl-superconductor/qsl-sc-course-part1-microscopic-route.html"
evidence_status: "expository-synthesis"
revised_at: "2026-12-09"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/QSL-SC-seminar-highlights_v2.0.pdf"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$. Dipolar spin-$1/2$ honeycomb Kitaev couplings are written in Pauli units $K, \\kappa$ ($K_{\\mathrm{spin}} = 4K$, $\\kappa_{\\mathrm{spin}} = 8\\kappa$, ferromagnetic $K = -1$, energy unit $K_0 = |K| = 1$) with $H_\\kappa = -\\kappa\\sum \\sigma_i^a\\sigma_j^c\\sigma_k^b$, positive Dirac branch $E_+(\\mathbf{K}) = 6\\sqrt{3}|\\kappa|$ (full BdG gap $\\Delta_{\\mathrm{BdG}}(\\mathbf{K}) = 12\\sqrt{3}|\\kappa|$), and chiral central charge $c_- = -\\frac{1}{2}\\operatorname{sgn}(\\kappa)$ (reversing the cyclic bond order $(\\alpha,\\gamma,\\beta) \\leftrightarrow (\\alpha,\\beta,\\gamma)$ reverses the sign). Antiferromagnetic Kondo coupling $H_K = 2J_K\\sum_j \\mathbf{S}_j \\cdot \\mathbf{s}_j = J_K\\sum_j \\boldsymbol{\\sigma}_j \\cdot \\mathbf{s}_j$. Link-sign convention across models ($A \\to B$ bonds): spin-$1/2$ uses $\\hat{u}_{\\langle ij\\rangle_a} = +\\mathrm{i}\\gamma_i^a\\gamma_j^a$, whereas spin-$3/2$ uses $\\hat{u}_{\\langle jl\\rangle_\\gamma} = -\\mathrm{i}\\eta_j^\\gamma\\eta_l^\\gamma$."
tags:
  - "kitaev-model"
  - "superconductivity"
  - "quantum-spin-liquids"
  - "heterostructures"
  - "kondo-coupling"
keywords:
  - "Kitaev QSL superconductor interface"
  - "electrically neutral Ising anyons"
  - "1D line defect vs lateral junction vs bilayer"
  - "dipolar spin-1/2 vs quadrupolar spin-3/2"
  - "exact isometric projection"
  - "gauge flux conservation"
related_modules:
  - "qsl-sc-course-part2-superconducting-vortices-and-proximity"
  - "qsl-sc-review-aasen2020-and-defects"
  - "qsl-sc-side-by-side-layers"
  - "microscopic-qsl-sc-kondo-coupling"
source_links:
  - label: "Caroli, de Gennes & Matricon, Phys. Lett. 9, 307 (1964)"
    url: "https://doi.org/10.1016/0031-9163(64)90375-0"
  - label: "Read & Green, Phys. Rev. B 61, 10267 (2000)"
    url: "https://arxiv.org/abs/cond-mat/9906453"
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Fu & Kane, Phys. Rev. Lett. 100, 096407 (2008)"
    url: "https://arxiv.org/abs/0707.1692"
  - label: "Jackeli & Khaliullin, Phys. Rev. Lett. 102, 017205 (2009)"
    url: "https://arxiv.org/abs/0809.4658"
  - label: "Chen, Pereira & Balents, Phys. Rev. B 82, 174440 (2010)"
    url: "https://arxiv.org/abs/1009.5115"
  - label: "Aasen et al., Phys. Rev. X 10, 031014 (2020)"
    url: "https://arxiv.org/abs/2002.01944"
  - label: "de Farias et al., Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig07-kitaev-visons.svg"
    alt: "Kitaev Majorana bond link decomposition and a string of flipped links connecting two plaquette visons."
    caption: "Exact Kitaev fractionalization and topological $\\mathbb{Z}_2$ vison defects: (a) each spin-$1/2$ site splits into one matter Majorana $\\gamma_j^0$ and three bond Majoranas $\\gamma_j^{x,y,z}$ paired into $A\\to B$ link operators $\\hat{u}_{\\langle ij\\rangle_a} = +\\mathrm{i}\\gamma_i^a\\gamma_j^a = \\pm 1$; (b) flipping a string of links switches $W_p = -1$ strictly at its two endpoint vison plaquettes."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qs-m1-geometries-and-universality-map.png"
    alt: "Two-panel synthesis showing (a) four QSL-SC coupling geometries (1D line defect, side-by-side lateral junction, vertical AA-stacked bilayer, and closed mesoscopic interferometer) and (b) the characteristic Pauli-unit energy scale hierarchy of the stacked bilayer."
    caption: "Kitaev spin-liquid and superconductor architectures: (a) four coupling geometries matching Section 2—1D weak-link line defect inside one chiral KSL ($c_- = -\\frac{1}{2}\\operatorname{sgn}(\\kappa)$), side-by-side lateral QSL–SC junction with deconfined 2D bulks, vertical $AA$-stacked 2D Kondo bilayer, and closed mesoscopic SC interferometer encircling a bulk vison $\\sigma$; (b) Pauli-unit energy hierarchy at $|\\kappa| = 0.15$ (labeled $|\\kappa_{\\mathrm{Pauli}}|$ in the plot) showing $\\Delta_{2v} \\approx 0.263\\,K_0$, the positive chiral Dirac branch $E_+(\\mathbf{K}) = 6\\sqrt{3}|\\kappa| = 1.56\\,K_0$, superconducting gap $\\Delta_0 = 0.60\\,K_0$, and unprojected mean-field spin-$1/2$ bulk Kondo thresholds—first-order onset $J_K^{\\mathrm{1st}} \\approx 2.77\\text{–}2.97\\,K_0$ (marked at the unprojected mean-field Type-B crossing $2.79\\,K_0$) below the unprojected mean-field $3.52\\,K_0$ spinodal."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Frames the electrical-readout problem for neutral Ising anyons in chiral Kitaev spin liquids, classifies 1D line-defect, lateral-seam, and stacked-bilayer geometries, and contrasts dipolar spin-1/2 magnets against exactly solvable quadrupolar spin-3/2 benchmarks."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "majorana-clifford"
  - "z2-vison"
  - "elitzur-gauge-redundancy"
  - "anyon-condensation-higgs"
  - "gamma8-quartet"
  - "octupolar-kondo"
  - "gutzwiller-projection"
  - "schrieffer-wolff"
---

A chiral Kitaev quantum spin liquid (KSL) is a **Mott insulator** whose fractionalized excitations—itinerant Majorana fermions ($\psi$) and $\mathbb{Z}_2$ flux defects or visons ($\sigma$) carrying non-Abelian Ising anyon statistics—carry **zero electric charge**. That electrical neutrality shields topological order from charge noise, yet it makes detecting, braiding, or reading out individual visons extraordinarily difficult: ordinary electrical currents cannot enter the insulating spin liquid, and thermal Hall measurements average over the entire macroscopic crystal.

Coupling the Kitaev layer to an electronic **superconductor (SC)** provides the sharpest theoretical route to local electrical readout, because a superconductor speaks the same algebraic language of **Bogoliubov–Majorana quasiparticles** ($\mathbb{Z}_2^F$ fermion parity) and **half-flux quantum ($hc/2e$) vortices** (Aasen et al. 2020; Pereira and Egger 2020; Kishony and Berg 2021; Lin 2024).

<div class="seminar-callout callout-navy">
<p><strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for octahedral $t_{2g}$ projection diagrams, Kanamori multiplets, Equation Sheet 1, and pure-Kitaev quench/control animations.</p>
</div>

## 1. Bridging emergent and physical fermion parity {#core-problem}

Inside a decoupled Kitaev spin liquid, representing each spin-$1/2$ site in four Hermitian Majoranas $(\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)$ subject to the physical gauge projection $\mathcal{P} = \prod_j (\mathbf{1} + D_j)/2$ ($D_j = \gamma_j^x \gamma_j^y \gamma_j^z \gamma_j^0 = +1$, $\sigma_j^a = \mathrm{i}\gamma_j^a \gamma_j^0$) maps $H_K = K\sum_{\langle ij\rangle_a}\sigma_i^a\sigma_j^a$ (in Pauli units, $K_0 = |K| = 1$) onto free matter fermions coupled to static $\mathbb{Z}_2$ bond links $\hat{u}_{\langle ij\rangle_a} = +\mathrm{i}\gamma_i^a\gamma_j^a = \pm 1$ ($A \to B$, KSL-SC-101-F01a). A physical spin flip $\sigma_j^\alpha$ therefore creates both an itinerant Majorana fermion $\psi$ and two adjacent $\mathbb{Z}_2$ visons ($\Delta_{2v} \approx 0.263\,K_0$ in Pauli units, KSL-SC-101-F01b). Turning on a weak time-reversal-breaking three-spin coupling $H_\kappa = -\kappa\sum_{\langle ijk\rangle_{\mathrm{cyc}}}\sigma_i^a\sigma_j^c\sigma_k^b$ opens a topological Dirac gap $\Delta_{\mathrm{BdG}}(\mathbf{K}) = 12\sqrt{3}|\kappa|$ (positive branch $E_+(\mathbf{K}) = 6\sqrt{3}|\kappa|$) carrying chiral central charge $c_- = -\frac{1}{2}\operatorname{sgn}(\kappa)$—which reverses to $c_- = +\frac{1}{2}\operatorname{sgn}(\kappa)$ under the opposite cyclic bond orientation—binding one neutral Majorana zero mode to each isolated vison (Kitaev 2006).

<details class="tufte-sidenote" id="sn-kslsc101-vison" markdown="1">
<summary>Wiki · $\mathbb{Z}_2$ vison flux &amp; Wilson loops</summary>

Static plaquette fluxes $W_p = \prod_{\langle ij\rangle \in p}\hat{u}_{ij} = \pm 1$ are gauge-invariant $\mathbb{Z}_2$ magnetic loops; flipping one bond string creates visons strictly at its two endpoints (KSL-SC-101-F01b). <span class="glossary-wiki-planned" data-glossary-term="z2-vison" data-wiki-slug="z2-vison-flux-and-wilson-loops">Concept Wiki note planned</span>

</details>

By contrast, an ordinary superconductor hosts **physical** Bogoliubov quasiparticles ($f$) created by tunneling electrons, governed by exact electron-number parity $P_F^{\mathrm{SC}}$. Coupling the two systems tries to identify $\psi$ with $f$ by condensing the composite boson $b_{\mathrm{comp}} = \psi \boxtimes f$ (topological spin $h = \frac{1}{2} + \frac{1}{2} \equiv 0 \pmod{1}$). Three core structural tensions follow immediately:

<details class="tufte-sidenote" id="sn-kslsc101-higgs" markdown="1">
<summary>Wiki · Anyon condensation &amp; Higgs confinement</summary>

Condensing $b_{\mathrm{comp}} = \psi \boxtimes f$ identifies emergent and electronic fermion parities while subjecting unpaired visons and superconducting vortices to linear Higgs string tension $\sigma_{\mathrm{Higgs}} > 0$. <span class="glossary-wiki-planned" data-glossary-term="anyon-condensation-higgs" data-wiki-slug="anyon-condensation-and-higgs-confinement">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-kslsc101-elitzur" markdown="1">
<summary>Wiki · Elitzur's theorem &amp; gauge redundancy</summary>

Local $\mathbb{Z}_2$ gauge invariance cannot break spontaneously, so any bare gauge-charged Kondo hybridization bilinear satisfies $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ after physical $D_j = +1$ projection. <span class="glossary-wiki-planned" data-glossary-term="elitzur-gauge-redundancy" data-wiki-slug="elitzur-theorem-and-gauge-redundancy">Concept Wiki note planned</span>

</details>

- **Flux-gap protection vs. flux melting:** Because dipolar Kondo exchange $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ anticommutes with Kitaev gauge links (`KSL-SC-102`), weak coupling ($J_K \ll \Delta_{2v}$) is shielded by the vison gap, whereas strong coupling ($J_K \gg K_0$) melts static fluxes into a trivial Kondo-singlet insulator.
- **Bulk confinement vs. boundary deconfinement:** Welding two 2D sheets across their entire area subjects unpaired visons and vortices to linear 2D Higgs string tension when condensed, whereas stitching them along a 1D lateral edge keeps both 2D bulks independently deconfined.
- **Auxiliary mean-field illusions vs. physical projection:** Unprojected four-Majorana Gaussian states carry $50\%$ unphysical $D_j = -1$ weight per site, and Elitzur's theorem enforces $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ on all gauge-charged hybridization bilinears, requiring exact projection oracles or an integrable benchmark.

## 2. Geometry atlas: four ways to couple a QSL to a conductor or defect {#geometry-atlas}

Organizing heterostructure proposals by **coupling geometry** clarifies which degrees of freedom hybridize and whether bulk anyons remain deconfined (KSL-SC-101-F02a):

| Geometry | Coupling Dimension & Mechanism | Bulk Vison Fate | Primary Experimental / Theoretical Signature |
| --- | --- | --- | --- |
| **1. 1D Line Defect (single KSL sheet)** | 1D weak-link exchange $\tilde{K}$ across a cut inside one chiral KSL ($c_- = \frac{1}{2}$) | Fully deconfined 2D bulk | Counterpropagating gapless Majorana modes for $\tilde{K}_c^-(h) < \tilde{K} < \tilde{K}_c^+(h)$; local NMR $1/T_1 \propto T^3$ (Freitas and Pereira 2022) |
| **2. Side-by-Side Lateral Junction** | 1D seam coupling a chiral KSL edge ($v_{\mathrm{KSL}}$) to a chiral SC edge ($v_{\mathrm{SC}}$) | Both 2D bulks remain deconfined | 1D fermion condensation ($\mathcal{M}(5,4)$ tricritical Ising $c = 7/10$), velocity-skewed Jackiw–Rebbi kinks, evanescent vison SC cloud (Aasen et al. 2020; Kishony and Berg 2021) |
| **3. Vertical $AA$-Stacked Bilayer** | 2D area-wide Kondo exchange $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ to an $s$-wave SC | Weak $J_K$: intact flux; strong $J_K$: flux-melted singlet insulator or conditional Higgs confinement | Perturbative $O(J_K^2, J_K^3\kappa, J_K^6)$ vison imprint, $(1,1)$ vison–vortex binding, $C_{2x}/C_{2y}$-protected Lehmann tunneling (Seifert et al. 2018; Lin 2024) |
| **4. Mesoscopic SC Island / Interferometer** | Closed loop or dual-junction geometry encircling bulk KSL visons | Isolated bulk visons inside the loop | Anyon parity readout via Fabry–Pérot conductance oscillations and $hc/2e$ Josephson flux shifts (Aasen et al. 2020) or local STM vison spectroscopy (Pereira and Egger 2020) |

The progression across these four geometries isolates physical ingredients step by step. The **1D line defect** removes electronic complexity altogether while retaining the $(c_R, c_L) = (\frac{1}{2}, \frac{1}{2})$ edge kinematics (`KSL-SC-103`). Replacing one KSL half with a chiral superconductor produces the **side-by-side lateral junction** with velocity mismatch $v_{\mathrm{SC}} \neq v_{\mathrm{KSL}}$ and electromagnetic phase winding (`KSL-SC-104`). Stacking the sheets vertically yields the **2D bilayer** studied in `KSL-SC-201`–`KSL-SC-202`.

### Phenomenological EFT: why an $s$-wave BCS bilayer outperforms chiral $p+\mathrm{i}p$ {#swave-vs-pip-eft}

Before solving any microscopic lattice Hamiltonian, a two-line phenomenological effective field theory (EFT) argument fixes the optimal superconducting partner for a stacked 2D bilayer—a conventional **$s$-wave BCS superconductor** ($\nu_{\mathrm{SC}} = 0$, $c_-^{\mathrm{SC}} = 0$) rather than a spinless chiral $p+\mathrm{i}p$ superconductor ($\nu_{\mathrm{SC}} = \pm 1$, $c_-^{\mathrm{SC}} = \pm\frac{1}{2}$; Caroli, de Gennes, and Matricon 1964; Read and Green 2000; Fu and Kane 2008):

1. **Bulk $(1,1)$ vortex–vison parity ($3$ modes vs. $2$ modes):** Co-centering a Kitaev vison ($\sigma$) beneath an elementary $\Phi_0 = h/(2e)$ Abrikosov vortex cancels their relative $\pi$ branch cuts. Pairing the vison's single zero mode $\gamma_v$ with the lowest gapped Caroli–de Gennes–Matricon (CdGM) doublet $(\eta_1, \eta_2)$ of an **$s$-wave BCS vortex** gives $1 + 2 = 3$ (odd) real Majoranas governed by a $3\times 3$ skew-symmetric matrix $A$ satisfying $\det(\mathrm{i}A_{3\times 3}) = 0$: **one exact Majorana zero mode survives permanently** and borrows electronic weight against a clean gapped bare-vortex null control (`KSL-SC-102`, `KSL-SC-204`). By contrast, a **chiral $p+\mathrm{i}p$ vortex** already traps a confounding bare zero mode $\gamma_{\mathrm{SC}}$, forming an even $1 + 1 = 2$ core pair $(\gamma_v, \gamma_{\mathrm{SC}})$ that generically splits away from zero energy to $\pm |g| \neq 0$.
2. **Universal chiral Majorana edge modes ($c_-^{\mathrm{stack}}$ vs. $c_-^{\mathrm{seam}}$):** For coplanar sheets sharing a common outward normal, stacking adds bulk Majorana Chern indices while a lateral seam subtracts them:
   $$
   c_-^{\mathrm{stack}} = \frac{1}{2}\bigl(\nu_{\mathrm{KSL}} + \nu_{\mathrm{SC}}\bigr),
   \qquad
   c_-^{\mathrm{seam}} = \frac{1}{2}\bigl(\nu_{\mathrm{KSL}} - \nu_{\mathrm{SC}}\bigr).
   $$
   Stacking a chiral Kitaev layer ($\nu_{\mathrm{KSL}} = \pm 1$) with an **$s$-wave BCS host ($\nu_{\mathrm{SC}} = 0$)** preserves the single universal $c_- = \pm\frac{1}{2}$ chiral Majorana edge mode intact (even inside a Higgs-condensed bulk), whereas pairing it with chiral $p+\mathrm{i}p$ ($\nu_{\mathrm{SC}} = \pm 1$) either gaps the edge completely ($c_- = 0$) or doubles it ($c_- = \pm 1$).

## 3. Dipolar spin-$1/2$ vs. quadrupolar $j_{\mathrm{eff}} = 3/2$ hosts {#dipolar-vs-quadrupolar}

Microscopically, $t_{2g}$ Mott insulators fork by electron count into two qualitatively different bilayer platforms (Jackeli and Khaliullin 2009; Chen, Pereira and Balents 2010; see `MIC-101`, `MIC-103`, and `MIC-104` for the explicit Schrieffer–Wolff derivations):

| Kinematic Property | Dipolar $S = \frac{1}{2}$ ($t_{2g}^5$ doublet) | Quadrupolar $j_{\mathrm{eff}} = \frac{3}{2}$ ($t_{2g}^1$ quartet) |
| --- | --- | --- |
| **Parton space & link sign ($A\to B$)** | 4 Majoranas ($D_j = \gamma^x\gamma^y\gamma^z\gamma^0$, $\hat{u}_{\langle ij\rangle_a} = +\mathrm{i}\gamma_i^a\gamma_j^a$) | 6 Majoranas ($D_j = +\mathrm{i}\eta^x\eta^y\eta^z\theta^x\theta^y\theta^z$, $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$) |
| **Flux conservation** | $[H_K, \hat{u}_{ij}] \neq 0$ (flux melts at large $J_K$) | $[H_K, \hat{u}_{ij}] \equiv 0$ (exact static fluxes) |
| **Projection weight** | $\ell_j = 50\%$ Gaussian leakage; PAV flips | Isometric ($0\%$ projection loss) |
| **Kondo threshold** | Finite $J_c > 0$ (protected by vison gap) | Thresholdless $J_c = 0^+$ in the exact integrable lattice limit ($[H_K, \hat{u}_{ij}] = 0$); finite $J_c^{\mathrm{Fock}} > 0$ in continuum-SC core wetting |
| **Theoretical role** | Realistic $\alpha\text{-}\mathrm{RuCl}_3$/SC platform | Exact non-MF benchmark (`KSL-SC-203`) |

<details class="tufte-sidenote" id="sn-kslsc101-sw" markdown="1">
<summary>Wiki · Schrieffer–Wolff perturbation theory</summary>

Integrating out virtual charge fluctuations between the Mott insulator and the adjacent superconductor yields the effective dipolar ($d^5$) versus multipolar ($d^1$) Kondo vertices while requiring matching observable rotations. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

- **Dipolar $d^5$ spin-$1/2$ hosts ($\mathrm{Ru}^{3+}, \mathrm{Ir}^{4+}$):** One $t_{2g}$ hole locks into a dipolar $j_{\mathrm{eff}} = 1/2$ Kramers doublet. Every spin component $\sigma_j^a = \mathrm{i}\gamma_j^a\gamma_j^0$ shares a bond Majorana with one incident Kitaev link $\hat{u}_{\langle ij\rangle_a} = +\mathrm{i}\gamma_i^a\gamma_j^a$, flipping adjacent plaquette fluxes dynamically ($[H_K, \hat{u}_{ij}] \neq 0$, derived in `KSL-SC-102`). Unprojected Gaussian mean-field states suffer $50\%$ local leakage, forcing finite-cluster physical projection checks.
- **Quadrupolar $d^1$ $j_{\mathrm{eff}} = 3/2$ hosts ($\mathrm{Re}^{6+}, \mathrm{Mo}^{5+}$):** Spin and orbital magnetic moments cancel in the dipole channel, leaving a fourfold $\Gamma_8$ quartet with multipolar exchanges. In the fine-tuned six-Majorana $\mathrm{Cl}(6)$ bilayer of de Farias et al. (2020) (`KSL-SC-203`), bond fluxes reside purely on $\eta_j^\gamma$ (note the opposite link-sign convention $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$ relative to spin-$1/2$ $+\mathrm{i}\gamma_i^a\gamma_j^a$) while octupolar Kondo coupling acts exclusively on matter modes $\theta_j^{x,z}$. Thus $[H_K, \hat{u}_{ij}] \equiv 0$, preserving exact flux conservation and enabling zero-loss isometric Gutzwiller projection at threshold $J_c = 0^+$ in the exact integrable lattice limit alongside an intrinsic odd-frequency spin-triplet channel—whereas coupling to a dispersive continuum $s$-wave superconductor with smooth vortex cores restores a finite core-wetting threshold $J_c^{\mathrm{Fock}} > 0$.

Although microscopically idealized, the solvable spin-$3/2$ quartet model serves as a rigorous non-mean-field benchmark calibrating the dipolar spin-$1/2$ problem.

## 4. Characteristic energy scales {#scales-and-map}

In normalized Pauli units at the baseline stacked-bilayer parameter slice ($K_0 = |K| = 1$, electron hopping $t = 1$, chemical potential $\mu = -0.60$, $|\kappa| = 0.15$, proximity gap $\Delta_0 = 0.60$, KSL-SC-101-F02b), dipolar spin-$1/2$ scales order cleanly: the exact bare two-vison gap sits at $\Delta_{2v} \approx 0.263\,K_0$, the exact Dirac branch sits at $E_+(\mathbf{K}) = 6\sqrt{3}|\kappa| = 1.56\,K_0$ (full BdG gap $3.12\,K_0$), and **unprojected mean-field** bulk Kondo condensation sets in near $J_K^{\mathrm{1st}} \approx 2.77\text{–}2.97\,K_0$ (Type-B crossing $2.79\,K_0$, unprojected mean-field bulk spinodal $3.52\,K_0$, with dangling open edges wetting earlier; physical $D_j = +1$ projected bulk/vortex thresholds remain scoped to projected benchmarks in `KSL-SC-201`–`202`).

<div class="seminar-callout callout-navy">
<p><strong>Module Connections:</strong> <a href="qsl-sc-course-part2-superconducting-vortices-and-proximity.html">KSL-SC-102: Superconducting Vortices &amp; Flux-Flip Obstruction</a> · <a href="qsl-sc-review-aasen2020-and-defects.html">KSL-SC-103: Chiral Edges, Interferometry &amp; Line Defects</a> · <a href="../microscopic-derivations/microscopic-qsl-sc-kondo-coupling.html">MIC-104: Interlayer QSL–SC Kondo Coupling</a>.</p>
</div>

## 5. References {#references}

- [Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309](https://doi.org/10.1016/0031-9163(64)90375-0).
- [Read, N., and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297](https://arxiv.org/abs/cond-mat/9906453).
- [Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111](https://arxiv.org/abs/cond-mat/0506438).
- [Fu, L., and Kane, C. L. (2008), *Superconducting proximity effect and Majorana fermions at the surface of a topological insulator*, Phys. Rev. Lett. **100**, 096407](https://arxiv.org/abs/0707.1692).
- [Jackeli, G., and Khaliullin, G. (2009), *Mott insulators in the strong spin–orbit coupling limit*, Phys. Rev. Lett. **102**, 017205](https://arxiv.org/abs/0809.4658).
- [Chen, G., Pereira, R., and Balents, L. (2010), *Exotic phases induced by strong spin–orbit coupling in ordered double perovskites*, Phys. Rev. B **82**, 174440](https://arxiv.org/abs/1009.5115).
- [Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118](https://arxiv.org/abs/1710.09381).
- [Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014](https://arxiv.org/abs/2002.01944).
- [de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110](https://arxiv.org/abs/2003.13790).
- [Pereira, R. G., and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202](https://arxiv.org/abs/2008.05334).
- [Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118](https://arxiv.org/abs/2108.07722).
- [Freitas, L. R. D., and Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104](https://arxiv.org/abs/2108.04320).
- [Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224](https://arxiv.org/abs/2210.06550).
