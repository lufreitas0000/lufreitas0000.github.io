---
id: "quadrupolar-course-part2-local-su2-woodbury-and-higgs"
topic_code: "KSL-SC-302"
track_id: "qsl-superconductor"
title: "Local SU(2) Symmetry, Woodbury & Higgs"
subtitle: "Why zero-energy local stitches drive an Ising competition in unprojected dynamics, how thermodynamic Woodbury $T$-matrices rule out flux crystals, and how spontaneous-chirality vs. exact-$\\kappa$ dual routes frame vortex–vison confinement"
order: 130
visible: true
module_mode: "sequence"
sequence_group: "quadrupolar-spin32-bilayers"
sequence_title: "Quadrupolar Spin-3/2 Bilayers"
sequence_index: 2
sequence_total: 2
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: "quadrupolar-course-part1-cl6-projection-and-pairing"
conventions: "Natural units $\\hbar = k_B = 1$. Bare integrable bilayer $H_0 = H_s + H_K$ with local $\\mathrm{SU}(2)$ pseudospins $\\hat{\\tau}_j = (-\\mathrm{i}\\zeta_j^1\\theta_j^z, -\\mathrm{i}\\zeta_j^2\\theta_j^z, -\\mathrm{i}\\zeta_j^1\\zeta_j^2)$; perturbative conduction hopping $\\delta H_c$ parametrized by NN $\\delta w$ and NNN $\\delta w'$; exact three-site spin-liquid coupling $\\delta H_s(\\kappa)$; K-point mixing weights $W_{\\mathrm{el}} + W_{\\mathrm{QSL}} = 1$."
tags:
  - "quadrupolar-spin-liquid"
  - "local-su2-symmetry"
  - "woodbury-t-matrix"
  - "topological-superconductivity"
  - "seminar-course"
keywords:
  - "local SU(2) tensor factorization"
  - "degenerate Schrieffer-Wolff"
  - "Woodbury T-matrix"
  - "Dual-Route chiral benchmark"
  - "gauge-Higgs confinement"
related_modules:
  - "quadrupolar-course-part1-cl6-projection-and-pairing"
source_links:
  - label: "de Farias, de Carvalho, Miranda & Pereira, Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Panigrahi, Coleman & Tsvelik, Phys. Rev. B 108, 045151 (2023)"
    url: "https://arxiv.org/abs/2303.00093"
figures:
  - src: "../../assets/img/seminars/quad-course-p2-su2-woodbury-dual-route.svg"
    alt: "Two-panel Warm Vellum diagram displaying the exact zero-energy local SU(2) tensor factorization on the left and the infinite-volume Woodbury T-matrix plus Dual-Route chiral benchmark architecture on the right."
    caption: "Left: exact zero-energy local $\\mathrm{SU}(2)$ factorization splits the $2^{5N}$ bilayer into $6N$ itinerant Majoranas times $2^{2N}$ degenerate pseudospins $\\hat{\\boldsymbol{\\tau}}_j$, driving an out-of-plane $\\hat{\\tau}^z$-FM phase under pure next-nearest-neighbor $\\delta w'$ until nearest-neighbor $\\delta w > \\delta w_c$ stabilizes chiral $\\mathrm{F}$. Right: the $L=\\infty$ Woodbury $T$-matrix establishes positive $\\mathrm{AF}$ Bogoliubov-FS vison gaps alongside the Dual-Route spontaneous-TRB vs. exact-$\\kappa$ framework."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Derives exact zero-energy local $\\mathrm{SU}(2)$ factorization, infinite-volume Woodbury $T$-matrix vison gaps, Dual-Route chiral benchmarks, and gauge-Higgs confinement."
glossary_terms:
  - "schrieffer-wolff"
  - "anyon-condensation-higgs"
  - "jackiw-rebbi-woodbury"
  - "z2-vison"
  - "mzm-cdgm"
---

Once we leave the gapless integrable point $\delta H_c = 0$, two central questions control the low-energy physics of a quadrupolar spin-$3/2$ bilayer: first, **which phase minimizes the total energy when local Kondo stitches $\hat{v}_j$ are dynamical** rather than frozen by hand? Second, **how do visons and superconducting vortices interact** once a chiral topological gap opens? Unprojected tensor factorization, infinite-volume Woodbury $T$-matrix determinants, and a Dual-Route chiral benchmark resolve both questions quantitatively.

<div class="seminar-callout callout-navy">
<p><strong>Companion Feed Narratives:</strong> Continues from <a href="quadrupolar-course-part1-cl6-projection-and-pairing.html">KSL-SC-301: Clifford Projection &amp; Odd-Frequency Pairing</a>, with companion discovery logs on <a href="../../notes/feed/log-2026-12-02-qsl-dual-route-spontaneous-chirality.html">Dual-Route Spontaneous Chirality</a> and <a href="../../notes/feed/log-2026-12-03-qsl-visons-woodbury-and-su2-instability.html">Woodbury $T$-Matrices &amp; Local $\mathrm{SU}(2)$</a>.</p>
</div>

## 1. Exact $E_v \equiv 0$ local $\mathrm{SU}(2)$ factorization and $\hat{\tau}^z$-FM competition {#local-su2}

In projected perturbation theory at fixed $\hat{v}_j = \pm 1$, comparing the uniform ferromagnetic ($\mathrm{F}$) and staggered antiferromagnetic ($\mathrm{AF}$) stitch sectors begins at order $O((\delta w')^2)$—the exact same perturbative order as virtual $\hat{v}_j$-flips. Unprojected exact diagonalization revealed why naive fixed-$\hat{v}_j$ perturbation denominators fail: in the integrable parent $H_0 = H_s + H_K$ (with fixed $\hat{u} = +1$), every site possesses a **gauge-invariant local $\mathrm{SU}(2)$ pseudospin triad** (KSL-SC-302-F01, left panel):

$$
\begin{aligned}
\hat{\tau}_j^x &= -\mathrm{i}\zeta_j^1\theta_j^z, \qquad
\hat{\tau}_j^y = -\mathrm{i}\zeta_j^2\theta_j^z, \\
\hat{\tau}_j^z &= -\mathrm{i}\zeta_j^1\zeta_j^2,
\end{aligned}
$$

satisfying $[H_0, \hat{\tau}_j^a] = 0$ and $[\hat{\tau}_j^z, D_l] = 0$ identically. Flipping $\hat{v}_j \to -\hat{v}_j$ therefore costs **strictly zero unperturbed energy ($E_v \equiv 0$)**.

**[Theorem: Exact Unprojected Factorization]** Across any finite cluster of $N$ unit cells, the full $2^{5N}$-dimensional bilayer Hilbert space factorizes identically into an itinerant $6N$-Majorana sector and $2N$ decoupled pseudospin-$1/2$ qubits (KSL-SC-302-F01, left panel):

$$
\begin{aligned}
\mathcal{H}_{2^{5N}}
  &= \mathcal{H}_{6N}(\theta^x, \theta^y, \tilde{\theta}^z)
    \otimes \mathcal{H}_{2^{2N}}(\hat{\boldsymbol{\tau}}).
\end{aligned}
$$

**[Exact Numerics: 1024D &amp; 32,768D ED + Degenerate SW]** Integrating out the gapped $6N$ sector via degenerate Schrieffer–Wolff perturbation theory matches 1024-dimensional exact diagonalization to $\le 6.55 \times 10^{-17}\,K$ and exposes an essential physical threshold:

<details class="tufte-sidenote" id="sn-kslsc302-sw" markdown="1">
<summary>Wiki · Schrieffer–Wolff perturbation theory</summary>

Because the $2^{2N}$ local pseudospins $\hat{\boldsymbol{\tau}}_j$ sit at strictly zero unperturbed energy ($E_v \equiv 0$), degenerate Schrieffer–Wolff elimination of the gapped $6N$ Majorana manifold determines the effective $\hat{\tau}^z\hat{\tau}^z$ Ising coupling cleanly. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

- Under **pure next-nearest-neighbor hopping $\delta w'$** below $\lambda_c^{\mathrm{Ising}} \approx 1.60\,K$, virtual spin-liquid fluctuations generate an Ising coupling $-2\chi_{bb}^{zz}(\delta w')^2 \hat{\tau}_i^z \hat{\tau}_j^z$ that drives an **unhybridized out-of-plane $\hat{\tau}^z$-ferromagnet** (verified in 32,768D Lanczos ED: $\langle\hat{\tau}_i^z\hat{\tau}_j^z\rangle_{\mathrm{NNN}} = 0.932$).
- Adding a modest **nearest-neighbor coupling $\delta w > \delta w_c(\lambda, \delta w')$** locks in-plane chirality at first order and restores the gapped chiral $\mathrm{F}$ state cleanly ($\langle\hat{\tau}_i^x\hat{\tau}_j^x\rangle \to -0.808$).

## 2. Infinite-volume Woodbury $T$-matrix and vison stability {#woodbury-tmatrix}

In the staggered $\mathrm{AF}$ sector, an odd-parity inter-sublattice hopping $\delta w'$ inflates the Dirac points into gapless Bogoliubov Fermi surfaces, suppressing finite-torus vison gaps and introducing $O(0.010\,K)$ discrete $\mathbf{k}$-mesh aliasing on $L = 24\text{--}30$ clusters. To remove finite-size bias completely, we formulate the exact **thermodynamic ($L = \infty$) Matsubara Woodbury $T$-matrix** restricted strictly to the defect bond support $\mathcal{S}$ (KSL-SC-302-F01, right panel):

$$
\begin{aligned}
\Delta E_{\mathrm{vis}}
  &= -\frac{1}{\pi}\int_0^\infty \mathrm{d}\omega\,
    \ln\det\bigl[\mathbb{1}_{\mathcal{S}} - V_{\mathcal{S}} G_0(\mathrm{i}\omega)\bigr].
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-kslsc302-woodbury" markdown="1">
<summary>Wiki · Jackiw–Rebbi defect modes &amp; Woodbury $T$-matrix</summary>

Restricting the exact Green-function resolvent to the finite-rank defect support $\mathcal{S}$ eliminates periodic-torus $\mathbf{k}$-mesh aliasing and extracts twelve-digit thermodynamic vison gaps directly at $L = \infty$. <span class="glossary-wiki-planned" data-glossary-term="jackiw-rebbi-woodbury" data-wiki-slug="jackiw-rebbi-and-woodbury-defect-modes">Concept Wiki note planned</span>

</details>

**[Exact Numerics &amp; Elliptic Oracle]** Evaluating the Brillouin-zone Green function $G_0(\mathrm{i}\omega)$ directly gives three precision benchmarks:

1. Restricted to a finite torus, the Woodbury determinant reproduces full $6N$ real-space BdG diagonalization to $6.9 \times 10^{-14}\,K$.
2. At $J_K = \lambda = 0$, $L = \infty$ quadrature recovers Kitaev's exact adjacent vison-pair gap to twelve digits ($\Delta E_{\mathrm{vis}}^{\mathrm{Kitaev}} = 0.263370749426\,K$), pinpointing a subtle $-5.8 \times 10^{-5}\,K$ real-frequency interpolation offset in earlier numerical estimates.
3. Across the controlled $\mathrm{AF}$ Bogoliubov-Fermi-surface window ($\delta w' \le 0.20\,K$, $\lambda \le 1.50\,K$), thermodynamic vison gaps soften markedly yet **saturate strictly positive** ($\Delta E_{\mathrm{vis}}^{\mathrm{AF}} \ge 0.0438\,K$), ruling out a nearest-neighbor flux-crystal collapse in the perturbative regime.

## 3. Dual-Route chiral architecture and Dirac mixing-angle laws {#dual-route-chirality}

Gapping the Dirac cones cleanly into a chiral $|C| = 1$ topological superconductor enables direct tests of Majorana bound-state hybridization without uncontrolled vertex approximations (KSL-SC-302-F01, right panel):

- **Route 1 (First-order spontaneous time-reversal breaking):** Projecting time-reversal-invariant $\delta H_c$ onto Kramers-conjugate uniform $\mathrm{F}$ sectors opens a $|C| = 1$ Haldane gap linearly in $\delta w'$ while keeping spin fluxes $\hat{u}$ strictly exact. Keeping second-order $\hat{\tau}$-fluctuation energies below $15\%$ of $\Delta E_{\mathrm{vis}}$ and avoiding the high-$\lambda$ $K \to M$ valley gap crossover ($\lambda_c \approx 0.98\,K$) defines a controlled perturbative benchmark window ($\lambda/K \in [0.75, 0.98]$, stabilized by NN $\delta w$, using positive single-particle BdG eigenvalues $e_n = \frac{1}{2}\varepsilon_n(\mathrm{i}A_{6N})$).
- **Route 2 (Strictly exact $\kappa$ twin):** Adding the three-site spin-liquid coupling $\delta H_s(\kappa) \propto \kappa\sum \hat{u}_{ij}\hat{u}_{jk}\theta_i^y\theta_k^y$ commutes identically with *both* $\hat{u}$ and $\hat{\boldsymbol{\tau}}_j$, realizing an exact $|C| = 1$ topological twin free of any $\hat{\tau}^z$-FM instability.

At the Dirac valley $K$, the bare zero mode partitions with exact algebraic weights $W_{\mathrm{el}} = \lambda^2/(\lambda^2 + J_K^2)$ and $W_{\mathrm{QSL}} = J_K^2/(\lambda^2 + J_K^2)$, fixing the closed-form Majorana coherence lengths:

$$
\begin{aligned}
\xi_{\mathrm{F}}^{(\mathrm{R1})}
  &\simeq \frac{K}{2\sqrt{3}\,|\delta w'|}\left(\frac{J_K}{\lambda}\right)^2 d_{\mathrm{NN}}, \\
\xi_{\mathrm{F}}^{(\mathrm{R2})}
  &\simeq \frac{K}{2\sqrt{3}\,|\kappa|}\,d_{\mathrm{NN}}.
\end{aligned}
$$

## 4. Conceptual bridge: gauge-Higgs confinement and topological defects {#gauge-higgs-bridge}

Even before invoking a dynamical continuum superconductor, comparing isolated spin-liquid visons $(1,0)$ against $\pi$-flux superconducting vortices $(0,1)$ exposes a fundamental topological duality. Holding the Kondo stitch $\hat{v}_j = +1$ uniform across a branch cut **Higgses** the spin-liquid $\mathbb{Z}_2$ gauge field wherever inter-site electronic hopping $\delta H_c \neq 0$ acts across the string—converting a deconfined $\mathbb{Z}_2$ flux in Route 2 ($\kappa$) into a linearly confined Higgs string in Route 1 ($\delta w, \delta w'$). Placing a superconducting $\pi$-vortex at the exact same core plaquette forms a **co-centered $(1,1)$ composite** whose monodromy cancels the electronic $\zeta^2$ sign twist identically—restoring deconfinement and isolating a pure composite topological defect.

<details class="tufte-sidenote" id="sn-kslsc302-higgs" markdown="1">
<summary>Wiki · Anyon condensation &amp; Higgs confinement</summary>

Uniform Kondo stitching acts as a static Higgs condensate on the $\mathbb{Z}_2$ gauge field, confining unpaired visons whenever inter-site electronic hopping crosses the branch cut while freeing co-centered $(1,1)$ composites. <span class="glossary-wiki-planned" data-glossary-term="anyon-condensation-higgs" data-wiki-slug="anyon-condensation-and-higgs-confinement">Concept Wiki note planned</span>

</details>

<div class="seminar-callout callout-navy">
<p><strong>Module Connections:</strong> Compare this exact quartet Higgs confinement mechanism with the dipolar spin-$1/2$ bilayer vortex EFT in <a href="qsl-sc-bilayer-with-vortices.html">KSL-SC-202: Bilayers with Vortices &amp; Four Energies</a> and the dispersive quartet vorticity toolkit in <a href="qsl-sc-course-part4-quartet-solvable-model-and-vorticity.html">KSL-SC-203: Solvable Quartet Bilayer &amp; Vorticity</a>.</p>
</div>

## 5. References {#references}

- [Fradkin, E., and Shenker, S. H. (1979), *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D **19**, 3682–3697](https://doi.org/10.1103/PhysRevD.19.3682).
- [Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111](https://arxiv.org/abs/cond-mat/0506438).
- [Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826](https://arxiv.org/abs/1105.0675).
- [de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110](https://arxiv.org/abs/2003.13790).
- [Panigrahi, A., Coleman, P., and Tsvelik, A. M. (2023), *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151](https://arxiv.org/abs/2303.00093).
