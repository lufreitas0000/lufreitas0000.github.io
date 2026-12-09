---
id: "vortex-dynamics-mobility-and-scattering"
sequence_total: 5
sequence_index: 4
sequence_title: "Phases, Visons & Exact Bounds"
sequence_group: "kitaev-phase-dynamics-and-visons"
topic_code: "KMF-108"
track_id: "non-integrable-kitaev-layer"
title: "Mobile Visons, Bands & Lifetimes"
subtitle: "Integrating out Majorana matter fluctuations to derive minimal tight-binding and kinetic models for mobile visons: exact FM vs. AFM destructive interference at $\\kappa = 0$, field-induced $-\\operatorname{sgn}(h)\\pi/2$-flux Chern bands, universal $T^{-2}$ to $T^{-4}$ mobility, and diffusive $1/t$ pair-annihilation lifetimes"
order: 80
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-09"
prerequisites: ""
conventions: "Pauli-unit Kitaev coupling $K$ (ferromagnetic $K = -1$, antiferromagnetic $K = +1$) perturbed by off-diagonal $\\Gamma$ ($\\sigma_i^x\\sigma_j^y + \\sigma_i^y\\sigma_j^x$ on $z$-bonds), Zeeman field $\\mathbf{h}$, and chiral mass $\\kappa$. Canonical four-Majorana operators $\\gamma_i^\\mu = (\\gamma_i^0, \\gamma_i^x, \\gamma_i^y, \\gamma_i^z)$ correspond to Kitaev's legacy $(c_i, b_i^x, b_i^y, b_i^z)$ notation ($\\sigma_i^a = i\\gamma_i^a\\gamma_i^0$, $D_i = \\gamma_i^x\\gamma_i^y\\gamma_i^z\\gamma_i^0 = +1$). On the physical subspace $P_G$ with $u_{ij}^z = +1$, the first-order vison-hopping operator reduces to $\\Delta H_\\Gamma = \\Gamma\\,i(\\gamma_i^x\\gamma_j^y)(-i\\gamma_i^0\\gamma_j^0 + 1)$. Natural units $\\hbar = k_B = 1$ are used in lattice energy scales while $\\hbar$ and $k_B$ are restored explicitly in transport coefficients; dressed charge density is derived in the Microscopic Models & Materials track."
tags:
  - "kitaev-model"
  - "vison-dynamics"
  - "majorana-scattering"
  - "chern-bands"
  - "transport"
  - "mobility"
keywords:
  - "FM vs AFM vison interference"
  - "Lowdin Majorana transition Green function"
  - "emergent pi-flux vison Chern band"
  - "Aharonov-Bohm Majorana scattering"
  - "universal T^-2 vison mobility"
  - "diffusive pair annihilation lifetime"
related_modules:
  - "vortex-properties-ldos-and-interactions"
  - "exact-sum-rules-and-topological-constraints"
  - "bulk-phases-projection-and-rpa"
  - "fixed-point-dynamics-and-basins"
source_links:
  - label: "Fukui, Hatsugai & Suzuki (2005), J. Phys. Soc. Jpn. 74, 1674"
    url: "https://arxiv.org/abs/cond-mat/0503172"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Zhang et al. (2021), Phys. Rev. B 104, 014411"
    url: "https://arxiv.org/abs/2103.13274"
  - label: "Joy & Rosch (2022), Phys. Rev. X 12, 041004"
    url: "https://arxiv.org/abs/2109.00250"
  - label: "Chen, Rao & Sodemann (2022), Phys. Rev. Res. 4, 043003"
    url: "https://arxiv.org/abs/2202.01238"
  - label: "Panigrahi, Coleman & Tsvelik (2023), Phys. Rev. B 108, 045151"
    url: "https://arxiv.org/abs/2303.00093"
figures:
  - src: "../../assets/img/seminars/cover-kmf-visons-and-mobility.svg"
    alt: "Minimalist warm-vellum triptych showing two separated honeycomb visons joined by a crimson gauge string, dual-path Aharonov-Bohm interference around a central flux plaquette, and a broadened dispersing vison band."
    caption: "Mobile visons, interference, and lifetimes: at left, indigo and ochre vison plaquettes linked by dashed crimson flipped bonds frame the microscopic vison-pair defect; at center, solid indigo and dashed ochre hopping arrows interfere destructively or constructively around a central indigo $\\pi$-flux hexagon via the Aharonov–Bohm phase; at right, the solid indigo dispersion curve inside its pale-indigo scattering-broadening band depicts mobile vison bands and Majorana-limited lifetimes."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/nm-m8-vison-hopping-interference-and-bands.png"
    alt: "Three-panel warm-parchment figure showing (a) exact finite-torus FM constructive vs AFM destructive vison hopping interference versus chiral mass kappa, (b) trivial FM Gamma > 0 vison band normalized by 3|t_Gamma| versus topological AFM -pi/2-flux vison bands normalized by 2|t_h|, and (c) Fukui-Hatsugai-Suzuki quantized AFM vison Chern numbers C_V = -3, +3, -1, +3 versus t_Gamma/t_h"
    caption: "Emergent kinetic Hamiltonian of mobile visons: (a) exact finite-torus Bogoliubov overlap evaluation ($L = 10, 14$) confirms constructive FM hopping ($|t_\\Gamma / \\Gamma| \\to 1.494$) against exact AFM destructive cancellation ($< 2\\times 10^{-15}$ at $\\kappa = 0$, lifted linearly as $\\approx 0.20|\\kappa/K|$); (b) dimensionless band shapes plotted with phase-specific normalizations—FM $\\Gamma > 0$ scaled by $3|t_\\Gamma|$ against TRS-broken ($\\kappa \\neq 0$, $h > 0$) AFM $-\\pi/2$-flux lower and upper bands (at $t_\\Gamma = 0$) scaled by $2|t_h|$—comparing dispersion topology rather than absolute bandwidth ratios; (c) lowest-band Fukui–Hatsugai–Suzuki Chern number under the standard Berry-curvature sign jumping cleanly across $C_V \\in \\{-3, +3, -1, +3\\}$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/nm-m8-majorana-scattering-mobility-and-lifetime.png"
    alt: "Three-panel warm-parchment figure showing (a) exact cancellation of the forward Aharonov-Bohm divergence by (1 - cos theta) in the momentum-transfer kernel, (b) smooth harmonic interpolation of the FM universal T^-2 to T^-4 vison mobility crossover versus flat AFM Majorana-assisted plateau, and (c) universal 1/t late-time diffusive pair annihilation across initial quench densities"
    caption: "Integrating out thermal Majorana scattering into effective vison transport and lifetime: (a) the transport weight $(1 - \\cos\\theta)$ cancels the forward $\\theta^{-2}$ Aharonov–Bohm singularity identically to a constant $1/\\pi$; (b) FM coherent visons obey a coupling-independent universal mobility $\\mu(T) = 6\\hbar v_m^2/(k_B T)^2$ for $k_B T \\ll W_v$ crossing over (solid curve: smooth harmonic interpolation between exact asymptotes) to $T^{-4}$ above $W_v = 9|t_\\Gamma|$, whereas AFM visons sit on a schematic perturbative ($|\\Gamma/K| \\ll 1$) incoherent Majorana-assisted plateau (axis units set $\\hbar = k_B = 1$, where $K$ in $v_m^2/K^2$ denotes the Kitaev exchange $|K|$ rather than Kelvin and $T/W_v$ denotes $k_B T / W_v$); (c) topological parity conservation enforces binary diffusion-limited annihilation $n_v(t) \\sim (\\alpha D t)^{-1}$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "What happens when non-integrable perturbations ($\\Gamma, J, \\mathbf{h}$) set static $\\mathbb{Z}_2$ visons into motion: deriving exact ferromagnetic versus antiferromagnetic two-path destructive interference and emergent $-\\pi/2$-flux vison Chern bands, integrating out Aharonov–Bohm Majorana scattering into universal $T^{-2}$ mobility and $1/t$ annihilation laws, and mapping the self-consistent frontier."
glossary_terms:
  - "z2-vison"
  - "vison-aharonov-bohm"
  - "majorana-clifford"
  - "projective-symmetry-group"
  - "mzm-cdgm"
  - "chern-topology-sixteenfold-way"
  - "two-pi-luttinger-ward"
  - "kitaev-honeycomb-model"
---

At the integrable Kitaev point, every plaquette operator $W_p$ commutes with the Hamiltonian, so $\mathbb{Z}_2$ visons are strictly immobile—infinite-mass defects frozen in place no matter how strongly the itinerant Majorana fermions scatter off them. The instant realistic non-integrable couplings enter—symmetric off-diagonal exchange $\Gamma$, Heisenberg coupling $J$, or a magnetic field $\mathbf{h}$—plaquette conservation breaks and visons acquire kinetic energy.

A mobile vison acts as a **heavy topological $\pi$-flux solenoid gliding through a relativistic Dirac Majorana gas**. Integrating out the fast Majorana matter fluctuations yields two linked effective descriptions: a **coherent dual-lattice tight-binding Hamiltonian** governing vison dispersion and topological Chern bands, and a **Boltzmann–Fokker–Planck kinetic equation** governing Aharonov–Bohm drag, universal $T^{-2}$ mobility, and binary pair-annihilation lifetimes.

## 1. Exact first-order vison hopping and FM vs. AFM two-path interference {#hopping-interference}

<details class="tufte-sidenote" id="sn-kmf108-vison-ab" markdown="1">
<summary>Wiki · Vison Aharonov–Bohm scattering &amp; hopping</summary>

Two-path FM vs. AFM hopping interference at $\kappa = 0$, projective $\pi$-flux vs. field-induced $-\operatorname{sgn}(h)\pi/2$-flux bands, and exact cancellation of the forward Aharonov–Bohm pole by $(1 - \cos\theta)$. <span class="glossary-wiki-planned" data-glossary-term="vison-aharonov-bohm" data-wiki-slug="vison-aharonov-bohm-scattering-and-hopping">Concept Wiki note planned</span>

</details>

Consider a single $z$-bond connecting sites $i \in A$ and $j \in B$ on a Kitaev plaquette (KMF-108-F01) with static gauge link $u_{ij}^z = \mathrm{i}\gamma_i^z\gamma_j^z = +1$, perturbed by the symmetric off-diagonal exchange $\Delta H_\Gamma = \Gamma(\sigma_i^x \sigma_j^y + \sigma_i^y \sigma_j^x)$ in Pauli units. Writing our canonical four-Majorana quartet $\gamma_i^\mu = (\gamma_i^0, \gamma_i^x, \gamma_i^y, \gamma_i^z)$ (bridging Kitaev's legacy notation $c_i \equiv \gamma_i^0$, $b_i^a \equiv \gamma_i^a$ used in Zhang–Halász–Zhu–Batista 2021 and Joy–Rosch 2022), substituting $\sigma_i^a = \mathrm{i}\gamma_i^a\gamma_i^0$, and applying the local physical constraint $D_i = \gamma_i^x\gamma_i^y\gamma_i^z\gamma_i^0 = +1$ (verified identically to $0.00 \times 10^0$ norm error in exact $16 \times 16$ two-site Fock space) collapses both terms onto a single next-nearest-neighbor (NNN) vison-hopping operator:

$$
\Delta H_\Gamma\big|_{P_G,\, u_{ij}^z = +1}
= \Gamma\,\mathrm{i}\!\left(\gamma_i^x\gamma_j^y\right)\!\left(-\mathrm{i}\,\gamma_i^0\gamma_j^0 + 1\right).
$$

Read that factorization physically. The gauge factor $\mathrm{i}\gamma_i^x\gamma_j^y$ flips the adjacent $x$-bond at site $i$ and $y$-bond at site $j$, moving a single vison from plaquette $p_a$ to its next-nearest-neighbor plaquette $p_b$ across the $z$-bond while leaving the two plaquettes sharing the $z$-bond untouched. Meanwhile, the matter factor $(-\mathrm{i}\gamma_i^0\gamma_j^0 + 1)$ creates **two interfering quantum amplitudes**: one path hops the vison while flipping the matter bond operator $-\mathrm{i}\gamma_i^0\gamma_j^0$, and the second path hops the vison with the matter identity operator $+1$.

Projecting onto the exact Majorana matter ground states $|M_a\rangle$ (vison at $p_a$) and $|M_b\rangle$ (vison at $p_b$) yields the exact first-order vison hopping amplitude (Zhang, Halász, Zhu, and Batista 2021; Joy and Rosch 2022):

$$
t_\Gamma
= \Gamma\,\langle M_a | M_b \rangle
\left(
\frac{\langle M_a | -\mathrm{i}\gamma_i^0\gamma_j^0 | M_b \rangle}{\langle M_a | M_b \rangle} + 1
\right),
$$

where the Majorana transition contraction is computed exactly via the Löwdin / Balian–Brézin formula

$$
G_{\mathrm{tr}}(p, q)
= \frac{\langle M_a | \gamma_p^0\gamma_q^0 | M_b \rangle}{\langle M_a | M_b \rangle}
= 2\Bigl[U_+^{(a)}\bigl((U_+^{(b)})^\dagger U_+^{(a)}\bigr)^{-1}(U_+^{(b)})^\dagger\Bigr]_{pq},
$$

with $U_+^{(a,b)}$ collecting the positive-energy eigenstates of $\mathrm{i}A^{(a,b)}$ (cross-verified against exact $4$-Majorana Fock diagonalization to $1.79 \times 10^{-14}$). Evaluating this formula on periodic $L \times L$ tori with a distant spectator vison placed on the exact longitudinal mirror axis $M_\parallel$ exposes one of the sharpest contrasts in all of Kitaev physics (KMF-108-F02a):

| Lattice / Chiral Mass $\kappa$ | Bogoliubov Overlap $|\langle M_a|M_b\rangle|$ | Ferromagnetic ($K < 0$): $|t_\Gamma / \Gamma|$ | Antiferromagnetic ($K > 0$): $|t_\Gamma / \Gamma|$ | Interference Mechanism |
| --- | --- | --- | --- | --- |
| **$L = 10$, $\kappa = 0.00$** | `0.7527` | **`1.5054`** ($\langle -\mathrm{i}\gamma_i^0\gamma_j^0\rangle_{\mathrm{tr}} = +1$) | **`1.84 × 10⁻¹⁵`** ($\langle -\mathrm{i}\gamma_i^0\gamma_j^0\rangle_{\mathrm{tr}} = -1$) | Exact constructive vs. exact destructive |
| **$L = 14$, $\kappa = 0.00$** | `0.7471` | **`1.4941`** *(thermodynamic `1.495`)* | **`1.19 × 10⁻¹⁵`** *(exact zero)* | Exact mirror/sublattice cancellation |
| **$L = 14$, $\kappa = 0.05$** | `0.7287` | `1.4572` | `0.0163` | Chiral mass lifts AFM node linearly |
| **$L = 14$, $\kappa = 0.10$** | `0.7007` | `1.4013` | `0.0226` | Matches Joy–Rosch $\approx 0.20|\kappa/K|$ |
| **$L = 14$, $\kappa = 0.14$** | `0.6796` | `1.3589` | `0.0305` | Pre-parity-crossing chiral regime |

- **Ferromagnetic Kitaev ($K < 0$):** The two pathways **add constructively** ($1 + 1 = 2$), giving a remarkably large coherent vison hopping $t_\Gamma \approx 1.495\,\Gamma$ and a wide bandwidth $W_v = 9|t_\Gamma| \approx 13.5|\Gamma|$. Consequently, even a modest $|\Gamma / K| \sim 0.03$ drives the bottom of the vison band toward zero energy, closing the vison gap rapidly and destabilizing the FM spin liquid.
- **Antiferromagnetic Kitaev ($K > 0$):** Reversing the sign of $K$ flips the bipartite matter bond contraction identically from $+1$ to $-1$, causing the two pathways to **cancel to machine precision** ($< 2\times 10^{-15}$ at $\kappa = 0$). Turning on a chiral mass $\kappa \neq 0$ lifts the cancellation only linearly ($\approx 0.20|\kappa/K|\,|\Gamma|$), explaining why the AFM Kitaev spin liquid survives perturbations far longer than its FM counterpart! Moreover, once $\kappa$ grows large enough on a finite torus ($\kappa \approx 0.20$ at $L = 10, 14$), hybridized zero modes cross zero energy and flip the vacuum fermion parity, driving $\langle M_a | M_b\rangle \to 0$ identically—a direct finite-size realization of parity-blocked vison tunneling.

## 2. Projective $\pi$-flux symmetry, field-induced $-\operatorname{sgn}(h)\pi/2$ Berry flux, and vison Chern bands {#vison-chern-bands}

<details class="tufte-sidenote" id="sn-kmf108-chern-topology" markdown="1">
<summary>Wiki · Majorana Chern topology &amp; 16-fold way</summary>

How bulk Chern parity classifies gapped $\mathbb{Z}_2$-gauged phases and links Majorana band Chern number $C_m$ with subtractive vison Chern bands $C_V$ in thermal Hall response. <span class="glossary-wiki-planned" data-glossary-term="chern-topology-sixteenfold-way" data-wiki-slug="chern-topology-sixteenfold-way">Concept Wiki note planned</span>

</details>

Integrating out the Majorana matter sector yields not only the *magnitude* of vison hopping, but also its **Berry phase** around closed loops on the dual triangular lattice of honeycomb plaquettes (Chen, Rao, and Sodemann 2022; Joy and Rosch 2022). Separating the time-reversal-symmetric ($\kappa = 0$) and time-reversal-broken ($\kappa \neq 0$) regimes is essential:

- **Time-reversal-symmetric limit ($\kappa = 0$):** Lattice translations $T_1, T_2$ act projectively on a single $\mathbb{Z}_2$ gauge defect with trivial flux ($T_1 T_2 T_1^{-1} T_2^{-1} = +1$, zero flux per rhombic cell) in the **FM** model ($K < 0$), but with a **projective $\pi$ flux per dual rhombic unit cell** ($T_1 T_2 T_1^{-1} T_2^{-1} = -1$) in the **AFM** model ($K > 0$). Because time-reversal and mirror symmetry hold at $\kappa = 0$, a net $\pm\pi/2$ triangular flux is strictly forbidden; instead, two reflection-related AFM hopping paths cancel identically ($t_h, t_\Gamma \to 0$).
- **FM visons ($K < 0$):** Zero background flux yields a single, topologically trivial band on the dual triangular lattice (bandwidth $W_v = 9|t_\Gamma|$, with six degenerate minima along the $\Gamma\text{–}M$ lines for $\Gamma > 0$ and maxima at $\Gamma, K$), shown in teal in KMF-108-F02b.
- **TRS-broken AFM visons ($K > 0$, $\kappa \neq 0$):** Applying a $[111]$ magnetic field $\mathbf{h}$ (inducing a chiral Majorana mass $\kappa \neq 0$) breaks time-reversal and mirror symmetry, lifts the destructive cancellation, and splits the projective rhombic $\pi$ flux evenly into an **exact $-\operatorname{sgn}(h)\,\pi/2$ Berry flux per elementary dual triangle** ($-\pi/2$ for $h > 0$, $+\pi/2$ for $h < 0$), doubling the magnetic unit cell into two dual sublattices. Including both nearest-neighbor field-induced hopping $t_h$ (generated at **first order** in $\mathbf{h}$ once $\kappa \neq 0$ lifts mirror cancellation, $|t_h| \approx 0.32\,h\sqrt{|\kappa/K|}$ in the AFM phase; Joy and Rosch 2022) and next-nearest-neighbor hopping $t_\Gamma$ in the $C_3$-symmetric uniform $-\pi/2$-per-triangle Peierls Hamiltonian $H_V(\mathbf{k}) = +t_h\,\mathrm{NN} + t_\Gamma\,\mathrm{NNN}$ (Landau gauge $A_2(m_1) = -\pi m_1$, shown for $h > 0$) yields two **gapped, topologically nontrivial** vison bands with $C_V = \pm 1$ at $t_\Gamma = 0$ (KMF-108-F02b).

Evaluating the gauge-invariant Fukui–Hatsugai–Suzuki (FHS) lattice Berry curvature under the standard sign convention $C_V = +\frac{1}{2\pi}\int F_{12}\,\mathrm{d}^2\mathbf{k} = -\frac{1}{2\pi}\sum_{\square}\arg(U_\square)$ proves that tuning the hopping ratio $t_\Gamma / t_h$ drives sharp **topological Chern-number transitions** in the lowest vison band across Dirac touchings at $t_\Gamma / t_h \in \{-1, -\tfrac{1}{2}, +1\}$ (KMF-108-F02c):

$$
C_V\!\left(\frac{t_\Gamma}{t_h}\right) =
\begin{cases}
-3, & t_\Gamma / t_h < -1, \\
+3, & -1 < t_\Gamma / t_h < -\tfrac{1}{2}, \\
-1, & -\tfrac{1}{2} < t_\Gamma / t_h < +1, \\
+3, & t_\Gamma / t_h > +1.
\end{cases}
$$

Notice two illuminating details: first, at $t_\Gamma = 0$, $C_V = -1$ has the **opposite sign** to the Majorana Chern number $C_m = +1$ (for $h_x h_y h_z > 0$), matching the subtractive vison thermal Hall signature of Joy and Rosch (2022); second, the exact $C_3$-symmetric uniform $-\pi/2$-per-triangle Peierls model resolves the narrow intermediate $(-1, -\tfrac{1}{2})$ $C_V = +3$ window in addition to the three broad regimes highlighted in Joy and Rosch Fig. 5a. Even without inserting an *explicit* three-spin $\kappa_{\mathrm{static}}$ term by hand, a weak $[111]$ magnetic field dynamically breaks time-reversal symmetry, induces $\kappa$, lifts the AFM cancellation, and equips the resulting mobile visons with topological Chern bands.

## 3. Integrating out Majorana scattering: universal mobility and pair-annihilation lifetime {#scattering-mobility-lifetime}

Now couple a mobile vison (carrying $\pi$-flux relative to the itinerant Majorana sea) to a finite-temperature bath of gapless 2D Dirac Majorana fermions with Dirac velocity $v_m = \sqrt{3}|K|a/\hbar$ in our canonical Pauli dispersion $E(\mathbf{k}) = 2|K||f(\mathbf{k})|$ for Bravais spacing $a = |\mathbf{a}_1|$ (note that Joy and Rosch use the half-amplitude normalization $E(\mathbf{k}) = |K||f(\mathbf{k})|$, giving $v_m = \frac{\sqrt{3}}{2}|K|a/\hbar$; all transport formulas expressed in terms of $v_m$ are normalization-independent). Treating the heavy vison as a classical Brownian particle scattering off relativistic Majorana quasiparticles integrates out the Majorana bath into a **Fokker–Planck momentum-diffusion equation** (Joy and Rosch 2022).

Two analytical miracles simplify the result dramatically:

1. **Exact cancellation of the forward Aharonov–Bohm singularity:** The 2D Aharonov–Bohm differential cross section of a $\pi$-flux tube diverges strongly in the forward direction, $k\,\mathrm{d}\sigma_{\mathrm{AB}}/\mathrm{d}\theta = [2\pi\sin^2(\theta/2)]^{-1}$ (with the relativistic Dirac spinor factor multiplying by $\cos^2(\theta/2)$). Yet momentum drag weights each collision by the momentum-transfer factor $(1 - \cos\theta) = 2\sin^2(\theta/2)$, which cancels the $\theta^{-2}$ pole **identically** at every scattering angle (KMF-108-F03a):

    $$
    \begin{aligned}
    (1 - \cos\theta)\,k\,\frac{\mathrm{d}\sigma_{\mathrm{AB}}}{\mathrm{d}\theta}
      &\equiv \frac{1}{\pi}, \\[4pt]
    (1 - \cos\theta)\,k\,\frac{\mathrm{d}\sigma_{\mathrm{Dirac}}}{\mathrm{d}\theta}
      &\equiv \frac{\cos^2(\theta/2)}{\pi}.
    \end{aligned}
    $$

2. **Parameter-free universal $T^{-2}$ mobility ($k_B T \ll W_v$):** Integrating the smooth transport rate over the thermal 2D Dirac bath uses the exact Fermi–Dirac integral $\int_0^\infty x^2\,\mathrm{e}^x(\mathrm{e}^x + 1)^{-2}\,\mathrm{d}x = \pi^2/6$ ($\approx 1.644934$, verified by numerical quadrature to $2.22 \times 10^{-16}$). Balancing momentum diffusion $D_p(T) = (k_B T)^3 / (6\hbar v_m^2)$ against Einstein's relation $\mu = k_B T / D_p$ yields the celebrated **universal low-temperature FM vison mobility** (Joy and Rosch 2022, *Phys. Rev. X* **12**, 041004, Sec. VI / arXiv:2109.00250; note that an early summary sentence in the preprint inverted the factor of $6$ in $D_p$ relative to their full Boltzmann derivation and final mobility formula):

    $$
    \mu_{\mathrm{FM}}(T) \simeq
    \begin{cases}
    \dfrac{6\,\hbar\,v_m^2}{(k_B T)^2},
      & k_B T \ll W_v = 9|t_\Gamma|\;\; (\text{universal}), \\[10pt]
    \dfrac{18\,\hbar\,t_\Gamma^2 v_m^2}{(k_B T)^4},
      & W_v \ll k_B T \ll |K|\;\; (\text{narrow-band}).
    \end{cases}
    $$

The low-temperature prediction is extraordinary: for $k_B T \ll W_v$, the FM vison mobility depends **neither on $\Gamma$ nor on the vison mass**, being locked purely by the Dirac Majorana velocity $v_m$ and temperature! Above the bandwidth $W_v$, thermal broadening suppresses coherent group velocity and bends the mobility smoothly onto a $T^{-4}$ law. By stark contrast, because coherent $t_\Gamma$ vanishes identically at $\kappa = 0$ in the **AFM** model, visons move only via *incoherent Majorana-assisted tunneling*—yielding a flat, suppressed mobility plateau $\mu_{\mathrm{AFM}} \sim \Gamma^2 a^4 / (\hbar^3 v_m^2)$ orders of magnitude below the FM coherent branch (KMF-108-F03b).

**Vison lifetime and diffusive $1/t$ pair annihilation:** Because the global torus Gauss law $\prod_p W_p = +1$ forbids a single vison from disappearing on its own, an excited vison population $n_v(t)$ created by a thermal quench or optical pulse can relax only when two diffusing visons encounter each other and annihilate ($v + v \to 0$). With Einstein diffusivity $D(T) = k_B T\,\mu(T)$, reaction–diffusion kinetics gives

$$
\frac{\mathrm{d}n_v}{\mathrm{d}t} = -\alpha\,D(T)\,n_v^2
\quad\Longrightarrow\quad
n_v(t) = \frac{n_0}{1 + \alpha\,D(T)\,n_0\,t}
\;\xrightarrow{t \gg \tau_{\mathrm{rec}}}\;
\frac{1}{\alpha\,D(T)\,t},
$$

where $\tau_{\mathrm{rec}} = [\alpha\,D(T)\,n_0]^{-1}$ is the effective pair-annihilation lifetime and $\alpha \sim 4\pi / \ln(D t / a^2)$ captures the slow 2D Smoluchowski logarithmic factor. Regardless of initial quench density $n_0$, all trajectories collapse onto the same universal $1/t$ algebraic tail at late times (KMF-108-F03c). Notice a striking physical inversion inside the universal FM regime ($T \ll W_v$): because $D_{\mathrm{FM}}(T) = k_B T\,\mu_{\mathrm{FM}}(T) \propto T^{-1}$ *decreases* as the Majorana gas heats up, hotter Majorana fermions drag visons harder and **lengthen** the vison recombination lifetime ($\tau_{\mathrm{rec}} \propto T / n_0$)!

## 4. Open mean-field frontier: toward self-consistent mobile-vortex models {#mean-field-frontier}

<details class="tufte-sidenote" id="sn-kmf108-2pi-dynamics" markdown="1">
<summary>Wiki · 2PI Luttinger–Ward &amp; dynamical self-energies</summary>

Going beyond static mean field to capture vison-continuum back-action and conserving real-time dynamics requires two-vertex 2PI Luttinger–Ward skeleton self-energies $\Sigma(\mathrm{i}\omega_m)$. <a class="glossary-wiki-link" data-glossary-term="two-pi-luttinger-ward" href="../../notes/feed/two-pi-luttinger-ward-functional.html">Read Wiki note →</a>

</details>

<div class="seminar-callout callout-navy">
<p><strong>Epistemic separation — proved vs. open research:</strong> Sections 1–2 rest on exact two-site operator algebra, machine-precision finite-torus Bogoliubov overlap calculations ($L = 10, 14$), and exact Fukui–Hatsugai–Suzuki lattice Chern invariants. Section 3 summarizes controlled dilute-vison Boltzmann kinetic theory valid for $n_v a^2 \ll 1$, $|\Gamma| \ll |K|$, and $T \ll |K|$. Extending these results into full non-perturbative <strong>self-consistent Majorana mean-field theory</strong>—retaining explicit back-action between moving visons, finite-density vison crystallization, chiral MZM occupation switching under braiding, and real-time time-dependent Hartree–Fock–Bogoliubov dynamics—remains active theoretical research (with charge-density couplings treated separately in microscopic derivations).</p>
</div>

Three concrete milestones frame full self-consistent mean-field simulations of mobile vortices:

1. **Adiabatic and Peierls–Nabarro barrier mapping under finite $(\Gamma, J, \mathbf{h})$:** Extending the static $u(\lambda) = \cos(\pi\lambda)$ barrier path of the companion vortex-LDOS module to full self-consistent bond relaxation, tracking how $\Gamma$ and $\mathbf{h}$ lower the real-space vison tunneling barrier before bulk magnetic order preempts the spin liquid.
2. **MZM parity switching as a dynamical bottleneck:** Testing how finite-$\kappa$ Majorana zero-mode crossings (where $\langle M_a | M_b\rangle \to 0$ on our $L = 10, 14$ tori) dynamically block single-vison hops and select bound **vison-pair hopping** ($2v$ composites carrying trivial fermion parity) as the dominant low-energy mobile excitation in the chiral non-Abelian phase.
3. **Minimal effective vison lattices at finite vison density:** Comparing exact-overlap single-vison tight-binding parameters $(t_h, t_\Gamma, \Phi_\triangle)$ against multi-vison self-consistent supercell energies to quantify vison–vison exchange and emergent flux-crystal phases.

## 5. References {#references}

- Fukui, T., Hatsugai, Y., and Suzuki, H. (2005), *Chern numbers in discretized Brillouin zone: Efficient method of computing (spin) Hall conductances*, J. Phys. Soc. Jpn. **74**, 1674–1677, [arXiv:cond-mat/0503172](https://arxiv.org/abs/cond-mat/0503172).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Zhang, S.-S., Halász, G. B., Zhu, W., and Batista, C. D. (2021), *Variational study of the Kitaev–Heisenberg–Gamma model*, Phys. Rev. B **104**, 014411, [arXiv:2103.13274](https://arxiv.org/abs/2103.13274); Zhang, S.-S., Halász, G. B., and Batista, C. D. (2022), *Theory of the Kitaev model in a $[111]$ magnetic field*, Nat. Commun. **13**, 399, [arXiv:2104.02892](https://arxiv.org/abs/2104.02892).
- Chen, C., Rao, P., and Sodemann, I. (2022), *Berry phases of vison transport in $\mathbb{Z}_2$ topologically ordered states from exact fermion-flux lattice dualities*, Phys. Rev. Res. **4**, 043003, [arXiv:2202.01238](https://arxiv.org/abs/2202.01238).
- Joy, A. P., and Rosch, A. (2022), *Dynamics of visons and thermal Hall effect in perturbed Kitaev models*, Phys. Rev. X **12**, 041004, [arXiv:2109.00250](https://arxiv.org/abs/2109.00250).
- Panigrahi, A., Coleman, P., and Tsvelik, A. (2023), *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151, [arXiv:2303.00093](https://arxiv.org/abs/2303.00093).
