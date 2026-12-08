---
id: "qsl-sc-bilayer-bulk-phases"
topic_code: "KSL-SC-201"
track_id: "qsl-superconductor"
title: "Bilayer Bulk Phases & Projection"
subtitle: "Dual SO(4) Majorana rooms, FM vs. AFM inequivalence, five-axis mean-field thresholds, exact Gutzwiller–Jastrow benchmarks, and 56-channel static RPA"
order: 60
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-research-deep-dives"
sequence_title: "Bilayer Probes & Solvable Quartet Models"
sequence_index: 1
sequence_total: 4
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: "qsl-sc-side-by-side-layers"
conventions: "Natural units $\\hbar = k_B = 1$; $AA$-stacked honeycomb bilayer with spin-$1/2$ operators $S_j^a = \\sigma_j^a/2$, electron spins $s_j^a = \\frac{1}{2}f_j^\\dagger\\tau^a f_j$, and Coleman–Miranda–Tsvelik Majorana bijection $f_{j\\uparrow} = \\frac{1}{2}(d_j^0 - \\mathrm{i}d_j^z)$, $f_{j\\downarrow} = \\frac{1}{2}(d_j^y - \\mathrm{i}d_j^x)$. Kitaev exchange $K_{\\mathrm{spin}} = 4K_{\\mathrm{Pauli}}$ ($K_{\\mathrm{Pauli}} = -1$, unit $K_0 = 1$, hopping $t = 1$), chiral coupling $H_\\kappa = -\\kappa_{\\mathrm{Pauli}}\\sum \\sigma_i^a\\sigma_j^c\\sigma_k^b$ ($\\kappa_{\\mathrm{spin}} = 8\\kappa_{\\mathrm{Pauli}}$, $\\Delta_{\\mathrm{sp}}(\\mathbf{K}) = 6\\sqrt{3}|\\kappa_{\\mathrm{Pauli}}|$, $c_- = -\\frac{1}{2}\\operatorname{sgn}(\\kappa_{\\mathrm{Pauli}})$), and antiferromagnetic Kondo coupling $H_K = 2J_K\\sum_j \\mathbf{S}_j \\cdot \\mathbf{s}_j = J_K\\sum_j \\boldsymbol{\\sigma}_j \\cdot \\mathbf{s}_j$ ($J_K > 0$)."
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
  - "qsl-sc-side-by-side-layers"
  - "qsl-sc-bilayer-with-vortices"
  - "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
source_links:
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Coleman, Miranda & Tsvelik, Phys. Rev. B 49, 8955 (1994)"
    url: "https://arxiv.org/abs/cond-mat/9305017"
  - label: "Capello et al., Phys. Rev. Lett. 94, 026406 (2005)"
    url: "https://arxiv.org/abs/cond-mat/0403430"
  - label: "Pedrocchi, Chesi & Loss, Phys. Rev. B 84, 165414 (2011)"
    url: "https://arxiv.org/abs/1105.4573"
  - label: "Seifert, Meng & Vojta, Phys. Rev. B 97, 085118 (2018)"
    url: "https://arxiv.org/abs/1710.09381"
  - label: "de Farias et al., Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-fig1-two-rooms-and-regimes.svg"
    alt: "Two-panel physics illustration showing (a) a three-dimensional AA-stacked honeycomb bilayer with an s-wave superconducting layer above a Kitaev honeycomb spin liquid linked by Kondo rungs, and (b) a phase diagram across Kondo coupling J_K and hole doping."
    caption: "Architecture and bulk regime map of the $AA$-stacked Kitaev–superconductor bilayer: (a) an $s$-wave superconducting layer coupled via vertical Kondo rungs $J_K$ above a Kitaev honeycomb spin liquid; (b) competing scales divide the $(J_K, -\\mu)$ plane into a deconfined topological bilayer, a flux-melted Kondo-singlet insulator, and a doped heavy-Fermi-liquid metal."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qs-m4-bilayer-bulk-projection-and-rpa.png"
    alt: "Three-panel synthesis showing (a) unprojected mean-field boundary wetting vs bulk critical Kondo thresholds, (b) exact N=4 Gutzwiller projection showing Gaussian VAP wrong-sign Kitaev bond repaired by exponential Jastrow alongside Kondo-Mott Yang 2-RDM Wick failure, and (c) dipolar spin-1/2 local parity leakage versus octupolar spin-3/2 zero-loss isometry."
    caption: "Bulk mean-field thresholds, exact physical projection, and dipolar vs. octupolar kinematics: (a) five-axis unprojected mean-field threshold ordering from bearded ($1.58\\,K_0$) and zigzag ($2.70\\,K_0$) edge wetting through Type-B+H ($2.77\\,K_0$), Type-B ($2.79\\,K_0$), and Type-A ($2.97\\,K_0$) first-order crossings up to the bulk spinodal ($3.52\\,K_0$); (b) on $N = 4$ ($J_K = 3.0$), Gaussian VAP produces a wrong-sign antiferromagnetic Kitaev bond ($-0.040$) that a two-parameter physical Jastrow flips back to $+0.107$ (exact ED $+0.115$), while Kondo–Mott double-occupancy suppression breaks Gaussian Wick factorization of the physical Yang 2-RDM; (c) dipolar spin-$1/2$ leakage parabola $\\ell_j = \\frac{1}{2} - 2|\\mathbf{m}_j|^2$ contrasted against zero-loss isometric projection in the quadrupolar $j_{\\mathrm{eff}} = 3/2$ model (momentum-resolved RPA $M_1$-stripe vs. $M_3$ gauge-copy geometry is shown separately in KSL-SC-201-F03)."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/gallery/feed/kslsc-side5-stripe-vs-gauge.svg"
    alt: "Two-panel schematic contrasting (a) the genuine period-2 M1 = (pi, 0) canted Kondo-SDW and staggered PDW stripe against (b) the spurious M3 = (pi, pi) local SU(2) gauge copy."
    caption: "Filtering physical RPA instabilities from local gauge copies in the doped Type-B heavy metal: (a) the period-2 $M_1 = (\\pi, 0)$ stripe carries genuine alternating in-plane spin canting and staggered pairing $\\pm\\Delta$ that cannot be removed by local $\\mathrm{SU}(2)$ rotations; (b) the $M_3 = (\\pi, \\pi)$ pattern flips only auxiliary hybridization signs $\\pm Z_0$ while leaving every physical bond and flux uniform."
    kind: "labeled-svg"
    max_width: "440px"
    placement: "fullwidth-bottom"
summary: "Establishes the translation-invariant bulk physics of AA-stacked Kitaev–superconductor bilayers: dual SO(4) Majorana algebras, FM vs. AFM inequivalence, five-axis KKT mean-field thresholds, exact Gutzwiller–Jastrow sign repair and Wick failure, and 56-channel static RPA."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "majorana-clifford"
  - "z2-vison"
  - "gutzwiller-projection"
  - "elitzur-gauge-redundancy"
  - "gaussian-wick"
  - "kkt-kinks"
  - "klein-duality"
  - "octupolar-kondo"
---

What bulk ground state emerges when a conventional $s$-wave superconductor sits directly atop a Kitaev spin liquid ($AA$-stacked honeycomb bilayer) before any vortices are threaded? Answering that translation-invariant question brings exact $\mathrm{SO}(4)$ operator symmetries, strong-coupling asymptotics, exact finite-cluster Gutzwiller projection, and 56-channel auxiliary-Majorana random-phase approximation ($\mathrm{RPA}$) onto the same lattice—cleanly separating proved theorems and variational bounds from conditional unprojected mean-field effects and open conjectures.

## 1. Two four-state $\mathrm{SO}(4)$ rooms and three bulk regimes {#so4-rooms-and-regimes}

Each site $j$ of the $AA$-stacked honeycomb bilayer pairs **two four-state Majorana rooms vertically** (KSL-SC-201-F01a), linked by local antiferromagnetic Kondo exchange $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$ ($J_K > 0$):

- **Bottom room (Kitaev Mott insulator):** Splitting $\boldsymbol{\sigma}_j$ into four Hermitian Majoranas $\gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T \equiv (c_j, b_j^x, b_j^y, b_j^z)^T$ (bridging the sitewide $\gamma_j^\mu$ basis of `KSL-SC-101`–`102` to the $(c_j, b_j^a)$ shorthand) enlarges $\mathcal{H}_{\mathrm{spin},j} \cong \mathbb{C}^2$ to $\mathcal{F}_j^K = \mathcal{F}_{+,j}^K \oplus \mathcal{F}_{-,j}^K$. The even-parity half ($D_j = b_j^x b_j^y b_j^z c_j = \gamma_j^x\gamma_j^y\gamma_j^z\gamma_j^0 = +1$) realizes the physical spin doublet via $\hat{\mathbf{L}}_j$, whereas $D_j = -1$ is an unphysical mirror doublet acted on by $\mathrm{SU}(2)_R$ gauge generators $\hat{\mathbf{R}}_j$.
- **Top room (superconducting electrons):** The conduction site $f_{j\sigma}$ has physical Fock space $\mathcal{F}_j^{\mathrm{SC}} \cong \mathbb{C}^4$ with zero unphysical states. Using the exact Coleman–Miranda–Tsvelik (1994) bijection

$$
f_{j\uparrow} = \frac{1}{2}(d_j^0 - \mathrm{i}d_j^z),
\qquad
f_{j\downarrow} = \frac{1}{2}(d_j^y - \mathrm{i}d_j^x),
$$

maps nearest-neighbor spin-singlet hopping onto $(\mathrm{i}t/2)\,d_i^T (2\mathsf{R}^z) d_j$ and packs both rooms into $\Gamma_j = (\gamma_j \mid d_j)^T$. Both layers share the identical six $\mathfrak{so}(4) \cong \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ generator matrices $(\mathsf{L}^a, \mathsf{R}^a)$ (`[Exact theorem]`): $\mathsf{L}^a$ generates physical spin on both sheets, while $\mathsf{R}^a$ generates unphysical gauge flips in the KSL and physical Anderson charge/pair pseudospin $\hat{I}_j^a$ in the SC.

### Microscopic Hamiltonian, pairing ensembles, and FM vs. AFM inequivalence

In natural units $\hbar = k_B = 1$ with Pauli unit $K_0 = |K_{\mathrm{Pauli}}| = -K_{\mathrm{Pauli}} = 1$ ($K_{\mathrm{spin}} = -4$) and hopping $t = 1$, the physical Hamiltonian on $\mathcal{H}_{\mathrm{phys}} = \mathcal{H}_{\mathrm{spin}} \otimes \mathcal{F}^{\mathrm{SC}}$ reads

$$
\begin{aligned}
H_{\mathrm{phys}} &= H_{\mathrm{KSL}} + H_{\mathrm{SC}} + H_K, \\
H_{\mathrm{KSL}} &= K_{\mathrm{Pauli}} \sum_{\langle ij\rangle_a} \sigma_i^a \sigma_j^a
  - \kappa_{\mathrm{Pauli}} \sum_{\langle ijk\rangle_{\mathrm{cyc}}} \sigma_i^a \sigma_j^c \sigma_k^b,
\end{aligned}
$$

with $H_K = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$. Two exact microscopic distinctions govern every calculation:

- **Type-A (proximity) vs. Type-B (intrinsic attractive-Hubbard) superconductivity (`[Exact]`):** Separating covariance $\Omega$, local anomalous pair amplitude $F_j \equiv \langle f_{j\downarrow} f_{j\uparrow}\rangle$ ($|F_j| \le \frac{1}{2}$), and pairing field $\Delta_j$ in $H_\Delta = -\sum_j(\Delta_j f_{j\uparrow}^\dagger f_{j\downarrow}^\dagger + \mathrm{H.c.})$ distinguishes fixed proximity **Type A** ($\Delta_j = \Delta_0$, source derivative $\partial e^{(A)}/\partial\Delta_0 = -2\operatorname{Re} F_j$) from intrinsic **Type B** ($H_{\mathrm{SC}}^{(B)} = H_0^{\mathrm{SC}}(\mu_B) - U_{\mathrm{SC}}\sum_j n_{j\uparrow} n_{j\downarrow}$, possessing exact staggered $\mathrm{SU}(2)_\eta$ symmetry at half filling $\tilde{\mu} = \mu_B + \frac{1}{2}U_{\mathrm{SC}} = 0$ and neutral honeycomb Dirac gap threshold $U_c^{\mathrm{Dirac}} = 2t/\langle|f(\mathbf{k})|^{-1}\rangle_{\mathrm{BZ}} \approx 2.231\,t$).
- **Ferromagnetic vs. antiferromagnetic Kitaev bilayers are physically distinct (`[Exact theorem]`):** For $J_K = 0$, Kitaev's four-sublattice Klein duality $U_{\mathrm{K4}} = \bigotimes_j \sigma_j^{g_j}$ maps FM ($K_{\mathrm{Pauli}} < 0$) onto AFM ($K_{\mathrm{Pauli}} > 0$) exchange at fixed $\kappa_{\mathrm{Pauli}}$. Once $J_K, t \neq 0$, this equivalence fails: rotating only spins makes $H_K$ site-anisotropic, while rotating both layers transforms uniform hopping into spin-orbit hopping. Integrating out the gapped KSL at $O(J_K^2)$ generates $+3 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) n_{j\uparrow} n_{j\downarrow} - 4 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{NN}}(0)\sum_{\langle ij\rangle_a} s_i^a s_j^a$, whose compass sign flips cleanly between FM and AFM hosts.

<details class="tufte-sidenote" id="sn-kslsc201-klein" markdown="1">
<summary>Wiki · Klein four-sublattice duality</summary>

The $2 \times 2$ four-sublattice spin rotation $U_{\mathrm{K4}}$ maps FM onto AFM Kitaev exchange in an isolated honeycomb sheet, but fails as a bilayer symmetry once uniform electronic hopping $t$ and Kondo rungs $J_K$ lock the two layers together. <span class="glossary-wiki-planned" data-glossary-term="klein-duality" data-wiki-slug="klein-duality">Concept Wiki note planned</span>

</details>

### Three bulk universality regimes

Across $(J_K, \mu)$, exact kinematics organize the vortex-free bilayer into three bulk regimes (KSL-SC-201-F01b):

1. **Weak Kondo ($J_K \ll \Delta_{2v}, \Delta_{\mathrm{SC}}$) — Deconfined Intact-Flux Bilayer (`Ising` $\boxtimes$ `sVec`):** Because every spin operator excites a gapped two-vison pair ($\Delta_{2v} \approx 0.263\,K_0$), the sheets decouple adiabatically with intact bulk flux ($\langle W_p\rangle \to +1$), $\gamma_{\mathrm{TEE}} = \ln 2$, and chiral central charge $c_- = -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ (reversing to $+\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ under the opposite cyclic bond orientation) (`[Exact perturbative stability]`).
2. **Strong Kondo ($J_K \gg K_0, t, \Delta_0$) near half filling — Flux-Melted Kondo-Singlet Insulator (`sVec`, $c_- = 0$):** Local singlets bind with atomic energy $-\frac{3}{2}J_K$ per site (`[Exact]`), pin $n_j \to 1$, suppress Cooper-pair off-diagonal order ($\lambda_0^{\mathrm{Yang}} \to 0$), and melt plaquette flux ($\langle W_p\rangle \to 0$) via $+J_K/2$ inter-flux matrix elements.
3. **Strong Kondo + Heavy Hole Doping (Type B, $\mu \lesssim -1.43\,K_0$, $J_K = 3.2\,K_0$) — Heavy-Fermi-Liquid Metal & $M_1$-Stripe:** Hole doping melts $\Delta_{\mathrm{SC}} \to 0$ and creates a heavy Fermi surface—resembling Kitaev–Kondo lattices (Seifert, Meng and Vojta 2018)—that nests at $M_1, M_2$ in unprojected mean field (`[Conditional MF]`; survival under exact $D_j = +1$ projection remains an `[Open conjecture]`).

## 2. Five-axis KKT mean-field hierarchy and why naive rescaling fails {#mf-hierarchy-and-rescaling}

Decoupling $H_K$ in constrained Majorana mean-field theory yields a Karush–Kuhn–Tucker min–max saddle point ($\min_{u,v,\hat{\zeta},\Delta}\max_{\boldsymbol{\lambda}} f_{\mathrm{HS}}$) over auxiliary parameters whose thresholds align once **five control axes** are fixed: Hamiltonian normalization, transition type (spinodal vs. first-order crossing vs. edge wetting), symmetry sector of the $4\times 4$ Majorana representation ($\mathbf{1}_4$ isotropic identity sector, $2\mathsf{R}^z$ time-reversal-even spin-singlet hopping/chemical-potential sector, and $2\mathsf{R}^y$ spin-singlet $s$-wave pairing sector in the CMT basis), pairing ensemble (Type A, Type B, Type B + Hartree), and projection status. Notice the structural analytical cautions in Gaussian `HS`+$\lambda$ theory: Kitaev bond softening generates a first-order transition before the bulk spinodal, and unpolarized Gaussian states enforce $50\%$ local leakage prior to projection.

<details class="tufte-sidenote" id="sn-kslsc201-kkt" markdown="1">
<summary>Wiki · Degenerate $T=0$ projectors &amp; KKT kinks</summary>

Zero-temperature gap closings and Lagrange gauge constraints generate non-smooth Danskin kinks and parity switches along KKT mean-field trajectories. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

At the baseline control slice ($K_0 = t = 1$, $\mu = -0.60$, $|\kappa_{\mathrm{Pauli}}| = 0.15$ with $c_- = -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$, $\Delta_0 = 0.60$), unprojected bulk thresholds obey the strict ordering in KSL-SC-201-F02a (`[Conditional MF]`):

$$
\begin{aligned}
J_K^{\mathrm{1st,B+H}}(2.7685)
&< J_K^{\mathrm{1st,B}}(2.7882)
< J_K^{\mathrm{1st,B},2\mathsf{R}^z}(2.8627) \\
&< J_K^{\mathrm{1st,A}}(2.9682)
< J_K^{\mathrm{1st,A},2\mathsf{R}^z}(3.0413)
< J_c^{\mathrm{bulk}}(3.5248),
\end{aligned}
$$

while open-boundary ribbons wet strictly earlier along under-coordinated edges (`1.5837` $K_0$ bearded $z=1$ < `2.6976` $K_0$ zigzag $z=2$ < `3.5248` $K_0$ bulk).

On a single isolated rung ($K = t = 0, N = 1$), exact $D = +1$ diagonalization yields Kondo binding $-\frac{3}{2}J_K$ and level crossing $J_K^* = \frac{2}{3}\sqrt{\mu^2 + \Delta_0^2}$ (`0.5657`), exactly half the constrained Gaussian prediction $J_K^{*,\mathrm{MF}} = \frac{4}{3}\sqrt{\mu^2 + \Delta_0^2}$ (`1.1314`) due to $50\%$ parity leakage (`[Exact]`). **On the lattice, however, naive $1/2$ rescaling fails (`[Exact]`):** at finite $t, K \neq 0$, exact-to-Gaussian ratios diverge across observables as $(2, \frac{1}{2}, \infty, \frac{1}{8})$ for Kondo binding, hopping renormalization, virtual $O(K^2/J_K)$ spin exchange, and four-point correlators.

## 3. Exact $D_j = +1$ Gutzwiller projection, Jastrow sign repair, and Wick breakdown {#gutzwiller-projection-ladder}

Projecting an enlarged $8N$-Majorana Gaussian parent $|\Phi\rangle$ onto $\mathcal{H}_{\mathrm{phys}}$ via $P_G|\Phi\rangle = \bigl(\prod_j \frac{1+D_j}{2}\bigr)|\Phi\rangle$ obeys five exact operator theorems (cross-checked to $< 10^{-13}$ between Pfaffian subset-sum oracles, Jordan–Wigner projectors, and full-flux sparse ED on $N = 1, 2, 4, 6$):

<details class="tufte-sidenote" id="sn-kslsc201-gutzwiller" markdown="1">
<summary>Wiki · Gutzwiller projection &amp; gauge parity</summary>

Orthogonal projection $P_G = \prod_j (1 + D_j)/2$ removes the $50\%$ mirror-sector weight of enlarged Majorana Gaussians and exposes finite-torus parity obstructions invisible to mean-field equations. <span class="glossary-wiki-planned" data-glossary-term="gutzwiller-projection" data-wiki-slug="gutzwiller-projection-and-gauge-redundancy">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-kslsc201-elitzur" markdown="1">
<summary>Wiki · Elitzur's theorem &amp; gauge redundancy</summary>

Because local gauge parity anticommutes with every bare Kondo hybridization bilinear ($\{\mathbf{Z}_j, D_j\} = 0$), $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ identically in every physical state. <span class="glossary-wiki-planned" data-glossary-term="elitzur-gauge-redundancy" data-wiki-slug="elitzur-theorem-and-gauge-redundancy">Concept Wiki note planned</span>

</details>

1. **Positive-Casimir duality (`[Exact]`):** $\hat{\mathbf{R}}_j^2 = \frac{3}{4} P_{-,j}$ and $\hat{\mathbf{L}}_j^2 = \frac{3}{4} P_{+,j}$, so vanishing average gauge moment $\langle\hat{\mathbf{R}}_j\rangle = \mathbf{0}$ only centers unphysical fluctuations without removing them.
2. **Exact $50\%$ local Gaussian leakage (`[Exact]`):** Every Gaussian parent satisfies $\ell_j = \frac{1}{2} - 2|\mathbf{m}_j|^2 + 2|\mathbf{q}_j|^2$ (KSL-SC-201-F02c), pinning unpolarized gauge-neutral parents to $\ell_j = \frac{1}{2}$ per site.
3. **Elitzur's exact selection rule (`[Exact]`):** Because $\{\mathbf{Z}_j, D_j\} = 0$, bare hybridization vanishes identically in every physical state, $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ (Elitzur 1975).
4. **Zero-weight parity obstructions (`[Exact]`):** Destructive global parity interference forces $w = \langle\Phi|P_G|\Phi\rangle \equiv 0$ on the uniform PBC four-site torus (Pedrocchi, Chesi and Loss 2011) and half of the eight dangling-bond vacua of a six-site open hexagon.
5. **Essential inter-flux mixing at finite $J_K$ (`[Exact]`):** On the six-site open hexagon, $+J_K \sigma_0^z s_0^z$ couples exact $W_p = +1$ and $W_p = -1$ sectors with matrix element $+J_K/2$; freezing $W_p = +1$ misses $+0.350\,K_0/\text{site}$ ($J_K = 1.5$) and $+2.293\,K_0/\text{site}$ ($J_K = 3.0$).

Evaluating exact physical observables on $N = 2$ and $N = 4$ (2D APBC torus, $\dim = 2{,}048$ per parity sector) yields three key diagnostics (KSL-SC-201-F02b):

- **Fixed-parent PAV inversions (`[Exact finite-N]`):** Simply projecting converged mean-field saddles (`PAV`) incurs `+1.546` $K_0/\text{site}$ error on $N = 4$ Type A ($J_K = 3.0$) and inverts Type-B orderings—modulated parents beating uniform $\mathbf{1}_4$ unprojected by `264–344` $\mathrm{m}K_0/\text{site}$ drop to fidelities `0.0000` and `0.0509` under $P_G$.
- **Gaussian VAP wrong-sign Kitaev bond (`[Variational bound]`):** Re-optimizing the symmetric Gaussian parent after projection (`VAP`) improves on PAV across `31/33` points and collapses the $\mathbf{1}_4$/$2\mathsf{R}^z$ split to `<= 3.4e-4` $K_0/\text{site}$ ($J_K \ge 3.0$), yet **universally predicts the wrong antiferromagnetic bond sign** (`-0.040` vs. ED `+0.115` on $N = 4$ Type A, $J_K = 3.0$) due to fermionic Pauli antisymmetry.
- **Two-parameter physical exponential Jastrow repair (`[Variational bound]`):** Acting directly inside $\mathcal{H}_{\mathrm{phys}}$ with the zero-leakage Jastrow correlator (Capello et al. 2005),

$$
\begin{aligned}
|\Psi_{\mathrm{VAP+J}}\rangle &= \exp\bigl(\eta_K B_K + \eta_J B_{\mathrm{Kondo}}\bigr)\, P_G|\Phi_{\mathrm{VAP}}\rangle, \\
B_K &= \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha\sigma_j^\alpha, \qquad
B_{\mathrm{Kondo}} = \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j,
\end{aligned}
$$

flips $100\%$ of Kondo-regime Kitaev bonds back to ferromagnetic ED sign (`+0.107` vs. `+0.115`), recovers `84.6%–97.1%` of the $N = 4$ ED–VAP gap ($J_K \ge 2.5$), and captures `73.1%–79.3%` of weak-$J_K$ perturbation theory (`-0.0314673` $J_K^2$ $K_0/\text{site}$).

- **Kondo–Mott breakdown of Gaussian Wick factorization:** While Gaussian Wick matches the physical Yang pair 2-RDM $C_{ij} = \langle f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger f_{j\downarrow} f_{j\uparrow}\rangle$ (Yang 1962) to $< 10^{-15}$ at $J_K = 0$, Kondo singlets suppress double occupancy ($\langle n_{j\uparrow} n_{j\downarrow}\rangle \to 0$) and collapse the physical Yang eigenvalue to `0.0036–0.0383` while $C_{\mathrm{Wick}}$ stays pinned near `0.25` (`550%–9,826%` Frobenius error). In Type-B ED, exact particle-number sector switching ($N_e = 6 \to 4$) adds doublon correlation beyond grand-canonical BCS. By contrast, in the fine-tuned spin-$3/2$ octupolar Kondo bilayer (`KSL-SC-203`, de Farias et al. 2020), zero dipolar leakage holds identically ($Q_v \mathcal{P}_j Q_v = \frac{1}{2}Q_v$, KSL-SC-201-F02c).

<details class="tufte-sidenote" id="sn-kslsc201-wick" markdown="1">
<summary>Wiki · Gaussian states &amp; Wick energy</summary>

Wick's theorem is a state restriction to quasi-free Gaussians rather than an operator identity; Kondo–Mott doublon suppression violates Gaussian factorization of the physical two-body Yang pair matrix. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a>

</details>

## 4. 56-channel momentum-resolved $\mathrm{RPA}(\mathbf{q})$ and the doped $M_1$-stripe {#rpa-and-m1-stripe}

Testing translation-symmetry breaking via 56-channel static $\mathrm{RPA}(\mathbf{q})$ (checked to $\le 2.7 \times 10^{-9}$ against finite differences, $C_3$, and inversion) alongside 4- and 8-site supercells (`[Conditional MF]`) shows:

- **Uniform baseline phases & $\kappa = 0$ equilibrium:** Neither the decoupled KSL+SC state nor the uniform $\mathbf{1}_4$ singlet insulator softens at $\mathbf{q} \neq 0$, and Type-B pairing Stoner stability holds everywhere (`>= +0.242` decoupled, `>= +0.5656` condensed), ruling out a primary linear FFLO instability.
- **Doped Type-B heavy metal ($\mu \in [-1.60, -1.43]$, $J_K = 3.2$) canted $M_1$-stripe:** Releasing all 16 components of $\mathbf{Z}_j$ and complex $\Delta_j$ exposes a mesh-converged instability at $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$ lowering energy by `-1.988` $\mathrm{m}K_0/\text{site}$ ($L_k = 18$) below uniform $2\mathsf{R}^z$ with alternating in-plane spins and staggered PDW (`(+1, -1, -1, +1)`, $|\Delta_j| = 0.02232\,K_0$), while local $\mathrm{SU}(2)_{\mathrm{gauge}}$ mirror artifacts ($M_3$) are filtered via quaternion rank tests (KSL-SC-201-F03). Survival under exact projection in multi-leg DMRG or VMC remains an `[Open conjecture]`.

| Bulk Diagnostic | Quantitative Outcome | Epistemic Status |
| --- | --- | --- |
| **FM vs. AFM Kitaev bilayer** | Physically inequivalent once $J_K, t \neq 0$; $O(J_K^2)$ compass exchange flips sign | Proved exact symmetry theorem |
| **Naive $1/2$ rescaling of MF $J_c$** | Refuted on lattice; exact-to-Gaussian ratios split as $(2, \frac{1}{2}, \infty, \frac{1}{8})$ | Proved exact strong-Kondo asymptotics |
| **Gaussian VAP vs. VAP+Jastrow ($N = 4, J_K = 3$)** | VAP wrong-sign bond `-0.040` repaired to `+0.107` (ED `+0.115`); `84.6%–97.1%` gap recovery | Exact finite-$N$ ED & strict variational bound |
| **Physical Yang 2-RDM vs. Gaussian Wick** | Exact $\lambda_0^{\mathrm{Yang}} = 0.0036\text{–}0.0383$ vs. Wick floor `0.25` (`550%–9,826%` error) | Exact finite-$N$ diagnostic |
| **Baseline uniform phases & $\kappa = 0$ RPA** | Zero primary linear FFLO; Type-B pairing Stoner criterion `>= +0.242` | Conditional unprojected MF (`RPA(q)`) |
| **Doped Type-B $M_1$-stripe ($\mu \in [-1.60, -1.43]$)** | `-1.988` $\mathrm{m}K_0/\text{site}$ below uniform $2\mathsf{R}^z$, $|\Delta_j| = 0.02232\,K_0$ | Conditional MF (post-projection survival open) |

## 5. References {#references}

- [Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704](https://doi.org/10.1103/RevModPhys.34.694).
- [Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982](https://doi.org/10.1103/PhysRevD.12.3978).
- [Coleman, P., Miranda, E., and Tsvelik, A. M. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982](https://arxiv.org/abs/cond-mat/9305017).
- [Capello, M., Becca, F., Fabrizio, M., Sorella, S., and Tosatti, E. (2005), *Variational description of Mott insulators*, Phys. Rev. Lett. **94**, 026406](https://arxiv.org/abs/cond-mat/0403430).
- [Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111](https://arxiv.org/abs/cond-mat/0506438).
- [Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414](https://arxiv.org/abs/1105.4573).
- [Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118](https://arxiv.org/abs/1710.09381).
- [de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110](https://arxiv.org/abs/2003.13790).
