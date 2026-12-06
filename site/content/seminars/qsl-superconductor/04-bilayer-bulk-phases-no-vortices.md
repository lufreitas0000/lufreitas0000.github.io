---
id: "qsl-sc-bilayer-bulk-phases"
track_id: "qsl-superconductor"
title: "Kitaev–Superconductor Bilayers: Bulk Phases Without Vortices"
subtitle: "Two four-state SO(4) rooms and three universality regimes, exact FM vs. AFM bilayer inequivalence, Type-A vs. Type-B pairing and the five-axis mean-field threshold hierarchy, exact D_j = +1 Gutzwiller projection and Jastrow sign repair, Kondo–Mott Yang 2-RDM Wick failure, and 56-channel momentum-resolved RPA stability"
order: 40
visible: true
module_mode: "standalone"
evidence_status: "verified-note"
revised_at: "2026-12"
prerequisites: "Second quantization, BCS superconductivity, the Kitaev honeycomb spin liquid, and the four-Majorana SO(4) parton representation."
conventions: "Natural units hbar = k_B = 1; AA-stacked honeycomb bilayer with canonical spin-1/2 operators S_j^a = sigma_j^a / 2 and electron spins s_j^a = (1/2) f_j^dag tau^a f_j. Kitaev exchange K_spin = 4 K_Pauli (ferromagnetic K_Pauli = -1 corresponds to K_spin = -4; positive Pauli unit K_0 = |K_Pauli| = 1, milli-exchange mK_0 = 10^{-3} K_0, hopping t = 1). Chiral three-spin coupling obeys kappa_spin = 8 kappa_Pauli = -8 kappa_solver for the same counterclockwise oriented corner (Dirac gap Delta_sp(K) = 6 sqrt(3) |kappa_Pauli|). Antiferromagnetic Kondo coupling H_K = +2 J_K sum_j S_j . s_j = +J_K sum_j sigma_j . s_j carries identical J_K > 0 in spin-1/2 and Pauli normalizations. Strict pairing triad separates covariance Omega, anomalous correlator F_j = <f_{j,dn} f_{j,up}>, and energy-valued pairing potential Delta_j in H_Delta = -sum_j (Delta_j f_{j,up}^dag f_{j,dn}^dag + H.c.)."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "superconductivity"
  - "gutzwiller-projection"
  - "rpa"
  - "quantum-spin-liquids"
keywords:
  - "Kitaev-superconductor bilayer bulk phases"
  - "SO(4) four-state rooms"
  - "FM vs AFM Kitaev bilayer inequivalence"
  - "Gutzwiller projection ladder"
  - "Jastrow sign repair"
  - "Kondo-Mott Yang 2-RDM Wick breakdown"
  - "momentum-resolved RPA stability"
  - "canted Kondo-SDW M1 stripe"
related_modules:
  - "qsl-sc-problem-statement-and-geometries"
  - "qsl-sc-review-aasen2020-and-defects"
  - "qsl-sc-side-by-side-layers"
  - "qsl-sc-bilayer-with-vortices"
source_links:
  - label: "Coleman, Miranda & Tsvelik, Phys. Rev. B 49, 8955 (1994)"
    url: "https://doi.org/10.1103/PhysRevB.49.8955"
  - label: "Seifert, Meng & Vojta, Phys. Rev. B 97, 085118 (2018)"
    url: "https://arxiv.org/abs/1710.09381"
  - label: "de Farias et al., Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Pedrocchi, Chesi & Loss, Phys. Rev. B 84, 165414 (2011)"
    url: "https://arxiv.org/abs/1105.4573"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-fig1-two-rooms-and-regimes.svg"
    alt: "Two-panel physics illustration showing (a) a three-dimensional AA-stacked honeycomb bilayer with an s-wave superconducting layer above a Kitaev honeycomb spin liquid linked by Kondo rungs, and (b) a phase diagram across Kondo coupling J_K and hole doping showing the deconfined bilayer, flux-melted Kondo-singlet insulator, and doped heavy-Fermi-liquid metal"
    caption: "Architecture and bulk regime map of the $AA$-stacked Kitaev–superconductor bilayer: (a) an $s$-wave superconducting layer coupled via vertical Kondo rungs $J_K$ above a Kitaev honeycomb spin liquid; (b) competing scales divide the $(J_K, -\\mu)$ plane into a deconfined topological bilayer, a flux-melted Kondo-singlet insulator, and a doped heavy-Fermi-liquid metal."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qs-m4-bilayer-bulk-projection-and-rpa.png"
    alt: "Three-panel warm-parchment figure showing (a) unprojected mean-field boundary wetting vs bulk critical Kondo thresholds, (b) exact N=4 Gutzwiller projection showing Gaussian VAP wrong-sign Kitaev bond repaired by two-parameter physical exponential Jastrow alongside Kondo-Mott Yang 2-RDM Wick failure, and (c) dipolar spin-1/2 local parity leakage versus octupolar spin-3/2 zero-loss isometry"
    caption: "Bulk thresholds, exact physical projection, and dipolar vs. octupolar kinematics: (a) five-axis unprojected mean-field threshold ordering from bearded ($1.58\\,K_0$) and zigzag ($2.70\\,K_0$) edge wetting through Type-B+H ($2.77\\,K_0$), Type-B ($2.79\\,K_0$), and Type-A ($2.97\\,K_0$) first-order crossings up to the bulk spinodal ($3.52\\,K_0$); (b) on $N = 4$ ($J_K = 3.0$), Gaussian VAP produces a wrong-sign antiferromagnetic Kitaev bond ($-0.040$) that a two-parameter physical Jastrow flips back to $+0.107$ (exact ED $+0.115$), while Kondo–Mott double-occupancy suppression breaks Gaussian Wick factorization of the physical Yang 2-RDM by $550\\%\\text{–}9{,}826\\%$; (c) exact dipolar spin-$1/2$ leakage parabola $\\ell_j = \\frac{1}{2} - 2|\\mathbf{m}_j|^2$ contrasted against zero-loss isometric projection in the fine-tuned quadrupolar $j_{\\mathrm{eff}} = 3/2$ model."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "A self-contained seminar on vortex-free bulk phases of AA-stacked Kitaev–superconductor bilayers: building intuition from two stacked SO(4) four-state rooms, proving FM vs. AFM bilayer inequivalence and the breakdown of naive mean-field rescaling, auditing exact D_j = +1 Gutzwiller projection, physical Jastrow sign repair, and Kondo–Mott Yang 2-RDM Wick failure, and classifying bulk stability and doped M1-stripe instabilities with 56-channel momentum-resolved RPA."
---

Before introducing vortices or visons into a two-dimensional Kitaev–superconductor bilayer, we must first understand the **translation-invariant bulk ground state**. That problem turns out to be an extraordinary laboratory for testing theoretical tools: exact operator symmetries, strong-coupling asymptotics, exact finite-cluster Gutzwiller projection, and 56-channel auxiliary-Majorana random-phase approximation ($\mathrm{RPA}$) all meet on the same lattice—and expose sharp places where unprojected mean-field intuition fails unless corrected directly inside the physical Hilbert space.

Throughout this standalone module we keep every claim labeled by its exact epistemic warrant: **proved exact theorems**, **exact finite-cluster diagonalization and strict variational bounds**, **conditional unprojected mean-field diagnostics**, and **open thermodynamic conjectures**.

## 1. Two four-state $\mathrm{SO}(4)$ rooms and three bulk regimes {#so4-rooms-and-regimes}

Picture each site $j$ of the $AA$-stacked honeycomb bilayer as **two four-state rooms stacked vertically** (Figure 1a), linked by local antiferromagnetic Kondo exchange $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ $= +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$ ($J_K > 0$):

- **Bottom room (Kitaev Mott insulator):** Physically each site is only a two-state spin-$\tfrac{1}{2}$ ($\mathcal{H}_{\mathrm{spin},j} \cong \mathbb{C}^2$). Splitting $\boldsymbol{\sigma}_j$ into four Hermitian Majoranas $\gamma_j = (c_j, b_j^x, b_j^y, b_j^z)^T$ enlarges the local Hilbert space to four states, $\mathcal{F}_j^K = \mathcal{F}_{+,j}^K \oplus \mathcal{F}_{-,j}^K$. The even-parity half ($D_j = b_j^x b_j^y b_j^z c_j = +1$) is the exact physical spin doublet generated by $\hat{\mathbf{L}}_j$; the odd-parity half ($D_j = -1$) is an unphysical mirror doublet governed by an independent $\mathrm{SU}(2)_R$ parton gauge algebra $\hat{\mathbf{R}}_j$.
- **Top room (superconducting electrons):** Directly above sits a spinful conduction electron site $f_{j\sigma}$ ($\sigma \in \{\uparrow, \downarrow\}$). Its physical Fock space $\mathcal{F}_j^{\mathrm{SC}} \cong \mathbb{C}^4$ is *already* four-dimensional with **zero unphysical states**: odd occupancy ($n_j = 1$) carries the physical spin $\mathbf{s}_j$, while even occupancy ($n_j \in \{0, 2\}$) carries charge and Cooper pairs.

Using the exact Coleman–Miranda–Tsvelik bijection (Coleman, Miranda & Tsvelik 1994) to rewrite $(f_{j\uparrow}, f_{j\downarrow})$ as four electron Majoranas $d_j = (d_j^0, d_j^x, d_j^y, d_j^z)^T$ packs both rooms into one eight-Majorana local spinor $\Gamma_j = (\gamma_j \mid d_j)^T$. Remarkably, **both layers obey the exact same six $\mathfrak{so}(4)$ generator matrices** $(\mathsf{L}^a, \mathsf{R}^a)$ (`[Exact theorem]`): the left ideal generates physical spin in both rooms, while the right ideal generates unphysical $\mathrm{SU}(2)_R$ gauge transformations in the spin liquid and physical Anderson charge/pair pseudospin $\hat{I}_j^a$ in the superconductor.

### Microscopic Hamiltonian, pairing ensembles, and FM vs. AFM inequivalence

In natural units $\hbar = k_B = 1$ with Pauli exchange unit $K_0 = |K_{\mathrm{Pauli}}| = -K_{\mathrm{Pauli}} = 1$ ($K_{\mathrm{spin}} = 4 K_{\mathrm{Pauli}} = -4$) and hopping $t = 1$, the exact physical Hamiltonian on $\mathcal{H}_{\mathrm{phys}} = \mathcal{H}_{\mathrm{spin}} \otimes \mathcal{F}^{\mathrm{SC}}$ reads

$$
\begin{aligned}
H_{\mathrm{phys}} &= H_{\mathrm{KSL}} + H_{\mathrm{SC}} + H_K, \\
H_{\mathrm{KSL}} &= K_{\mathrm{Pauli}} \sum_{\langle ij\rangle_a} \sigma_i^a \sigma_j^a
  - \kappa_{\mathrm{Pauli}} \sum_{\langle ijk\rangle_{\mathrm{cyc}}} \sigma_i^a \sigma_j^c \sigma_k^b, \\
H_K &= +2 J_K \sum_{j} \mathbf{S}_j \cdot \mathbf{s}_j
  = +J_K \sum_{j} \boldsymbol{\sigma}_j \cdot \mathbf{s}_j.
\end{aligned}
$$

Two exact microscopic distinctions must be stated before running any approximation:

- **Type-A (proximity) vs. Type-B (intrinsic attractive-Hubbard) superconductivity (`[Exact]`):** We distinguish the dimensionless covariance $\Omega$, the local anomalous correlator $F_j \equiv \langle f_{j\downarrow} f_{j\uparrow}\rangle$ ($|F_j| \le \frac{1}{2}$), and the pairing energy $\Delta_j$ in $H_\Delta = -\sum_j(\Delta_j f_{j\uparrow}^\dagger f_{j\downarrow}^\dagger + \mathrm{H.c.})$. A **Type-A** substrate imposes $\Delta_j = \Delta_0$ externally, explicitly breaking $U(1)_{\mathrm{EM}} \to \mathbb{Z}_2^F$ with source derivative $\partial e^{(A)}/\partial\Delta_0 = -2\operatorname{Re} F_j$. By contrast, a **Type-B** attractive-Hubbard monolayer $H_{\mathrm{SC}}^{(B)} = H_0^{\mathrm{SC}}(\mu_B)$ $- U_{\mathrm{SC}}\sum_j n_{j\uparrow} n_{j\downarrow}$ ($U_{\mathrm{SC}} > 0$) preserves $U(1)_{\mathrm{EM}}$ microscopically, possesses an exact staggered $\mathrm{SU}(2)_\eta$ pseudospin degeneracy between $s$-wave pairing and sublattice charge order at half filling $\tilde{\mu} = \mu_B + \frac{1}{2}U_{\mathrm{SC}} = 0$, and requires $U_{\mathrm{SC}} > U_c^{\mathrm{Dirac}} \approx 2.237\,t$ to open a BCS gap at the neutral Dirac point.
- **Ferromagnetic vs. antiferromagnetic Kitaev bilayers are physically distinct (`[Exact theorem]`):** For an isolated Kitaev monolayer ($J_K = 0$), Kitaev's four-cell Klein-four $\pi$-rotation $U_{\mathrm{K4}} = \bigotimes_j \sigma_j^{g_j}$ maps ferromagnetic ($K_{\mathrm{Pauli}} < 0$) onto antiferromagnetic ($K_{\mathrm{Pauli}} > 0$) exchange at fixed chiral term $\kappa_{\mathrm{Pauli}} \mapsto +\kappa_{\mathrm{Pauli}}$. Once $J_K, t \neq 0$, this duality breaks: rotating only local spins renders $H_K$ site- and axis-anisotropic, while rotating both layers jointly turns uniform hopping into bond-dependent $\mathrm{SU}(2)$ spin-orbit hopping. Integrating out the gapped spin liquid at second order in $J_K$ generates a repulsive onsite Hubbard shift $+3 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) n_{j\uparrow} n_{j\downarrow}$ alongside a nearest-neighbor compass exchange $-4 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{NN}}(0)\sum_{\langle ij\rangle_a} s_i^a s_j^a$ whose sign flips cleanly between FM and AFM Kitaev hosts.

### Three bulk universality regimes

Across Kondo coupling $J_K$ and chemical potential $\mu$, exact kinematics organize the vortex-free bilayer into three regimes:

1. **Weak Kondo ($J_K \ll \Delta_{2v}, \Delta_{\mathrm{SC}}$) — Deconfined Intact-Flux Bilayer (`Ising` $\boxtimes$ `sVec`):** Because every spin operator $\sigma_j^\alpha$ creates a gapped two-vison pair ($\Delta_{2v} \approx 0.26\,K_0$), the two sheets decouple adiabatically at weak $J_K$ with intact bulk flux ($\langle W_p\rangle \to +1$), topological entanglement entropy $\gamma_{\mathrm{TEE}} = \ln 2$, and chiral central charge $c_- = \frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{solver}})$ $= -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ (`[Exact perturbative stability]`).
2. **Strong Kondo ($J_K \gg K_0, t, \Delta_0$) near half filling — Flux-Melted Kondo-Singlet Insulator (`sVec`, $c_- = 0$):** Local antiferromagnetic singlets bind with exact atomic energy $-\frac{3}{2}J_K$ per site (`[Exact]`), pin one electron per site ($n_j \to 1$), suppress Cooper-pair off-diagonal long-range order ($\lambda_0^{\mathrm{Yang}} \to 0$), melt plaquette flux ($\langle W_p\rangle \to 0$) through exact $+J_K/2$ inter-flux matrix elements, and open a singlet-breaking parity gap $\Delta E_{\mathrm{phys}} \sim 2 J_K$.
3. **Strong Kondo + Heavy Hole Doping (Type B, $\mu \lesssim -1.43\,K_0$, $J_K = 3.2\,K_0$) — Heavy-Fermi-Liquid Metal & $M_1$-Stripe:** Pulling electrons away from half filling melts the self-consistent $s$-wave gap ($\Delta_{\mathrm{SC}} \to 0$) and forms a heavy-Fermi-liquid Fermi surface—resembling the fractionalized-Fermi-liquid competition of Kitaev–Kondo lattices (Seifert, Meng & Vojta 2018)—that nests at $\mathbf{q}^* = M_1, M_2$ in unprojected mean-field theory (`[Conditional MF]`; survival under exact projection remains an `[Open conjecture]`).

## 2. Five-axis mean-field hierarchy and why naive rescaling fails {#mf-hierarchy-and-rescaling}

Before comparing unprojected mean-field results against exact physical states, two subtle calibration pitfalls must be cleared out of the way.

First, apparent discrepancies across unprojected `HS+λ` mean-field studies collapse completely once **five control axes** are matched: Hamiltonian normalization, transition criterion (linear spinodal vs. first-order crossing vs. edge wetting), symmetry sector (`I4`, `2Rz`, `2Ry`), pairing ensemble (Type A, Type B, Type B + Hartree), and projection status. At the baseline control point ($K_0 = t = 1$, $\mu = -0.60$, $\kappa_{\mathrm{solver}} = 0.15$, $\Delta_0 = 0.60$), the unprojected bulk thresholds obey the strict ordering shown in Figure 2a (`[Conditional MF]`):

$$
J_K^{\mathrm{1st,B+H}}(2.7685)
< J_K^{\mathrm{1st,B}}(2.7882)
< J_K^{\mathrm{1st,B,2Rz}}(2.8627)
< J_K^{\mathrm{1st,A}}(2.9682)
< J_K^{\mathrm{1st,A,2Rz}}(3.0413)
< J_c^{\mathrm{bulk}}(3.5248),
$$

while open-boundary ribbons wet strictly earlier along under-coordinated dangling edges (`1.5837 K_0` bearded $z=1$ < `2.6976 K_0` zigzag $z=2$ < `3.5248 K_0` bulk).

Second, **can one simply halve unprojected mean-field critical couplings to predict physical lattice transitions?** On a single isolated rung ($K = t = 0$, $N = 1$), exact $D = +1$ diagonalization yields Kondo singlet energy $-\frac{3}{2} J_K$ and exact level crossing $J_K^* = \frac{2}{3}\sqrt{\mu^2 + \Delta_0^2}$ (`0.5657` at $\mu = -0.6, \Delta_0 = 0.6$), whereas constrained Gaussian `HS+λ` mean-field theory gives $-\frac{3}{4} J_K$ and $J_K^{*,\mathrm{MF}} = \frac{4}{3}\sqrt{\mu^2 + \Delta_0^2}$ (`1.1314`)—an exact factor of $2$ caused by $50\%$ local parity leakage (`[Exact]`). However, **exact strong-Kondo asymptotics disprove any universal rescaling on the lattice** (`[Exact]`): once $t, K \neq 0$, exact-to-Gaussian ratios split by observable across $(2, \frac{1}{2}, \infty, \frac{1}{8})$ for Kondo binding, hopping renormalization, virtual $O(K^2/J_K)$ Kitaev bond energy (absent in Gaussian theory), and higher-order correlations. Physical crossover physics must therefore be audited directly inside $\mathcal{H}_{\mathrm{phys}}$.

## 3. Exact $D_j = +1$ Gutzwiller projection, Jastrow sign repair, and Wick breakdown {#gutzwiller-projection-ladder}

Projecting an enlarged $8N$-Majorana Gaussian parent $|\Phi\rangle$ onto $\mathcal{H}_{\mathrm{phys}}$ via $P_G|\Phi\rangle = \bigl(\prod_j \frac{1+D_j}{2}\bigr)|\Phi\rangle$ obeys five exact operator theorems (cross-checked to $< 10^{-13}$ between Pfaffian subset-sum oracles, enlarged-Fock Jordan–Wigner projectors, and full-flux sparse ED on $N = 1, 2, 4, 6$):

1. **Positive-Casimir duality (`[Exact]`):** On every site, $\hat{\mathbf{G}}_j^2 = \hat{\mathbf{R}}_j^2 = \frac{3}{4} P_{-,j}$ and $\hat{\mathbf{S}}_j^2 = \hat{\mathbf{L}}_j^2 = \frac{3}{4} P_{+,j}$. Enforcing $\langle\hat{\mathbf{G}}_j\rangle = \mathbf{0}$ only centers the unphysical shadow; a maximally mixed unphysical doublet still has $\langle\hat{\mathbf{G}}_j\rangle = \mathbf{0}$ with $100\%$ leakage.
2. **Exact $50\%$ local Gaussian leakage (`[Exact]`):** For any Gaussian parent, local parity leakage obeys $\ell_j = \frac{1}{2} - 2|\mathbf{m}_j|^2 + 2|\mathbf{q}_j|^2$ (Figure 2c), locking every unpolarized, gauge-neutral Gaussian spin-liquid parent to $\ell_j = \frac{1}{2}$ on every site and obeying $\max_j \ell_j \le 1 - w \le \min(1, \sum_j \ell_j)$.
3. **Elitzur's exact selection rule (`[Exact]`):** Because $\{\mathbf{Z}_j, D_j\} = 0$, bare hybridization vanishes identically in every physical state, $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ (Elitzur 1975).
4. **Zero-weight parity obstructions (`[Exact]`):** Nonzero local weight ($1 - \ell_j = \frac{1}{2}$) does not guarantee nonzero global weight $w = \langle\Phi|P_G|\Phi\rangle$. On a two-site dimer with $\chi = (-1,+1,+1,+1)$, on the uniform PBC four-site torus (Pedrocchi, Chesi & Loss 2011), and on half of the eight dangling-bond vacua of the six-site open hexagon, global parity interference forces $w \equiv 0$ identically.
5. **Essential inter-flux mixing at finite $J_K$ (`[Exact]`):** On the six-site open hexagon, $+J_K \sigma_0^z s_0^z$ couples exact $W_p = +1$ and $W_p = -1$ spin states with matrix element **$+J_K/2$**. Freezing $W_p = +1$ in fixed-flux ED misses `+0.350 K_0/site` at $J_K = 1.5$ and **`+2.293 K_0/site`** at $J_K = 3.0$.

Evaluating the full projection ladder on $N = 2$ and $N = 4$ (2D APBC torus, $\dim = 2{,}048$ per parity sector) uncovers three striking physical lessons (Figure 2b):

- **Fixed-parent PAV inversions (`[Exact finite-N]`):** Simply projecting unprojected mean-field saddles (`PAV`) sits far above exact ED (`+1.546 K_0/site` error at $J_K = 3.0$ on $N = 4$ Type A) and inverts energy ordering—on $N = 4$ Type B at $J_K = 3.0$, modulated parents that beat uniform `I4` unprojected by `264–344 mK_0/site` collapse under $P_G$ to near-zero fidelity (`0.0000` and `0.0509`) while `I4` wins projected by `597–932 mK_0/site`.
- **Gaussian VAP suffers a universal wrong-sign Kitaev bond (`[Variational bound]`):** Re-optimizing the 10-parameter symmetric Gaussian parent *after* projection (`VAP`) strictly improves over all four PAV controls on `31/33` benchmark rows and collapses the `I4`/`2Rz` split to `<= 3.4e-4 K_0/site` for $J_K \ge 3.0$. Yet **projected Gaussian VAP universally predicts the wrong antiferromagnetic sign** for the Kitaev bond across the entire Kondo-singlet regime (`-0.040` vs. exact ED `+0.115` on $N = 4$ Type A, $J_K = 3.0$), because residual intersite correlations in a projected fermionic Gaussian state are dictated by Pauli antisymmetry.
- **Two-parameter physical exponential Jastrow repairs the sign everywhere (`[Variational bound]`):** Acting strictly inside $\mathcal{H}_{\mathrm{phys}}$ with the zero-leakage Jastrow correlator (Capello et al. 2005)

$$
|\Psi_{\mathrm{VAP+J}}\rangle = \exp\bigl(\eta_K B_K + \eta_J B_{\mathrm{Kondo}}\bigr)\, P_G|\Phi_{\mathrm{VAP}}\rangle,
\qquad
B_K = \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha\sigma_j^\alpha,
\qquad
B_{\mathrm{Kondo}} = \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j,
$$

stays strictly variational on `33/33` rows, **flips $100\%$ of Kondo-regime Kitaev bonds back to the positive ferromagnetic ED sign** (`+0.107` vs. ED `+0.115` at $N = 4, J_K = 3.0$), recovers **`98.9%–99.9%`** ($N = 2$) and **`84.6%–97.1%`** ($N = 4$) of the ED–VAP energy gap for $J_K \ge 2.5$, and at weak $J_K \in \{0.5, 1.0, 1.5\}$ captures **`73.1%–79.3%`** of the exact second-order perturbative shift (`-0.0314673 J_K^2 K_0/site`).

Two further exact non-Gaussian diagnostics set sharp limits on mean-field pair correlators:

- **Kondo–Mott breakdown of Gaussian Wick factorization (`550%–9,826%`):** Comparing the exact physical Yang pair 2-RDM $C_{ij} = \langle f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger f_{j\downarrow} f_{j\uparrow}\rangle$ (Yang 1962) against its Gaussian Wick approximation $C_{\mathrm{Wick}}$ shows exact agreement ($< 10^{-15}$) in Type A at $J_K = 0$. Once local Kondo singlets suppress double occupancy ($\langle n_{j\uparrow} n_{j\downarrow}\rangle \to 0$), the physical Yang eigenvalue collapses to $\lambda_0^{\mathrm{Yang}} = 0.0036\text{–}0.0383$ while $C_{\mathrm{Wick}}$ remains stuck at the uncorrelated $\frac{1}{4}$ floor—failing by **`550%–9,826%`** in Frobenius norm!
- **Type-B exact particle-number switching and spin-$3/2$ contrast:** Under $H_{\mathrm{SC}}^{(B)}$ ($[H_{\mathrm{phys}}^{(B)}, \hat{N}_e] = 0$), exact $N = 4$ ED switches from $N_e = 6$ ($J_K \le 2.0$) to $N_e = 4$ ($J_K = 3.0$), leaving `0.075–0.101 K_0/site` of doublon correlation energy beyond a grand-canonical BCS Gaussian parent at $J_K = 0$. By contrast, in the fine-tuned quadrupolar $j_{\mathrm{eff}} = 3/2$ octupolar Kondo bilayer (de Farias et al. 2020), the conserved local parity projector $Q_v = (\mathbf{1} + \hat{v}_j)/2$ and physical projector $\mathcal{P}_j = (\mathbf{1} + D_j)/2$ satisfy the exact isometric projection identity $Q_v \mathcal{P}_j Q_v = \frac{1}{2} Q_v$ (Figure 2c), removing dipolar leakage completely ($0\%$ loss) and activating hybridization at $J_c = 0^+$ with mixed odd-frequency pairing.

## 4. 56-channel momentum-resolved $\mathrm{RPA}(\mathbf{q})$ and the doped $M_1$-stripe {#rpa-and-m1-stripe}

To test whether uniform bulk phases spontaneously break translation symmetry or form Fulde–Ferrell–Larkin–Ovchinnikov (FFLO) pairing in unprojected mean-field theory, we evaluate the full 56-channel static random-phase approximation $\mathrm{RPA}(\mathbf{q})$ (checked to $\le 2.7 \times 10^{-9}$ against independent $\Gamma$ and $M_3$ finite-difference, $C_3$, inversion, and Hessian–Jacobian oracles) alongside unconstrained 4- and 8-site supercells (`[Conditional MF]`):

- **Baseline Kondo sweeps and $\kappa = 0$ equilibrium are strictly uniform with zero primary linear FFLO instability:** Neither the decoupled KSL+SC state ($u = 1$) nor the uniform strong-Kondo `I4` singlet insulator ($u = 0$) softens at any finite wavevector $\mathbf{q} \neq 0$. Setting $\kappa = 0$ creates only a tiny `-3.33 mK_0` (`-0.10%`) Dirac-cone preemption at $\mathbf{q}^* \approx (\pi/4, 0)$ on the metastable superheated decoupled spinodal (`3.331` vs. `3.335 K_0`), well above the uniform first-order transition. Across all sampled Type-B equilibrium roots, the clamped pairing Stoner criterion stays strictly positive (`>= +0.242` decoupled, `>= +0.5656` condensed), ruling out a primary linear finite-$\mathbf{q}$ pairing instability.
- **Doped Type-B heavy-Fermi-liquid metal ($\mu \in [-1.60, -1.43]$, $J_K = 3.2$) forms a canted $M_1$-stripe with induced $\pi$-staggered PDW:** Releasing all 16 components of $\mathbf{Z}_j$ and complex $\Delta_j$ exposes a mesh-converged ($L_k = 12, 18, 24$) instability at $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$. Full complex KKT solutions on 4- and 8-site supercells converge to machine precision (`res <= 4.4e-16`) at `-1.942 mK_0/site` ($L_k = 12$) and `-1.988 mK_0/site` ($L_k = 18$) below uniform `2Rz`, exhibiting gauge-invariant period-2 alternating in-plane spins ($\langle S_j^y\rangle = \mp 0.0379$, $\langle s_j^y\rangle = \mp 0.0233$), uniform out-of-plane canting, and an induced sublattice- and stripe-staggered pair-density-wave modulation (`(+1, -1, -1, +1)` site signs, $|\Delta_j| = 0.02232\,K_0$, zero spatial average). Global $U(1)$ rotation makes all $\Delta_j$ purely real with unchanged free energy (`<= 8.9e-16`), and continuous-BZ off-mesh sampling lowers the spectral minimum from `0.0377` to `0.00665 K_0`, calling for denser self-consistent meshes before claiming a bulk gap.
- **Exact gauge-artifact filtering and open beyond-mean-field question:** Apparent $M_3$ checkerboard solutions ($\mathbf{Z}_2 = -\mathbf{Z}_0$) are eliminated cleanly as pure local $\mathrm{SU}(2)_{\mathrm{gauge}}$ re-labelings by testing site-local quaternion recovery across ranks `1..4` (`[Exact algebraic filter]`). Because finite-cluster $D_j = +1$ projection penalizes modulated parents strongly, testing whether the doped $M_1$-stripe Kondo–SDW + staggered PDW survives exact projection in multi-leg DMRG or projected VMC remains an explicit **`[Open conjecture]`**.

| Bulk Diagnostic | Quantitative Outcome | Epistemic Status |
| --- | --- | --- |
| **FM vs. AFM Kitaev bilayer** | Physically inequivalent once $J_K, t \neq 0$; $O(J_K^2)$ compass exchange flips sign | Proved exact symmetry theorem |
| **Naive $1/2$ rescaling of MF $J_c$** | Refuted on lattice; exact-to-Gaussian ratios split as $(2, \frac{1}{2}, \infty, \frac{1}{8})$ | Proved exact strong-Kondo asymptotics |
| **Gaussian VAP vs. VAP+Jastrow ($N = 4, J_K = 3$)** | VAP wrong-sign bond `-0.040` repaired to `+0.107` (ED `+0.115`); `84.6%–97.1%` gap recovery | Exact finite-$N$ ED & strict variational bound |
| **Physical Yang 2-RDM vs. Gaussian Wick** | Exact $\lambda_0^{\mathrm{Yang}} = 0.0036\text{–}0.0383$ vs. Wick floor `0.25` (`550%–9,826%` error) | Exact finite-$N$ diagnostic |
| **Baseline uniform phases & $\kappa = 0$ RPA** | Zero primary linear FFLO; Type-B pairing Stoner criterion `>= +0.242` | Conditional unprojected MF (`RPA(q)`) |
| **Doped Type-B $M_1$-stripe ($\mu \in [-1.60, -1.43]$)** | `-1.988 mK_0/site` below uniform `2Rz`, $|\Delta_j| = 0.02232\,K_0$, off-mesh $E_{\min} = 0.00665\,K_0$ | Conditional MF (post-projection survival open) |

## 5. References {#references}

- Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704.
- Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982.
- Coleman, P., Miranda, E., and Tsvelik, A. M. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982.
- Capello, M., Becca, F., Fabrizio, M., Sorella, S., and Tosatti, E. (2005), *Variational description of Mott insulators*, Phys. Rev. Lett. **94**, 026406.
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414.
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110.
