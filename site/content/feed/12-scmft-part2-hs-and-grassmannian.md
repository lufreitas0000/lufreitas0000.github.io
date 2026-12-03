---
id: "scmft-part2-hs-and-grassmannian"
title: "Majorana Mean-Field Theory (Part 2): General-Graph Multi-Body Theory, Path Integrals, and the Variational Grassmannian"
subtitle: "From a concrete two-spin dimer to an abstracted R-body hypergraph Hamiltonian, closed-form HS & Grassmannian matrices A^(r), 1PI vs. 2PI Luttinger–Ward diagrams, and concrete specialization"
date: "2026-12"
revised_at: "2026-12"
order: 92
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–4)"
prerequisites: "Part 1: Spin-1/2 fractionalization, Cl(4), AQFT constrained kinematics, universal (L^a, R^a) ideals, and Kitaev's single-pair lift Lhat^a - Rhat^a."
conventions: "Zero-temperature (T=0) focus; spin-1/2 units; abstracted R-body hypergraph Hamiltonian H_Lambda = sum_{r=1}^R H_Lambda^(r); global real skew covariance Omega_{pq} = i<gamma^p gamma^q - delta_{pq} 1>; vertex 0-cochain V_i = Omega_{ii} and edge 1-cochain U_{ij} = Omega_{ij}; inner product <A, B> = Tr(A^T B); Majorana Green's function G(i omega_m) = 2(i omega_m 1 - i A)^(-1)."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "hubbard-stratonovich"
  - "grassmannian"
  - "luttinger-ward"
  - "variational-methods"
keywords:
  - "multi-body spin Hamiltonian"
  - "gauge cochains"
  - "Hubbard-Stratonovich transformation"
  - "Fierz ambiguity"
  - "1PI and 2PI effective action"
  - "Luttinger-Ward functional"
  - "quasi-free states"
  - "real orthogonal Grassmannian"
  - "universal Euler double-counting"
  - "zero-mode degeneracy"
figures:
  - src: "../../assets/img/gallery/feed/scmft-dimer-state-space.svg"
    alt: "Concrete two-spin antiferromagnetic Heisenberg dimer embedding into 16-dimensional Majorana Fock space alongside the convex space of all density matrices containing the exact singlet strictly outside the non-convex Gaussian manifold"
    caption: "Concrete two-spin dimer geometry: the exact singlet ground state (E_0 = -3J/4) sits inside the convex density-matrix space S with vanishing covariance (Omega = 0, kappa_4 = -1), strictly outside the non-convex Gaussian manifold M_QF."
    kind: "labeled-svg"
    max_width: "100%"
  - src: "../../assets/img/gallery/feed/scmft-hs-grassmannian-duality.svg"
    alt: "Zero-temperature non-convex Gaussian manifold inside convex state space bracketed by the 2-RDM SDP relaxation, paired with the general R-body path-integral HS and Fierz-free Grassmannian derivation flow"
    caption: "General R-body T=0 structure: Hubbard–Stratonovich decoupling and Grassmannian Rayleigh–Ritz stationarity share the universal Euler counterterm -(r-1)E^(r) and coincide on channel-pure saddles (and 2PI Hartree–Fock), while the Grassmannian resolves 1PI Fierz ambiguity automatically."
    kind: "labeled-svg"
    max_width: "100%"
  - src: "../../assets/img/gallery/feed/scmft-1pi-2pi-fierz-channels.svg"
    alt: "Left panel: three exact four-Majorana Fierz channels Direct D, Parallel Fock F1, and Crossed Fock F2 showing why static 1PI Hubbard-Stratonovich decoupling biases phase boundaries. Right panel: 2PI Luttinger-Ward vacuum skeletons (double-bubble, oyster, 3-body ring, and 2-vertex sunset) generating Hartree tadpole and Fock exchange arc self-energies with exact unit weight."
    caption: "Diagrammatic resolution of the Fierz ambiguity: static 1PI HS forces a budget alpha_D + alpha_{F1} + alpha_{F2} = 1 (halving the Kitaev dimer critical field and breaking variational bounds), whereas 2PI Luttinger–Ward skeletons generate all channels with exact unit weight (1, 1, 1) and reproduce the universal Euler counterterm as a Legendre remainder."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 2 of a self-contained four-part theoretical review of zero-temperature Majorana sc-MFT: starting from a concrete two-spin Heisenberg dimer, we abstract to an arbitrary R-body spin Hamiltonian on any graph/hypergraph, derive closed-form HS matrices A_HS(phi) alongside the Fierz-free Grassmannian matrices A^(1), A^(2), A^(3), unpack four-Majorana Fierz channels and 1PI vs. 2PI Luttinger–Ward/CJT diagrams in detail, and specialize cleanly to two-body and chiral three-spin models."
---

Mean-field decoupling is often introduced with the shorthand $O_1 O_2 \approx \langle O_1\rangle O_2 + O_1\langle O_2\rangle - \langle O_1\rangle\langle O_2\rangle$, as though four operators could be approximated directly by two. That shorthand is algebraically false. What self-consistent mean-field theory (sc-MFT) actually does is restrict the variational search from the **full convex space of density matrices** $\mathcal{S}$ to the strictly smaller, **non-convex manifold of Gaussian (Wick-factorizing) states** $\mathcal{M}_{\mathrm{QF}}$.

A concrete two-spin model makes this picture unmistakable. Take the antiferromagnetic Heisenberg dimer on $\mathcal{H}_{\mathrm{spin}} = \mathbb{C}^2\otimes\mathbb{C}^2$ with $H_{\mathrm{dimer}} = J\,\mathbf{S}_1\cdot\mathbf{S}_2$ ($J > 0$). Its unique exact ground state is the spin singlet $|\psi_{\mathrm{s}}\rangle = \frac{1}{\sqrt{2}}(|\,\uparrow\downarrow\rangle - |\,\downarrow\uparrow\rangle)$ at energy $E_0 = -\frac{3}{4}J$. Embedded via $\iota = \iota_1\otimes\iota_2$ into the $16$-dimensional $8$-Majorana Fock space $\mathcal{F}_1\otimes\mathcal{F}_2$ ($D_1 = D_2 = +1$), every inter-site bilinear $\gamma_1^\mu\gamma_2^\nu$ flips $(D_1,D_2) = (+1,+1)\to(-1,-1)$, every on-site $\hat{\mathbf{L}}_i$ vanishes by singlet invariance, and every $\hat{\mathbf{R}}_i$ annihilates $D_i=+1$. Hence **every two-point Majorana covariance vanishes identically**, $\Omega_{pq} \equiv 0$, so Gaussian Wick contraction predicts $\langle\sigma_1^z\sigma_2^z\rangle_{\mathrm{Wick}} = 0$ while the exact singlet gives $-1$ (connected fourth cumulant $\kappa_4 = -1$). The exact ground state $\rho_{\mathrm{singlet}}$ lies strictly outside $\mathcal{M}_{\mathrm{QF}}$.

Focusing squarely on **zero temperature ($T = 0$)**, we now formulate sc-MFT in completely general language for an arbitrary $R$-body spin Hamiltonian on any graph/hypergraph—deriving closed-form single-particle matrices $\mathbf{A}$ through both Hubbard–Stratonovich path integrals and Grassmannian geometry before specializing back to concrete two-body and chiral three-spin lattice models.

## 1. Abstracted $R$-body hypergraph Hamiltonian and gauge cochains $(\mathsf{V}_i, \mathsf{U}_{ij})$ {#general-hamiltonian}

On a finite lattice $\Lambda = (\mathcal{V}, \mathcal{E})$ ($N = |\mathcal{V}|$), concrete spin-$1/2$ models typically start from two-body exchange plus Zeeman fields (optionally augmented by a chiral three-spin term $H_3$):

$$
H = \frac{1}{2}\sum_{i,j\in\mathcal{V}}\sum_{a,b} J_{ij}^{ab}\,S_i^a S_j^b - \sum_{i\in\mathcal{V}}\sum_a h_i^a S_i^a \;\; \Bigl(\,+\, H_3\,\Bigr) \in \mathcal{A}_{\mathrm{spin}} \qquad (\mathbf{J}_{ji} = \mathbf{J}_{ij}^T).
$$

To expose the universal structure of Majorana sc-MFT across *any* graph and *any* interaction order, we abstract this to a general $R$-body spin Hamiltonian on a finite vertex set $\mathcal{V}$ (a weighted hypergraph):

$$
H_\Lambda = \sum_{r=1}^R H_\Lambda^{(r)},
\qquad
H_\Lambda^{(r)} = \sum_{\{i_1,\dots,i_r\}\in\binom{\mathcal{V}}{r}}\sum_{a_1,\dots,a_r} J_{i_1\cdots i_r}^{a_1\cdots a_r}\,S_{i_1}^{a_1}\cdots S_{i_r}^{a_r},
$$

encompassing Zeeman fields ($H_\Lambda^{(1)}$), arbitrary two-body exchanges ($H_\Lambda^{(2)}$), chiral three-spin terms ($H_\Lambda^{(3)}$), and four-spin ring-exchange or plaquette terms ($H_\Lambda^{(4)}$). Introducing composite indices $\alpha = (i, a) \in \mathcal{V}\times\{x,y,z\}$ and local Hermitian even-parity Majorana bilinears $\hat{O}_\alpha \equiv \frac{\mathrm{i}}{4}\gamma^T \mathsf{W}_\alpha \gamma$ ($\mathsf{W}_\alpha \in \mathfrak{so}(4N)$ supported strictly on vertex $i$; for Kitaev's lift, $\mathsf{W}_{(i,a)} = \mathsf{L}^a - \mathsf{R}^a$ on block $i$), the extended-space Hamiltonian becomes a **standardized totally symmetric tensor polynomial**:

$$
\widehat{H}_\lambda = \sum_{r=1}^R \frac{1}{r!}\sum_{\alpha_1,\dots,\alpha_r} K^{(r)}_{\alpha_1\cdots\alpha_r}\,\hat{O}_{\alpha_1}\cdots\hat{O}_{\alpha_r} + \sum_{i\in\mathcal{V}}\sum_a \lambda_i^a\,\hat{R}_i^a,
$$

where $K^{(r)}_{\alpha_1\cdots\alpha_r}$ is totally symmetric in $(\alpha_1,\dots,\alpha_r)$ and vanishes whenever two indices share a site (so all factors strictly commute, $[\hat{O}_{\alpha_m}, \hat{O}_{\alpha_n}] = 0$).

Partitioning the global real skew-symmetric covariance $\Omega_{pq} = \mathrm{i}\langle\gamma^p\gamma^q - \delta_{pq}\mathbf{1}\rangle \in \mathfrak{so}(4N)$ into $4\times 4$ blocks separates two physically distinct objects: on-site blocks $\mathsf{V}_i^{\mu\nu} \equiv \Omega_{ii}^{\mu\nu} = \mathrm{i}\langle\gamma_i^\mu\gamma_i^\nu - \delta^{\mu\nu}\mathbf{1}\rangle \in \mathfrak{so}(4)$ (6 real local parameters) and directed inter-site blocks $\mathsf{U}_{ij}^{\mu\nu} \equiv \Omega_{ij}^{\mu\nu} = \mathrm{i}\langle\gamma_i^\mu\gamma_j^\nu\rangle \in \mathbb{R}^{4\times 4}$ ($\mathsf{U}_{ji} = -\mathsf{U}_{ij}^T$). In lattice gauge theory and algebraic topology, a vertex is a $0$-simplex and a directed edge $(i,j)$ is a $1$-simplex, so $\mathsf{V}_i$ is a **vertex $0$-cochain** and $\mathsf{U}_{ij}$ is an antisymmetric **edge $1$-cochain**. Under local orthogonal gauge rotations $\gamma_i \mapsto O_i\gamma_i$ ($O_i \in \mathrm{SO}(4)$), they transform distinctly:

$$
\mathsf{V}_i \;\longmapsto\; O_i\,\mathsf{V}_i\,O_i^T \quad (\text{adjoint } 0\text{-cochain}),
\qquad
\mathsf{U}_{ij} \;\longmapsto\; O_i\,\mathsf{U}_{ij}\,O_j^T \quad (\text{bifundamental } 1\text{-cochain}),
$$

so $\mathsf{V}_i$ carries local invariants while ordered products of $\mathsf{U}_{ij}$ around closed plaquettes form gauge-invariant Wilson loops.

## 2. Derivation I: Path-integral HS theory for the abstracted $R$-body Hamiltonian {#hs-derivation}

Majorana Grassmann path integrals carry three peculiarities relative to complex fermions: (1) real self-conjugate Grassmann fields $\gamma^p(\tau)$ give a $\frac{1}{4}\gamma^T\partial_\tau\gamma$ Berry phase and integrate to a **Pfaffian** (signed square root of a determinant); (2) elementary bilinears $O_{pq} = \mathrm{i}\gamma^p\gamma^q$ are Hermitian and involutory ($O_{pq}^2 = \mathbf{1} \implies |\langle O_{pq}\rangle| \le 1$), while local Kitaev spin bilinears satisfy $\|\hat{O}_\alpha\|_{\mathrm{op}} = \frac{1}{2}$ ($|\langle\hat{O}_\alpha\rangle| \le \frac{1}{2}$); and (3) every quadratic kernel $\mathbf{A}$ is strictly real skew-symmetric.

Taking the **repulsive case ($g > 0$) first**, any commuting bilinear product $g\,\hat{O}_1\hat{O}_2$ decouples exactly at time slice $\Delta\tau$ along the two-real-variable anti-conjugate contour $\phi_{1,2} = \mathrm{i}u \pm v$ ($(u,v) \in \mathbb{R}^2$), which guarantees strict Gaussian convergence $+\Delta\tau\,g\,\phi_1\phi_2 = -\Delta\tau\,g(u^2+v^2) \le 0$:

$$
\exp\bigl(-\Delta\tau\,g\,\hat{O}_1\hat{O}_2\bigr)
= \frac{\Delta\tau\,g}{\pi}\iint_{\mathbb{R}^2}\mathrm{d}u\,\mathrm{d}v\;
  \exp\Bigl(-\Delta\tau\,g\bigl[\phi_2\hat{O}_1 + \phi_1\hat{O}_2 - \phi_1\phi_2\bigr]\Bigr)
\qquad (g > 0).
$$

For the **attractive case ($g < 0$)**, rotating the contour by $90^\circ$ to $\phi_{1,2} = u \pm \mathrm{i}v$ yields $+\Delta\tau\,g\,\phi_1\phi_2 = -\Delta\tau|g|(u^2+v^2) \le 0$ and the exact same formula with prefactor $\frac{\Delta\tau|g|}{\pi}$. Extending to all interaction orders $r = 1,\dots,R$ (using Gaussian HS for $r = 2$ and exact functional Dirac deltas $\mu_\alpha(\hat{O}_\alpha - \phi_\alpha)$ for $r \ge 3$) yields a purely quadratic Grassmann action with **explicit closed-form** single-particle matrix and counterterm:

$$
\begin{aligned}
\mathbf{A}_{\mathrm{HS}}(\phi, \boldsymbol{\lambda})
&= \sum_{\alpha} K^{(1)}_\alpha\,\mathsf{W}_\alpha
  + \sum_{r=2}^{R}\frac{1}{(r-1)!}\sum_{\alpha_1,\dots,\alpha_r} K^{(r)}_{\alpha_1\cdots\alpha_r}\,\phi_{\alpha_2}\cdots\phi_{\alpha_r}\,\mathsf{W}_{\alpha_1}
  + \sum_{i,a} \lambda_i^a\,\mathsf{R}_i^a, \\
E_{\mathrm{const}}^{\mathrm{HS}}(\phi)
&= -\sum_{r=2}^{R}\frac{r-1}{r!}\sum_{\alpha_1,\dots,\alpha_r} K^{(r)}_{\alpha_1\cdots\alpha_r}\,\phi_{\alpha_1}\cdots\phi_{\alpha_r}.
\end{aligned}
$$

Integrating out $\gamma(\tau)$ yields $S_{\mathrm{eff}}(\phi,\boldsymbol{\lambda}) = -\ln\operatorname{Pf}[\partial_\tau + \mathrm{i}\mathbf{A}_{\mathrm{HS}}(\phi,\boldsymbol{\lambda})] + \int_0^\beta\mathrm{d}\tau\,E_{\mathrm{const}}^{\mathrm{HS}}(\phi)$, with $T \to 0$ energy $E_{\mathrm{MF}}^{\mathrm{HS}} = -\frac{1}{2}\sum_k \varepsilon_k + E_{\mathrm{const}}^{\mathrm{HS}}(\phi)$. Differentiating both closed-form expressions directly with respect to $\phi_\gamma$ cancels every combinatorial prefactor identically across all $r \ge 2$:

$$
-\frac{1}{4}\operatorname{Tr}\!\left(\frac{\partial\mathbf{A}_{\mathrm{HS}}}{\partial\phi_\gamma}\Omega\right) + \frac{\partial E_{\mathrm{const}}^{\mathrm{HS}}}{\partial\phi_\gamma}
= \sum_{r=2}^{R}\frac{1}{(r-2)!}\sum_{\alpha_1,\dots,\alpha_{r-1}} K^{(r)}_{\alpha_1\cdots\alpha_{r-1}\gamma}\,\phi_{\alpha_2}\cdots\phi_{\alpha_{r-1}}\bigl(\langle\hat{O}_{\alpha_1}\rangle_\Omega - \phi_{\alpha_1}\bigr) = 0,
$$

solved self-consistently by $\phi_\alpha = -\frac{1}{4}\operatorname{Tr}(\mathsf{W}_\alpha\Omega) = \langle\hat{O}_\alpha\rangle_\Omega$ and $\Omega = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}_{\mathrm{HS}})$.

**Preview of the 1PI Fierz caveat:** Decoupling strictly in the on-site basis $\{\hat{O}_{(i,a)}\}$ produces only Hartree matrices in $\mathbf{A}_{\mathrm{HS}}$, whereas Fierz-rearranging into link bilinears produces only Fock hopping, and any exact 1PI single-time-slice split must satisfy $\alpha_D + \alpha_{F_1} + \alpha_{F_2} = 1$. After deriving the Fierz-free Grassmannian equations below, Section 4 unpacks the exact 1PI vs. 2PI diagrammatic resolution in full.

## 3. Derivation II: Algebraic Grassmannian and closed-form $\mathbf{A}^{(1)}, \mathbf{A}^{(2)}, \mathbf{A}^{(3)}$ {#grassmannian}

On the CAR algebra $\mathcal{A}_{\mathrm{CAR}}(\mathbb{R}^{4N})$ (Araki 1970; Bach–Lieb–Solovej 1994), a **quasi-free (Gaussian) state** $\omega_\Omega$ obeys Wick's Pfaffian law $\omega_\Omega(\gamma^{p_1}\cdots\gamma^{p_{2k}}) = (-\mathrm{i})^k\operatorname{Pf}[\Omega_{p_r p_s}]$, with positivity $\mathbf{1} + \mathrm{i}\Omega \succeq 0 \iff \|\Omega\|_2 \le 1$ and pure boundary $\Omega^2 = -\mathbf{1}$. Naming this pure boundary the **real orthogonal Grassmannian** $\mathrm{Gr}(2N, 4N) \cong \mathrm{O}(4N)/\mathrm{U}(2N)$ solves three problems at once:

- **Tangent-space stationarity:** Its tangent space $T_\Omega\mathrm{Gr} = \{\Xi\in\mathfrak{so}(4N) : \Xi\Omega + \Omega\Xi = 0\}$ converts constrained nonlinear optimization over $\Omega^2 = -\mathbf{1}$ directly into $[\mathbf{A}, \Omega] = 0$.
- **Disconnected fermion-parity topology:** $\mathrm{Gr}(2N, 4N)$ splits into two disconnected islands $\operatorname{Pf}(\Omega) = \pm 1$, explaining why fermion parity can flip only across a spectral gap closing.
- **Complex structures and real solvers:** Every pure $\Omega$ defines a complex structure on $\mathbb{R}^{4N}$, directly guiding skew-Schur and matrix-sign solvers (Part 4).

Minimizing the $T = 0$ Rayleigh–Ritz energy $\mathcal{E}_\lambda(\Omega) = \sum_{r=1}^R E^{(r)}(\Omega) + \sum_{i,a}\lambda_i^a\langle\hat{R}_i^a\rangle_\Omega$ over $\mathcal{M}_{\mathrm{QF}}$ defines the single-particle matrix $\mathbf{A}(\Omega, \boldsymbol{\lambda}) \in \mathfrak{so}(4N)$ via the **explicit skew-gradient recipe**:

$$
\delta\mathcal{E}_\lambda(\Omega) = -\frac{1}{4}\operatorname{Tr}\bigl(\mathbf{A}(\Omega,\boldsymbol{\lambda})\,\delta\Omega\bigr)
\quad\Longleftrightarrow\quad
A_{pq}(\Omega, \boldsymbol{\lambda}) = 2\left(\frac{\partial\mathcal{E}_\lambda}{\partial\Omega_{pq}} - \frac{\partial\mathcal{E}_\lambda}{\partial\Omega_{qp}}\right) = 4\,\bigl(\nabla_\Omega\mathcal{E}_\lambda\bigr)_{pq}.
$$

Because $E^{(r)}(\Omega)$ is homogeneous of degree $r$ in $\Omega$, Euler's theorem proves $-\frac{1}{4}\operatorname{Tr}(\mathbf{A}^{(r)}\Omega) = r\,E^{(r)}(\Omega)$, yielding the **universal multi-body counterterm** $E_{\mathrm{const}}(\Omega) = -\sum_{r=2}^R (r-1)E^{(r)}(\Omega) = -E^{(2)} - 2E^{(3)} - 3E^{(4)} - \cdots$, restoring $\omega_\Omega(\widehat{H}_{\mathrm{MF}}) = \mathcal{E}_\lambda(\Omega)$ identically. Writing $o_\alpha \equiv \langle\hat{O}_\alpha\rangle_\Omega = -\frac{1}{4}\operatorname{Tr}(\mathsf{W}_\alpha\Omega)$, evaluating the Pfaffian and differentiating gives closed-form, automatically skew-symmetric matrices for **$r = 1, 2, 3$**:

$$
\begin{aligned}
\mathbf{A}^{(1)} &= \sum_{\alpha} K^{(1)}_\alpha\,\mathsf{W}_\alpha \quad\bigl(\text{plus }\sum_{i,a}\lambda_i^a\mathsf{R}_i^a\bigr), \\
\mathbf{A}^{(2)}(\Omega) &= \sum_{\alpha,\beta} K^{(2)}_{\alpha\beta}\,o_\beta\,\mathsf{W}_\alpha + \frac{1}{2}\sum_{\alpha,\beta} K^{(2)}_{\alpha\beta}\,\mathsf{W}_\alpha\,\Omega\,\mathsf{W}_\beta, \\
\mathbf{A}^{(3)}(\Omega) &= \frac{1}{2}\sum_{\alpha,\beta,\delta} K^{(3)}_{\alpha\beta\delta}\!\left[\Bigl(o_\beta o_\delta - \frac{1}{8}\operatorname{Tr}(\mathsf{W}_\beta\Omega\mathsf{W}_\delta\Omega)\Bigr)\mathsf{W}_\alpha + o_\alpha\,\mathsf{W}_\beta\Omega\mathsf{W}_\delta + \frac{1}{2}\,\mathsf{W}_\alpha\Omega\mathsf{W}_\beta\Omega\mathsf{W}_\delta\right].
\end{aligned}
$$

When $\mathbf{A}$ is gapped, stationarity $[\mathbf{A}, \Omega] = 0$ selects the unique pure ground state $\Omega = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A})$. Whenever a gap closes ($\dim\ker\mathbf{A} = 2m > 0$), pure states span a degenerate Grassmannian face $\mathrm{Gr}(m, 2m)$ (capable of spontaneous symmetry breaking or parity selection), whereas setting $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ yields the symmetry-preserving maximally mixed $T \to 0^+$ limit (with zero-mode entropy $m\ln 2$).

## 4. Fierz channel ambiguity, 1PI vs. 2PI effective actions, and Majorana diagrams {#fierz-1pi-2pi}

Why did the Hubbard–Stratonovich derivation (Section 2) produce only Hartree matrices while the Grassmannian derivation (Section 3) produced both Hartree and Fock terms simultaneously? Isolate any single quartic interaction of four distinct real Majoranas $A = \gamma_i^\mu$, $B = \gamma_i^\nu$, $C = \gamma_j^\rho$, $D = \gamma_j^\sigma$ ($i \neq j$). Because distinct Majoranas strictly anticommute and are self-conjugate, the *same* operator admits exactly $3!! = 3$ bilinear reorderings—unifying direct, exchange, and Cooper/anomalous channels because Majorana lines carry no charge arrow:

$$
V_{ij} = g\,(\mathrm{i}AB)(\mathrm{i}CD)
= g\Bigl[\alpha_D\,(\mathrm{i}AB)(\mathrm{i}CD) - \alpha_{F_1}\,(\mathrm{i}AC)(\mathrm{i}BD) + \alpha_{F_2}\,(\mathrm{i}AD)(\mathrm{i}BC)\Bigr],
\qquad \alpha_D + \alpha_{F_1} + \alpha_{F_2} = 1.
$$

On a Kitaev bond, $D$ is local magnetic Weiss exchange ($\mathsf{V}_i, \mathsf{V}_j$), $F_1$ is the exact Kitaev spin-liquid bond channel ($\mathsf{U}_{ij}^{cc}, \mathsf{U}_{ij}^{00}$), and $F_2$ is cross-flavor hybridization ($\mathsf{U}_{ij}^{c0}, \mathsf{U}_{ij}^{0c}$). In the **exact path integral**, all choices summing to $1$ are identical because the missing channels live inside one-boson-loop and higher $\delta\phi$-fluctuations of the **1PI effective action** $\Gamma_{1\mathrm{PI}}[\phi_{\mathrm{cl}}] = S_{\mathrm{eff}}[\phi_{\mathrm{cl}}; \boldsymbol{\alpha}] + \frac{1}{2}\operatorname{Tr}\ln(\delta^2 S_{\mathrm{eff}}/\delta\phi^2) + \cdots$. Truncating to the static tree-level saddle $\Gamma_{1\mathrm{PI}}^{(0)}$ drops those bosonic loops and freezes the channel weights at $(\alpha_D, \alpha_{F_1}, \alpha_{F_2})$ instead of the exact Gaussian Pfaffian weights $(1, 1, 1)$:

$$
\omega_\Omega(V_{ij}) = g\bigl(\Omega_{AB}\Omega_{CD} - \Omega_{AC}\Omega_{BD} + \Omega_{AD}\Omega_{BC}\bigr),
\qquad
-\frac{1}{8}\operatorname{Tr}(\mathsf{W}_\alpha\Omega\mathsf{W}_\beta\Omega) = \frac{1}{4}\bigl(-\Omega_{AC}\Omega_{BD} + \Omega_{AD}\Omega_{BC}\bigr).
$$

Two elementary exact diagnostics expose how severe static 1PI bias is:

- **Antiferromagnetic Kitaev–Zeeman dimer ($H = K S_1^z S_2^z - h(S_1^z + S_2^z)$, $K > 0$):** Comparing the feasible QSL ($F_1$, exact energy $-\frac{K}{4}$) and polarized ($D$, exact energy $+\frac{K}{4} - h$) branches gives the exact transition at $h_c^{\mathrm{2PI}} = h_c^{\mathrm{exact}} = \frac{K}{2}$. Under *any* static 1PI split $\alpha_D + \alpha_{F_1} = 1$ ($\alpha_{F_2} = 0$), $E_{1\mathrm{PI}}^{\mathrm{QSL}} = -(1-\alpha_D)\frac{K}{4}$ and $E_{1\mathrm{PI}}^{\mathrm{pol}} = +\alpha_D\frac{K}{4} - h$ cross at $h_c^{\mathrm{1PI}} = \frac{K}{4}$ (**off by an exact factor of 2 regardless of $\alpha_D$!**), and for every $\alpha_D < 1$ and $h > \frac{K}{2}$, $E_{1\mathrm{PI}}^{\mathrm{pol}} < E_0$ **violates the Rayleigh–Ritz variational bound**.
- **Competing attractive orders ($E_{\mathrm{QSL}} < 0$ in $F_1$ vs. $E_{\mathrm{mag}} < 0$ in $D$):** Static 1PI shifts the first-order phase boundary to $E_{\mathrm{QSL}}/E_{\mathrm{mag}} = \alpha_D / (1 - \alpha_D)$, sweeping continuously from $0$ to $\infty$ as $\alpha_D \in (0, 1)$.

Quantum field theory resolves this completely by passing from a single-channel boson $\phi$ (**1PI**) to the full Euclidean Majorana Green's function $G_{pq}(\tau,\tau') = -\langle\mathcal{T}_\tau\gamma^p(\tau)\gamma^q(\tau')\rangle$ (**2PI Luttinger–Ward / Cornwall–Jackiw–Tomboulis effective action**), with Matsubara propagator $G(\mathrm{i}\omega_m) = 2(\mathrm{i}\omega_m\mathbf{1} - \mathrm{i}\mathbf{A})^{-1}$, antisymmetry $G(-\mathrm{i}\omega_m)^T = -G(\mathrm{i}\omega_m)$, equal-time jump $G(\tau,\tau^-) - G(\tau,\tau^+) = -2\mathbf{1}$, and symmetric bridge $G_{\mathrm{sym}} = \frac{1}{\beta}\sum_{\omega_m} G(\mathrm{i}\omega_m) = \mathrm{i}\Omega$:

$$
\Gamma_{2\mathrm{PI}}[G] = \frac{1}{2}\operatorname{Tr}\ln(-G) - \frac{1}{2}\operatorname{Tr}\bigl(G_0^{-1}G - \mathbf{1}\bigr) + \Phi_{\mathrm{LW}}[G],
\qquad
G^{-1} = G_0^{-1} - \Sigma[G],
\qquad
\delta\Phi_{\mathrm{LW}}[G] = \frac{1}{2}\operatorname{Tr}\bigl(\Sigma[G]\,\delta G\bigr).
$$

Keeping all one-vertex 2PI vacuum skeletons intact—the **double-bubble** ($D$), the **oyster** (combining $F_1 + F_2$ into $-\frac{1}{8}\operatorname{Tr}(\mathsf{W}_\alpha\Omega\mathsf{W}_\beta\Omega)$), and multi-body rings ($r \ge 3$)—sets $\Phi_{\mathrm{LW}}^{\mathrm{HF}}[G] = \int_0^\beta\mathrm{d}\tau\sum_{r=2}^R E^{(r)}(\Omega[G(\tau)])$. Cutting one dressed $G$ line yields the exact Fierz-free 1PI self-energy $\Sigma_{\mathrm{HF}} = \frac{\mathrm{i}}{2}\mathbf{A}_{\mathrm{int}}(\Omega)$ (Hartree tadpole $\mathbf{B}_i$ plus Fock exchange arc $\mathbf{A}_{ij}$), and the 2PI Legendre subtraction reproduces the universal Euler double-counting counterterm identically:

$$
-\frac{1}{2\beta}\operatorname{Tr}\bigl(\Sigma_{\mathrm{HF}}\,G\bigr) + \frac{\Phi_{\mathrm{LW}}^{\mathrm{HF}}}{\beta}
= +\frac{1}{4}\operatorname{Tr}\bigl(\mathbf{A}_{\mathrm{int}}\,\Omega\bigr) + \sum_{r=2}^R E^{(r)}(\Omega)
= -\sum_{r=2}^R (r - 1)\,E^{(r)}(\Omega) = E_{\mathrm{const}}(\Omega),
$$

proving $\lim_{\beta\to\infty}\Gamma_{2\mathrm{PI}}^{\mathrm{HF}}[G]/\beta = \mathcal{E}_\lambda(\Omega)$ across all $R$-body orders! Beyond static sc-MFT, adding two-vertex 2PI sunset/basketball skeletons $\Phi_{\mathrm{LW}}^{(2)}[G]$ systematically introduces dynamical self-energies $\Sigma(\mathrm{i}\omega_m)$ (lifetimes, vison continuum) and connected cumulants $\kappa_4 \neq 0$ (recovering the dimer singlet) while preserving Baym–Kadanoff conservation laws and Ward identities.

## 5. Specialization to concrete two-body (+ chiral three-spin) spin-$1/2$ models {#assembly}

Plugging $K^{(1)}_{(i,a)} = -h_i^a$, $K^{(2)}_{(i,a),(j,b)} = J_{ij}^{ab}$, and $\mathsf{W}_{(i,a)} = \mathsf{L}^a - \mathsf{R}^a$ straight into $\mathbf{A}^{(1)} + \mathbf{A}^{(2)}(\Omega)$ immediately recovers the concrete $4\times 4$ bond hopping and on-site blocks in terms of $(\mathsf{U}_{ij}, \mathsf{V}_i)$:

$$
\begin{aligned}
\mathbf{A}_{ij}(\mathsf{U}) &= +\frac{1}{2}\sum_{a,b} J_{ij}^{ab}\,(\mathsf{L}^a - \mathsf{R}^a)\,\mathsf{U}_{ij}\,(\mathsf{L}^b - \mathsf{R}^b), \\
\mathbf{B}_i(\mathsf{V}, \boldsymbol{\lambda}) &= -\sum_a h_{\mathrm{eff},i}^a\,\mathsf{L}^a + \sum_a \bigl(\lambda_i^a + h_{\mathrm{eff},i}^a\bigr)\mathsf{R}^a,
\qquad
h_{\mathrm{eff},i}^a \equiv h_i^a - \sum_{j,b} J_{ij}^{ab}\langle\hat{L}_j^b - \hat{R}_j^b\rangle_\Omega, \\
E_{\mathrm{const}}(\mathsf{U}, \mathsf{V}) &= -\frac{1}{2}\sum_{i,j,a,b} J_{ij}^{ab}\!\left[\frac{1}{16}\bigl\langle\mathsf{L}^a - \mathsf{R}^a, \mathsf{V}_i\bigr\rangle\bigl\langle\mathsf{L}^b - \mathsf{R}^b, \mathsf{V}_j\bigr\rangle + \frac{1}{8}\operatorname{Tr}\!\Bigl(\mathsf{U}_{ij}^T(\mathsf{L}^a - \mathsf{R}^a)\mathsf{U}_{ij}(\mathsf{L}^b - \mathsf{R}^b)\Bigr)\right].
\end{aligned}
$$

Likewise, plugging a chiral three-spin term $H_3 = \sum_{\{i,j,k\}} \kappa_{ijk}\,S_i^x S_j^y S_k^z$ into $\mathbf{A}^{(3)}(\Omega)$ immediately adds the counterterm $-2E^{(3)}(\Omega)$, dressed vertex/nearest-neighbor blocks, and a pure two-step next-nearest-neighbor hopping $\mathbf{A}_{ik}^{(3)} \ni \frac{1}{2}\kappa_{ijk}\,\mathsf{W}_i^x\,\mathsf{U}_{ij}\,\mathsf{W}_j^y\,\mathsf{U}_{jk}\,\mathsf{W}_k^z$. Next, Part 3 unpacks how enforcing $\langle\hat{\mathbf{R}}_i\rangle = \mathbf{0}$ turns this self-consistent cycle into a $T = 0$ min–max saddle.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization, SO(4) Algebra, and Projective Groups](./scmft-part1-so4-spin-representations.html) · **Part 2 (this post)** · [Part 3: KKT Geometry, Analytical Models, and Lift Selection](./scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers and Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
