---
id: "kslsc-phenomenology-eft-and-projection-foundation"
title: "Kitaev–Superconductor Bilayers: Phenomenology, Spin-Bundle EFT, and the Physical Projection Foundation"
subtitle: "What happens when a chiral Kitaev spin liquid meets a conventional superconductor—from local kinematics and spin-bundle gauge theory to exact projection and protected tunneling doublets"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 109
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
prerequisites: "Second quantization, BCS superconductivity, the Kitaev honeycomb spin liquid, and the four-Majorana parton representation."
conventions: "Natural units hbar = k_B = 1; ferromagnetic Kitaev Pauli exchange K > 0, chiral three-spin coupling kappa, and antiferromagnetic Kondo coupling J_K > 0."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "superconductivity"
  - "effective-field-theory"
  - "gutzwiller-projection"
  - "quantum-spin-liquids"
keywords:
  - "Kitaev-superconductor bilayer"
  - "spin-bundle-twisted Z2 gauge EFT"
  - "meridional holonomy"
  - "anyon condensation"
  - "Gutzwiller projection"
  - "Jastrow variation after projection"
  - "wrong-sign Kitaev bond"
  - "non-Gaussian Yang 2-RDM"
  - "anticommuting joint pi-spin rotations"
  - "physical Lehmann spectroscopy"
  - "momentum-resolved RPA"
  - "Klein-four symmetry breaking"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-fig1-two-rooms-and-regimes.svg"
    alt: "Two-panel physics illustration showing (a) a three-dimensional AA-stacked honeycomb bilayer with a cobalt-blue s-wave superconducting layer carrying Cooper pairs above a Kitaev honeycomb spin liquid with red x, green y, and blue z bonds and a pink vison plaquette W_p = -1 linked by vertical golden Kondo rungs, and (b) a colored two-dimensional phase cartoon across Kondo coupling J_K and hole doping showing the deconfined bilayer, flux-melted Kondo-singlet insulator, and doped heavy-Fermi-liquid metal."
    caption: "Architecture and qualitative phase diagram of the Kitaev–superconductor bilayer: (a) an $s$-wave superconducting honeycomb layer stacked directly above a chiral Kitaev spin liquid via antiferromagnetic Kondo rungs; (b) competing scales divide the $(J_K, -\mu)$ plane into a deconfined topological bilayer, a flux-melted Kondo-singlet insulator, and a doped heavy-Fermi-liquid metal."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "A self-contained, illustrated synthesis of two-dimensional Kitaev–superconductor bilayers: building intuition from stacked local rooms and colored phase cartoons, formulating the spin-bundle-twisted Z2 gauge EFT on M \\ L, proving weak-coupling symmetry obstructions, framing exact physical Hilbert-space constraints, and deriving protected odd-parity tunneling doublets."
---

When a chiral Kitaev quantum spin liquid is stacked directly against a conventional $s$-wave superconductor, two radically different kinds of quantum order meet on the same lattice. One layer fractionalizes localized spins into Majorana fermions and non-Abelian $\mathbb{Z}_2$ fluxes; the other binds itinerant electrons into Cooper pairs with a clean superconducting gap.

Understanding what actually happens at their interface requires separating universal principles from approximation artifacts. This essay builds a self-contained physical picture—from local operator kinematics and infrared topological field theory to exact symmetry obstructions and tunneling spectroscopy—while keeping technical conversion tables and numerical benchmarks tucked into collapsible sidenotes and appendices.

<nav class="seminar-toc" aria-label="Article sections">
  <div class="seminar-toc-label">Article Roadmap</div>
  <ol>
    <li><a href="#local-kinematics">Local Kinematics &amp; Three Regimes</a></li>
    <li><a href="#spin-bundle-eft">Spin-Bundle-Twisted ℤ₂ Gauge EFT</a></li>
    <li><a href="#weak-coupling-vison">Weak-Coupling Vison Anatomy</a></li>
    <li><a href="#physical-projection">Physical Hilbert-Space Constraints</a></li>
    <li><a href="#tunneling-and-defects">Tunneling Doublets &amp; Vortex–Visons</a></li>
    <li><a href="#universal-synthesis">Bulk Stability, Ledger &amp; Course Map</a></li>
  </ol>
</nav>

## 1. Local Kinematics and Three Universal Regimes {#local-kinematics}

<figure class="tufte-side-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-side1-two-rooms.svg" alt="Vertical diagram of one bilayer site as two stacked four-state rooms: a fully physical four-state superconducting electron room above a four-Majorana Kitaev room split into physical D_j = +1 spin states and unphysical D_j = -1 mirror states linked by Kondo exchange." loading="lazy" decoding="async">
  <figcaption class="tufte-side-figcaption">One site as two four-state rooms: both layers share the same six $\mathfrak{so}(4)$ generators, but only the Kitaev layer carries an unphysical $D_j = -1$ mirror.</figcaption>
</figure>

Consider an $AA$-stacked honeycomb bilayer in which every site $j$ pairs a localized spin-$\tfrac{1}{2}$ moment from the Kitaev layer with a spinful conduction electron $f_{j\sigma}$ from the superconductor. A helpful mental image is **two four-state rooms stacked vertically on every site**:

- **The top room (superconductor):** One spinful electron spans a four-dimensional Fock space $\mathcal{F}_j^{\mathrm{SC}} \cong \mathbb{C}^4$. Odd occupancy ($n_j = 1$) carries the physical electron spin $\mathbf{s}_j$; even occupancy ($n_j \in \{0, 2\}$) carries physical charge and Cooper-pair fluctuations. Every state is physical.
- **The bottom room (Kitaev spin liquid):** A localized spin-$\tfrac{1}{2}$ spans only two states. Representing it with four Majorana fermions $(c_j, b_j^x, b_j^y, b_j^z)$ doubles the space to four dimensions, split by $D_j = b_j^x b_j^y b_j^z c_j$. The $D_j = +1$ half is the physical spin doublet; the $D_j = -1$ half is an unphysical gauge mirror.

<div class="seminar-callout" markdown="1">

**Mental image — one $\mathfrak{so}(4)$ algebra, two physical roles:** Packing each conduction electron into four real Majoranas (Coleman–Miranda–Tsvelik 1994) decomposes both four-state rooms identically as $\mathbb{C}^4 = \mathbf{2}_L \oplus \mathbf{2}_R$ under the same six $\mathfrak{so}(4) \cong \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ generators:

$$\begin{aligned}
\text{KSL room: }\;
(\hat{\mathbf{L}}_j,\; \hat{\mathbf{R}}_j)
&= (\mathbf{S}_j,\; \mathbf{G}_j^{\mathrm{gauge}}), \\
\text{SC room: }\;
(\hat{\mathbf{L}}_j,\; \hat{\mathbf{R}}_j)
&= (\mathbf{s}_j,\; \mathbf{I}_j^{\mathrm{charge/pair}}).
\end{aligned}$$

The left ideal generates physical spin in both rooms, whereas the right ideal generates physical Anderson charge/pairing pseudospin in the superconductor but an unphysical $\mathrm{SU}(2)_R$ parton gauge algebra in the spin liquid.

</div>

<details class="tufte-sidenote" id="sn-course-so4" markdown="1">
<summary>Course link · SO(4) ideals &amp; Majorana partons</summary>

The Lie-theoretic origin of the universal $(\hat{\mathbf{L}}_j, \hat{\mathbf{R}}_j)$ ideals, Clifford algebra $\mathrm{Cl}(4)$, and $D_j = +1$ Hodge duality is developed in full in [Majorana Mean-Field Theory (Part 1)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html), using the unified pure-$\gamma^\mu$ notation $(\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z) \leftrightarrow (c_j, b_j^x, b_j^y, b_j^z)$.

</details>

### Microscopic Hamiltonian and Structural Contrasts

<details class="tufte-sidenote" id="sn-pauli-spin" markdown="1">
<summary>Sidenote · Spin-1/2 vs. Pauli normalization</summary>

With $S_j^\alpha = \sigma_j^\alpha / 2$, translating between Pauli and spin-$\tfrac{1}{2}$ parameters multiplies $K$ by $4$ and $\kappa$ by $8$ while keeping $J_K$ identical in $H_K = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$. Compact conversion table in Appendix A.

</details>

Working in natural units ($\hbar = k_B = 1$) with ferromagnetic Kitaev exchange $K > 0$, chiral three-spin coupling $\kappa$, electron hopping $t > 0$, and antiferromagnetic Kondo exchange $J_K > 0$, the exact physical Hamiltonian reads

$$
H_{\mathrm{phys}} = H_{\mathrm{KSL}} + H_{\mathrm{SC}} + H_K,
$$

with spin-liquid, superconducting, and Kondo contributions

$$
\begin{aligned}
H_{\mathrm{KSL}} &= -K \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha \sigma_j^\alpha
  - \kappa \sum_{\langle ijk\rangle_{\mathrm{cyc}}} \sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta, \\
H_{\mathrm{SC}} &= -t \sum_{\langle ij\rangle,\sigma} \bigl(f_{i\sigma}^\dagger f_{j\sigma} + \mathrm{H.c.}\bigr)
  - \mu \sum_{j,\sigma} n_{j\sigma} + H_{\mathrm{pair}}, \\
H_K &= +J_K \sum_{j} \boldsymbol{\sigma}_j \cdot \mathbf{s}_j,
\end{aligned}
$$

where $\langle ijk\rangle_{\mathrm{cyc}}$ runs over oriented honeycomb corners $(i \stackrel{\alpha}{-} j \stackrel{\beta}{-} k)$ with cyclic $(\alpha, \beta, \gamma)$ ($\epsilon_{\alpha\beta\gamma} = +1$).

Two exact microscopic distinctions shape the phenomenology before any approximation is made.

<details class="tufte-sidenote" id="sn-fm-afm" markdown="1">
<summary>Sidenote · Why FM and AFM bilayers split</summary>

In an isolated Kitaev plane ($J_K = 0$), a four-cell Klein-four $\pi$-rotation flips the sign of $K$ at fixed $\kappa$—a duality analyzed in [Majorana Mean-Field Theory (Part 6)](./kmf-foundations-part6-symmetry-rpa-and-multicell.html). Once $J_K$ and electron hopping turn on, rotating only local spins destroys isotropy in $H_K$, while rotating both layers turns uniform hopping into bond-dependent spin-orbit hopping. At $O(J_K^2)$, the induced compass exchange between electron spins reverses sign between FM and AFM hosts.

</details>

First, **proximity-induced and intrinsic superconductors behave differently**. An externally imposed proximity term $H_{\mathrm{pair}}^{(A)} = -\Delta_0 \sum_j (f_{j\uparrow}^\dagger f_{j\downarrow}^\dagger + \mathrm{H.c.})$ explicitly breaks $U(1)$ charge conservation down to fermion parity $\mathbb{Z}_2^F$. By contrast, an intrinsic attractive-Hubbard interaction $H_{\mathrm{pair}}^{(B)} = -U_{\mathrm{SC}} \sum_j n_{j\uparrow} n_{j\downarrow}$ preserves $U(1)$ microscopically, carries an exact pairing–charge degeneracy at half filling, and requires a finite attraction threshold to open a gap at the neutral Dirac points.

Second, **ferromagnetic and antiferromagnetic Kitaev bilayers are physically inequivalent** once interlayer Kondo exchange and hopping are active, breaking the four-cell Klein-four duality of the isolated spin liquid.

### Three Universal Regimes

Competing scales—the two-vison gap $\Delta_{2v}$, the superconducting gap $\Delta_{\mathrm{SC}}$, Kondo exchange $J_K$, and hole doping $-\mu$—divide the phase diagram (Figure 1b) into three regimes:

1. **Weak Kondo ($J_K \ll \Delta_{2v}, \Delta_{\mathrm{SC}}$) — Deconfined Bilayer:** Every spin flip $\sigma_j^\alpha$ creates a gapped two-vison pair, protecting the topological phase against weak coupling. Plaquette flux stays intact ($\langle W_p\rangle \to +1$), topological entanglement entropy stays at $\ln 2$, and $c_- = \pm \tfrac{1}{2}$.
2. **Strong Kondo near half filling — Flux-Melted Kondo-Singlet Insulator:** Local antiferromagnetic singlets bind with exact atomic energy $-\tfrac{3}{2} J_K$ per site and pin one electron onto every site. Cooper pairing collapses, plaquette fluxes melt ($\langle W_p\rangle \to 0$), and a singlet-breaking gap of order $2 J_K$ opens in a trivial phase ($c_- = 0$).
3. **Strong Kondo with heavy hole doping — Heavy-Fermi-Liquid Metal:** Removing electrons melts the intrinsic $s$-wave gap and restores a heavy-fermion Fermi surface reminiscent of doped Kitaev–Kondo lattices (Seifert–Meng–Vojta 2018). Unprojected mean-field theory predicts a period-2 magnetic and pair-modulated stripe here, whose survival after exact projection remains open.

## 2. Universal Infrared Theory: Spin-Bundle-Twisted $\mathbb{Z}_2$ Gauge EFT {#spin-bundle-eft}

To predict universal topological properties—flux statistics, thermal Hall response, Majorana zero modes, and anyon condensation—we need the right infrared effective field theory (EFT).

<div class="seminar-callout callout-crimson" markdown="1">

**Why purely Abelian Chern–Simons–Higgs fails:** No Abelian $K$-matrix action can capture the spin-$\tfrac{1}{2}$ chiral Kitaev phase. Its non-Abelian Ising anyon $\sigma$ carries irrational quantum dimension $d_\sigma = \sqrt{2}$, obeys $\sigma \times \sigma = 1 + \psi$, and supports half-integer chiral central charge $c_- = \pm \tfrac{1}{2}$. Moreover, a single real $(2+1)\mathrm{D}$ two-component Majorana fermion $\chi$ has no $U(1)$ vector current:

$$
\bar{\chi}\gamma^\mu \chi \equiv 0.
$$

</div>

Instead, the dynamical $\mathbb{Z}_2$ gauge field $a$ couples to $\chi$ purely as a **discrete sign twist of the real Majorana spin bundle**, shifting the background spin structure $\eta \mapsto \eta + a$. Inserting a vison worldline $L \subset M$ via the dual Wilson line $\exp(\mathrm{i}\oint_L b)$ excises $L$ from spacetime and imposes meridional holonomy

$$
\exp\!\left(\mathrm{i}\oint_{\mu_L} a\right) = -1,
$$

reversing Majorana parallel transport across branch sheets terminating on $L$. In Lorentzian $(-,+,+)$ signature with real Dirac matrices $\gamma^\mu$, the resulting continuum action reads

$$\begin{aligned}
S_{\mathrm{EFT}}
  &= \int_{M \setminus L} \mathrm{d}^3 x \left[
      \frac{\mathrm{i}}{2}\bar{\chi}
      \bigl(\gamma^\mu D_\mu^{(\eta+a)} + m_\chi\bigr)\chi
    \right] \\
  &\quad + \int_{M \setminus L} \left[
      \frac{2}{2\pi} a \wedge \mathrm{d}b
      + \frac{c_-^{\mathrm{UV}}}{96\pi}
        \operatorname{Tr}\!\left(\omega \wedge \mathrm{d}\omega
        + \frac{2}{3}\omega^3\right)
    \right].
\end{aligned}$$

<figure class="tufte-fullwidth-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-fig2-spin-bundle-eft.svg" alt="Two-panel EFT diagram showing (a) the excised spacetime M \ L around a vison worldline L with a Majorana sign-reversal branch sheet and meridional holonomy -1, and (b) anyon condensation from Ising x sVec into trivial sVec lines branching into either a trivial c_- = 0 Kondo insulator or a gapped topological c_- = +-1/2 window." loading="lazy" decoding="async">
  <figcaption class="tufte-fullwidth-figcaption">Infrared gauge structure of the chiral bilayer: (a) the dynamical $\mathbb{Z}_2$ gauge field twists the real Majorana spin structure on $M \setminus L$ with meridional holonomy $-1$ around each vison worldline; (b) condensing $b = \psi \boxtimes f$ trivializes anyon line content while leaving $c_-$ and vortex–vison locking controlled by microscopic bulk physics.</figcaption>
</figure>

### Separating the Three Ultraviolet Inputs

Using this field theory predictively requires keeping three independent lattice inputs separate:

1. **Continuum Dirac mass $m_\chi$:** Fixes only the *change* $\delta c_-(m_\chi)$ in topological response across a gap closing.
2. **Gravitational framing $c_-^{\mathrm{UV}}$:** Fixes the ultraviolet baseline of the total quantized thermal Hall conductance $c_- = c_-^{\mathrm{UV}} + \delta c_-(m_\chi) = \pm \tfrac{1}{2}$ set by the sign of $\kappa$, with zero contribution from the conventional $s$-wave superconductor.
3. **Odd lattice Majorana Chern number ($\nu = \pm 1$):** Binds one unpaired Majorana zero mode to each vison worldline $L$ (Jackiw–Rossi 1981; Read–Green 2000; Kitaev 2006), creating the non-Abelian $\sigma$ defect with radial localization length (in Bravais lattice spacing $a$)

$$
\xi_{\mathrm{MZM}} = \frac{v_F}{|m|} = \frac{K}{6|\kappa|}\,a.
$$

### Anyon Condensation and Two Essential Hypotheses

<details class="tufte-sidenote" id="sn-quadrupolar" markdown="1">
<summary>Sidenote · Dipolar vs. quadrupolar bilayers</summary>

In a dipolar spin-$\tfrac{1}{2}$ Kitaev layer, every spin component anticommutes with two adjacent gauge links, so Kondo coupling must flip fluxes and faces a finite threshold. By contrast, fine-tuned quadrupolar $j_{\mathrm{eff}} = \tfrac{3}{2}$ models (de Farias et al. 2020) feature octupolar moments commuting with all gauge links, allowing thresholdless hybridization—a mechanism absent in ordinary dipolar bilayers.

</details>

Strong interlayer hybridization can condense the composite boson $b = \psi \boxtimes f$ built from an emergent Kitaev fermion $\psi$ and a physical Bogoliubov quasiparticle $f$ (Fradkin–Shenker 1979; Burnell 2018; Aasen et al. 2020; Pereira–Egger 2020; Kishony–Berg 2021). Condensation collapses the topological line content from $\mathrm{Ising} \boxtimes \mathbf{sVec}$ to trivial fermionic lines $\mathbf{sVec}$ and confines isolated visons ($\gamma_{\mathrm{TEE}}: \ln 2 \to 0$).

Two physical caveats govern what survives after condensation:

- **Line content alone does not fix $c_-$:** Trivializing anyon lines leaves the invertible fermionic phase $c_- \in \tfrac{1}{2}\mathbb{Z}$ unfixed. A bulk-gapped $\nu = \pm 1$ condensed window retains $c_- = \pm \tfrac{1}{2}$, whereas the uniform strong-Kondo singlet insulator closes and reopens the bulk gap into the trivial phase $c_- = 0$.
- **Vortex–vison locking requires finite superconducting stiffness:** Locking the $\mathbb{Z}_2$ gauge field to the superconducting phase (Lin 2024) confines standalone visons $(1,0)$ and standalone vortices $(0,1)$ while deconfining co-centered $(1,1)$ composites whose double-cover spinor monodromy cancels.

Explicitly, a composite carrying $n$ visons and $m$ superconducting vortices sees spinor monodromy

$$
\mathcal{H}_{\mathcal{C}}(n, m) = (-1)^{n + m}\mathbf{1},
$$

so dynamical flux locking operates only when superconducting phase stiffness survives inside a bulk-gapped topological window.

### Utility and Limitations: Side-by-Side Junctions vs. 2D Bilayers

<figure class="tufte-side-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-side4-junction-vs-bilayer.svg" alt="Two-part contrast diagram showing (a) a side-by-side 1D SC-QSL junction where both 2D bulks remain intact and EFT strongly constrains boundary fermion conversion, versus (b) a 2D stacked bilayer where bulk Kondo rungs permeate the entire area and compete against both plaquette flux and superconducting stiffness." loading="lazy" decoding="async">
  <figcaption class="tufte-side-figcaption">Why geometry controls EFT reach: side-by-side junctions protect both 2D bulks externally, whereas 2D bilayers couple the full area directly.</figcaption>
</figure>

Knowing both what this EFT can deliver and where it falls silent is essential for interpreting SC–QSL proposals without overclaiming.

**Where the EFT is genuinely predictive:**

- **Universal bulk invariants and invalid-model screening:** In both geometries, the theory fixes the non-Abelian fusion rules ($\sigma \times \sigma = 1 + \psi$), quantized thermal Hall conductance ($c_- = \pm \tfrac{1}{2}$ via framing), the odd parity of Majorana zero modes on odd-flux excised worldlines, and the impossibility of purely Abelian Chern–Simons–Higgs descriptions.
- **Side-by-side (lateral 1D) SC–QSL junctions:** When a Kitaev layer and a superconductor meet only along a one-dimensional boundary (Aasen et al. 2020; Pereira–Egger 2020; Kishony–Berg 2021), both two-dimensional bulks stay externally protected—deconfined $\mathrm{Ising}$ on one side and phase-stiff $\mathbf{sVec}$ on the other. Here the EFT shines directly: it constrains the universal 1D boundary anomaly, governs coherent conversion between Bogoliubov quasiparticles and neutral Kitaev fermions ($f \leftrightarrow \psi$), and dictates how bulk visons dragged to the edge switch junction parity and transport.
- **Consistency bookkeeping for 2D bilayers:** In a stacked bilayer, the EFT still supplies sharp kinematic consistency checks—proving that trivializing line content to $\mathbf{sVec}$ never fixes $c_-$ alone, and establishing monodromy cancellation $(-1)^{n+m} = +1$ as a necessary condition for deconfined $(1,1)$ vison–vortex composites.

**Where the EFT breaks down:**

- **No microscopic energetics or phase selection:** The continuum action cannot predict critical Kondo couplings, cannot decide whether a 2D bilayer enters a gapped $\nu = \pm 1$ topological window or jumps directly into a trivial Kondo-singlet insulator ($c_- = 0$), and cannot determine whether vortices spontaneously nucleate visons or only bind pre-existing ones.
- **Blind to lattice symmetries and Mott correlations:** Discarding the lattice hides the exact $\kappa = 0$ zero-$\pi$-flux obstruction, the ferromagnetic-versus-antiferromagnetic bilayer asymmetry, inter-flux mixing ($+J_K/2$), and the strong non-Gaussian Kondo–Mott suppression of Cooper pairing.
- **Invalid in gapless and metallic regimes:** Wherever low-energy fermionic matter becomes gapless—such as the $\kappa = 0$ Dirac spin liquid or the heavily doped heavy-Fermi-liquid metal—a gapped-bulk topological EFT ceases to apply.

<div class="seminar-callout callout-ochre" markdown="1">

**Bottom line — why geometry changes the role of EFT:** In a **side-by-side 1D junction**, the EFT is a workhorse predictive tool because both 2D bulks remain intact. In a **2D stacked bilayer**, bulk Kondo exchange acts everywhere at once, simultaneously attacking Kitaev flux integrity ($\langle W_p\rangle \to 0$) and superconducting stiffness ($\Delta_{\mathrm{SC}} \to 0$). The EFT therefore tells us *what a gapped condensed topological bilayer must look like if realized*, but microscopic lattice analysis—weak-coupling perturbation theory (Section 3) and exact physical projection (Sections 4–5)—must decide whether that regime actually opens.

</div>

## 3. Perturbative Anatomy and Symmetry Obstructions: How a Superconductor Feels a Vison {#weak-coupling-vison}

<figure class="tufte-side-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-side2-vison-hexagon.svg" alt="Colored Kitaev honeycomb hexagon around an isolated pink vison plaquette W_p0 = -1 with red x, green y, and blue z bonds and outward dangling spins, annotating the O(J_K^2) bond exchange, O(J_K^3 kappa) chiral corner, and O(J_K^6) six-spin ring." loading="lazy" decoding="async">
  <figcaption class="tufte-side-figcaption">Weak-coupling perturbative scales on a vison plaquette: $O(J_K^2)$ bond exchange, $O(J_K^3\kappa)$ chiral corner flux, and $O(J_K^6)$ direct $W_{p_0}$ ring exchange.</figcaption>
</figure>

Before turning to strong coupling, consider the cleanest analytically controlled geometry: a six-site $s$-wave superconducting hexagon ($\Delta > 0$, bare real hopping $t > 0$) resting directly above an isolated vison ($W_{p_0} = -1$) in an infinite Kitaev plane at weak coupling, $J_K \ll \Delta_{2v}$.

<details class="tufte-sidenote" id="sn-three-site" markdown="1">
<summary>Sidenote · Why six sites, not three A-sites?</summary>

Keeping only the three $A$-sublattice sites eliminates nearest-neighbor hopping $t$, every Kitaev bond, and every connected $A\text{--}B\text{--}A$ corner, collapsing the superconductor into three disconnected islands. Six sites is the minimal ring retaining genuine supercurrent, all six Kitaev bonds, all six corners, and the full plaquette operator $W_{p_0}$.

</details>

A crucial analytical feature makes weak-coupling perturbation theory well defined even when the Kitaev matter fermions are gapless at $\kappa = 0$: every Kondo vertex $H_{K,m} = J_K \boldsymbol{\sigma}_m \cdot \mathbf{s}_m$ flips two adjacent Kitaev plaquettes. Every virtual intermediate state therefore carries at least two visons with excitation energy $\ge \Delta_{2v} > 0$, keeping the resolvent $G_Q = Q(E_0 - H_0)^{-1}Q$ strictly nonsingular.

### Exact Order-by-Order Schrieffer–Wolff Hierarchy

Integrating out the gapped vison bath via Schrieffer–Wolff perturbation theory (Bravyi–DiVincenzo–Loss 2011) maps local spin operators $\boldsymbol{\sigma}_m$ onto gauge-invariant Kitaev spin correlators that act as effective couplings on the superconductor:

**First order $O(J_K)$ — Strictly zero.** Because every $\sigma_m^\alpha$ changes two plaquette eigenvalues, $P H_K P = 0$ identically.

**Second order $O(J_K^2)$ — Vison-modulated Kitaev exchange.** Static flux conservation forces the dynamical spin correlator $\langle T_\tau \sigma_i^\alpha(\tau)\sigma_j^\beta(0)\rangle_{\mathrm{KSL}}$ to vanish beyond nearest neighbors and vanish unless $\alpha = \beta$ matches the bond type (Baskaran–Mandal–Shankar 2007). Virtual two-vison pairs therefore imprint a bond-directional Kitaev interaction directly onto the conduction electron spins:

$$\begin{aligned}
H_{\mathrm{eff}}^{(2)}
&= -\sum_{\langle mn\rangle_\alpha \subset p_0}
   J_{\mathrm{eff},\alpha}(W_{p_0})\, s_m^\alpha s_n^\alpha \\
&\quad + \delta\mu^{(2)}(W_{p_0})\sum_{m \in p_0} \mathbf{s}_m^2.
\end{aligned}$$

Because the vison shifts the local Majorana spectrum around $p_0$, $J_{\mathrm{eff},\alpha}(-1) \neq J_{\mathrm{eff},\alpha}(+1)$: the superconductor already feels the vison at $O(J_K^2)$ through purely real, time-reversal-even two-body couplings.

**Third order $O(J_K^3 \kappa)$ — Exact three-spin corner identity and Haldane flux.** Returning to the ground flux sector with three distinct spins requires a connected corner $(i \stackrel{\alpha}{-} j \stackrel{\beta}{-} k)$ with complementary middle component $\gamma$. On the physical subspace $D_j = +1$, this corner operator obeys an exact flux-conserving Majorana identity whose sign is set by the Levi-Civita orientation $\epsilon_{\alpha\beta\gamma}$:

$$\begin{aligned}
\sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta
&= +\mathrm{i}\,\epsilon_{\alpha\beta\gamma}\,
\hat{u}_{ij}^\alpha \hat{u}_{jk}^\beta\, c_i c_k, \\
\bigl[\sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta,\, W_p\bigr] &= 0.
\end{aligned}$$

At $\kappa = 0$, physical time reversal ($\boldsymbol{\sigma} \mapsto -\boldsymbol{\sigma}$) multiplies every three-spin correlator by $(-1)^3 = -1$ and forces $H_{\mathrm{eff}}^{(3)} \equiv 0$ identically. Turning on $\kappa \neq 0$ activates this correlator linearly in $\kappa$. Along the electron spin line, the Pauli product $\tfrac{1}{8}\tau^\alpha \tau^\gamma \tau^\beta = -\tfrac{\mathrm{i}}{8}\epsilon_{\alpha\beta\gamma}\mathbf{1}_2$ is **purely imaginary** (with opposite signs on cyclic vs. anticyclic corners), generating a spin-independent Haldane next-nearest-neighbor hopping (Haldane 1988) and a small, continuous orbital flux $\Phi_{\mathrm{eff}} \propto J_K^3 \kappa$ that vanishes smoothly as $\kappa \to 0$.

**Sixth order $O(J_K^6)$ — Direct ring coupling to $W_{p_0}$.** Selecting the six outward spin components around the perimeter literally reproduces the exact Kitaev plaquette operator $\sigma_0^x \sigma_1^y \sigma_2^z \sigma_3^x \sigma_4^y \sigma_5^z = W_{p_0}$, inducing a direct six-spin ring exchange:

$$
H_{\mathrm{eff}}^{(6,\mathrm{ring})} = J_6\, W_{p_0}\, s_0^x s_1^y s_2^z s_3^x s_4^y s_5^z,
\qquad
J_6 \sim \frac{J_K^6}{\Delta_{2v}^5},
$$

whose sign reverses directly between $W_{p_0} = +1$ and $-1$. Along the single-particle electron loop around $p_0$, however, the Pauli product is $(\tau^x \tau^y \tau^z)^2 = (\mathrm{i}\mathbf{1}_2)^2 = -\mathbf{1}_2 \in \mathbb{R}$, yielding only a real, $C_6^{\mathrm{so}}$-symmetric hopping shift—never a $\pi$-flux.

<div class="seminar-callout callout-teal" markdown="1">

**Exact Theorem — The $\kappa = 0$ Zero-$\pi$-Flux Obstruction:** In the uncondensed phase continuously connected to $J_K = 0$ with bare real hopping $t > 0$ and gap $\Delta > 0$, weak Kondo coupling at $\kappa = 0$ imprints **strictly zero Peierls $\pi$-flux** onto the superconductor at every finite order in $J_K$.

**Proof structure:** *(1) Gauge invariance preserves $C_6^{\mathrm{so}}$ and $\{C_{2x}, C_{2y}\}$:* Every Kitaev spin correlator depends solely on $\{W_p\}$, rendering the vison gauge string invisible and preserving both the combined six-fold spin–orbit rotation $C_6^{\mathrm{so}} = R_{60^\circ} \otimes U_{2\pi/3}^{\mathrm{spin}}$ and the global joint $\pi$-spin rotations $\{C_{2x}, C_{2y}\}$ (proved in Section 5). *(2) Spin-scalar real uniform hopping:* Because no Pauli matrix $\tau^a$ commutes with both $C_{2x}$ and $C_{2y}$, spin-orbit hopping is forbidden identically; together with Kramers $\mathcal{T}_{\mathrm{phys}}$, $C_6^{\mathrm{so}}$, and the bulk gap $\Delta > 0$, integrating out the vison bath generates a real, spin-scalar, bond-uniform static hopping $t_{m,m+1}^{\mathrm{eff}} = t + \delta t(J_K, W_{p_0}) \in \mathbb{R}$. *(3) Loop positivity and continuity:* At weak coupling ($|\delta t| < t$, so $t + \delta t \neq 0$),

$$
\prod_{m=0}^{5} t_{m,m+1}^{\mathrm{eff}} = \bigl(t + \delta t\bigr)^{6} > 0
\implies
\Phi_{\mathrm{eff}} = 0 \pmod{2\pi}.
$$

Because any $\mathcal{T}_{\mathrm{phys}}$-invariant loop flux is quantized to $\{0, \pi\}$, adiabatic continuity from $J_K = 0$ forbids jumping to $\pi$ without closing a gap.

</div>

This theorem sharply classifies equilibrium vison observables at $\kappa = 0$. Both the equilibrium ring current $\langle \hat{I}_{\mathrm{ring}}\rangle$ and the Cooper-pair winding number $m_{\mathrm{ODLRO}}$ vanish identically. Yet whereas a clean $C_6$-symmetric BCS state satisfies $\hat{I}_{\mathrm{ring}}|\Psi_{\mathrm{BCS}}\rangle \equiv 0$ identically at $J_K = 0$, the induced $O(J_K^2)$ and $O(J_K^6)$ interactions activate a finite, vison-sensitive **current variance** $\langle \hat{I}_{\mathrm{ring}}^2\rangle$ and opposite-bond current correlations even when average circulation vanishes.

### Why Fixed-Gauge Mean Field Appears to Bypass the Obstruction

To see precisely how mean-field hybridization evades this theorem, define the local electron–Majorana hybridization bilinears

$$
\hat{\mathcal{Z}}_{m\sigma}^0 = \mathrm{i} f_{m\sigma} c_m,
\qquad
\hat{\mathcal{V}}_{m\sigma} = \sum_{a,\sigma'} \tau_{\sigma\sigma'}^a \bigl(\mathrm{i} f_{m\sigma'} b_m^a\bigr).
$$

By exact Clifford algebra, the quartic Kondo exchange decomposes without approximation into a quadratic saddle point plus an exact fluctuation error operator with $\delta\hat{\mathcal{Z}}_{m\sigma}^0 = \hat{\mathcal{Z}}_{m\sigma}^0 - \zeta_{m\sigma}$ and $\delta\hat{\mathcal{V}}_{m\sigma} = \hat{\mathcal{V}}_{m\sigma} - v_{m\sigma}$:

$$\begin{aligned}
H_{K,m} &= H_{K,m}^{\mathrm{MF}}[\zeta, v] \\
&\quad + \frac{J_K}{4}\sum_{\sigma}\Bigl(
  \mathrm{i}\,\delta\hat{\mathcal{V}}_{m\sigma}^\dagger\,
  \delta\hat{\mathcal{Z}}_{m\sigma}^0 + \mathrm{H.c.}\Bigr).
\end{aligned}$$

Because both hybridization bilinears anticommute with $D_m$, condensing $\zeta \neq 0$ simultaneously **drops the exact quartic fluctuation operator** and **fixes a $\mathbb{Z}_2$ gauge string prior to Gutzwiller projection**.

Once that quadratic saddle is fixed, integrating out the entire infinite Kitaev plane is **exact** via the Green's function Schur complement:

$$
\Sigma_{\mathrm{KSL}}(\omega; \kappa, W_{p_0})
  = W_{\mathrm{hyb}}\, G_{\mathrm{KSL}}^{(p_0,p_0)}(\omega; \kappa, W_{p_0})\, W_{\mathrm{hyb}}^\dagger.
$$

Writing the conduction electrons in Majorana components $\eta_{j\sigma,1} = f_{j\sigma} + f_{j\sigma}^\dagger$ and $\eta_{j\sigma,2} = -\mathrm{i}(f_{j\sigma} - f_{j\sigma}^\dagger)$ (distinct from the Section 2 spin structure $\eta$), bipartite sublattice symmetry at $\kappa = 0$ maps each integrated Kitaev link $u_{AB}$ onto an equal-weight **Kitaev Majorana bond** (Kitaev 2001),

$$
\mathrm{i}\eta_{A\uparrow,2}\eta_{B\uparrow,1}
  = -\bigl(f_{A\uparrow}^\dagger f_{B\uparrow} + \mathrm{H.c.}\bigr)
    + \bigl(f_{A\uparrow} f_{B\uparrow} + \mathrm{H.c.}\bigr),
$$

combining hopping and $p$-wave triplet pairing with equal amplitude. Because $\Sigma_{\mathrm{KSL}}(0)$ directly inherits the flipped gauge link $u_{ij} = -1$ across the vison branch cut, it transfers an exact $\pi$-flux already at $\kappa = 0$—and once $\kappa \neq 0$ opens the topological bulk gap, adds a singular zero-energy Majorana pole $|v_0|^2 (\omega + \mathrm{i}0^+)^{-1}\mathbf{P}_{\mathrm{MZM}}$ inside the superconducting gap. Deciding which of these fixed-gauge signatures survive gauge restoration is precisely why exact physical projection is indispensable.

## 4. Physical Hilbert-Space Constraints Beyond Mean Field {#physical-projection}

Restoring the physical Kitaev spin subspace applies the Gutzwiller projector

$$
P_G = \prod_{j} \frac{1 + D_j}{2}.
$$

Even without invoking a specific projected solver, three exact physical-space constraints explain why unprojected mean-field pictures cannot be trusted quantitatively across the Kondo crossover:

<details class="tufte-sidenote" id="sn-rescaling" markdown="1">
<summary>Sidenote · Why uniform 1/2 rescaling fails</summary>

On a single isolated rung ($K = t = 0$), exact physics gives singlet energy $-\tfrac{3}{2} J_K$ while constrained Gaussian mean field gives $-\tfrac{3}{4} J_K$—an exact factor of $2$ from $50\%$ local leakage. Once $K$ and $t$ turn on, however, exact-to-Gaussian strong-coupling ratios split across four incompatible observables: $2$ for the leading Kondo energy, $\tfrac{1}{2}$ for $O(t^2/J_K)$ hopping, $\infty$ for $O(K^2/J_K)$ Kitaev exchange, and $\tfrac{1}{8}$ for the proximity-pairing tail—ruling out any uniform critical-coupling rescaling.

</details>

**1. Exact $50\%$ local leakage and Elitzur's rule.** Any unpolarized, gauge-neutral Gaussian state puts exactly half of its local weight on every site into the unphysical $D_j = -1$ mirror. Collecting the $4 \times 4$ onsite Kitaev–electron Majorana hybridization bilinears into $\mathbf{Z}_j$, every component anticommutes with $D_j$ and therefore vanishes identically in every physical state ($\langle \mathbf{Z}_j \rangle_{\mathrm{phys}} \equiv 0$, Elitzur 1975); meanwhile, no uniform rescaling maps mean-field critical couplings onto exact lattice physics.

**2. Essential inter-flux mixing.** At finite $J_K$, the Kondo interaction directly mixes opposite plaquette sectors: for any $W_p = +1$ Kitaev state $|\chi_+\rangle$, perimeter spin component $\alpha$ anticommuting with $W_p$, flipped $W_p = -1$ state $|\chi_-\rangle = \sigma_j^\alpha |\chi_+\rangle$, and polarized electron spin $s_j^\alpha = +\tfrac{1}{2}$,

$$
\bigl\langle \chi_-;\, s_j^\alpha = +\tfrac{1}{2} \bigm|
H_{K,j} \bigm|
\chi_+;\, s_j^\alpha = +\tfrac{1}{2} \bigr\rangle
= +\frac{J_K}{2},
$$

invalidating fixed-flux approximations across the crossover.

**3. Non-Gaussian Kondo–Mott correlations.** On small clusters $(N \le 6)$, projected fermionic Gaussian states suffer a universal wrong-sign (antiferromagnetic) Kitaev bond from Pauli antisymmetry, while local singlet formation suppresses double occupancy and breaks Gaussian Wick factorization of the physical Yang pair density matrix $C_{ij}$ (Yang 1962) by orders of magnitude.

<div class="seminar-related-nav" markdown="1">

**Method scope and technical companion:** Exact subset-sum Gutzwiller projection and full-space exponential Jastrow optimization are **not applicable as a scalable thermodynamic solver**—combinatorial parity sums and Hilbert-space scaling restrict exact evaluation to small clusters ($N \le 6$), where they serve strictly as a diagnostic oracle for testing variational ansätze. The full projection theorems, two-parameter Jastrow sign repair, Wick-breakdown diagnostics, and quantitative finite-cluster tables live in the dedicated companion note: [Exact Gutzwiller Projection, Jastrow Sign Repair, and Wick Breakdown in Small Clusters](./kslsc-projection-jastrow-and-wick-benchmarks.html).

</div>

## 5. Physical Tunneling Spectroscopy and Vortex–Vison Composites {#tunneling-and-defects}

Scanning tunneling spectroscopy (cf. Bauer et al. 2023) probes physical single-electron transitions between opposite fermion-parity ground manifolds in $\mathcal{H}_{\mathrm{phys}}$. Its low-energy signature is set by the physical parity gap $\Delta E_{\mathrm{phys}} = E_0^{\mathrm{odd}} - E_0^{\mathrm{even}}$ and the spin-averaged Lehmann spectral weight

$$\begin{aligned}
Z_{\mathrm{phys}}(j)
&= \frac{1}{2\,d_{\mathrm{GS}}}
  \sum_{m \in \mathrm{GS}} \sum_{\sigma \in \{\uparrow,\downarrow\}}
  \sum_{n \in \mathrm{opp\,GS}}
  \Bigl(\bigl|\langle n | f_{j\sigma}^\dagger | m \rangle\bigr|^2 \\
&\qquad\qquad\qquad\qquad\qquad
  + \bigl|\langle n | f_{j\sigma} | m \rangle\bigr|^2\Bigr).
\end{aligned}$$

<div class="seminar-callout callout-teal" markdown="1">

**Exact Theorem — Kramers-Like Odd Doublets Without Time Reversal:** In the absence of Zeeman or Rashba spin-orbit fields, global joint $\pi$-spin rotations $C_{2x}$ and $C_{2y}$ acting simultaneously on all Kitaev and electron spins commute identically with $H_{\mathrm{phys}}$, even when $\kappa \neq 0$ and a complex superconducting vortex $\Delta_j = |\Delta_j|\mathrm{e}^{\mathrm{i} m_v \theta_j}$ both break time reversal:

$$
\begin{aligned}
\bigl[C_{2\alpha}, H_{\mathrm{phys}}\bigr] &= 0 \qquad (\alpha \in \{x, y\}), \\
C_{2x} C_{2y} &= (-1)^{N + N_e}\, C_{2y} C_{2x}.
\end{aligned}
$$

**Why it holds:**

- Under $C_{2x}$, $(\sigma^x, \sigma^y, \sigma^z) \mapsto (+\sigma^x, -\sigma^y, -\sigma^z)$ on both layers, so every Kitaev bond and Kondo dot product acquires $(\pm 1)^2 = +1$.
- Every chiral corner multiplies one $+1$ by two $-1$ factors ($+1$), and $s$-wave singlet pairing $f_{j\uparrow}^\dagger f_{j\downarrow}^\dagger$ is a spin scalar regardless of complex vortex phase $\theta_j$.
- Each localized spin contributes a factor $-1$ to $C_{2x} C_{2y} = -C_{2y} C_{2x}$ while each electron site contributes $(-1)^{n_j}$; on any even-site lattice, every odd-electron eigenspace therefore has even degeneracy ($d_{\mathrm{odd}} \in 2\mathbb{Z}_{>0}$, forming an exact doublet or higher even multiplet).

</div>

<figure class="tufte-fullwidth-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-fig4-lehmann-doublets.svg" alt="Level transition diagram showing an even ground state with commuting C_2x and C_2y connected via physical electron tunneling to an exact odd-parity doublet protected by anticommuting C_2x and C_2y even at nonzero kappa, contrasting single-state ansatz failure against symmetry-closed block excitation success." loading="lazy" decoding="async">
  <figcaption class="tufte-fullwidth-figcaption">Exact symmetry protection of odd-parity tunneling multiplets: because $C_{2x}$ and $C_{2y}$ anticommute for odd electron number on any even-site bilayer, single-state variational ansätze lock onto one doublet partner and miss roughly half the tunneling weight, whereas symmetry-closed excitation bases recover the full multiplet.</figcaption>
</figure>

This symmetry immediately dictates how physical tunneling must be calculated. Independent single-state variational ansätze inevitably lock onto one vector inside the odd doublet, missing roughly half the physical tunneling weight $Z_{\mathrm{phys}}$. On small clusters $(N \le 6)$, closing a compact projected excitation-Krylov subspace under $\{I, C_{2x}, C_{2y}, C_{2x}C_{2y}\}$ preserves every exact multiplet degeneracy and recovers both the parity gap and spectral weight accurately inside a tiny fraction of the physical Hilbert space (Appendix B).

### Vortex–Vison Binding vs. Spontaneous Creation

<figure class="tufte-side-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-side3-vortex-vison.svg" alt="Illustration of a co-centered (1,1) vison-vortex composite: a central pink vison plaquette W_p = -1 overlaid with blue superconducting vortex phase-winding arrows and a glowing golden central Majorana zero mode gamma_0 surrounded by intact green far-field plaquettes W_p = +1." loading="lazy" decoding="async">
  <figcaption class="tufte-side-figcaption">The $(1,1)$ composite geometry: certifying a localized zero-bias pole $\gamma_0$ requires an intact topological bulk ($W_p^{\mathrm{far}} \to +1$) well outside the vortex core.</figcaption>
</figure>

<details class="tufte-sidenote" id="sn-cdgm-core" markdown="1">
<summary>Sidenote · Why core-only clusters cannot separate (1,1) from (0,1)</summary>

In a macroscopic clean superconductor, a bare vortex $(0,1)$ hosts gapped Caroli–de Gennes–Matricon core states (Caroli–de Gennes–Matricon 1964) separated by $\delta E_{\mathrm{CdGM}} \sim \Delta_{\mathrm{SC}}^2 / E_F$, whereas a co-centered $(1,1)$ composite can pin a zero-energy Majorana mode. On a single six-site hexagon, every vertex sits inside the core with no distant bulk plaquette, so both defect configurations show small gaps and strong tunneling weight.

</details>

Placing large-system conditional mean-field studies alongside exact six-site full-flux diagonalization separates established energetics from the open macroscopic question:

- **Pre-existing visons bind; spontaneous creation stays costly (conditional mean field):** Across large periodic tori, superconducting vortices attract pre-existing visons, yet creating a new vison spontaneously at a vortex core remains strictly endothermic at both zero and finite temperature.
- **Strong core response (exact six-site full-flux diagonalization):** At weak Kondo coupling, the unbiased ground state maintains intact bulk flux. Threading a superconducting vortex sharply suppresses the parity gap and pulls plaquette flux downward, while finite pinning fields amplify tunneling weight alongside substantial core flux mixing.
- **The open macroscopic test:** Certifying whether a macroscopic $(1,1)$ composite hosts a true zero-bias electronic pole inside an intact topological bulk ($W_p^{\mathrm{far}} \to +1$) while bare vortices $(0,1)$ remain gapped requires scaling symmetry-closed projected spectroscopy to much larger defect lattices.

## 6. Bulk Stability, Predictive Synthesis, and Course Connections {#universal-synthesis}

<figure class="tufte-side-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-side5-stripe-vs-gauge.svg" alt="Two-part contrast diagram showing (a) a genuine period-2 canted stripe with alternating physical spins and staggered pairing signs +Delta and -Delta versus (b) a spurious local SU(2) gauge checkerboard where only auxiliary hybridization signs alternate while physical observables remain uniform." loading="lazy" decoding="async">
  <figcaption class="tufte-side-figcaption">Genuine translation breaking vs. gauge artifacts: algebraic filtering separates true period-2 spin/pair modulation from local $\mathrm{SU}(2)$ re-labelings of a uniform 2-site cell.</figcaption>
</figure>

Why do uniform baseline bilayers resist finite-momentum Fulde–Ferrell–Larkin–Ovchinnikov pairing, and where could spatial modulation realistically arise?

In the weak-Kondo regime, the Kitaev layer is gapped to spin excitations ($\Delta_{2v}$) and imparts no Zeeman splitting to the superconducting Fermi surface. In the strong-Kondo insulator near half filling, local singlets quench double occupancy and open a large gap, leaving no Fermi surface to nest. Consequently, momentum-resolved static random-phase approximation (RPA) and multi-cell mean-field checks confirm that baseline Kondo sweeps and $\kappa = 0$ equilibrium phases stay **spatially uniform** with zero primary linear finite-momentum pairing instability.

Heavy hole doping of an intrinsic attractive-Hubbard layer changes that picture by melting the $s$-wave gap into a **heavy-Fermi-liquid metal**. In unprojected mean-field theory, the resulting Fermi surface nests at the zone-boundary stripe wavevectors $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$, driving a candidate period-2 canted Kondo spin-density wave that induces a secondary $\pi$-staggered pair modulation.

<details class="tufte-sidenote" id="sn-course-rpa" markdown="1">
<summary>Course link · Static RPA &amp; multi-cell gauge artifacts</summary>

The momentum-resolved static $\mathrm{RPA}(\mathbf{q})$ framework and multi-cell gauge-copy diagnostics are introduced for the single Kitaev layer in [Majorana Mean-Field Theory (Part 6)](./kmf-foundations-part6-symmetry-rpa-and-multicell.html), built on the self-consistent solvers certified in [Majorana Mean-Field Theory (Part 4)](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html).

</details>

Distinguishing genuine translation breaking at $M_1$ from spurious multi-cell checkerboards at $M_3 = (\pi, \pi)$ requires exact algebraic filtering against local $\mathrm{SU}(2)$ gauge re-labelings (Appendix C), which alternate the sign of the onsite auxiliary hybridization matrix $\pm \mathbf{Z}_0$ from cell to cell without altering any physical bond or flux. Because finite-cluster $D_j = +1$ projection strongly penalizes modulated unprojected parents, whether this doped stripe survives exact projection in the thermodynamic limit remains open.

### Universal Predictive Ledger

| Physical Question | Universal Prediction | Epistemic Status |
| --- | --- | --- |
| **Weak-$J_K$ vison imprint at $\kappa = 0$?** | Strictly zero Peierls $\pi$-flux to all finite orders $(C_6^{\mathrm{so}}, \{C_{2x}, C_{2y}\}, \mathcal{T}_{\mathrm{phys}})$; superconductor detects visons via $O(J_K^2)$ Kitaev exchange, $O(J_K^3\kappa)$ chiral flux, $O(J_K^6)$ direct $W_{p_0}$ ring coupling, and current variance $\langle\hat{I}_{\mathrm{ring}}^2\rangle$. | Proved exact theorem & analytical perturbation theory |
| **Can mean-field $J_c$ be rescaled by $1/2$?** | No. Isolated-rung factor of $2$ breaks on the lattice into incompatible observable ratios $(2, \tfrac{1}{2}, \infty, \tfrac{1}{8})$. | Proved exact asymptotics |
| **FM vs. AFM Kitaev bilayer?** | Physically inequivalent once $J_K, t \neq 0$; Kitaev's $U_{\mathrm{K4}}$ symmetry breaks and the $O(J_K^2)$ compass interaction flips sign. | Proved exact symmetry theorem |
| **Universal infrared topology & EFT reach?** | Spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT on $M \setminus L$ (never Abelian CS–Higgs); strongly predictive for side-by-side 1D junctions; kinematic constraint in 2D bilayers where bulk $J_K$ attacks both $W_p$ and $\Delta_{\mathrm{SC}}$. | Exact EFT / TQFT framework |
| **What do physical $D_j = +1$ constraints force?** | $50\%$ local Gaussian leakage, $\langle \mathbf{Z}_j \rangle_{\mathrm{phys}} \equiv 0$, single-site $+J_K/2$ inter-flux mixing, wrong-sign (AFM) Gaussian VAP bonds, and Kondo–Mott breakdown of Wick factorization (exact subset-sum projection is a small-cluster diagnostic oracle only). | Exact operator theorems & small-cluster oracle $(N \le 6)$ |
| **Odd-parity tunneling multiplets at $\kappa \neq 0$?** | Protected by anticommuting $C_{2x}, C_{2y}$ without time reversal; single-state ansätze fail $Z_{\mathrm{phys}}$, while symmetry-closed excitation bases resolve exact multiplets. | Proved exact symmetry theorem & small-cluster variational verification $(N \le 6)$ |
| **Bulk stability & doped stripe?** | Baseline sweeps and $\kappa = 0$ equilibrium stay uniform with zero primary linear FFLO; heavy hole doping yields a candidate canted Kondo–SDW + $\pi$-staggered PDW stripe (filtered against local gauge copies). | Conditional unprojected mean field (post-projection open) |
| **Vortex–vison composites?** | Vortices attract pre-existing visons while spontaneous creation stays endothermic in large-torus MF; exact $N = 6$ ED confirms core gap collapse and flux pulling; macroscopic $(1,1)$ vs. $(0,1)$ separation remains open. | Conditional MF + exact $N=6$ ED + open $L \ge 20$ conjecture |

<div class="seminar-callout callout-ochre" markdown="1">

**Two decisive open frontiers:** **(1)** Scaling symmetry-closed projected spectroscopy onto large defect tori ($L \ge 20$) to test whether a physical $(1,1)$ composite hosts a zero-bias electronic pole inside an intact topological bulk while bare vortices stay gapped; and **(2)** testing whether the doped unprojected stripe survives exact $D_j = +1$ projection in multi-leg tensor-network or projected Monte Carlo simulations.

</div>

<div class="seminar-related-nav" markdown="1">

**How this synthesis connects to the Notes curriculum:**

- **Spin liquid–superconductor modules (`KSL-SC-201` & `KSL-SC-202`):** Synthesized directly into [Bilayer Bulk Phases & Projection](../../seminars/qsl-superconductor/qsl-sc-bilayer-bulk-phases.html) and [Bilayers with Vortices & Four Energies](../../seminars/qsl-superconductor/qsl-sc-bilayer-with-vortices.html).

- **Local $\mathfrak{so}(4)$ rooms & lift geometry (Sections 1 & 4):** Built directly on [Majorana Mean-Field Theory (Part 1): Spin-1/2 Fractionalization & SO(4) Algebra](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) and [Part 3: KKT Geometry, Exact Kitaev Solvability & Lift Selection](../../seminars/non-integrable-kitaev-layer/scmft-part3-kkt-constraints-and-models.html).
- **Gaussian saddle points & chiral mass gaps (Sections 2 & 3):** Connects to [Part 2: Gaussian Kinematics & 1PI vs. 2PI Structure](../../seminars/non-integrable-kitaev-layer/scmft-part2-hs-and-grassmannian.html) and [Part 7: Exact Weak-Field Brillouin Integrals & Cubic Gap Paradox](./kmf-foundations-part7-weak-field-gap-and-limits.html).
- **Physical projection & small-cluster diagnostics (Section 4):** Pairs [Part 5: Physical Projection, Leakage Ceilings & Zero-Weight Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) with the bilayer technical companion [Exact Gutzwiller Projection, Jastrow Sign Repair & Wick Breakdown](./kslsc-projection-jastrow-and-wick-benchmarks.html).
- **Klein duality, static $\mathrm{RPA}(\mathbf{q})$ & solver convergence (Sections 1 & 6):** Extends [Part 6: Klein Duality, Static RPA & Multi-Cell Phase Competition](./kmf-foundations-part6-symmetry-rpa-and-multicell.html), [Part 4: Self-Consistent Solvers & Convergence Certificates](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html), and [Pure-Kitaev Fixed-Point Dynamics, Fractal Basins & Weak-Field Bifurcation](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html) into the bilayer regime.

</div>

## Appendices: Technical Conventions and Quantitative Benchmarks {#appendices}

The collapsible appendices below collect compact normalization bridges, finite-cluster numerical benchmarks, and detailed mean-field diagnostics.

<details class="note-appendix" markdown="1">
<summary>Appendix A · Compact Normalization Table, Pairing Ensembles, and Weak-Coupling Correlators</summary>

With $S_j^\alpha = \sigma_j^\alpha / 2$ and $s_j^\alpha = \tfrac{1}{2} f_j^\dagger \tau^\alpha f_j$, all Hamiltonian conventions convert via three exact identities (using $K = -K_{\mathrm{Pauli}} = K_0 = 1$, $t = 1$, $\mathrm{m}K_0 = 10^{-3} K_0$ in Appendices B–C):

| Coupling | Pauli Convention | Spin-$\tfrac{1}{2}$ Bridge | Chirality / Energy Note |
| --- | --- | --- | --- |
| **Kitaev exchange** | $+K_{\mathrm{Pauli}} \sigma_i^\alpha \sigma_j^\alpha$ ($K = -K_{\mathrm{Pauli}}$) | $K_{\mathrm{spin}} = 4 K_{\mathrm{Pauli}}$ | Ferromagnetic baseline $K_{\mathrm{Pauli}} = -1 \leftrightarrow K = 1 \leftrightarrow K_{\mathrm{spin}} = -4$. |
| **Chiral three-spin** | $-\kappa_{\mathrm{Pauli}} \sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta$ | $\kappa_{\mathrm{spin}} = 8 \kappa_{\mathrm{Pauli}}$ | Gap $\Delta_{\mathrm{sp}}(\mathbf{K}) = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$; $c_- = -\tfrac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$. |
| **Kondo exchange** | $+J_K \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$ | $+2 J_K \mathbf{S}_j \cdot \mathbf{s}_j$ | Identical $J_K > 0$ in both conventions. |

**Pairing ensembles:** Separating dimensionless Majorana covariance $\Omega$, anomalous correlator $F_j = \langle f_{j\downarrow} f_{j\uparrow}\rangle$ ($|F_j| \le \tfrac{1}{2}$), and pairing potential $\Delta_j$ in $H_\Delta = -\sum_j (\Delta_j f_{j\uparrow}^\dagger f_{j\downarrow}^\dagger + \mathrm{H.c.})$ distinguishes **Type A** (fixed proximity $\Delta_0$, source work $\partial e^{(A)}/\partial \Delta_0 = -2\operatorname{Re} F_j$) from **Type B** (intrinsic attractive Hubbard $-U_{\mathrm{SC}} \sum_j n_{j\uparrow} n_{j\downarrow}$, exact staggered $\mathrm{SU}(2)_\eta$ degeneracy at $\tilde{\mu} = \mu_B + \tfrac{1}{2} U_{\mathrm{SC}} = 0$, neutral honeycomb Dirac threshold $U_c^{\mathrm{Dirac}} = 2t / \langle |f(\mathbf{k})|^{-1}\rangle_{\mathrm{BZ}} \approx 2.231\,t$).

**Weak-coupling KSL correlators:** Defining the static spin-$\tfrac{1}{2}$ susceptibility $\chi_{\mathrm{KSL}}(0) = \int \mathrm{d}\tau\,\langle T_\tau S_i^\alpha(\tau) S_j^\alpha(0)\rangle_{\mathrm{KSL}}$, integrating out the KSL at $O(J_K^2)$ generates $+3 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) n_{j\uparrow} n_{j\downarrow} - 4 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{NN}}(0) \sum_{\langle ij\rangle_\alpha} s_i^\alpha s_j^\alpha$. On a vison hexagon, $\langle \sigma_i^\alpha \sigma_j^\alpha \rangle$ shifts from $+0.52487$ to $+0.48387$ ($\kappa = 0$), and $\langle \sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta \rangle$ shifts from $+0.11186$ to $+0.04121$ ($\kappa_{\mathrm{Pauli}} = +0.10$). Exact $2^{12} = 4{,}096$-state Fock diagonalization verifies the $\kappa = 0$ zero-$\pi$-flux theorem to $< 10^{-12}$.

</details>

<details class="note-appendix" markdown="1">
<summary>Appendix B · Symmetry-Closed Block Krylov Spectroscopy and Vortex–Vison Numerics</summary>

**Physical Lehmann spectroscopy benchmarks ($17$ parameter points across $N = 2, 4$ and $N = 6$ uniform anchor):**

- **Single-state VAP + Jastrow failure:** Incurs $Z_{\mathrm{phys}}$ errors of $44.1\%\text{–}79.1\%$ across $15/17$ tested parameter points, plus $2.45\%$ and $74.6\%$ parity-gap errors at $N = 2$, $J_K = 0.5, 1.0$.
- **Symmetry-closed Block Excitation-Krylov:** Closing seed orthonormalization and every accepted Krylov step under $\{I, C_{2x}, C_{2y}, C_{2x}C_{2y}\}$ captures exact `(even, odd)` multiplet degeneracies `(2,4)`, `(2,2)`, and `(1,2)` with symmetry closure $\le 8.3 \times 10^{-14}$, odd-doublet splitting $\le 7.2 \times 10^{-14}\,K_0$, retained spectral weight $1.000000$, and anticommutation sum rule $\le 1.6 \times 10^{-15}$.
- **Worst-case and $N = 6$ compression accuracy:** Worst-case errors across all $17$ tested parameter points are $0.0336\%$ on $\Delta E_{\mathrm{phys}}$ and $0.0231\%$ on $Z_{\mathrm{phys}}$. On the $N = 6$ open hexagon ($\dim = 131{,}072$ per parity sector, $J_K = 3.0$), just $108$ / $132$ basis states ($0.082\%$ / $0.101\%$ of $\mathcal{H}_{\mathrm{phys}}$) achieve $0.00024\%$ gap error and $0.00234\%$ $Z_{\mathrm{phys}}$ error.

**Vortex–vison defect benchmarks (large-torus conditional MF vs. exact $N = 6$ full-flux ED):**

- **Large-torus conditional MF ($L = 20\text{–}33$):** Extrapolated vison–vortex binding energies lie in $-0.033$ to $-0.085\,K_0$, while spontaneous vison creation at a vortex stays strictly endothermic across $T = 0$ and all $88$ converged finite-$T$ solutions ($\Delta F_{\mathrm{create}\mid\mathrm{vortex}} \ge +0.4058\,K_0 > 0$). Fixed-gauge Schur-complement embedding of an infinite KSL plane into a superconducting hexagon produces a $14.2\times$ zero-bias LDOS resonance at $\kappa \neq 0$.
- **Exact $N = 6$ full-flux sparse ED:** At $J_K = 0.8$ ($h_W = 0$), the bulk even ground state holds $\langle W_p \rangle = +0.9016$ with $\Delta E_{\mathrm{phys}} = +0.3853\,K_0$; adding one electron shifts $\Delta\langle W_p\rangle = -0.662$, while threading an $m_v = +1$ vortex collapses $\Delta E_{\mathrm{phys}}$ by $5.7\times$ (to $+0.0677\,K_0$) and pulls $\Delta\langle W_p\rangle = -0.468$. At $J_K = 1.0$ under pinning fields $h_W = \pm 0.3$ ($H(h_W) = H(0) - h_W W_p$), pinned four-defect energy differences are $-0.15571\,K_0$ (even) and $-0.01002\,K_0$ (odd) with $124\times\text{–}493\times$ $Z_{\mathrm{phys}}$ enhancement over pinned $(0,0)$, substantial flux mixing ($\langle W_p\rangle_{(1,1)} = -0.2395$), and post-subtraction net differences $-0.14507\,K_0$ (even) vs. $+0.01821\,K_0$ (odd).

</details>

<details class="note-appendix" markdown="1">
<summary>Appendix C · Unprojected Mean-Field Thresholds, RPA(q), and Doped M₁-Stripe Details</summary>

**Five-axis baseline threshold ordering** ($K_0 = t = 1$, $\mu = -0.60$, $\kappa_{\mathrm{Pauli}} = -0.15$, $\Delta_0 = 0.60$, constrained unprojected Hubbard–Stratonovich mean field comparing the isotropic rank-4 Kondo-singlet saddle against the rank-2 axial-hybridized metallic saddle):

$$
J_K^{\mathrm{1st,B+Hartree}}(2.7685)
< J_K^{\mathrm{1st,B}}(2.7882)
< J_K^{\mathrm{1st,B,axial}}(2.8627)
< J_K^{\mathrm{1st,A}}(2.9682)
< J_K^{\mathrm{1st,A,axial}}(3.0413)
< J_c^{\mathrm{bulk}}(3.5248).
$$

Open-boundary ribbons wet strictly earlier along dangling edges: $1.5837\,K_0$ (bearded, $z = 1$) $< 2.6976\,K_0$ (zigzag, $z = 2$) $< 3.5248\,K_0$ (clean bulk).

**56-channel momentum-resolved static $\mathrm{RPA}(\mathbf{q})$** (anchored to independent $\Gamma$/$M_3$ finite-difference, $C_3$, inversion, and Hessian–Jacobian oracles to $\le 2.7 \times 10^{-9}$):

- **Uniform baseline & $\kappa = 0$ equilibrium:** Neither the decoupled phase ($u = 1$) nor the uniform strong-Kondo isotropic singlet insulator ($u = 0$) softens at $\mathbf{q} \neq 0$. At $\kappa = 0$, only the *metastable superheated* decoupled spinodal shows a tiny $-3.33\,\mathrm{m}K_0$ ($-0.10\%$) Dirac-cone nesting preemption at $\mathbf{q}^* \approx (\pi/4, 0)$ ($3.331$ vs. $3.335\,K_0$). Across sampled Type-B equilibrium roots, the clamped pairing Stoner criterion stays strictly positive ($\ge +0.242$ decoupled, $\ge +0.5656$ condensed), with zero primary linear pairing-only finite-$\mathbf{q}$ instability.
- **Doped Type-B axial heavy-Fermi-liquid metal ($\mu \in [-1.60, -1.43]$, $J_K = 3.2$):** Releasing all 16 components of $\mathbf{Z}_j$ and complex $\Delta_j$ exposes a mesh-converged ($L_k = 12, 18, 24$) instability at $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$. Full complex KKT solutions on 4- and 8-site supercells converge to KKT stationarity residual $\le 4.4 \times 10^{-16}$ at $-1.942\,\mathrm{m}K_0/\text{site}$ ($L_k = 12$) and $-1.988\,\mathrm{m}K_0/\text{site}$ ($L_k = 18$) below the uniform axial saddle, exhibiting period-2 alternating in-plane moments ($\langle S_j^y \rangle = \mp 0.0379$, $\langle s_j^y \rangle = \mp 0.0233$) with uniform out-of-plane canting and an induced staggered PDW (`(+1, -1, -1, +1)` signs, $|\Delta_j| = 0.02232\,K_0$, zero uniform average; purely real after one global $U(1)$ rotation to $\le 8.9 \times 10^{-16}\,K_0/\text{site}$). On-mesh spectral minima ($0.03504\,K_0$ at $L_k = 12$, $0.03770\,K_0$ at $L_k = 18$) overestimate continuous-BZ off-mesh minima of the same fixed stationary Hamiltonians ($0.00736\,K_0$ and $0.00665\,K_0$).
- **Exact local quaternion gauge filter:** Apparent $M_3 = (\pi, \pi)$ checkerboard solutions ($\mathbf{Z}_2 = -\mathbf{Z}_0$, flipping the onsite $4 \times 4$ hybridization matrix across adjacent 2-site cells) and local quaternion copies in decoupled or single-axis dimer states are pure local $\mathrm{SU}(2)_{\mathrm{gauge}}$ re-labelings of 2-site primitive states. Testing site-local quaternion recovery across ranks $1\text{–}4$ against combined $4 \times 4$ nearest-neighbor Kitaev+chiral bond and NNN wedge Hamiltonian matrices eliminates all gauge-artifact false positives cleanly.

</details>

## References

- Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704.
- Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309.
- Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982.
- Fradkin, E. and Shenker, S. H. (1979), *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D **19**, 3682–3697.
- Jackiw, R. and Rossi, P. (1981), *Zero modes of the vortex-fermion system*, Nucl. Phys. B **190**, 681–691.
- Haldane, F. D. M. (1988), *Model for a quantum Hall effect without Landau levels: Condensed-matter realization of the "parity anomaly"*, Phys. Rev. Lett. **61**, 2015–2018.
- Coleman, P., Miranda, E., and Tsvelik, A. M. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982.
- Read, N. and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297.
- Kitaev, A. (2001), *Unpaired Majorana fermions in quantum wires*, Phys.-Usp. **44**, 131–136.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact results for spin dynamics and fractionalization in the Kitaev model*, Phys. Rev. Lett. **98**, 247201.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Burnell, F. J. (2018), *Anyon condensation and its applications*, Annu. Rev. Condens. Matter Phys. **9**, 307–327.
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110.
- Pereira, R. G. and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202.
- Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Scanning tunneling spectroscopy of Majorana zero modes in a Kitaev spin liquid*, Phys. Rev. B **107**, 054432.
- Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224.

---

**Companion foundational reading:** [Exact Gutzwiller Projection, Jastrow Sign Repair, and Wick Breakdown (Technical Companion)](./kslsc-projection-jastrow-and-wick-benchmarks.html) · [Majorana Mean-Field Theory (Part 1)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · [Part 6: Klein Duality & Static RPA](./kmf-foundations-part6-symmetry-rpa-and-multicell.html) · [Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
