---
id: "gutzwiller-projection-and-2pi-actions"
sequence_total: 3
sequence_index: 2
sequence_title: "Parton Gauge Theory & Effective Actions"
sequence_group: "parton-gauge-and-field-foundations"
topic_code: "FND-202"
track_id: "algebraic-foundations"
title: "Gutzwiller Projection & Effective Actions"
subtitle: "Split $*$-algebra compression, zero-weight Gaussian ghost states, compact $\\mathrm{SU}(2)_R$ Haar projection, and $1\\mathrm{PI}$ Fierz bias vs. $2\\mathrm{PI}$ Luttinger–Ward functionals"
revised_at: "2026-12-08"
order: 50
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/QSL-Algebraic-Projective-Foundations.pdf"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$; $M = 4$ Majoranas $\\gamma_j = (\\gamma_j^0, \\gamma_j^x, \\gamma_j^y, \\gamma_j^z)^T$ per site generating $\\mathrm{Cl}_{4N,0}(\\mathbb{R})$ with Frobenius inner product $\\langle A, B\\rangle = \\mathrm{Tr}(A^T B)$ on $\\mathfrak{so}(4N)$ and quadratic quantization $\\hat{\\mathcal{O}}(A) = (i/4)\\gamma^T A\\gamma$."
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "finite-lattice-rigor-and-benchmarks"
  - "scmft-part2-hs-and-grassmannian"
  - "scmft-part3-kkt-constraints-and-models"
source_links:
  - label: "Wen (2002), Phys. Rev. B 65, 165113"
    url: "https://arxiv.org/abs/cond-mat/0107071"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Pedrocchi, Chesi & Loss (2011), Phys. Rev. B 84, 165414"
    url: "https://arxiv.org/abs/1105.4573"
tags:
  - "quantum-spin-liquids"
  - "gutzwiller"
  - "luttinger-ward"
  - "many-body-rigor"
keywords:
  - "Gutzwiller projection"
  - "split short exact sequence"
  - "zero-weight ghost states"
  - "2PI Luttinger-Ward functional"
  - "Fierz channel bias"
figures:
  - src: "../../assets/img/seminars/cover-fnd-parton-gauge.svg"
    alt: "Minimalist warm-vellum triptych showing periodic honeycomb Wilson loops, a Gutzwiller projection funnel filtering unphysical ghost states, and a closed 2PI Luttinger-Ward skeleton loop with three Kitaev interaction rungs."
    caption: "Gutzwiller projection and $2\\mathrm{PI}$ effective actions: at left, solid sage and dashed cobalt holonomy arcs wrap a periodic honeycomb patch; at center, the vertical sage arrow and dashed funnel project the enlarged Fock disk onto the physical spin subspace ($P_G = \\iota\\iota^\\dagger$, red–green–blue dots) while discarding unphysical ghost states (open dashed circles); at right, the solid outer and dashed inner propagator rings joined by red ($x$), green ($y$), and blue ($z$) rungs represent the Fierz-invariant $2\\mathrm{PI}$ Luttinger–Ward vacuum skeleton."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qsl-projective-cohomology-and-2pi.svg"
    alt: "Two-panel synthesis diagram pairing (a) the orthogonal covering tower Spin(2n) -> SO(2n) -> PSO(2n), Wen's PSG extension, and braided anyon categories with (b) compact SU(2)R Haar projection and 1PI Fierz bias versus 2PI Luttinger-Ward resolution."
    caption: "Symmetry context and channel-complete effective action: panel (a) recalls how $2\\pi$ spinor minus signs flow through $\\mathrm{Spin}(2n) \\twoheadrightarrow \\mathrm{SO}(2n) \\twoheadrightarrow \\mathrm{PSO}(2n)$ into Wen's Projective Symmetry Groups and Abelian vs. non-Abelian anyons (Part 1, Parton Counting & Projective Symmetries), while panel (b) summarizes this module's exact compact $\\mathrm{SU}(2)_R$ Haar singlet projection and $2\\mathrm{PI}$ Luttinger–Ward cure for artificial critical-field halving and variational bound violations (Sections 1–2 and Appendix C)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Split $*$-algebra compression, why average gauge neutrality admits zero-weight Gaussian ghost states, compact $\\mathrm{SU}(2)_R$ Haar projection, and resolving $1\\mathrm{PI}$ Fierz bias via $2\\mathrm{PI}$ Luttinger–Ward functionals."
glossary_terms:
  - "gutzwiller-projection"
  - "low-energy-projection"
  - "gaussian-wick"
  - "orthogonal-grassmannian"
  - "two-pi-luttinger-ward"
  - "majorana-clifford"
  - "kkt-kinks"
---

The split $*$-algebra compression $\mathcal{C}_\iota(\widehat{X}) = \iota^\dagger \widehat{X} \iota$ maps every gauge-invariant observable on the enlarged Majorana Fock space back to the physical spin algebra $\mathcal{A}_{\mathrm{spin}}$. Exactly at the integrable Kitaev point, static bond operators keep eigenstates inside the physical sector $D_j = +1$; the moment Heisenberg $J$, off-diagonal $\Gamma$, or Zeeman fields $\mathbf{h}$ break integrability, approximate Gaussian states leak into the unphysical mirror sector $D_j = -1$, exposing two fundamental obstructions.

## 1. Physical projection versus zero-weight ghost states {#projection-ghosts-and-channels}

<details class="tufte-sidenote" id="sn-fnd202-low-energy-projection" markdown="1">
<summary>Wiki note · Low-energy projection &amp; operator realizability</summary>

The compression map $\mathcal{C}_\iota(\widehat{X}) = \iota^\dagger \widehat{X} \iota$ projects gauge-invariant parton operators back onto $\mathcal{A}_{\mathrm{spin}}$, separating physically equivalent lifts from unphysical kernel terms in $\mathcal{I}_{\mathrm{unphys}}$. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

<details class="tufte-sidenote" id="sn-fnd202-gaussian-wick" markdown="1">
<summary>Wiki note · Gaussian states &amp; Wick energy</summary>

Every pure quasi-free Majorana state is fixed uniquely by its antisymmetric matrix of static two-point correlations $\Omega$, whose higher expectation values factorize into Pfaffians. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a>

</details>

Two distinct Majorana rewritings of the exact same physical spin operator—say Kitaev's single-pair $\hat{L}_j^a - \hat{R}_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$ versus the purely physical-sector lift $\hat{L}_j^a$—act identically on physical states ($D_j = +1$) yet differ on unphysical mirror sectors ($D_j = -1$). When variational wavefunctions are restricted to free-fermion Gaussian states—parametrized by their antisymmetric matrix of static two-point correlations $\Omega \in \mathrm{OGr}(2N, 4N)$—subject only to the average Lagrange constraint $\langle\hat{\mathbf{R}}_j\rangle = \mathbf{0}$, two exact failures occur (**[Theorem]**, proved in Appendix B):

<details class="tufte-sidenote" id="sn-fnd202-ogr" markdown="1">
<summary>Wiki note · Orthogonal Grassmannian $\mathrm{OGr}(2N, 4N)$</summary>

Pure Gaussian Majorana states form the compact manifold $\mathrm{OGr}(2N, 4N) = \{\Omega^T = -\Omega,\; \Omega^2 = -\mathbf{1}\}$, whose non-convex geometry excludes exact spin singlets and admits zero-weight ghost points. <span class="glossary-wiki-planned" data-glossary-term="orthogonal-grassmannian" data-wiki-slug="orthogonal-grassmannian-variational-manifold">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-fnd202-gutzwiller" markdown="1">
<summary>Wiki note · Gutzwiller projection &amp; gauge redundancy</summary>

Average neutrality $\langle\hat{\mathbf{R}}_j\rangle = \mathbf{0}$ is strictly weaker than local projection $P_G = \prod_j P_{+,j}$, allowing pure Gaussian states with zero physical weight ($w_{\mathrm{phys}} = 0$). <span class="glossary-wiki-planned" data-glossary-term="gutzwiller-projection" data-wiki-slug="gutzwiller-projection-and-gauge-redundancy">Concept Wiki note planned</span>

</details>

1. **Exact spin singlets fall outside all free-fermion states:** Even on a simple two-spin antiferromagnetic Heisenberg dimer ($\mathbf{S}_1\cdot\mathbf{S}_2$), the exact singlet has zero magnetization and zero parity-preserving single-Majorana hopping, so *every* two-point Majorana static correlation vanishes ($\Omega \equiv 0$) while spin correlations remain maximal ($\langle\sigma_1^z\sigma_2^z\rangle = -1$).
2. **Zero-weight "ghost" states survive average constraints:** On a four-site pair of dimers, an explicit pure Gaussian state satisfies average gauge neutrality $\langle\hat{\mathbf{R}}_j\rangle = \mathbf{0}$ on every site and overall even fermion parity ($\operatorname{Pf}(\Omega) = +1$), while locking each dimer into opposite local parities ($D_1 D_2 = -1$) so that exact Gutzwiller projection annihilates the state completely ($P_G|\Psi_\Omega\rangle = 0$).

## 2. Fierz channel bias in $1\mathrm{PI}$ vs. $2\mathrm{PI}$ effective actions {#fierz-1pi-2pi}

<details class="tufte-sidenote" id="sn-fnd202-2pi" markdown="1">
<summary>Wiki note · $1\mathrm{PI}$ vs. $2\mathrm{PI}$ Luttinger–Ward functional</summary>

Retaining direct, exchange, and pairing Fierz channels symmetrically inside $\Gamma_{2\mathrm{PI}}[G]$ eliminates decoupling ambiguity, restores Rayleigh–Ritz bounds, and matches RPA stability to free-energy curvature. <a class="glossary-wiki-link" data-glossary-term="two-pi-luttinger-ward" href="../../notes/feed/two-pi-luttinger-ward-functional.html">Read Wiki note →</a>

</details>

Naive single-channel Hubbard–Stratonovich decoupling also breaks variational bounds. Any four-Majorana spin interaction $g(\mathrm{i}AB)(\mathrm{i}CD)$ simultaneously encodes three competing physical pairings—direct magnetic Weiss exchange ($D$), spin-liquid bond hopping ($F_1$), and cross-flavour mixing ($F_2$):

$$
(\mathrm{i}AB)(\mathrm{i}CD)
= \alpha_D\,(\mathrm{i}AB)(\mathrm{i}CD)
- \alpha_{F_1}\,(\mathrm{i}AC)(\mathrm{i}BD)
+ \alpha_{F_2}\,(\mathrm{i}AD)(\mathrm{i}BC),
\qquad
\alpha_D + \alpha_{F_1} + \alpha_{F_2} = 1.
$$

<details class="tufte-sidenote" id="sn-fnd202-kkt-projectors" markdown="1">
<summary>Wiki note · Degenerate $T=0$ projectors &amp; KKT kinks</summary>

At zero temperature, smooth Grassmannian branch responses $\chi^{\mathrm{branch}} = -B^T H^{-1} B$ hold away from gap closings; when eigenvalues hit zero under Lagrange constraints, spectral projectors jump across non-smooth KKT kinks. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

In a static one-particle-irreducible ($1\mathrm{PI}$) auxiliary-field saddle approximation, choosing the split parameter $\alpha_D$ arbitrarily biases magnetic order against fractionalized spin liquids. On the exact two-site antiferromagnetic Kitaev–Zeeman dimer (Appendix C.2), any tree-level $1\mathrm{PI}$ decoupling cuts the critical Zeeman field strictly in half ($h_c^{\mathrm{1PI,sym}} = K/4$ versus the exact $K/2$) and pushes polarized variational energies *below* the exact ground-state energy (**[Theorem]** on the two-site dimer).

Moving to a **two-particle-irreducible ($2\mathrm{PI}$) Luttinger–Ward** description—equivalently, full Hartree–Fock–Bogoliubov Gaussian variation—retains every Fierz channel symmetrically with unit weight $(1, 1, 1)$, restores strict Rayleigh–Ritz upper bounds, and guarantees that dynamical RPA stability agrees with the true curvature of the variational free energy (**[Theorem]**, Appendix C).

<details class="seminar-appendix-drawer" id="appendix-b-functorial-kinematics" markdown="1">
<summary>Appendix B — Functorial *-Algebra Compression, Operator Lifts, and Zero-Weight Ghost Proof</summary>

### B.1 Split short exact $*$-algebra sequence and global vs. local lifts

At $M = 4$ with $\gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T$ and $D_j = \gamma_j^x\gamma_j^y\gamma_j^z\gamma_j^0$, Hodge duality $\star$ splits $\mathfrak{so}(4) = \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ into orthonormal self-dual ($\hat{L}_j^a$) and anti-self-dual ($\hat{R}_j^a$) ideals. Gauge-invariant even Majorana observables form the local-parity commutant $\mathcal{B}_{\mathrm{inv}} \equiv \{\widehat{X} \in \mathrm{Cl}_{4N,0}^0(\mathbb{R}) : [D_j, \widehat{X}] = 0\;\forall j\}$, in which $P_G = \prod_{j\in V} P_{+,j}$ is central.

The global isometry $\iota : \mathcal{H}_{\mathrm{spin}} \hookrightarrow \mathcal{F}_\Lambda$ induces a unital surjective $*$-algebra homomorphism $\mathcal{C}_\iota(\widehat{X}) \equiv \iota^\dagger\widehat{X}\iota$ and a non-unital injective splitting $\pi_+(X) \equiv \iota X\iota^\dagger$, giving the **split short exact sequence of $*$-algebras**:

$$
\begin{aligned}
0 \;\longrightarrow\; \mathcal{I}_{\mathrm{unphys}}
&\;\longrightarrow\; \mathcal{B}_{\mathrm{inv}}
  \;\stackrel{\mathcal{C}_\iota}{\longrightarrow}\;
  \mathcal{A}_{\mathrm{spin}} \;\longrightarrow\; 0, \\
\mathcal{B}_{\mathrm{inv}}
&= \pi_+(\mathcal{A}_{\mathrm{spin}}) \oplus \mathcal{I}_{\mathrm{unphys}},
\end{aligned}
$$

where $\mathcal{I}_{\mathrm{unphys}} \equiv \ker\mathcal{C}_\iota = (\mathbf{1} - P_G)\mathcal{B}_{\mathrm{inv}}$. For $N \ge 2$, the local canonical lift at vertex $j$ is $\pi_{+,j}(S_j^a) = \hat{L}_j^a$, whereas the global canonical embedding is $\pi_+(S_j^a) = \hat{L}_j^a P_G = \hat{L}_j^a \prod_{k \neq j} P_{+,k}$, differing by $\hat{L}_j^a(\mathbf{1} - P_G) \in \mathcal{I}_{\mathrm{unphys}} \setminus \{0\}$. Within $\mathfrak{so}(4)$, $\mathsf{L}^a + \sum_b C^{ab}\mathsf{R}^b$ defines an exact Lie-algebra homomorphism iff $\operatorname{cof}(C) = C \iff C \in \{0\} \cup \mathrm{SO}(3)$; Kitaev's single-pair lift $C = -\mathbf{1}_3$ ($\hat{L}_j^a - \hat{R}_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$) acts on $\mathcal{F}_-$ as $-\hat{R}^a$ while guaranteeing $(\hat{L}_j^a - \hat{R}_j^a)^2 = \frac{1}{4}\mathbf{1}$.

### B.2 Analytical Gaussian singlet obstruction and $N = 4$ zero-weight ghost witness

On the pure Gaussian manifold $\mathrm{OGr}(2N, 4N) = \{\Omega \in \mathfrak{so}(4N) : \Omega^2 = -\mathbf{1}_{4N}\}$ of static two-point correlation matrices, two exact analytical witnesses establish why linear neutrality $\langle\hat{\mathbf{R}}_j\rangle_\Omega = \mathbf{0}$ is strictly weaker than $P_G|\Psi_\Omega\rangle \neq 0$:

1. **Exact singlet vanishing static correlations ($\Omega \equiv 0$):** On the embedded $N=2$ spin-$1/2$ singlet $|\Psi_{\mathrm{sing}}\rangle = \iota\,\tfrac{1}{\sqrt{2}}(|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle)$, every inter-site bilinear $\gamma_1^\mu\gamma_2^\nu$ flips $(D_1, D_2) = (+1,+1) \to (-1,-1)$, every on-site $\hat{\mathbf{L}}_j$ vanishes by $\mathrm{SU}(2)$ invariance, and $\hat{\mathbf{R}}_j|\Psi_{\mathrm{sing}}\rangle = 0$. Therefore $\Omega_{pq} \equiv 0$ identically despite $\langle\sigma_1^z\sigma_2^z\rangle = -1$ (connected fourth cumulant $\kappa_4 = -1$).
2. **Explicit $N = 4$ zero-weight KKT ghost:** On $N = 2$ sites, take $\Omega'_{11} = \Omega'_{22} = 0$ and $\Omega'_{12} = \operatorname{diag}(-1, +1, +1, +1)$, stabilizing $\mathrm{i}\gamma_1^0\gamma_2^0 = -1$ and $\mathrm{i}\gamma_1^a\gamma_2^a = +1$ ($a \in \{x, y, z\}$). Although $\langle\hat{\mathbf{R}}_j\rangle_{\Omega'} = \mathbf{0}$, reordering yields $D_1 D_2|\Psi_{\Omega'}\rangle = -|\Psi_{\Omega'}\rangle$, forcing $P_{+,1}P_{+,2}|\Psi_{\Omega'}\rangle = 0$. Tensoring two identical dimers on $N = 4$ sites gives $\Omega = \Omega' \oplus \Omega' \in \mathrm{OGr}(8, 16)$ with $\langle\hat{\mathbf{R}}_j\rangle_\Omega = \mathbf{0}$ everywhere, global even parity $\operatorname{Pf}(\Omega) = (-1)^2 = +1$, and **total Gutzwiller annihilation**:

$$
P_G |\Psi_\Omega\rangle = \Bigl(\prod_{j=1}^4 P_{+,j}\Bigr)|\Psi_\Omega\rangle = 0
\qquad
\bigl(w_{\mathrm{phys}}(\Omega) \equiv \langle\Psi_\Omega| P_G |\Psi_\Omega\rangle = 0\bigr).
$$

</details>

<details class="seminar-appendix-drawer" id="appendix-c-measures-and-2pi" markdown="1">
<summary>Appendix C — Path-Integral Measures, Compact SU(2) Haar Projection, and 2PI / RPA Proofs</summary>

### C.1 Time-sliced Fourier measure and compact $\mathrm{SU}(2)_R$ Haar singlet projection

In the Euclidean functional integral ($\beta = M_\tau \Delta\tau$), introducing auxiliary fields $\phi_I(\tau_m)$ for bilinears $\hat{O}_I(\tau_m)$ requires the dimensionless Fourier normalization $\Delta\tau\,\mathrm{d}\tilde{\mu}_I/(2\pi)$:

$$
\begin{aligned}
&\int_{-\infty}^{+\infty}\!\mathrm{d}\phi_I(\tau_m)
  \int_{-\infty}^{+\infty}\!\frac{\Delta\tau\,\mathrm{d}\tilde{\mu}_I(\tau_m)}{2\pi} \\
&\quad \times \exp\!\Bigl[-\mathrm{i}\Delta\tau\,\tilde{\mu}_I(\tau_m)
  \bigl(\hat{O}_I(\tau_m) - \phi_I(\tau_m)\bigr)\Bigr] = \mathbf{1}.
\end{aligned}
$$

Enforcing non-commuting $\mathrm{SU}(2)_R$ gauge neutrality on $\mathcal{F}_j = \mathcal{F}_{+,j} \oplus \mathcal{F}_{-,j}$ integrates $U_R(g_j) = \exp(-\mathrm{i}\theta_j\hat{\mathbf{n}}_j\cdot\hat{\mathbf{R}}_j)$ against the normalized compact Haar measure $\mathrm{d}\mu_{\mathrm{Haar}}$ ($\int_{\mathrm{SU}(2)_R}\mathrm{d}\mu_{\mathrm{Haar}} = 1$). By Schur–Peter–Weyl orthogonality, the spin-$1/2$ doublet $\mathcal{F}_{-,j}$ integrates to zero while the singlet $\mathcal{F}_{+,j}$ integrates to unity, giving $P_{+,j} = \int_{\mathrm{SU}(2)_R}\mathrm{d}\mu_{\mathrm{Haar}}(g_j)\,U_R(g_j)$ identically.

### C.2 Fierz channel bias in $1\mathrm{PI}$ decoupling vs. $2\mathrm{PI}$ Luttinger–Ward and matched-kernel RPA

On the antiferromagnetic two-site Kitaev–Zeeman model $H = K S_1^z S_2^z - h(S_1^z + S_2^z)$ ($K > 0$, $h \ge 0$, exact crossing $h_c^{\mathrm{exact}} = K/2$), any tree-level $1\mathrm{PI}$ Hubbard–Stratonovich split $(\alpha_D, 1 - \alpha_D, 0)$ yields $E_{1\mathrm{PI}}^{\mathrm{QSL}} = -(1 - \alpha_D)K/4$ and $E_{1\mathrm{PI}}^{\mathrm{pol}} = +\alpha_D K/4 - h$, proving

$$
\begin{aligned}
h_c^{\mathrm{1PI,sym}} &= \frac{K}{4} = \frac{1}{2}\,h_c^{\mathrm{exact}}, \\
E_{1\mathrm{PI}}^{\mathrm{pol}}(h) - E_0^{\mathrm{exact}}(h)
&= (\alpha_D - 1)\frac{K}{4} < 0
  \qquad \bigl(h > \tfrac{K}{2},\; \alpha_D < 1\bigr),
\end{aligned}
$$

halving the symmetric critical field for *any* $\alpha_D$ and violating the Rayleigh–Ritz lower bound on this two-site model. Passing to the $2\mathrm{PI}$ Luttinger–Ward functional $\Gamma_{2\mathrm{PI}}[G] = \frac{1}{2}\operatorname{Tr}\ln(-G) - \frac{1}{2}\operatorname{Tr}(G_0^{-1}G - \mathbf{1}) + \Phi_{\mathrm{LW}}[G]$ with all one-vertex vacuum skeletons $\Phi_{\mathrm{LW}}^{\mathrm{HF}}[G] = \int_0^\beta \mathrm{d}\tau\sum_{r=2}^R E^{(r)}(\Omega[G(\tau)])$ restores all Fierz channels with unit weight $(1, 1, 1)$ and reproduces the universal Euler Legendre counterterm at $\beta \to \infty$:

$$
\begin{aligned}
E_{\mathrm{const}}(\Omega)
&= -\frac{1}{2\beta}\operatorname{Tr}\bigl(\Sigma_{\mathrm{HF}} G\bigr)
  + \frac{\Phi_{\mathrm{LW}}^{\mathrm{HF}}}{\beta} \\
&= -\sum_{r=2}^R (r - 1)\,E^{(r)}(\Omega),
\end{aligned}
$$

which for six-Majorana three-spin interactions ($r = 3$, $5!! = 15$ Wick pairings per monomial) gives $\mathbf{A}^{(3)}(\Omega) = 4\nabla_\Omega E^{(3)}(\Omega)$ and $E_{\mathrm{const}}^{(3)}(\Omega) = -2\,E^{(3)}(\Omega)$. Along any smooth gapped saddle $\Omega^*(\boldsymbol{\lambda})$ with positive tangent-space Grassmannian Hessian $H \succ 0$ and tangent-multiplier coupling $B$, implicit differentiation gives $\chi^{\mathrm{branch}}_{IJ} = -(B^T H^{-1} B)_{IJ} \preceq 0$; applying the Schur complement and Woodbury identity to the auxiliary-field RPA Hessian $\mathbf{M}_{\phi\phi}$ proves $\chi^{RR}_{\mathrm{HS}}(0) = \chi^{\mathrm{branch}}$ **if and only if** the auxiliary fields decouple the complete Fierz-free Hartree–Fock–Bogoliubov kernel ($\mathbf{A}_{\mathrm{HS}} = \mathbf{A}_{\mathrm{MF}}$).

</details>

## References {#references}

- X.-G. Wen, *Quantum orders and symmetric spin liquids*, Phys. Rev. B **65**, 165113 (2002), [arXiv:cond-mat/0107071](https://arxiv.org/abs/cond-mat/0107071).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- F. L. Pedrocchi, S. Chesi, and D. Loss, *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414 (2011), [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
