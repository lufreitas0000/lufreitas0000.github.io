---
id: "qsl-sc-problem-statement-and-geometries"
sequence_total: 5
sequence_index: 1
sequence_title: "QSL–SC Research Deep-Dives"
sequence_group: "qsl-sc-research-deep-dives"
topic_code: "KSL-SC-201"
track_id: "qsl-superconductor"
title: "Wiring Neutral Anyons to Superconductors: Heterostructure Geometries and Trade-Offs"
subtitle: "Why Mott-insulating Kitaev spin liquids hide Ising anyons from charge probes, comparing 1D line defects, side-by-side lateral junctions, and vertical $AA$-stacked bilayers across dipolar spin-$1/2$ and quadrupolar $j_{\\mathrm{eff}} = 3/2$ hosts"
order: 60
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
revised_at: "2026-12"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$. Dipolar spin-$1/2$ honeycomb Kitaev exchange $K_{\\mathrm{spin}} = 4K_{\\mathrm{Pauli}}$ (ferromagnetic $K_{\\mathrm{Pauli}} = -1$, unit $K_0 = |K_{\\mathrm{Pauli}}| = 1$) with chiral three-spin coupling $\\kappa_{\\mathrm{spin}} = 8\\kappa_{\\mathrm{Pauli}}$, positive Dirac branch energy $E_+(\\mathbf{K}) = 6\\sqrt{3}|\\kappa_{\\mathrm{Pauli}}|$ (full BdG gap $\\Delta_{\\mathrm{BdG}}(\\mathbf{K}) = 12\\sqrt{3}|\\kappa_{\\mathrm{Pauli}}|$). Interlayer antiferromagnetic Kondo coupling $H_K = 2J_K\\sum_j \\mathbf{S}_j \\cdot \\mathbf{s}_j = J_K\\sum_j \\boldsymbol{\\sigma}_j \\cdot \\mathbf{s}_j$. Quadrupolar $j_{\\mathrm{eff}} = 3/2$ hosts use the six-Majorana $\\mathrm{Cl}(6)$ representation of de Farias et al. (PRB 2020)."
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
  - "qsl-sc-review-aasen2020-and-defects"
  - "qsl-sc-side-by-side-layers"
  - "qsl-sc-bilayer-bulk-phases"
  - "qsl-sc-bilayer-with-vortices"
source_links:
  - label: "Aasen et al., Phys. Rev. X 10, 031014 (2020)"
    url: "https://arxiv.org/abs/2002.01944"
  - label: "de Farias et al., Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Freitas & Pereira, Phys. Rev. B 105, L041104 (2022)"
    url: "https://arxiv.org/abs/2108.04320"
figures:
  - src: "../../assets/img/seminars/qs-m1-geometries-and-universality-map.png"
    alt: "Three-panel warm-parchment synthesis showing (a) three QSL-SC coupling geometries (1D line defect, side-by-side lateral junction, and vertical AA-stacked bilayer), (b) exact kinematic comparison between dipolar spin-1/2 and quadrupolar j_eff=3/2 hosts, and (c) the characteristic energy scale hierarchy of the stacked bilayer"
    caption: "Roadmap of Kitaev spin-liquid and superconductor architectures: (a) comparing a 1D weak-link line defect inside a single chiral KSL, a side-by-side lateral QSL–SC junction (1D counterpropagating zipper with deconfined 2D bulks), and a vertical $AA$-stacked 2D Kondo bilayer; (b) exact microscopic contrast between dipolar spin-$1/2$ ($[H_K, \\hat{u}_{ij}] \\neq 0$, $50\\%$ Gaussian leakage) and quadrupolar $j_{\\mathrm{eff}} = 3/2$ octupolar Kondo hosts ($[H_K, \\hat{u}_{ij}] \\equiv 0$, isometric zero-loss projection); (c) characteristic Pauli-unit energy hierarchy organizing weak- vs. strong-Kondo regimes."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "How can an electrically neutral quantum spin liquid talk to an electronic probe without destroying its fractionalized bulk? This conceptual roadmap compares 1D line defects, side-by-side lateral junctions, and vertical $AA$-stacked bilayers, contrasting realistic dipolar spin-$1/2$ magnets against exactly solvable quadrupolar $j_{\\mathrm{eff}} = 3/2$ benchmarks."
glossary_terms:
  - "z2-vison"
  - "mzm-cdgm"
---

A chiral Kitaev quantum spin liquid (KSL) is a **Mott insulator** whose fractionalized excitations—itinerant Majorana fermions ($\psi$) and $\mathbb{Z}_2$ flux defects or visons ($\sigma$) carrying non-Abelian Ising anyon statistics—carry **zero electric charge**. That electrical neutrality is a double-edged sword. It shields topological order from charge noise, yet it makes detecting, braiding, or reading out individual visons extraordinarily difficult: ordinary electrical currents cannot enter the insulating spin liquid, and thermal Hall measurements average over the entire macroscopic sample.

How can we wire an electrically neutral non-Abelian spin liquid to the electrical toolbox of a conventional laboratory—scanning tunneling microscopy, Josephson interferometry, and superconducting vortices—without destroying the spin liquid itself? Coupling the Kitaev layer to a **superconductor (SC)** provides the sharpest theoretical route, because a superconductor naturally speaks the same language of **Bogoliubov–Majorana quasiparticles** ($\mathbb{Z}_2^F$ fermion parity) and **half-flux quantum ($hc/2e$) vortices** (Aasen et al. 2020; Pereira and Egger 2020; Kishony and Berg 2021; Lin 2024).

This standalone roadmap organizes the **entire QSL + SC track** before any detailed calculation begins—mapping out which heterostructure geometries exist, how dipolar spin-$1/2$ and quadrupolar $j_{\mathrm{eff}} = 3/2$ models differ at the exact operator level, and which questions belong to proved theorems versus active research.

## 1. The core problem: bridging emergent and physical fermion parity {#core-problem}

Inside a decoupled Kitaev spin liquid, physical spin flips always create excitations in pairs: a local spin operator $\sigma_j^\alpha = \mathrm{i} b_j^\alpha c_j$ excites both an itinerant Majorana fermion $c_j$ and two adjacent $\mathbb{Z}_2$ visons (energy cost $\Delta_{2v} \approx 0.263\,K_0$ in Pauli units). By contrast, an ordinary superconductor hosts **physical** Bogoliubov quasiparticles ($f$) created by tunneling electrons, which obey exact physical electron-number parity $P_F^{\mathrm{SC}}$.

Turning on an exchange coupling between the two systems tries to identify the emergent KSL fermion $\psi$ with the transparent Bogoliubov quasiparticle $f$ by condensing the composite boson $b_{\mathrm{comp}} = \psi \boxtimes f$ (topological spin $h = \frac{1}{2} + \frac{1}{2} \equiv 0 \pmod{1}$). Whenever that identification succeeds—either across a 2D area or along a 1D boundary track—the superconductor gains direct electrical access to the spin liquid's fractionalized sector. Yet three deep physical tensions immediately emerge:

- **Flux-gap protection vs. flux melting:** Because dipolar Kondo exchange $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ anticommutes with the Kitaev gauge links $\hat{u}_{ij}$, weak coupling ($J_K \ll \Delta_{2v}$) is blocked by the vison gap, while strong coupling ($J_K \gg K_0$) risks melting the spin liquid completely into a trivial Kondo-singlet insulator.
- **Bulk confinement vs. boundary deconfinement:** Welding two 2D sheets face-to-face across their entire area subjects isolated visons to a 2D Higgs membrane tension whenever an interlayer condensate forms; stitching them side-by-side along a 1D edge keeps both 2D bulks independently deconfined.
- **Auxiliary mean-field illusions vs. physical projection:** In spin-$1/2$ four-Majorana parton theory, unprojected Gaussian states carry $50\%$ unphysical $D_j = -1$ occupancy on every site, and Elitzur's theorem enforces $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ identically for every gauge-charged hybridization bilinear. Distinguishing genuine physical signals from mean-field artifacts requires exact projection oracles or an exactly solvable benchmark.

## 2. Geometry atlas: four ways to couple a QSL to a conductor or defect {#geometry-atlas}

Rather than treating "QSL + SC" as a single monolithic model, it is far more clarifying to separate the problem by **coupling geometry** (Figure 1a):

| Geometry | Coupling Dimension & Mechanism | Bulk Vison Fate | Primary Experimental / Theoretical Signature |
| --- | --- | --- | --- |
| **1. 1D Line Defect (single KSL sheet)** | 1D weak-link exchange $\tilde{K}$ across a cut inside one chiral KSL ($c_- = \frac{1}{2}$) | Fully deconfined 2D bulk | Counterpropagating gapless Majorana modes for $\tilde{K}_c^-(h) < \tilde{K} < \tilde{K}_c^+(h)$; local NMR $1/T_1 \propto T^3$ (Freitas and Pereira 2022) |
| **2. Side-by-Side Lateral Junction** | 1D seam coupling a chiral KSL edge ($v_{\mathrm{KSL}}$) to a chiral SC edge ($v_{\mathrm{SC}}$) | Both 2D bulks remain deconfined | 1D fermion condensation ($\mathcal{M}(5,4)$ tricritical Ising $c = 7/10$), velocity-skewed Jackiw–Rebbi kinks, evanescent vison SC cloud (Aasen et al. 2020; Kishony and Berg 2021) |
| **3. Vertical $AA$-Stacked Bilayer** | 2D area-wide Kondo exchange $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ to an $s$-wave SC | Weak $J_K$: intact flux; strong $J_K$: flux-melted singlet insulator or conditional Higgs confinement | Perturbative $O(J_K^2, J_K^3\kappa, J_K^6)$ vison imprint, $(1,1)$ vison–vortex binding, $C_{2x}/C_{2y}$-protected Lehmann tunneling (Seifert et al. 2018; Lin 2024) |
| **4. Mesoscopic SC Island / Interferometer** | Closed loop or dual-junction geometry encircling bulk KSL visons | Isolated bulk visons inside the loop | Anyon parity readout via Fabry–Pérot conductance oscillations and $hc/2e$ Josephson flux shifts (Aasen et al. 2020) or local charge and STM vison spectroscopy (Pereira and Egger 2020) |

Notice the conceptual progression across these four geometries. The **1D line defect** inside a single chiral KSL isolates pure counterpropagating Majorana physics with zero electronic complexity. Replacing one KSL half with a chiral superconductor yields the **side-by-side lateral junction**, which introduces velocity mismatch ($v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$) and electromagnetic phase winding while keeping both 2D bulks completely free of bulk confinement. Stacking the two sheets vertically produces the **2D bilayer**, where area-wide Kondo exchange drives bulk phase competition alongside 2D vortex–vison composites.

## 3. Dipolar spin-$1/2$ vs. quadrupolar $j_{\mathrm{eff}} = 3/2$ hosts {#dipolar-vs-quadrupolar}

A second orthogonal axis cuts across every geometry above: **does the interlayer Kondo interaction commute with the spin liquid's $\mathbb{Z}_2$ gauge links $\hat{u}_{ij}$?** Comparing realistic dipolar spin-$1/2$ models against the exactly solvable $j_{\mathrm{eff}} = 3/2$ quadrupolar–octupolar model of de Farias, de Carvalho, Miranda, and Pereira (2020) separates universal topological physics from model-specific mean-field artifacts (Figure 1b):

- **Dipolar spin-$1/2$ hosts (e.g. $\alpha\text{-RuCl}_3$/SC):** Each site carries a two-dimensional spin-$1/2$ represented by four Majoranas $(c, b^x, b^y, b^z)$ with constraint $D_j = b_j^x b_j^y b_j^z c_j = +1$. Because dipolar spin components anticommute with two of the three adjacent bond operators ($\{\sigma_j^\gamma, \hat{u}_{jl}^{\gamma'}\} = 0$ for $\gamma \neq \gamma'$), Kondo coupling flips plaquette fluxes dynamically ($[H_K, \hat{u}_{ij}] \neq 0$). Consequently, weak-$J_K$ hybridization faces a finite threshold ($J_c > 0$ or first-order jump), mean-field decoupling introduces $50\%$ local unphysical occupancy before Gutzwiller projection, and finite-cluster projection is required to verify phase ordering.
- **Quadrupolar $j_{\mathrm{eff}} = 3/2$ hosts (de Farias et al. 2020):** Each $\Gamma_8$ quartet is represented by six Majoranas $(\eta^x, \eta^y, \eta^z, \theta^x, \theta^y, \theta^z)$ with constraint $D_j = \mathrm{i}\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1$, coupled to low-energy conduction-electron Majoranas $(\zeta_j^1, \zeta_j^2)$. Because bond-directional quadrupolar exchanges live on $\boldsymbol{\eta}$ while octupolar Kondo coupling $H_K = J_K \sum_j \zeta_j^1 \zeta_j^2 \theta_j^x \theta_j^z$ acts exclusively on $\boldsymbol{\theta}$, the Kondo term **commutes identically with every gauge link** ($[H_K, \hat{u}_{ij}] \equiv 0$, verified to $0.0$ norm error in exact Clifford algebra)! Moreover, factoring $H_K = \mathrm{i} J_K \sum_j \hat{v}_j \zeta_j^2 \theta_j^x$ through the conserved local Hermitian operator $\hat{v}_j = -\mathrm{i}\zeta_j^1 \theta_j^z = \pm 1$ obeys the exact anticommutation $\{D_j, \hat{v}_j\} = 0$, which proves an **exact single-site isometric projection identity**:

$$
Q_v\,\mathcal{P}_j\,Q_v = \frac{1}{2}\,Q_v,
\qquad
Q_v = \frac{\mathbf{1} + \hat{v}_j}{2},
\qquad
\mathcal{P}_j = \frac{\mathbf{1} + D_j}{2}.
$$

Verified identically to $0.0$ norm error in $16\times 16$ $\mathrm{Cl}(8)$ Clifford algebra, this identity means projection onto $D_j = +1$ annihilates **zero** eigenstates ($0\%$ projection loss) and activates hybridization thresholdlessly ($J_c = 0^+$) with intrinsic odd-frequency spin-triplet pairing and zero local spin dipole. Although physically fine-tuned, the quadrupolar spin-$3/2$ bilayer serves as a **gold-standard exact non-mean-field benchmark** against which dipolar spin-$1/2$ approximations can be calibrated.

## 4. Characteristic energy scales and reading map {#scales-and-map}

In Pauli units ($K_0 = |K_{\mathrm{Pauli}}| = 1$, hopping $t = 1$, Figure 1c), dipolar spin-$1/2$ bilayer physics is governed by a clear separation of scales: the bare two-vison excitation gap sits at $\Delta_{2v} \approx 0.263\,K_0$, the positive chiral Dirac branch sits at $E_+(\mathbf{K}) = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$ ($1.56\,K_0$, corresponding to full upper-to-lower BdG gap $\Delta_{\mathrm{BdG}} = 3.12\,K_0$ at $|\kappa_{\mathrm{Pauli}}| = 0.15$), a representative proximity gap sits at $\Delta_0 = 0.60\,K_0$, and unprojected bulk Kondo condensation sets in near $J_K^{\mathrm{1st}} \approx 2.77\text{–}2.97\,K_0$ (spinodal $3.52\,K_0$, with dangling open edges wetting much earlier).

<div class="seminar-callout callout-navy">
<p><strong>How to navigate this track:</strong> Every module in <em>Kitaev QSL + Superconductor</em> is self-contained. Start with the companion review of QHE, chiral superconductors, Aasen et al. (2020), and 1D line defects for the topological edge foundations; jump to Side-by-Side SC–QSL Layers for our active work-in-progress lateral-junction EFT and interactive unequal-velocity explorer; or go straight to the two stacked-bilayer modules (Bulk Phases Without Vortices, and Bilayers with Vortices) for exact projection, spin-bundle EFT, and tunneling spectroscopy.</p>
</div>

## 5. References {#references}

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110.
- Pereira, R. G., and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202.
- Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Freitas, L. R. D., and Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104.
- Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224.
