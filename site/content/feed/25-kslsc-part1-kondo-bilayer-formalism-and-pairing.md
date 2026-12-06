---
id: "kslsc-part1-kondo-bilayer-formalism-and-pairing"
title: "Kitaev–Superconductor Bilayers (Part 1): Eight-Majorana Kondo Formalism, Pairing Taxonomy, and Klein-Four Symmetry"
subtitle: "Two four-state rooms in SO(4) × SO(4), the strict pairing triad, orthogonal Type A/B/Mixed pairing models, the 4 ⊕ 12 singlet–triplet Kondo kernel, and why ferromagnetic and antiferromagnetic Kitaev bilayers diverge"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 105
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Kitaev–Superconductor Bilayers (Parts 1–4)"
prerequisites: "Second quantization, BCS superconductivity, and the four-Majorana SO(4) representation of spin-1/2 operators."
conventions: "Canonical spin-1/2 operators S_i^a = sigma_i^a / 2 on an AA-stacked honeycomb bilayer (natural units hbar = k_B = 1, bulk energies intensive per site e = E / N). Kitaev exchange K = 4 K_Pauli (ferromagnetic K_Pauli = -1 corresponds to K = -4; positive Pauli exchange unit K_0 = |K_Pauli| = |K| / 4), chiral three-spin coupling kappa_spin = 8 kappa_Pauli (single-particle Dirac edge Delta_sp = 6 sqrt(3) |kappa_Pauli| = Delta_K / 2), and interlayer antiferromagnetic Kondo exchange H_K = +2 J_K sum_i S_i . s_i = +J_K sum_i sigma_i . s_i (J_K > 0 identical in spin-1/2 and Pauli normalizations). Local eight-Majorana spinor Gamma_i = (gamma_i^0, gamma_i^x, gamma_i^y, gamma_i^z | d_i^0, d_i^x, d_i^y, d_i^z)^T obeying {Gamma_i^mu, Gamma_j^nu} = 2 delta_{ij} delta^{mu nu} 1; strict pairing triad separating dimensionless covariance Omega, dimensionless anomalous expectation F_i = <f_{i,dn} f_{i,up}>, and energy-valued pairing potential Delta_i."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "superconductivity"
  - "majorana-mean-field"
  - "quantum-spin-liquids"
keywords:
  - "Kitaev-superconductor bilayer"
  - "eight-Majorana SO(4) algebra"
  - "Coleman-Miranda-Tsvelik bijection"
  - "strict pairing triad"
  - "Type A proximity vs Type B Hubbard pairing"
  - "singlet-triplet Kondo Fock kernel"
  - "Klein-four symmetry breaking"
  - "strong-Kondo exact-to-Gaussian ratios"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-bilayer-kondo-pairing-architecture.svg"
    alt: "Two-panel warm-parchment diagram showing (a) an AA-stacked Kitaev honeycomb spin liquid beneath a conventional s-wave superconductor coupled by vertical antiferromagnetic Kondo bonds J_K, contrasting the gauge-free four-state SC Fock room against the parity-doubled KSL room alongside the 8N Majorana covariance block structure and exact 4 plus 12 singlet-triplet Kondo Fock spectrum, and (b) the strict pairing triad separating Omega, F_i, and Delta_i across orthogonal Type A, Type B, and Mixed models above the period-(2,2) Klein-four unitary U_K4 showing why ferromagnetic and antiferromagnetic Kitaev layers remain unitarily equivalent in isolation but become physically inequivalent in a coupled bilayer"
    caption: "Architecture and symmetry structure of the Kitaev–superconductor bilayer: (a) stacking a Kitaev spin liquid beneath an $s$-wave superconductor via vertical Kondo exchange $+2J_K\\mathbf{S}_i\\cdot\\mathbf{s}_i$ joins two $\\mathrm{SO}(4)$ Majorana quartets into an $8N$-Majorana system whose Kondo Fock kernel $\\mathcal{T}(\\mathbf{Z})$ attracts exclusively inside the four-dimensional singlet sphere $S^3 \\cong \\mathrm{SU}(2)_R$ (eigenvalue $-\\tfrac{3}{4}$) while repelling all twelve triplet channels ($+\\tfrac{1}{4}$); (b) separating the dimensionless anomalous correlator $F_i = \\langle f_{i\\downarrow} f_{i\\uparrow}\\rangle$ from the energy-valued potential $\\Delta_i$ decouples Type A, Type B, and Mixed pairing from spin-liquid ansätze, while Kitaev's period-$(2,2)$ Klein-four unitary $U_{\\mathrm{K4}}$ proves that ferromagnetic ($K < 0$) and antiferromagnetic ($K > 0$) Kitaev layers cease to be unitarily equivalent once coupled to itinerant electrons."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 1 of a four-part series on Kitaev–superconductor bilayers: building the exact eight-Majorana SO(4) × SO(4) operator algebra and constrained kinematics, establishing the strict pairing triad (Omega, F_i, Delta_i) and orthogonal Type A / Type B / Mixed pairing taxonomy, deriving the exact 4 ⊕ 12 singlet–triplet Kondo Fock kernel and strong-Kondo disproof of uniform rescaling, and proving via Kitaev's period-(2,2) Klein-four unitary why ferromagnetic and antiferromagnetic Kitaev layers become physically inequivalent in a coupled bilayer."
---

Stack an electrically insulating Kitaev honeycomb spin liquid directly beneath a conventional $s$-wave superconductor, site atop site in $AA$ registry, and connect each vertical pair by local antiferromagnetic Kondo spin exchange $J_K$. At every honeycomb vertex $i$, two four-dimensional local rooms now stand directly one above the other. Downstairs in the Mott insulator, a physical spin-$1/2$ occupies only a two-dimensional room $\mathcal{H}_{\mathrm{spin},i} \cong \mathbb{C}^2$; representing its fractionalization into four Majorana fermions doubles that room into $\mathcal{F}_i^K = \mathcal{F}_{+,i}^K \oplus \mathcal{F}_{-,i}^K$, split by Kitaev's local parity $D_i = \gamma_i^x\gamma_i^y\gamma_i^z\gamma_i^0 = \pm 1$ into a physical spin doublet ($D_i = +1$) and an unphysical mirror gauge doublet ($D_i = -1$). Directly upstairs, a spinful conduction-electron site $\mathcal{F}_i^{\mathrm{SC}} \cong \mathbb{C}^4$ is *already* four-dimensional: its odd-occupancy half ($n_{f,i} = 1$) carries physical electron spin, while its even-occupancy half ($n_{f,i} \in \{0, 2\}$) carries physical charge and Cooper-pair fluctuations—with **zero unphysical states**.

Remarkably, both rooms are organized by the *exact same* six universal $\mathfrak{so}(4)$ generator matrices $(\mathsf{L}^a, \mathsf{R}^a)$. Turning the $4N$ spin-liquid Majoranas and $4N$ conduction-electron Majoranas into a unified $8N$-Majorana system exposes the exact symmetry structure of interlayer Kondo hybridization, separates three inequivalent physical pairing models from variational ansatz choices, and immediately pins down where exact operator algebra ends and unprojected mean-field approximation begins.

This four-part series develops the theoretical, bulk-phase, projection, real-space defect, and finite-temperature foundations of Kitaev–superconductor bilayers from first principles. Part 1 locks the exact $8N$-Majorana formalism, pairing taxonomy, Kondo Fock spectrum, and Klein-four symmetry breaking; Part 2 audits bulk $s$-wave phases against momentum-resolved instabilities and exact $D_j = +1$ Gutzwiller projection; Part 3 analyzes real-space vison–vortex conversion, discrete gauge-invariant topological winding, and lattice flux probes; and Part 4 maps the real-space vison–vortex trapping potential, mobile vortex de-pinning, quaternion core textures, and finite-temperature Pomeranchuk thermodynamics.

## 1. Eight-Majorana bilayer kinematics and four commuting $\mathfrak{su}(2)$ algebras {#eight-majorana-algebra}

On an $N$-site $AA$-stacked honeycomb lattice $\Lambda = (\mathcal{V}, \mathcal{E})$ in natural units $\hbar = k_B = 1$, the microscopic bilayer Hamiltonian acts on the exact physical Hilbert space $\mathcal{H}_{\mathrm{phys}} = (\mathbb{C}^2)^{\otimes N} \otimes \mathcal{F}_\Lambda^{\mathrm{SC}}$ as $H_{\mathrm{phys}} = H_{\mathrm{KSL}} + H_{\mathrm{SC}} + H_K$. Writing canonical spin-$1/2$ operators $S_i^a = \frac{1}{2}\sigma_i^a$ ($[S_i^a, S_j^b] = \mathrm{i}\delta_{ij}\epsilon_{abc}S_i^c$, $\mathbf{S}_i^2 = \frac{3}{4}\mathbf{1}$) and conduction-electron spins $\mathbf{s}_i = \frac{1}{2}f_i^\dagger \boldsymbol{\tau} f_i$ ($\boldsymbol{\tau}$ denoting $2\times 2$ electron-spin Pauli matrices), the three microscopic pieces are

$$
\begin{aligned}
H_{\mathrm{KSL}} &= K \sum_{\langle ij\rangle_a} S_i^a S_j^a - \kappa_{\mathrm{spin}} \sum_{\langle ijk\rangle} S_i^x S_j^y S_k^z \\
                 &= K_{\mathrm{Pauli}} \sum_{\langle ij\rangle_a} \sigma_i^a \sigma_j^a - \kappa_{\mathrm{Pauli}} \sum_{\langle ijk\rangle} \sigma_i^x \sigma_j^y \sigma_k^z, \\
H_0^{\mathrm{SC}} &= -t \sum_{\langle ij\rangle,\sigma}\bigl(f_{i\sigma}^\dagger f_{j\sigma} + \mathrm{H.c.}\bigr) - \mu \sum_{i\in\mathcal{V}}\bigl(n_{i\uparrow} + n_{i\downarrow} - \mathbf{1}\bigr), \\
H_K &= +2 J_K \sum_{i\in\mathcal{V}} \mathbf{S}_i \cdot \mathbf{s}_i = +J_K \sum_{i\in\mathcal{V}} \boldsymbol{\sigma}_i \cdot \mathbf{s}_i \qquad (J_K > 0).
\end{aligned}
$$

Here $K = 4 K_{\mathrm{Pauli}}$ and $\kappa_{\mathrm{spin}} = 8 \kappa_{\mathrm{Pauli}}$ connect canonical spin-$1/2$ and Pauli normalizations exactly, while the chiral three-spin sum runs over all $3N$ counter-clockwise honeycomb wedges (six per plaquette). In the zero-flux sector ($W_p = +1$), the chiral Haldane structure factor $g_H(\mathbf{k}) = \sin k_1 - \sin k_2 + \sin(k_2 - k_1)$ attains $|g_H(\pm\mathbf{K})| = \frac{3\sqrt{3}}{2}$, giving single-particle Dirac band edge $\Delta_{\mathrm{sp}} = \frac{3\sqrt{3}}{4}|\kappa_{\mathrm{spin}}| = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$ and full particle–hole excitation threshold $\Delta_K = 2\Delta_{\mathrm{sp}} = 12\sqrt{3}|\kappa_{\mathrm{Pauli}}|$ (distinguishing $\Delta_{\mathrm{sp}}$ from $\Delta_K$ avoids a classic factor-of-two gap mismatch). Because $2\mathbf{S}_i = \boldsymbol{\sigma}_i$, the Kondo coupling $J_K$ takes the *identical* numerical value in both spin-$1/2$ and Pauli normalizations: on a single isolated rung ($K = \kappa_{\mathrm{spin}} = t = 0$), the physical spin singlet sits at exact energy $-\frac{3}{2}J_K$ and the triplet at $+\frac{1}{2}J_K$.

To place both layers on an identical algebraic footing, assemble four Hermitian spin-liquid Majorana operators $\gamma_i = (\gamma_i^0, \gamma_i^x, \gamma_i^y, \gamma_i^z)^T$ ($\gamma_i^0 \equiv c_i$ matter, $\gamma_i^a \equiv b_i^a$ bond in Kitaev's 2006 notation) and four Hermitian conduction-electron Majoranas $d_i = (d_i^0, d_i^x, d_i^y, d_i^z)^T$ into an eight-component local spinor $\Gamma_i = (\gamma_i \mid d_i)^T$ satisfying $\{\Gamma_i^\mu, \Gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$. Following Coleman, Miranda, and Tsvelik (1993, 1994), define $d_i^\mu$ by the exact unitary bijection on $\mathcal{F}_i^{\mathrm{SC}} \cong \mathbb{C}^4$:

$$
\begin{aligned}
f_{i\uparrow} &= \frac{1}{2}\bigl(-d_i^0 + \mathrm{i} d_i^z\bigr), &\qquad
d_i^0 &= -\bigl(f_{i\uparrow} + f_{i\uparrow}^\dagger\bigr), &\qquad
d_i^z &= -\mathrm{i}\bigl(f_{i\uparrow} - f_{i\uparrow}^\dagger\bigr), \\
f_{i\downarrow} &= \frac{1}{2}\bigl(-d_i^y + \mathrm{i} d_i^x\bigr), &\qquad
d_i^y &= -\bigl(f_{i\downarrow} + f_{i\downarrow}^\dagger\bigr), &\qquad
d_i^x &= -\mathrm{i}\bigl(f_{i\downarrow} - f_{i\downarrow}^\dagger\bigr).
\end{aligned}
$$

Now recall the six orthonormal self-dual ($\star\mathsf{L}^a = +\mathsf{L}^a$) and anti-self-dual ($\star\mathsf{R}^a = -\mathsf{R}^a$) basis matrices of $\mathfrak{so}(4)$ under inner product $\langle \mathsf{A}, \mathsf{B}\rangle = \operatorname{Tr}(\mathsf{A}^T\mathsf{B})$, with $(\mathsf{L}^a)_{0,a} = -\frac{1}{2}$, $(\mathsf{R}^a)_{0,a} = +\frac{1}{2}$, and $(\mathsf{L}^a)_{bc} = (\mathsf{R}^a)_{bc} = -\frac{1}{2}\epsilon_{abc}$. Applying the quadratic quantization map $\hat{\mathcal{O}}_i^{(q)}(\mathsf{A}) \equiv \frac{\mathrm{i}}{4}q_i^T \mathsf{A} q_i$ independently to $q = \gamma$ and $q = d$ yields **four mutually commuting $\mathfrak{su}(2)$ algebras** on the $16$-state single-site space $\mathcal{F}_i^K \otimes \mathcal{F}_i^{\mathrm{SC}}$:

$$
\begin{aligned}
\hat{L}_i^a &= \hat{\mathcal{O}}_i^{(\gamma)}(\mathsf{L}^a) = P_{+,i}\!\left(\frac{\mathrm{i}}{2}\gamma_i^a\gamma_i^0\right), &\qquad
\hat{R}_i^a &= \hat{\mathcal{O}}_i^{(\gamma)}(\mathsf{R}^a) = -P_{-,i}\!\left(\frac{\mathrm{i}}{2}\gamma_i^a\gamma_i^0\right), \\
\hat{s}_i^a &= \hat{\mathcal{O}}_i^{(d)}(\mathsf{L}^a) = \frac{1}{2} f_i^\dagger \tau^a f_i, &\qquad
\hat{I}_i^a &= \hat{\mathcal{O}}_i^{(d)}(\mathsf{R}^a),
\end{aligned}
$$

where $P_{\pm,i} = \frac{1}{2}(\mathbf{1} \pm D_i)$ projects onto $D_i = \gamma_i^x\gamma_i^y\gamma_i^z\gamma_i^0 = \pm 1$, and $\hat{\mathbf{I}}_i$ is the physical Anderson–Nambu charge–pairing pseudospin:

$$
\begin{aligned}
\hat{I}_i^x + \mathrm{i}\hat{I}_i^y &= f_{i\downarrow} f_{i\uparrow}, &\qquad
\hat{I}_i^x - \mathrm{i}\hat{I}_i^y &= f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger, &\qquad
\hat{I}_i^z &= \frac{1}{2}\bigl(\mathbf{1} - n_{i\uparrow} - n_{i\downarrow}\bigr).
\end{aligned}
$$

This algebraic parallelism reveals the exact kinematic asymmetry between the two layers. Embedding $\mathcal{H}_{\mathrm{phys}}$ into the enlarged $8N$-Majorana space $\mathcal{F}_\Lambda^{\mathrm{tot}} = \mathcal{F}_\Lambda^K \otimes \mathcal{F}_\Lambda^{\mathrm{SC}}$ via the isometry $\iota = (\bigotimes_i \iota_{K,i}) \otimes \mathbf{1}_{\mathcal{F}_\Lambda^{\mathrm{SC}}}$ ($\iota^\dagger \iota = \mathbf{1}_{\mathcal{H}_{\mathrm{phys}}}$, $\iota\iota^\dagger = P_G \equiv \prod_i P_{+,i}$) defines the $*$-embedding $\pi_+(X) = \iota X \iota^\dagger$ and compression $\mathcal{C}(\widehat{X}) = \iota^\dagger \widehat{X} \iota$ on the parity-invariant algebra $\mathcal{B}_{\mathrm{inv}} = \{\widehat{X} \in \mathrm{Cl}^{\mathrm{even}}(8N) : [D_i, \widehat{X}] = 0\}$. Its kernel $\mathcal{I}_{\mathrm{unphys}} = \ker\mathcal{C}$ contains the entire spin-liquid right ideal ($\hat{R}_i^a \in \mathcal{I}_{\mathrm{unphys}}$, with Casimir $\hat{\mathbf{R}}_i^2 = \frac{3}{4}P_{-,i}$), whereas both superconducting $\mathfrak{su}(2)$ sectors embed faithfully with zero redundancy ($\hat{\mathbf{s}}_i^2 = \frac{3}{4}P_{\mathrm{odd},i}$ and $\hat{\mathbf{I}}_i^2 = \frac{3}{4}P_{\mathrm{even},i}$ partition the full physical electronic Fock space).

## 2. The strict pairing triad and three orthogonal pairing models {#pairing-triad-models}

A recurring source of dimensional drift, sign errors, and hidden Hamiltonian mutations in Bogoliubov–de Gennes (BdG) bilayer calculations is using a single symbol $\Delta_i$ interchangeably for a Majorana covariance entry, a dimensionless Cooper-pair amplitude, and an energy-valued pairing potential. We therefore enforce a **strict pairing triad** across every analytical derivation and numerical solver:

1. **Majorana covariance $\Omega$ (dimensionless):** the $8N\times 8N$ real skew-symmetric matrix $\Omega_{pq} = \mathrm{i}\langle \Gamma^p \Gamma^q - \delta_{pq}\mathbf{1}\rangle$ ($\Omega^T = -\Omega$, $\mathbf{1}_{8N} + \mathrm{i}\Omega \succeq 0$) characterizing any even Gaussian state $\rho_G$. Its diagonal $4\times 4$ blocks hold $\mathsf{V}_i^K = \Omega_{\gamma_i,\gamma_i}$ and $\mathsf{V}_i^{\mathrm{SC}} = \Omega_{d_i,d_i}$; its horizontal blocks hold the Kitaev bond covariances $\mathsf{U}_{ij}^K = \Omega_{\gamma_i,\gamma_j}$ (containing link scalars $u_{ij}^a$ and matter bonds $v_{ij}$); and its vertical interlayer blocks hold the real $4\times 4$ hybridization matrices $\mathbf{Z}_i \equiv \Omega_{\gamma_i,d_i}$, with $(\mathbf{Z}_i)_{\mu\nu} = \langle \mathrm{i}\gamma_i^\mu d_i^\nu\rangle$.
2. **Anomalous pair expectation $F_i$ (dimensionless):** the state-based local $s$-wave pairing correlator extracted directly from $\Omega_{d_i,d_i}$,
   $$
   F_i \equiv \langle f_{i\downarrow} f_{i\uparrow}\rangle = \langle \hat{I}_i^x + \mathrm{i}\hat{I}_i^y\rangle = \frac{1}{4}\bigl\langle \mathsf{R}^x + \mathrm{i}\mathsf{R}^y,\, \Omega_{d_i,d_i}\bigr\rangle,
   \qquad
   |F_i| \le \frac{1}{2}.
   $$
3. **Pairing potential $\Delta_i$ (energy units):** the local coupling entering the quadratic BdG Hamiltonian with a uniform leading minus sign so that a winding potential $\Delta_i = |\Delta_i|e^{+\mathrm{i}m_v\theta_i}$ locks the equilibrium correlator phase to $\arg F_i = +m_v\theta_i$:
   $$
   \begin{aligned}
   H_\Delta + H_\mu &= -\sum_{i\in\mathcal{V}}\bigl(\Delta_i f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger + \Delta_i^* f_{i\downarrow} f_{i\uparrow}\bigr) - \mu \sum_{i\in\mathcal{V}}\bigl(n_{i\uparrow} + n_{i\downarrow} - \mathbf{1}\bigr) \\
                    &= \sum_{i\in\mathcal{V}}\bigl(-2\operatorname{Re}\Delta_i\,\hat{I}_i^x - 2\operatorname{Im}\Delta_i\,\hat{I}_i^y + 2\mu\,\hat{I}_i^z\bigr).
   \end{aligned}
   $$

Separating $F_i$ from $\Delta_i$ makes three physically inequivalent superconducting realizations completely transparent:

| Pairing Model | Microscopic Realization | Self-Consistency & Counterterm | Symmetry & Physical Regime |
| --- | --- | --- | --- |
| **Type A (Proximity)** | Stiff external 3D superconducting substrate | $\Delta_i = \Delta_{\mathrm{ext},i}$ held fixed; zero pairing counterterm | Breaks $\mathrm{U}(1)_{\mathrm{EM}} \to \mathbb{Z}_2^F$ explicitly; supplies source work $\partial e^{(A)}/\partial\Delta_0 = -2\operatorname{Re} F_i$ and keeps a weak pairing tail at large $J_K$ |
| **Type B (Intrinsic)** | Attractive onsite Hubbard monolayer $-g_{\mathrm{SC}}\sum_i n_{i\uparrow}n_{i\downarrow}$ ($g_{\mathrm{SC}} > 0$) | $\Delta_i = g_{\mathrm{SC}} F_i$; counterterm $+\sum_i |\Delta_i|^2 / g_{\mathrm{SC}}$ | Preserves microscopic $\mathrm{U}(1)_{\mathrm{EM}}$; allows complete Kondo destruction of pairing ($\Delta_i \to 0$) and captures core pair-breaking back-reaction |
| **Mixed (Hybrid)** | Intrinsic attractive monolayer on a proximity substrate | $\Delta_i = \Delta_{\mathrm{ext},i} + g_{\mathrm{SC}} F_i$; counterterm $+\sum_i |\Delta_i - \Delta_{\mathrm{ext},i}|^2 / g_{\mathrm{SC}}$ | Explicit phase pinning via $\Delta_{\mathrm{ext},i}$ combined with self-consistent core amplitude depletion |

Two exact analytical facts govern Type B already in the decoupled ($J_K = 0$) limit. First, rewriting $-\mu_B(n_i - \mathbf{1}) - g_{\mathrm{SC}} n_{i\uparrow}n_{i\downarrow} = -\tilde{\mu}(n_i - \mathbf{1}) - g_{\mathrm{SC}}(n_{i\uparrow}-\frac{1}{2}\mathbf{1})(n_{i\downarrow}-\frac{1}{2}\mathbf{1}) - \frac{1}{4}g_{\mathrm{SC}}\mathbf{1}$ with shifted chemical potential $\tilde{\mu} = \mu_B + \frac{1}{2}g_{\mathrm{SC}}$ exposes an exact staggered $\mathrm{SU}(2)_\eta$ pseudospin symmetry at half filling ($\tilde{\mu} = 0$, generated by $\eta^+ = \sum_{i\in A}f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger - \sum_{i\in B}f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger$), making uniform $s$-wave superconductivity strictly degenerate with sublattice charge-density-wave order unless $\tilde{\mu} \neq 0$. Second, at the Dirac semimetal point $\mu = 0$, the linearly vanishing honeycomb density of states $\rho_{\mathrm{SC}}(E) = |E|/(\pi\sqrt{3}t^2)$ keeps the particle–particle bubble finite, requiring a finite critical attraction $g_{\mathrm{SC}} > g_c^{\mathrm{Dirac}} = 2t / W_3(-1) = 2t/\langle |f(\mathbf{k})|^{-1}\rangle_{\mathbf{k}} \approx 2.23105\,t$ for spontaneous onsite pairing.

Crucially, **pairing-model selection must remain strictly orthogonal to spin-liquid variational ansätze and gauge-frame choices**. Coupling an algorithmic flag such as releasing the phase of $\mathbf{Z}_i$ to dynamic updates of $\Delta_i$ silently mutates a Type A proximity Hamiltonian into a Mixed Hamiltonian, invalidating cross-model energetic comparisons. Keeping $(\Omega, F_i, \Delta_i)$ explicit and validating Type A, Type B, and Mixed independently eliminates that trap completely.

## 3. Exact $4 \oplus 12$ singlet–triplet Kondo kernel and strong-Kondo disproof of rescaling {#singlet-triplet-kernel}

Evaluating the canonical spin-supported Kondo vertex $\widehat{H}_{K,i}^{(0)} = +2 J_K \hat{\mathbf{L}}_i \cdot \hat{\mathbf{s}}_i = -\frac{J_K}{8}\sum_a (\gamma_i^T\mathsf{L}^a\gamma_i)(d_i^T\mathsf{L}^a d_i)$ in an arbitrary Gaussian state separates into a spin-Hartree contraction $+2 J_K \langle\hat{\mathbf{L}}_i\rangle\cdot\langle\hat{\mathbf{s}}_i\rangle$ plus the interlayer Fock exchange functional

$$
\begin{aligned}
E_{K,i}^{\mathrm{Fock}}[\mathbf{Z}_i] &= \frac{J_K}{4}\bigl\langle \mathbf{Z}_i,\, \mathcal{T}(\mathbf{Z}_i)\bigr\rangle,
\qquad
\mathcal{T}(\mathbf{Z}) \equiv \sum_{a\in\{x,y,z\}} \mathsf{L}^a \mathbf{Z} \mathsf{L}^a.
\end{aligned}
$$

Using the diagonal adjoint Casimir $\mathcal{C}_{\mathrm{adj}}(\mathbf{Z}) = -\sum_a [\mathsf{L}^a, [\mathsf{L}^a, \mathbf{Z}]] = \frac{3}{2}\mathbf{Z} + 2\mathcal{T}(\mathbf{Z})$ on $\mathbb{R}^4 \otimes \mathbb{R}^4 \cong 4\cdot\mathbf{0} \oplus 4\cdot\mathbf{1}$ proves an exact orthogonal spectral decomposition of the $16$-dimensional hybridization space:

$$
\begin{aligned}
\mathbb{R}^{4\times 4} &= \mathcal{V}_{\mathrm{sing}}^{(4)} \oplus \mathcal{V}_{\mathrm{trip}}^{(12)},
\qquad
\mathcal{T}\big|_{\mathcal{V}_{\mathrm{sing}}^{(4)}} = -\frac{3}{4}\,\mathrm{id},
\qquad
\mathcal{T}\big|_{\mathcal{V}_{\mathrm{trip}}^{(12)}} = +\frac{1}{4}\,\mathrm{id}, \\
E_{K,i}^{\mathrm{Fock}}[\mathbf{Z}_i] &= -\frac{3 J_K}{16}\|\mathbf{Z}_{i,s}\|_F^2 + \frac{J_K}{16}\|\mathbf{Z}_{i,t}\|_F^2,
\end{aligned}
$$

where $\mathcal{V}_{\mathrm{sing}}^{(4)} = \operatorname{span}\{\mathbf{1}_4, 2\mathsf{R}^x, 2\mathsf{R}^y, 2\mathsf{R}^z\} \cong \mathbb{R}_{\ge 0}\times S^3$ is the four-dimensional quaternionic commutant of $\{\mathsf{L}^a\}$. Antiferromagnetic Kondo coupling ($J_K > 0$) therefore attracts *exclusively* inside the spin-singlet three-sphere $S^3 \cong \mathrm{SU}(2)_R$ and repels all twelve spin-triplet channels. In unprojected Hubbard–Stratonovich mean-field theory ($\mathrm{HS}+\lambda$), coupling $\mathbf{Z}_i$ to the superconducting Nambu field leaks a spurious gauge polarization into the spin-liquid mirror sector; adding the Karush–Kuhn–Tucker (KKT) counter-torque $+\sum_i \boldsymbol{\lambda}_i\cdot\hat{\mathbf{R}}_i$ restores first-moment neutrality $\langle\hat{\mathbf{R}}_i\rangle = \mathbf{0}$ via a min–max saddle over $(\mathbf{Z}_s, u, v, \Delta)$ versus $(\mathbf{Z}_t, \boldsymbol{\lambda})$.

Yet exact operator algebra imposes **two sharp epistemic guardrails** on this unprojected saddle before any phase diagram is computed:

- **Three-object separation and open lift ambiguity:** On $\mathcal{H}_{\mathrm{phys}}$, the canonical spin-supported Kondo vertex ($\eta = 0$) and Kitaev's single-pair lift ($\eta = -1$), $\widehat{H}_{K,i}^{(\eta)} = +2J_K(\hat{\mathbf{L}}_i + \eta\hat{\mathbf{R}}_i)\cdot\hat{\mathbf{s}}_i \in \pi_+(H_{K,i}) + \mathcal{I}_{\mathrm{unphys}}$, produce *identical* physics after Gutzwiller projection $P_G$. Before projection, however, they differ by $+2\eta J_K \hat{\mathbf{R}}_i\cdot\hat{\mathbf{s}}_i \in \mathcal{I}_{\mathrm{unphys}}$, and Elitzur's theorem (1975) guarantees $\langle\mathbf{Z}_i\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ identically. The physical operator $H_{\mathrm{phys}}$, its enlarged-space lift $H_{\mathrm{ext}}$, and the gauge-fixed auxiliary Hamiltonian $H_{\mathrm{MF}}$ must therefore never be conflated.
- **Strong-Kondo disproof of empirical rescaling:** Perturbing around the exact physical product of local Kondo singlets ($t, |K_{\mathrm{Pauli}}|, \Delta_0 \ll J_K$, with $K_0 \equiv |K_{\mathrm{Pauli}}| = |K|/4$) versus the auxiliary Gaussian $\mathrm{HS}+\lambda$ saddle yields four irreconcilable exact-to-Gaussian ratios:
  $$
  \begin{aligned}
  e_{\mathrm{phys}}(J_K) &= -\frac{3}{2}J_K - \frac{t^2}{2J_K} - \frac{3K_0^2}{8J_K} - \frac{\kappa_{\mathrm{Pauli}}^2}{2J_K} + \frac{5K_0 t^2}{12J_K^2} + \mathcal{O}(J_K^{-3}), \\
  f_{\mathrm{HS}}(J_K) &= -\frac{3}{4}J_K - \frac{t^2}{J_K} + \mathcal{O}(J_K^{-2}),
  \qquad
  F_{\mathrm{phys}}^{(A)} = \frac{2t^2\Delta_0}{9J_K^3} = \frac{1}{8}\,F_{\mathrm{MF}}^{(A)}.
  \end{aligned}
  $$
  The leading Kondo energy is underestimated by $2\times$, the kinetic $\mathcal{O}(t^2/J_K)$ energy is *overestimated* by $2\times$ (ratio $1/2$), the $\mathcal{O}(K_0^2/J_K)$ Kitaev energy vanishes identically in Gaussian $\mathrm{HS}+\lambda$ (ratio $\infty$), and the Type A proximity pairing tail is overestimated by $8\times$ (ratio $1/8$). **No uniform factor-of-two rescaling can repair unprojected mean-field theory**—motivating the exact finite-cluster projection audit in Part 2.

## 4. Exact period-$(2,2)$ Klein-four symmetry $U_{\mathrm{K4}}$ and FM versus AFM bilayer inequivalence {#klein-four-inequivalence}

On a bipartite honeycomb lattice, it is tempting to claim that reversing the Kitaev coupling sign ($K \mapsto -K$) is a trivial sublattice symmetry via $\mathbf{S}_{i\in B} \mapsto -\mathbf{S}_{i\in B}$. That naive inversion is **algebraically illegal**: negating all three spin components reverses the $\mathfrak{su}(2)$ commutator, leaving a defect $[-S^x, -S^y] - \mathrm{i}(-S^z) = \mathrm{i}\sigma^z$ of operator norm $1$ (verified to $< 10^{-15}$).

The genuine unitary equivalence of the *isolated* pure Kitaev layer is Kitaev's proper $\mathrm{SO}(3)$ **period-$(2,2)$ Klein-four unitary** $U_{\mathrm{K4}} = \bigotimes_j \sigma_j^{g_j}$ on any even-dimension periodic honeycomb torus (or open lattice), assigning $g_j \in \{\mathbf{1}, x, y, z\}$ on cell $(n_1, n_2) \bmod 2$ for sublattices $(A, B)$ as

$$
(0,0) \mapsto (\mathbf{1}, x), \qquad
(0,1) \mapsto (z, y), \qquad
(1,0) \mapsto (y, z), \qquad
(1,1) \mapsto (x, \mathbf{1}).
$$

Every local $\pi$-rotation preserves $[S_j^a, S_j^b] = \mathrm{i}\epsilon_{abc}S_j^c$ identically, flips all three Kitaev bond sums simultaneously ($U_{\mathrm{K4}} H_a U_{\mathrm{K4}}^\dagger = -H_a$ for $a \in \{x, y, z\}$), and leaves the chiral three-spin term strictly **invariant** ($U_{\mathrm{K4}} H_\kappa U_{\mathrm{K4}}^\dagger = +H_\kappa$) because every oriented corner equals $-\frac{\mathrm{i}}{2}$ times the commutator of two reversed bonds—verified directly across the full $2^8 = 256$-dimensional spin Hilbert space of the $2\times 2$ torus to $< 10^{-13}$.

Crucially, **this unitary equivalence fails completely once the Kitaev layer is Kondo-coupled to conduction electrons ($J_K \neq 0, t \neq 0$):**

- **Spin-only rotation breaks Kondo isotropy:** Acting with $U_{\mathrm{K4}}$ on the localized spins alone preserves one spin component and negates the other two at every nontrivial site (sign sum $-1$), transforming isotropic $2J_K\mathbf{S}_j\cdot\mathbf{s}_j$ into a site- and component-anisotropic exchange.
- **Joint $\mathrm{SU}(2)$ rotation twists electron hopping into spin–orbit coupling:** Accompanying $U_{\mathrm{K4}}$ with matching local $\mathrm{SU}(2)$ electron spin rotations $U_j^{\mathrm{SC}} \in \{\mathbf{1}_2, -\mathrm{i}\tau^x, -\mathrm{i}\tau^y, -\mathrm{i}\tau^z\}$ ($\det U_j^{\mathrm{SC}} = +1$) leaves both isotropic Kondo exchange $H_K$ and onsite singlet pairing $H_\Delta$ strictly invariant, *but* maps spin-independent electron hopping $-t f_i^\dagger f_j$ into bond-dependent pure spin-flip $\mathrm{SU}(2)$ spin–orbit hopping $U_i^{\mathrm{SC}\dagger} U_j^{\mathrm{SC}} = \pm\mathrm{i}\tau^x$ ($z$-bonds), $\pm\mathrm{i}\tau^y$ ($x$-bonds), and $\pm\mathrm{i}\tau^z$ ($y$-bonds)—strictly traceless to $< 10^{-14}$ on every bond.

The physical consequence appears immediately at second order in weak Kondo coupling ($J_K \ll \Delta_{2v}$). Because exact flux conservation $[H_{\mathrm{KSL}}, W_p] = 0$ forces the connected KSL spin susceptibility to vanish strictly beyond nearest neighbors (Baskaran, Mandal, and Shankar 2007), integrating out the spin liquid via Schrieffer–Wolff perturbation theory generates a gauge-invariant static electronic interaction:

$$
\begin{aligned}
\Delta H_{\mathrm{eff}}^{\mathrm{SC},(2)}
&= +3 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) \sum_i n_{i\uparrow} n_{i\downarrow}
   - \frac{3}{2} J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) \sum_i n_i \\
&\quad - 4 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{NN}}(0) \sum_{\langle ij\rangle_a} s_i^a s_j^a.
\end{aligned}
$$

Virtual spin flips always generate a *repulsive* onsite Hubbard shift $\Delta U_{\mathrm{eff}}^{\mathrm{onsite}} = +3J_K^2\chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) > 0$ that opposes onsite $s$-wave pairing, whereas the nearest-neighbor compass coupling $J_{\mathrm{comp}}^{\mathrm{eff}} = -4J_K^2\chi_{\mathrm{KSL}}^{\mathrm{NN}}(0)$ reverses sign cleanly between ferromagnetic ($K < 0$, $\chi_{\mathrm{KSL}}^{\mathrm{NN}}(0) > 0$, favoring transverse nearest-neighbor spin-triplet pairing) and antiferromagnetic ($K > 0$, $\chi_{\mathrm{KSL}}^{\mathrm{NN}}(0) < 0$, favoring nearest-neighbor singlet and longitudinal triplet channels) Kitaev hosts. Ferromagnetic and antiferromagnetic Kitaev bilayers are therefore distinct physical models that must be analyzed separately.

| Result | Epistemic Status | Verification Anchor |
| --- | --- | --- |
| $8N$-Majorana $\mathrm{SO}(4)_K \times \mathrm{SO}(4)_{\mathrm{SC}}$ algebra, pairing triad, and $4 \oplus 12$ Kondo Fock spectrum | Proved exact operator & matrix theorems | Explicit $16\times 16$ CAR matrices & symbolic checks ($< 10^{-14}$) |
| Period-$(2,2)$ Klein-four $U_{\mathrm{K4}}$ invariance of pure KSL & breaking in coupled bilayer | Proved exact finite-lattice theorems | Full $2^8 = 256$-state spin check ($< 10^{-13}$) & $\mathrm{SU}(2)$ hopping trace ($< 10^{-14}$) |
| Weak-Kondo trace-out $\Delta H_{\mathrm{eff}}^{\mathrm{SC},(2)}$ & strong-Kondo ratios $(2, \frac{1}{2}, \infty, \frac{1}{8})$ | Controlled exact physical asymptotics | Exact Schrieffer–Wolff & $N = 2, 4, 6$ full-flux ED cross-checks |
| Unprojected $\mathrm{HS}+\lambda$ saddle & Kondo lift choice ($\eta = 0$ vs. $\eta = -1$) | Conditional Gaussian MF / open methodological hypothesis | Adjudicated strictly via $D_j = +1$ projection in Part 2 |

With the $8N$-Majorana kinematics, orthogonal pairing models, and symmetry guardrails locked, Part 2 maps the bulk $s$-wave bilayer phase diagram and subjects every unprojected phase boundary to momentum-resolved finite-$\mathbf{q}$ stability and exact Gutzwiller projection audits.

## References

- Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982.
- Coleman, P., Miranda, E., and Tsvelik, A. M. (1993), *Possible realization of odd-frequency pairing in heavy fermion compounds*, Phys. Rev. Lett. **70**, 2960–2963.
- Coleman, P., Miranda, E., and Tsvelik, A. M. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact results for spin dynamics and fractionalization in the Kitaev model*, Phys. Rev. Lett. **98**, 247201.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- Choi, W., Klein, P. W., Rosch, A., and Kim, Y. B. (2018), *Topological superconductivity in the Kondo–Kitaev model*, Phys. Rev. B **98**, 155123.
- Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.

---

**Series navigation:** **Part 1 (this post)** · [Part 2: Bulk s-Wave Phases, RPA & Projection](./kslsc-part2-bulk-swave-phases-rpa-and-projection.html) · [Part 3: Vison–Vortex Conversion & Winding](./kslsc-part3-vison-vortex-conversion-and-winding.html) · [Part 4: Vison Trapping & Finite-T Thermodynamics](./kslsc-part4-vison-trapping-and-finite-temperature.html) · *Companion series:* [Majorana sc-MFT Part 1: SO(4) Spin Representations](./scmft-part1-so4-spin-representations.html) · [Majorana sc-MFT Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html).
