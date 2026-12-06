---
id: "kslsc-phenomenology-eft-and-projection-foundation"
title: "Kitaev–Superconductor Bilayers: Phenomenology, Spin-Bundle EFT, and the Physical Projection Foundation"
subtitle: "A self-contained synthesis of local kinematics, universal infrared gauge theory, weak-coupling symmetry obstructions, exact Gutzwiller projection, and protected tunneling doublets"
date: "2026-12"
revised_at: "2026-12"
order: 95
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
prerequisites: "Second quantization, BCS superconductivity, the Kitaev honeycomb spin liquid, and the four-Majorana SO(4) parton representation."
conventions: "Natural units hbar = k_B = 1. Main text uses a single Pauli Kitaev convention with ferromagnetic exchange K > 0, chiral three-spin coupling kappa, and antiferromagnetic Kondo exchange J_K > 0. Multi-convention normalization bridges (spin-1/2 vs. Pauli vs. chiral-corner sign) and numerical benchmark tables are collected in the collapsed Appendices."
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
    alt: "Two-panel schematic showing (a) the vertical local Hilbert space of one bilayer site—a fully physical four-state superconducting electron room above a four-Majorana Kitaev room split into physical D_j = +1 spin states and unphysical D_j = -1 mirror states—and (b) the three universal regimes across Kondo coupling J_K and chemical potential mu."
    caption: "Local kinematics and universal regimes of the Kitaev–superconductor bilayer: (a) each site stacks a fully physical four-state electron Fock space above a gauge-redundant four-Majorana spinon space linked by antiferromagnetic Kondo exchange; (b) competing energy scales organize the phase diagram into three regimes across Kondo coupling and doping."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "A self-contained expository synthesis of two-dimensional Kitaev–superconductor bilayers: building physical intuition from two four-state rooms and three universal regimes, formulating the spin-bundle-twisted Z2 gauge EFT on vison-excised spacetime M \\ L, proving weak-coupling symmetry obstructions, auditing exact Gutzwiller projection and Jastrow sign repair, and deriving protected odd-parity tunneling doublets."
---

When a chiral Kitaev quantum spin liquid is stacked directly against a conventional $s$-wave superconductor, two radically different kinds of quantum order meet on the same lattice. One layer fractionalizes localized spins into Majorana fermions and non-Abelian $\mathbb{Z}_2$ fluxes; the other binds itinerant electrons into Cooper pairs with a clean superconducting gap.

Understanding what actually happens at their interface requires separating universal principles from approximation artifacts. This note builds a self-contained physical picture—from local operator kinematics and infrared topological field theory to exact Gutzwiller projection and physical tunneling spectroscopy—while relegating convention bridges and quantitative benchmark tables to collapsed appendices at the end.

## 1. Local Kinematics and Three Universal Regimes {#local-kinematics}

Consider an $AA$-stacked honeycomb bilayer in which every site $j$ pairs a localized spin-$\tfrac{1}{2}$ moment from the Kitaev layer with a spinful conduction electron $f_{j\sigma}$ from the superconducting layer. A useful mental image is **two four-state rooms stacked vertically on top of one another**:

- **The top room (superconductor):** A single spinful electron site spans a four-dimensional Fock space $\mathcal{F}_j^{\mathrm{SC}} \cong \mathbb{C}^4$. Odd occupancy carries the electron spin $\mathbf{s}_j$; even occupancy carries charge and Cooper-pair fluctuations. Every state in this room is physical.
- **The bottom room (Kitaev spin liquid):** A physical spin-$\tfrac{1}{2}$ spans only two states. Representing it with four Majorana operators $(c_j, b_j^x, b_j^y, b_j^z)$ doubles the local space to four states, split by the local parity operator $D_j = b_j^x b_j^y b_j^z c_j$. The even sector ($D_j = +1$) is the physical spin doublet; the odd sector ($D_j = -1$) is an unphysical gauge mirror.

Packing the electron operators into four real Majoranas via the Coleman–Miranda–Tsvelik representation (Coleman–Miranda–Tsvelik 1994) reveals an exact algebraic unity. Both rooms are governed by the exact same six $\mathfrak{so}(4)$ generators, split into left and right $\mathrm{SU}(2)$ ideals. The left ideal generates physical spin in both layers, whereas the right ideal generates physical charge and pairing in the superconductor but an unphysical $\mathrm{SU}(2)_R$ parton gauge algebra in the spin liquid.

### Microscopic Model and Exact Structural Contrasts

Working in natural units ($\hbar = k_B = 1$) with a ferromagnetic Kitaev exchange $K > 0$, a time-reversal-breaking chiral three-spin coupling $\kappa$, and an antiferromagnetic interlayer Kondo coupling $J_K > 0$, the exact physical Hamiltonian reads

$$
H_{\mathrm{phys}} = H_{\mathrm{KSL}} + H_{\mathrm{SC}} + H_K,
$$

with the spin-liquid and Kondo contributions written in Pauli normalization as

$$
\begin{aligned}
H_{\mathrm{KSL}} &= -K \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha \sigma_j^\alpha
  - \kappa \sum_{\langle ijk\rangle_{\mathrm{cyc}}} \sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta, \\
H_K &= +J_K \sum_{j} \boldsymbol{\sigma}_j \cdot \mathbf{s}_j
  = +2 J_K \sum_{j} \mathbf{S}_j \cdot \mathbf{s}_j.
\end{aligned}
$$

Two exact microscopic distinctions shape the entire phenomenology before any approximation is introduced.

First, **proximity-induced and intrinsic superconductors behave differently**. Fixing an external pairing potential $\Delta_0$ explicitly breaks electromagnetic $U(1)$ charge conservation down to fermion parity $\mathbb{Z}_2^F$. By contrast, an intrinsic attractive-Hubbard layer preserves $U(1)$ microscopically, carries an exact degeneracy between pairing and charge order at half filling, and requires a finite attraction threshold to open a gap at the neutral honeycomb Dirac points (details in Appendix A).

Second, **ferromagnetic and antiferromagnetic Kitaev bilayers are physically inequivalent**. For an isolated Kitaev plane ($J_K = 0$), a four-site Klein-four $\pi$-spin rotation flips the sign of $K$ at fixed $\kappa$. Once electron hopping and Kondo coupling turn on, that mapping breaks: rotating only local spins destroys isotropy in $H_K$, while rotating both layers turns uniform hopping into bond-dependent spin-orbit hopping. At second order in $J_K$, integrating out the spin liquid induces a nearest-neighbor compass interaction between conduction spins whose sign reverses between ferromagnetic and antiferromagnetic hosts.

### Three Universal Regimes

Competing energy scales—the two-vison gap $\Delta_{2v}$, the superconducting gap $\Delta_{\mathrm{SC}}$, the Kondo exchange $J_K$, and electron doping $\mu$—organize the bilayer into three distinct regimes:

1. **Weak Kondo ($J_K \ll \Delta_{2v}, \Delta_{\mathrm{SC}}$) — Deconfined Bilayer:** Every single spin flip $\sigma_j^\alpha$ excites a gapped pair of visons, protecting the topological phase against weak interlayer coupling. Plaquette fluxes remain intact ($\langle W_p\rangle \to +1$), topological entanglement entropy stays at $\ln 2$, and the chiral central charge remains $c_- = \pm \tfrac{1}{2}$.
2. **Strong Kondo near half filling — Flux-Melted Kondo-Singlet Insulator:** Local antiferromagnetic singlets bind with exact atomic energy $-\tfrac{3}{2} J_K$ per site, lock one electron onto every site, suppress double occupancy and Cooper pairing, melt plaquette fluxes ($\langle W_p\rangle \to 0$), and open a large singlet-breaking gap of order $2 J_K$ in a topologically trivial phase ($c_- = 0$).
3. **Strong Kondo with heavy hole doping — Heavy-Fermi-Liquid Metal:** Removing electrons melts the intrinsic $s$-wave gap and restores a heavy-fermion Fermi surface reminiscent of doped Kitaev–Kondo lattices (Seifert–Meng–Vojta 2018). Unprojected mean-field theory predicts a period-2 magnetic and pair-modulated stripe instability here, though its survival after exact physical projection remains an open question.

## 2. Universal Infrared Theory: Spin-Bundle-Twisted $\mathbb{Z}_2$ Gauge EFT {#spin-bundle-eft}

To predict universal topological behavior—flux statistics, thermal Hall response, Majorana zero modes, and anyon condensation—one must start from the correct infrared effective field theory (EFT).

A recurring pitfall is attempting to model a chiral Kitaev spin liquid coupled to a superconductor with an Abelian Chern–Simons–Higgs theory. **No purely Abelian $K$-matrix action can describe the spin-$\tfrac{1}{2}$ chiral Kitaev phase.** Its non-Abelian Ising anyon $\sigma$ carries irrational quantum dimension $d_\sigma = \sqrt{2}$, obeys the fusion rule $\sigma \times \sigma = 1 + \psi$, and supports half-integer chiral central charge $c_- = \pm \tfrac{1}{2}$.

Even more fundamentally, a single real $(2+1)\mathrm{D}$ two-component Majorana fermion $\chi$ cannot couple minimally to a $U(1)$ gauge field through a vector current, because the bilinear vanishes identically:

$$
\bar{\chi}\gamma^\mu \chi \equiv 0.
$$

Instead, the dynamical $\mathbb{Z}_2$ gauge field $a$ enters solely as a **discrete sign twist of the real Majorana spin bundle**, shifting the background spin structure $\eta \mapsto \eta + a$. Inserting a vison worldline $L$ inside spacetime $M$ via the dual Wilson line $\exp(\mathrm{i}\oint_L b)$ excises $L$ from spacetime and fixes a flat $\mathbb{Z}_2$ connection on $M \setminus L$ with meridional holonomy

$$
\exp\!\left(\mathrm{i}\oint_{\mu_L} a\right) = -1,
$$

reversing the Majorana parallel-transport sign across branch sheets terminating on $L$. The resulting continuum action reads

$$
S_{\mathrm{EFT}} = \int_{M \setminus L} \left[
  \frac{\mathrm{i}}{2}\bar{\chi}\bigl(\gamma^\mu D_\mu^{(\eta+a)} + m_\chi\bigr)\chi
  + \frac{2}{2\pi} a \wedge \mathrm{d}b
  + \frac{c_-^{\mathrm{UV}}}{96\pi}\operatorname{Tr}\!\left(\omega \wedge \mathrm{d}\omega + \frac{2}{3}\omega^3\right)
\right].
$$

<figure class="tufte-fullwidth-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-fig2-spin-bundle-eft.svg" alt="Two-panel EFT diagram showing (a) the excised spacetime M \ L around a vison worldline L with a Majorana sign-reversal branch sheet and meridional holonomy -1, and (b) anyon condensation from Ising x sVec into trivial sVec lines branching into either a trivial c_- = 0 Kondo insulator or a gapped topological c_- = +-1/2 window." loading="lazy" decoding="async">
  <figcaption class="tufte-fullwidth-figcaption">Infrared gauge structure of the chiral bilayer: (a) because a real Majorana carries no vector current, the dynamical $\mathbb{Z}_2$ gauge field twists the spin structure on $M \setminus L$ with meridional holonomy $-1$ around each vison worldline; (b) condensing the composite boson $b = \psi \boxtimes f$ eliminates topological line content but leaves the chiral central charge $c_-$ and vortex–vison locking dependent on microscopic bulk physics.</figcaption>
</figure>

### Separating the Three Ultraviolet Inputs

Using this field theory predictively requires distinguishing three independent lattice inputs:

1. **Continuum Dirac mass $m_\chi$:** Controls only the *change* in topological response across a bulk gap closing.
2. **Gravitational framing $c_-^{\mathrm{UV}}$:** Fixes the absolute quantized thermal Hall conductance $c_- = \pm \tfrac{1}{2}$ set by the sign of the lattice chiral term $\kappa$, with zero background contribution from the conventional $s$-wave superconductor.
3. **Odd lattice Majorana Chern number ($\nu = \pm 1$):** Binds a single unpaired Majorana zero mode to each vison worldline $L$ (Jackiw–Rossi 1981; Read–Green 2000; Kitaev 2006), creating the non-Abelian $\sigma$ defect. Its radial localization length scales inversely with the chiral gap,

$$
\xi_{\mathrm{MZM}} = \frac{v_F}{m} = \frac{K}{6|\kappa|}.
$$

### Anyon Condensation and Two Essential Hypotheses

Strong interlayer hybridization can condense the composite boson $b = \psi \boxtimes f$ formed from an emergent Kitaev fermion $\psi$ and a physical Bogoliubov quasiparticle $f$ (Fradkin–Shenker 1979; Burnell 2018; Aasen et al. 2020; Pereira–Egger 2020; Kishony–Berg 2021). Condensation collapses the topological line content from $\mathrm{Ising} \boxtimes \mathbf{sVec}$ to trivial fermionic lines $\mathbf{sVec}$ and confines isolated visons ($\gamma_{\mathrm{TEE}}: \ln 2 \to 0$).

Two physical caveats prevent over-interpreting this condensation picture:

- **Line content alone does not fix $c_-$:** Trivializing anyon lines leaves the invertible fermionic phase $c_- \in \tfrac{1}{2}\mathbb{Z}$ undetermined. Inside a bulk-gapped $\nu = \pm 1$ condensed window, Kitaev's framing anomaly preserves $c_- = \pm \tfrac{1}{2}$; in the uniform strong-Kondo singlet insulator, however, the bulk gap closes and reopens into the trivial phase $c_- = 0$.
- **Vortex–vison locking requires finite superconducting stiffness:** Locking the $\mathbb{Z}_2$ gauge field to the electromagnetic phase (Lin 2024) confines standalone visons $(1,0)$ and standalone superconducting vortices $(0,1)$ while deconfining co-centered $(1,1)$ composites whose double-cover spinor monodromy cancels,

$$
\mathcal{H}_{\mathcal{C}}(n, m) = (-1)^{n + m}\mathbf{1}.
$$

Dynamical flux locking therefore operates only when superconducting phase stiffness survives inside a bulk-gapped topological window.

This framework also clarifies the sharp divide between dipolar spin-$\tfrac{1}{2}$ Kitaev bilayers and fine-tuned quadrupolar $j_{\mathrm{eff}} = \tfrac{3}{2}$ models (de Farias et al. 2020). In a dipolar spin-$\tfrac{1}{2}$ Kitaev layer, every spin component anticommutes with two adjacent gauge links, so Kondo coupling must flip fluxes and faces a finite threshold. In the fine-tuned quadrupolar limit where octupolar moments commute with all gauge links, hybridization activates at arbitrarily weak coupling—a mechanism absent in ordinary spin-$\tfrac{1}{2}$ bilayers.

## 3. How a Superconductor Feels a Vison at Weak Coupling {#weak-coupling-vison}

Before turning to strong coupling, consider the cleanest controlled setting: place a gapped $s$-wave superconductor directly over an infinite Kitaev plane hosting a single isolated vison ($W_{p_0} = -1$) at weak Kondo exchange ($J_K \ll \Delta_{2v}$).

Integrating out the gapped spin liquid via exact Schrieffer–Wolff perturbation theory (Bravyi–DiVincenzo–Loss 2011) maps interlayer spin couplings onto gauge-invariant spin correlators of the Kitaev ground state:

$$
H_{\mathrm{eff}}^{\mathrm{SC}} = H_{\mathrm{SC}}
  + H_{\mathrm{eff}}^{(2)}[J_K^2]
  + H_{\mathrm{eff}}^{(3)}[J_K^3 \kappa]
  + \cdots
  + H_{\mathrm{eff}}^{(6,\mathrm{ring})}[J_K^6 W_{p_0}].
$$

Each leading order has a sharp physical meaning:

- **First order ($O(J_K)$) vanishes identically:** A single Kitaev spin creates a two-vison pair and has zero ground-state expectation value.
- **Second order ($O(J_K^2)$) imprints vison-modulated Kitaev exchange:** Because Kitaev spin correlations are strictly nearest-neighbor and bond-diagonal (Baskaran–Mandal–Shankar 2007), virtual two-vison fluctuations induce a bond-directional Ising interaction between conduction electron spins whose strength shifts locally around the vison plaquette.
- **Third order ($O(J_K^3 \kappa)$) vanishes at $\kappa = 0$ and generates chiral flux at $\kappa \neq 0$:** Three spins around a connected corner return to the same flux sector only when chiral symmetry breaking is present.
- **Sixth order ($O(J_K^6)$) couples directly to $W_{p_0}$:** Selecting the outward spin components around the six perimeter sites reproduces the plaquette operator $W_{p_0}$ itself, generating a six-spin ring exchange that flips sign directly between $W_{p_0} = +1$ and $W_{p_0} = -1$.

### The Exact $\kappa = 0$ Zero-$\pi$-Flux Obstruction

A natural question is whether weak Kondo coupling at $\kappa = 0$ ever imprints a Peierls $\pi$-flux onto the superconducting electrons. **Exact symmetry proves that the induced Peierls flux is strictly zero to every finite order in $J_K$.**

Every gauge-invariant spin-liquid correlator depends only on the flux configuration $\{W_p\}$ and cannot see the gauge string ending at the vison. Around an isolated vison plaquette, combined six-fold spin–orbit rotation $C_6^{\mathrm{so}}$ and physical Kramers time reversal $\mathcal{T}_{\mathrm{phys}}$ force the renormalized nearest-neighbor electron hopping $t_{\mathrm{eff}}$ to stay real and bond-uniform.

Consequently, the hopping product around the six-site hexagon is strictly positive,

$$
\prod_{m=0}^{5} t_{m,m+1}^{\mathrm{eff}} = t_{\mathrm{eff}}^{6} > 0,
$$

locking the effective Peierls flux to $\Phi_{\mathrm{eff}} = 0 \pmod{2\pi}$ identically.

Unprojected mean-field theory bypasses this theorem only by condensing a $\mathbb{Z}_2$-gauge-charged hybridization field before projection—dropping exact quartic gauge fluctuations and explicitly fixing a gauge string. Once that gauge is fixed, the quadratic hybrid model transfers a $\pi$-flux and a strong zero-bias resonance onto the superconductor. Determining which features survive gauge restoration therefore requires working directly in the physical Hilbert space.

## 4. Crossing into the Physical Hilbert Space {#physical-projection}

Restoring the physical spin subspace applies the Gutzwiller projector

$$
P_G = \prod_{j} \frac{1 + D_j}{2}
$$

to enlarged Majorana wavefunctions. Four exact structural results govern this projection before any variational optimization begins:

1. **Exact $50\%$ local Gaussian leakage:** For any unpolarized, gauge-neutral Gaussian parent state, exactly half of the local probability weight on every site lies in the unphysical $D_j = -1$ mirror. Setting the average gauge charge to zero does not remove this leakage, because the gauge Casimir operator equals $\tfrac{3}{4} P_{-,j}$ identically.
2. **No uniform rescaling connects mean field to exact physics:** On a single isolated rung, exact physics yields Kondo binding energy $-\tfrac{3}{2} J_K$, whereas constrained Gaussian mean field yields $-\tfrac{3}{4} J_K$—an exact factor of $2$ directly from $50\%$ leakage. Once hopping and Kitaev exchange turn on, however, exact-to-Gaussian ratios split by observable across incompatible values ($2$, $\tfrac{1}{2}$, $\infty$, and $\tfrac{1}{8}$), disproving any uniform critical-coupling rescaling.
3. **Elitzur's rule and global parity zeros:** Bare hybridization anticommutes with $D_j$ and vanishes identically in every physical state, $\langle \mathbf{Z}_j \rangle_{\mathrm{phys}} \equiv 0$ (Elitzur 1975). Moreover, nonzero local physical weight does not guarantee nonzero global projection weight: parity interference can annihilate an entire enlarged state ($P_G |\Phi\rangle \equiv 0$), as occurs on periodic four-site tori and half of the dangling-bond vacua of a six-site hexagon (Pedrocchi–Chesi–Loss 2011).
4. **Essential inter-flux mixing:** On any finite plaquette at finite $J_K$, the Kondo term mixes exact $W_p = +1$ and $W_p = -1$ sectors with matrix element

$$
\langle W_p = -1 \mid H_K \mid W_p = +1 \rangle = +\frac{J_K}{2}.
$$

Freezing $W_p = +1$ misses substantial energy across the Kondo crossover and artificially locks the plaquette flux.

<figure class="tufte-fullwidth-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-fig3-projection-and-jastrow.svg" alt="Four-stage projection ladder from unprojected Gaussian mean field (50 percent local leakage) through fixed-parent PAV (reversing unprojected orderings) and Gaussian VAP (exposing a universal wrong-sign antiferromagnetic Kitaev bond) to two-parameter physical Jastrow repair restoring ferromagnetic order and capturing Kondo-Mott Wick failure." loading="lazy" decoding="async">
  <figcaption class="tufte-fullwidth-figcaption">Exact $D_j = +1$ projection hierarchy verified against full-flux exact diagonalization on finite clusters: optimizing fermionic Gaussian parents after projection still produces an unphysical antiferromagnetic Kitaev bond across the entire Kondo regime, which a minimal physical Jastrow factor repairs everywhere.</figcaption>
</figure>

### The Wrong-Sign Kitaev Bond and Physical Jastrow Repair

Comparing exact full-flux diagonalization against projected wavefunctions on finite clusters ($N = 2, 4, 6$) reveals a striking universal mechanism (quantitative tables in Appendix B).

Projecting fixed unprojected mean-field saddles directly (projection after variation) restores $D_j = +1$ and reverses unprojected phase orderings—modulated saddles that win unprojected collapse under projection—yet remains far above the exact ground energy.

Re-optimizing the Gaussian parent *after* projection (variation after projection, VAP) lowers the energy substantially, yet uncovers a **universal sign obstruction**: across the entire Kondo-singlet regime, projected fermionic Gaussian states generate a **negative (antiferromagnetic) Kitaev bond** $\langle \sigma_i^\alpha \sigma_j^\alpha \rangle < 0$ even when the microscopic coupling is ferromagnetic. Physically, building strong onsite Kondo singlets out of Gaussian pair fluctuations leaves intersite spin correlations controlled by fermionic Pauli antisymmetry, which enforces the wrong sign.

Acting directly inside the physical Hilbert space with a two-parameter exponential Jastrow factor (Capello et al. 2005),

$$
|\Psi_{\mathrm{VAP+J}}\rangle = \exp\!\bigl(\eta_K B_K + \eta_J B_{\mathrm{Kondo}}\bigr)\, P_G |\Phi_{\mathrm{VAP}}\rangle,
$$

where $B_K = \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha \sigma_j^\alpha$ and $B_{\mathrm{Kondo}} = \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$, introduces zero gauge leakage and remains strictly variational. Across every finite-cluster Kondo benchmark, this minimal physical Jastrow **flips every Kitaev bond back to the ferromagnetic sign** and closes nearly the entire energy gap to exact diagonalization, while capturing weak-coupling perturbation theory cleanly at small $J_K$.

### Kondo–Mott Breakdown of Gaussian Wick Factorization

Exact physical states also expose how severely local Kondo singlets violate Gaussian pairing intuition. Superconducting off-diagonal long-range order is measured by the physical pair reduced density matrix (Yang 1962),

$$
C_{ij} = \bigl\langle f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger f_{j\downarrow} f_{j\uparrow} \bigr\rangle,
$$

which can be compared directly against its Gaussian Wick factorization.

At $J_K = 0$ in a proximity-paired layer, Wick factorization is exact. Once local Kondo singlets pin one electron per site and suppress double occupancy ($\langle n_{j\uparrow} n_{j\downarrow}\rangle \to 0$), the true physical Yang pair eigenvalue collapses toward zero, whereas Gaussian Wick factorization stays pinned near the uncorrelated $\tfrac{1}{4}$ floor—failing by orders of magnitude. Any quantitative theory of pairing suppression across the Kondo crossover must therefore treat electron correlations beyond Gaussian Wick contractions.

## 5. Physical Tunneling Spectroscopy and Vortex–Vison Composites {#tunneling-and-defects}

Scanning tunneling spectroscopy (cf. Bauer et al. 2023) probes physical single-electron transitions between opposite fermion-parity ground manifolds in $\mathcal{H}_{\mathrm{phys}}$. Its low-energy signature is set by the physical parity gap $\Delta E_{\mathrm{phys}} = E_0^{\mathrm{odd}} - E_0^{\mathrm{even}}$ and the spin-averaged Lehmann spectral weight

$$
Z_{\mathrm{phys}}(j) = \frac{1}{2\,d_{\mathrm{GS}}} \sum_{m \in \mathrm{GS}} \sum_{\sigma \in \{\uparrow,\downarrow\}} \sum_{n \in \mathrm{opp\,GS}} \left( \bigl|\langle n | f_{j\sigma}^\dagger | m \rangle\bigr|^2 + \bigl|\langle n | f_{j\sigma} | m \rangle\bigr|^2 \right).
$$

### Exact Odd-Parity Doublets Without Time Reversal

Because the chiral term $\kappa \neq 0$ and a superconducting vortex both break time reversal $\mathcal{T}$, one might expect all odd-parity degeneracies to split. **An exact spin-rotation symmetry proves otherwise.**

Global joint $\pi$-spin rotations $C_{2x}$ and $C_{2y}$—rotating all Kitaev spins and all conduction electron spins simultaneously—commute identically with the full bilayer Hamiltonian, even at $\kappa \neq 0$ and in the presence of an arbitrary complex vortex profile $\Delta_j = |\Delta_j|\mathrm{e}^{\mathrm{i} m_v \theta_j}$:

$$
\begin{aligned}
\bigl[C_{2\alpha}, H_{\mathrm{phys}}\bigr] &= 0 \qquad (\alpha \in \{x, y\}), \\
C_{2x} C_{2y} &= (-1)^{N + N_e}\, C_{2y} C_{2x}.
\end{aligned}
$$

On any even-site lattice, $C_{2x}$ and $C_{2y}$ commute in the even-electron sector yet **anticommute** in the odd-electron sector. Every odd-parity ground state therefore forms an exact Kramers-like doublet ($d_{\mathrm{odd}} \ge 2$) with zero reliance on time-reversal symmetry.

<figure class="tufte-fullwidth-figure labeled-svg">
  <img src="../../assets/img/gallery/feed/kslsc-fig4-lehmann-doublets.svg" alt="Level transition diagram showing an even ground state with commuting C_2x and C_2y connected via physical electron tunneling to an exact odd-parity doublet protected by anticommuting C_2x and C_2y even at nonzero kappa, contrasting single-state ansatz failure against symmetry-closed block excitation success." loading="lazy" decoding="async">
  <figcaption class="tufte-fullwidth-figcaption">Exact symmetry protection of odd-parity tunneling multiplets: because $C_{2x}$ and $C_{2y}$ anticommute for odd electron number on any even-site bilayer, single-state variational ansätze lock onto one doublet partner and miss roughly half the tunneling weight, whereas symmetry-closed excitation bases recover the full multiplet.</figcaption>
</figure>

This theorem carries an immediate practical consequence. Independent single-state variational ansätze inevitably lock onto one vector inside the degenerate odd doublet, missing roughly half (or more) of the physical tunneling weight $Z_{\mathrm{phys}}$. Closing a small projected excitation-Krylov subspace under $\{I, C_{2x}, C_{2y}, C_{2x}C_{2y}\}$ resolves every exact multiplet degeneracy and recovers both the parity gap and tunneling weight accurately inside a tiny fraction of the physical Hilbert space (benchmarks in Appendix C).

### Vortex–Vison Binding vs. Spontaneous Creation

Comparing large-torus conditional mean-field calculations against exact full-flux diagonalization on a six-site hexagon clarifies both what is established and what remains open for vortex–vison composites:

- **Large-system conditional mean field:** Pre-existing visons bind attractively to superconducting vortices, yet spontaneous nucleation of a vison at a vortex stays strictly endothermic at both zero and finite temperature.
- **Exact six-site full-flux diagonalization:** At weak Kondo coupling, the unbiased ground state maintains intact bulk flux. Threading an $m_v = +1$ superconducting vortex sharply suppresses the parity gap and pulls plaquette flux downward, while finite pinning fields yield enhanced tunneling weight accompanied by strong core flux mixing.
- **The open thermodynamic test:** On a single six-site hexagon, every site sits inside the vortex core with no distant bulk plaquette, so both a co-centered $(1,1)$ composite and a bare vortex $(0,1)$ exhibit small gaps and large core weight. Certifying whether a macroscopic $(1,1)$ composite produces a true zero-bias electronic pole inside an intact topological bulk while bare vortices stay gapped by Caroli–de Gennes–Matricon level spacing (Caroli–de Gennes–Matricon 1964) requires scaling symmetry-closed projected spectroscopy to much larger defect lattices.

## 6. Bulk Stability, Predictive Synthesis, and Open Frontiers {#universal-synthesis}

Across uniform baseline sweeps and $\kappa = 0$ equilibrium phases, momentum-resolved random-phase approximation ($\mathrm{RPA}$) and multi-cell checks show that the unprojected bulk remains **spatially uniform**, with no primary linear Fulde–Ferrell–Larkin–Ovchinnikov finite-momentum pairing instability.

Only under heavy hole doping of an intrinsic attractive-Hubbard superconductor does the heavy-Fermi-liquid Fermi surface soften at zone-boundary $M$ wavevectors, forming a candidate period-2 canted Kondo spin-density wave carrying a weak $\pi$-staggered pair modulation in unprojected mean-field theory. Distinguishing such genuine translation-breaking candidates from spurious multi-cell solutions requires exact algebraic filtering against local $\mathrm{SU}(2)$ gauge re-labelings (Appendix D). Because exact finite-cluster projection strongly penalizes modulated unprojected parents, whether this doped stripe survives Gutzwiller projection in the thermodynamic limit remains an open beyond-mean-field conjecture.

### Universal Predictive Ledger

Pulling the entire framework together yields a compact predictive map organized strictly by epistemic warrant:

| Physical Question | Universal Prediction | Epistemic Status |
| --- | --- | --- |
| **Weak-$J_K$ vison imprint at $\kappa = 0$?** | Strictly zero Peierls $\pi$-flux to all finite orders ($C_6^{\mathrm{so}} + \mathcal{T}_{\mathrm{phys}}$); superconductor detects visons at $O(J_K^2)$ Kitaev exchange, $O(J_K^3\kappa)$ chiral flux, and $O(J_K^6)$ direct $W_{p_0}$ ring coupling. | Proved exact theorem & finite-cluster ED |
| **Can mean-field $J_c$ be rescaled by $1/2$?** | No. Isolated-rung factor of $2$ breaks on the lattice into incompatible observable ratios ($2, \tfrac{1}{2}, \infty, \tfrac{1}{8}$). | Proved exact asymptotics |
| **FM vs. AFM Kitaev bilayer?** | Physically inequivalent once $J_K, t \neq 0$; Kitaev's $U_{\mathrm{K4}}$ symmetry breaks and the $O(J_K^2)$ compass interaction flips sign. | Proved exact symmetry theorem |
| **Universal infrared topology?** | Governed by spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT on $M \setminus L$ (never Abelian CS–Higgs); $c_- = \pm \tfrac{1}{2}$; $(1,1)$ locking needs finite SC stiffness inside a gapped $\nu = \pm 1$ window. | Exact EFT / TQFT framework |
| **What does exact $D_j = +1$ projection change?** | Enforces $\langle \mathbf{Z}_j \rangle_{\mathrm{phys}} \equiv 0$; Gaussian VAP universally yields a wrong-sign (AFM) Kitaev bond repaired everywhere by a two-parameter physical Jastrow; Kondo–Mott suppression breaks Gaussian Wick factorization. | Exact finite-cluster ED & variational bounds |
| **Odd-parity tunneling multiplets at $\kappa \neq 0$?** | Protected by anticommuting $C_{2x}, C_{2y}$; single-state ansätze fail $Z_{\mathrm{phys}}$, while symmetry-closed excitation bases resolve exact multiplets. | Proved exact symmetry theorem & variational verification |
| **Bulk stability & doped stripe?** | Baseline sweeps and $\kappa = 0$ equilibrium are uniform with zero primary linear FFLO; heavy hole doping yields a candidate canted Kondo–SDW + $\pi$-staggered PDW stripe. | Conditional unprojected mean field (post-projection open) |
| **Vortex–vison composites?** | Vortices attract pre-existing visons while spontaneous creation stays endothermic in large-torus MF; exact $N = 6$ ED confirms core gap collapse and flux pulling; macroscopic $(1,1)$ vs. $(0,1)$ separation remains open. | Conditional MF + exact $N=6$ ED + open $L \ge 20$ conjecture |

Two clean, falsifiable frontiers now stand out: scaling symmetry-closed Jastrow plus excitation-Krylov spectroscopy onto large defect tori ($L \ge 20$) to test whether a physical $(1,1)$ composite hosts a zero-bias electronic pole inside an intact topological bulk, and testing whether the doped unprojected stripe survives exact $D_j = +1$ projection in multi-leg tensor-network or projected Monte Carlo simulations.

## Appendices: Technical Conventions and Quantitative Benchmarks {#appendices}

The collapsible appendices below record normalization dictionaries, finite-cluster numerical benchmarks, and detailed mean-field diagnostics supporting the universal statements above.

<details class="note-appendix" markdown="1">
<summary>Appendix A · Hamiltonian Normalizations, Sign Bridges, and Pairing Ensembles</summary>

To compare analytical derivations, spin-$\tfrac{1}{2}$ Hamiltonians, and lattice solvers cleanly without chirality-sign drift, every convention connects through exact operator bridges:

$$
\begin{aligned}
K_{\mathrm{spin}} &= 4 K_{\mathrm{Pauli}}, &
\kappa_{\mathrm{spin}} &= 8 \kappa_{\mathrm{Pauli}} = -8 \kappa_{\mathrm{solver}}, &
H_K &= +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j.
\end{aligned}
$$

Here $S_j^\alpha = \sigma_j^\alpha / 2$, $s_j^\alpha = \tfrac{1}{2} f_j^\dagger \tau^\alpha f_j$, and $\kappa_{\mathrm{solver}}$ denotes the convention $H_\kappa = +\kappa_{\mathrm{solver}} \sum_{\mathrm{CCW}} \sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta$ on the same counterclockwise oriented corner. Because the single-particle Dirac gap $\Delta_{\mathrm{sp}}(\mathbf{K}) = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}| = \tfrac{3\sqrt{3}}{4}|\kappa_{\mathrm{spin}}|$ is blind to chirality, tracking the signed bridge $c_- = \tfrac{1}{2}\nu_{\mathrm{BdG}} = \tfrac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{solver}}) = -\tfrac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ prevents silent chirality inversions. Throughout the numerical benchmarks in Appendices B–D, energies are reported in ferromagnetic Pauli exchange units $K_0 = |K_{\mathrm{Pauli}}| = 1$ ($K_{\mathrm{spin}} = -4$, hopping $t = 1$, milli-exchange $\mathrm{m}K_0 = 10^{-3} K_0$), so a baseline solver value $\kappa_{\mathrm{solver}} = +0.15$ corresponds to $\kappa_{\mathrm{Pauli}} = -0.15$ and $\kappa_{\mathrm{spin}} = -1.20$.

**Strict pairing triad and Type-A vs. Type-B superconductivity:** We distinguish the dimensionless $8N \times 8N$ Majorana covariance $\Omega$, the dimensionless local anomalous correlator $F_j = \langle f_{j\downarrow} f_{j\uparrow}\rangle$ ($|F_j| \le \tfrac{1}{2}$), and the energy-valued pairing potential $\Delta_j$ in $H_\Delta = -\sum_j (\Delta_j f_{j\uparrow}^\dagger f_{j\downarrow}^\dagger + \mathrm{H.c.})$.

- **Type A (proximity-induced):** Fixes $\Delta_j = \Delta_0$ externally, breaking $U(1)_{\mathrm{EM}} \to \mathbb{Z}_2^F$ with source work $\partial e^{(A)}/\partial \Delta_0 = -2\operatorname{Re} F_j$.
- **Type B (intrinsic attractive-Hubbard):** Uses $H_{\mathrm{SC}}^{(B)} = H_0^{\mathrm{SC}}(\mu_B) - U_{\mathrm{SC}} \sum_j n_{j\uparrow} n_{j\downarrow}$ ($U_{\mathrm{SC}} > 0$), preserving $U(1)_{\mathrm{EM}}$, carrying an exact staggered $\mathrm{SU}(2)_\eta$ pairing–CDW degeneracy at $\tilde{\mu} = \mu_B + \tfrac{1}{2} U_{\mathrm{SC}} = 0$, and requiring $U_{\mathrm{SC}} > U_c^{\mathrm{Dirac}} \approx 2.237\,t$ to open a BCS gap at the neutral Dirac point.

At weak $J_K$ in the exact second-order Schrieffer–Wolff expansion, integrating out the KSL generates a repulsive onsite Hubbard shift $+3 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) n_{j\uparrow} n_{j\downarrow}$ plus nearest-neighbor compass exchange $-4 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{NN}}(0) \sum_{\langle ij\rangle_\alpha} s_i^\alpha s_j^\alpha$. Around an isolated vison on a six-site hexagon at $\kappa = 0$, the local Kitaev bond correlator $\langle \sigma_i^\alpha \sigma_j^\alpha \rangle$ drops from $+0.52487$ to $+0.48387$; at $\kappa_{\mathrm{Pauli}} = +0.10$, the three-spin corner correlator $\langle \sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta \rangle$ shifts from $+0.11186$ (flux-free) to $+0.04121$ (vison). The $\kappa = 0$ zero-$\pi$-flux theorem was cross-checked to $< 10^{-12}$ in exact $2^{12} = 4{,}096$-state Fock diagonalization.

</details>

<details class="note-appendix" markdown="1">
<summary>Appendix B · Exact Finite-Cluster Projection, Jastrow, and Wick Benchmarks (N = 1, 2, 4, 6)</summary>

Independent Pfaffian subset-sum evaluators, zero-Pfaffian enlarged-Fock Jordan–Wigner projectors, and full-flux sparse exact diagonalization agree to $< 10^{-13}$ across $N = 1, 2, 4, 6$ (with explicit subset-sum conditioning guards $\mathrm{cond} = w_{\mathrm{abs}} / w$ against global parity zeros).

| Diagnostic | Cluster & Setup | Quantitative Benchmark Result |
| --- | --- | --- |
| **Fixed-flux error** | $N = 6$ open hexagon | Freezing $W_p = +1$ misses $+0.350\,K_0/\text{site}$ at $J_K = 1.5$ and $+2.293\,K_0/\text{site}$ at $J_K = 3.0$. |
| **Fixed-parent PAV inversions** | $N = 4$ APBC torus, $J_K = 3.0$ | Type-A PAV sits $+1.546\,K_0/\text{site}$ above ED; Type-B modulated parents beating uniform `I4` unprojected by $264\text{–}344\,\mathrm{m}K_0/\text{site}$ drop to fidelities $0.0000$ and $0.0509$ under $P_G$, while `I4` wins projected by $597\text{–}932\,\mathrm{m}K_0/\text{site}$. |
| **Gaussian VAP optimization** | $N = 2, 4$, 10-parameter symmetric parent | Strictly beats all four PAV controls on $31/33$ benchmark rows (tying on two Type-A $J_K = 0$ rows); narrows `I4`/`2Rz` split to $\le 1.53 \times 10^{-4}\,K_0/\text{site}$ (Type A) and $\le 3.38 \times 10^{-4}$ (Type B) for $J_K \ge 3.0$. |
| **Universal wrong-sign bond** | $N = 4$ Type A, $J_K = 3.0$ | Gaussian VAP yields $\langle \sigma_i^\alpha \sigma_j^\alpha \rangle = -0.040$ vs. exact ED $+0.115$. |
| **Two-parameter physical Jastrow** | $N = 2, 4$ (all 33 rows) | Strictly monotone ($E_{\mathrm{VAP+J}} \le E_{\mathrm{VAP}}$ on $33/33$ rows); restores ferromagnetic bond ($+0.107$ vs. ED $+0.115$ at $N=4, J_K=3.0$); recovers $98.9\%\text{–}99.9\%$ ($N=2$) and $84.6\%\text{–}97.1\%$ ($N=4$) of ED-to-VAP gap for $J_K \ge 2.5$; at weak $J_K \in \{0.5, 1.0, 1.5\}$ on $N=4$ Type A captures $73.1\%$, $72.9\%$, and $79.3\%$ of exact 2nd-order PT ($-0.0314673\,J_K^2\,K_0/\text{site}$, total shift $85.3\%\text{–}96.7\%$). |
| **Yang 2-RDM Wick failure** | $N = 2, 4$ Type A | Exact ($< 10^{-15}$) at $J_K = 0$; once singlets form ($J_K \ge 1.5$ on $N=2$, $J_K \ge 2.5$ on $N=4$), physical $\lambda_0^{\mathrm{Yang}} = 0.0036\text{–}0.0383$ while Wick retains the $\tfrac{1}{4}$ floor, failing by $550\%\text{–}9{,}826\%$ in relative Frobenius norm. |
| **Type-B charge switching & H+F omission** | $N = 4$ bare Hubbard / $N = 2$ dimer | Exact $N=4$ Type-B ED switches $N_e = 6 \to 4$ by $J_K = 3.0$, leaving $0.075\text{–}0.101\,K_0/\text{site}$ of non-Gaussian doublon energy at $J_K = 0$ (motivating number-projected BCS + doublon Jastrow $P_{N_e}\exp(\eta_U \sum_j n_{j\uparrow} n_{j\downarrow})$). Cooper-only unprojected scoring omits $89.8\%\text{–}94.8\%$ of exact Hartree+Fock quartic energy on a weakly paired dimer ($50\%/50\%$ on a maximally paired half-filled site). |

</details>

<details class="note-appendix" markdown="1">
<summary>Appendix C · Symmetry-Closed Block Krylov Spectroscopy and Vortex–Vison Numerics</summary>

**Physical Lehmann spectroscopy benchmarks ($17$ points across $N = 2, 4$ and $N = 6$ uniform anchor):**

- **Single-state VAP + Jastrow failure:** Incurs $Z_{\mathrm{phys}}$ errors of $44.1\%\text{–}79.1\%$ across $15/17$ rows, plus $2.45\%$ and $74.6\%$ parity-gap errors at $N = 2$, $J_K = 0.5, 1.0$.
- **Symmetry-closed Block Excitation-Krylov:** Closing seed orthonormalization and every accepted Krylov step under $\{I, C_{2x}, C_{2y}, C_{2x}C_{2y}\}$ captures exact `(even, odd)` multiplet degeneracies `(2,4)`, `(2,2)`, and `(1,2)` with symmetry closure $\le 8.3 \times 10^{-14}$, odd-doublet splitting $\le 7.2 \times 10^{-14}\,K_0$, retained spectral weight $1.000000$, and anticommutation sum rule $\le 1.6 \times 10^{-15}$.
- **Worst-case and $N = 6$ compression accuracy:** Worst-case errors across all $17$ rows are $0.0336\%$ on $\Delta E_{\mathrm{phys}}$ and $0.0231\%$ on $Z_{\mathrm{phys}}$. On the $N = 6$ open hexagon ($\dim = 131{,}072$ per parity sector, $J_K = 3.0$), just $108$ / $132$ basis states ($0.082\%$ / $0.101\%$ of $\mathcal{H}_{\mathrm{phys}}$) achieve $0.00024\%$ gap error and $0.00234\%$ $Z_{\mathrm{phys}}$ error.

**Vortex–vison defect benchmarks (large-torus conditional MF vs. exact $N = 6$ full-flux ED):**

- **Large-torus conditional MF ($L = 20\text{–}33$):** Extrapolated vison–vortex binding energies lie in $-0.033$ to $-0.085\,K_0$, while spontaneous vison creation at a vortex stays strictly endothermic across $T = 0$ and all $88$ converged finite-$T$ solutions ($\Delta F_{\mathrm{create}\mid\mathrm{vortex}} \ge +0.4058\,K_0 > 0$). Fixed-gauge Schur-complement embedding of an infinite KSL plane into a superconducting hexagon produces a $14.2\times$ zero-bias LDOS resonance at $\kappa \neq 0$.
- **Exact $N = 6$ full-flux sparse ED:** At $J_K = 0.8$ ($h_W = 0$), the bulk even ground state holds $\langle W_p \rangle = +0.9016$ with $\Delta E_{\mathrm{phys}} = +0.3853\,K_0$; adding one electron shifts $\Delta\langle W_p\rangle = -0.662$, while threading an $m_v = +1$ vortex collapses $\Delta E_{\mathrm{phys}}$ by $5.7\times$ (to $+0.0677\,K_0$) and pulls $\Delta\langle W_p\rangle = -0.468$. At $J_K = 1.0$ under pinning fields $h_W = \pm 0.3$ ($H(h_W) = H(0) - h_W W_p$), pinned four-defect energy differences are $-0.15571\,K_0$ (even) and $-0.01002\,K_0$ (odd) with $124\times\text{–}493\times$ $Z_{\mathrm{phys}}$ enhancement over pinned $(0,0)$, substantial flux mixing ($\langle W_p\rangle_{(1,1)} = -0.2395$), and post-subtraction net differences $-0.14507\,K_0$ (even) vs. $+0.01821\,K_0$ (odd).

</details>

<details class="note-appendix" markdown="1">
<summary>Appendix D · Unprojected Mean-Field Thresholds, RPA(q), and Doped M₁-Stripe Details</summary>

**Five-axis baseline threshold ordering** ($K_0 = t = 1$, $\mu = -0.60$, $\kappa_{\mathrm{solver}} = 0.15$, $\Delta_0 = 0.60$, unprojected `HS+λ` mean field):

$$
J_K^{\mathrm{1st,B+H}}(2.7685)
< J_K^{\mathrm{1st,B}}(2.7882)
< J_K^{\mathrm{1st,B,2Rz}}(2.8627)
< J_K^{\mathrm{1st,A}}(2.9682)
< J_K^{\mathrm{1st,A,2Rz}}(3.0413)
< J_c^{\mathrm{bulk}}(3.5248).
$$

Open-boundary ribbons wet strictly earlier along dangling edges: $1.5837\,K_0$ (bearded, $z = 1$) $< 2.6976\,K_0$ (zigzag, $z = 2$) $< 3.5248\,K_0$ (clean bulk).

**56-channel momentum-resolved static $\mathrm{RPA}(\mathbf{q})$** (anchored to independent $\Gamma$/$M_3$ finite-difference, $C_3$, inversion, and Hessian–Jacobian oracles to $\le 2.7 \times 10^{-9}$):

- **Uniform baseline & $\kappa = 0$ equilibrium:** Neither the decoupled phase ($u = 1$) nor the uniform strong-Kondo `I4` singlet insulator ($u = 0$) softens at $\mathbf{q} \neq 0$. At $\kappa = 0$, only the *metastable superheated* decoupled spinodal shows a tiny $-3.33\,\mathrm{m}K_0$ ($-0.10\%$) Dirac-cone nesting preemption at $\mathbf{q}^* \approx (\pi/4, 0)$ ($3.331$ vs. $3.335\,K_0$). Across sampled Type-B equilibrium roots, the clamped pairing Stoner criterion stays strictly positive ($\ge +0.242$ decoupled, $\ge +0.5656$ condensed, archived minimum $0.5656994$), with zero primary linear pairing-only finite-$\mathbf{q}$ instability.
- **Doped Type-B `2Rz` heavy-Fermi-liquid metal ($\mu \in [-1.60, -1.43]$, $J_K = 3.2$):** Releasing all 16 components of $\mathbf{Z}_j$ and complex $\Delta_j$ exposes a mesh-converged ($L_k = 12, 18, 24$) instability at $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$. Full complex KKT solutions on 4- and 8-site supercells converge to $\mathrm{res} \le 4.4 \times 10^{-16}$ at $-1.942\,\mathrm{m}K_0/\text{site}$ ($L_k = 12$) and $-1.988\,\mathrm{m}K_0/\text{site}$ ($L_k = 18$) below uniform `2Rz`, exhibiting period-2 alternating in-plane moments ($\langle S_j^y \rangle = \mp 0.0379$, $\langle s_j^y \rangle = \mp 0.0233$) with uniform out-of-plane canting and an induced staggered PDW (`(+1, -1, -1, +1)` signs, $|\Delta_j| = 0.02232\,K_0$, zero uniform average; purely real after one global $U(1)$ rotation to $\le 8.9 \times 10^{-16}\,K_0/\text{site}$). On-mesh spectral minima ($0.03504\,K_0$ at $L_k = 12$, $0.03770\,K_0$ at $L_k = 18$) overestimate continuous-BZ off-mesh minima of the same fixed stationary Hamiltonians ($0.00736\,K_0$ and $0.00665\,K_0$).
- **Exact local quaternion gauge filter:** Apparent $M_3$ checkerboard solutions ($\mathbf{Z}_2 = -\mathbf{Z}_0$) and local quaternion copies in decoupled or single-axis dimer states are pure local $\mathrm{SU}(2)_{\mathrm{gauge}}$ re-labelings of 2-site primitive states. Testing site-local quaternion recovery across ranks $1\text{–}4$ against combined $4 \times 4$ nearest-neighbor Kitaev+chiral bond and NNN wedge Hamiltonian matrices eliminates all gauge-artifact false positives cleanly.

</details>

## References

- Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704.
- Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309.
- Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982.
- Fradkin, E. and Shenker, S. H. (1979), *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D **19**, 3682–3697.
- Jackiw, R. and Rossi, P. (1981), *Zero modes of the vortex-fermion system*, Nucl. Phys. B **190**, 681–691.
- Coleman, P., Miranda, E., and Tsvelik, A. M. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982.
- Read, N. and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297.
- Capello, M., Becca, F., Fabrizio, M., Sorella, S., and Tosatti, E. (2005), *Variational description of Mott insulators*, Phys. Rev. Lett. **94**, 026406.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact results for spin dynamics and fractionalization in the Kitaev model*, Phys. Rev. Lett. **98**, 247201.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414.
- Burnell, F. J. (2018), *Anyon condensation and its applications*, Annu. Rev. Condens. Matter Phys. **9**, 307–327.
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110.
- Pereira, R. G. and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202.
- Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Scanning tunneling spectroscopy of Majorana zero modes in a Kitaev spin liquid*, Phys. Rev. B **107**, 054432.
- Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224.

---

**Companion foundational reading:** [Majorana sc-MFT Foundations (Seminars Part 1)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · [Part 6: Klein Duality, RPA & Multi-Cell Phases](./kmf-foundations-part6-symmetry-rpa-and-multicell.html) · [Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
