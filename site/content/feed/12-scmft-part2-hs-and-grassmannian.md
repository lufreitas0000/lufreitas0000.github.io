---
id: "scmft-part2-hs-and-grassmannian"
title: "Majorana Mean-Field Theory (Part 2): Zero-Temperature Hubbard–Stratonovich Decoupling and the Variational Grassmannian"
subtitle: "Wick's theorem as a state property, convergent real-variable HS contours for both coupling signs, T=0 zero-mode degeneracies, and closed-form matrix assembly"
date: "2026-12"
revised_at: "2026-12"
order: 92
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–7)"
prerequisites: "Part 1: Spin-1/2 fractionalization, AQFT constrained kinematics, universal (L^a, R^a) ideals, and Kitaev's single-pair lift Lhat^a - Rhat^a."
conventions: "Zero-temperature (T=0) focus; spin-1/2 units; global real skew covariance Omega_{pq} = i<gamma^p gamma^q - delta_{pq} 1>; vertex 0-cochain V_i = Omega_{ii} and directed edge 1-cochain U_{ij} = Omega_{ij}; matrix inner product <A, B> = Tr(A^T B)."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "hubbard-stratonovich"
  - "grassmannian"
  - "variational-methods"
keywords:
  - "Hubbard-Stratonovich transformation"
  - "convergent HS contour"
  - "quasi-free states"
  - "real orthogonal Grassmannian"
  - "zero-mode degeneracy"
  - "Wick theorem"
  - "double-counting subtraction"
figures:
  - src: "../../assets/img/gallery/feed/scmft-hs-grassmannian-duality.svg"
    alt: "Zero-temperature non-convex Gaussian manifold inside convex state space bracketed by the 2-RDM SDP relaxation, paired with the exact equivalence diagram between Grassmann Hubbard-Stratonovich saddles and T=0 Rayleigh-Ritz stationarity on Gr(2N, 4N)"
    caption: "Zero-temperature geometric and functional-integral equivalence of Majorana sc-MFT: static convergent Hubbard–Stratonovich saddles coincide term-by-term with tangent-plane Rayleigh–Ritz stationarity on the real orthogonal Grassmannian $\\mathrm{Gr}(2N, 4N)$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 2 of a self-contained seven-part theoretical review of zero-temperature Majorana sc-MFT: why Wick factorization defines the Gaussian manifold rather than an operator identity, how convergent two-real-variable HS contours handle both signs of exchange, how T=0 zero-mode degeneracies and parity islands behave on Gr(2N, 4N), and closed-form matrix assembly for arbitrary spin-1/2 exchange J_{ij}."
---

Mean-field decoupling is often introduced with the shorthand $O_1 O_2 \approx \langle O_1\rangle O_2 + O_1\langle O_2\rangle - \langle O_1\rangle\langle O_2\rangle$, as though a quartic operator could be approximated directly by a quadratic operator. That shorthand obscures both the physics and the mathematics. What this rule actually expresses is **Wick's theorem**: inside a *Gaussian (quasi-free)* many-body state, every higher-order correlation function factors completely into sums of products of two-point contractions.

An exact two-spin counterexample shows why Wick factorization is **never an identity on operators**. Take two spin-$1/2$ moments in the exact physical ($D_1 = D_2 = +1$) spin singlet $|\Psi_{\mathrm{singlet}}\rangle = \frac{1}{\sqrt{2}}(|\!\uparrow\downarrow\rangle - |\!\downarrow\uparrow\rangle)$. Any inter-site Majorana bilinear $\gamma_1^\mu\gamma_2^\nu$ anticommutes with $D_1$ and $D_2$, flipping $(+1,+1) \to (-1,-1)$ and therefore having zero expectation value; on-site bilinears decompose into $\hat{\mathbf{L}}_i$ (zero by singlet invariance) and $\hat{\mathbf{R}}_i$ (zero on $D_i = +1$). Thus **every single two-point Majorana covariance vanishes identically**, $\Omega_{pq} \equiv 0$, so Gaussian Wick factorization predicts $\langle\sigma_1^z\sigma_2^z\rangle_{\mathrm{Wick}} = 0$ whereas the exact singlet has $\langle\sigma_1^z\sigma_2^z\rangle = -1$ (connected fourth cumulant $\kappa_4 = -1$).

Focusing squarely on **zero temperature ($T = 0$)**—where quantum spin liquids live and where spectral gaps, zero modes, and fermion-parity sectors must be treated with care—we derive self-consistent mean-field theory (sc-MFT) through two completely independent routes: a convergent Grassmann path integral and direct Rayleigh–Ritz geometry on the real orthogonal Grassmannian. Both land on the exact same matrix equations.

## 1. General spin-1/2 Hamiltonian and gauge cochains $(\mathsf{V}_i, \mathsf{U}_{ij})$ {#general-hamiltonian}

On any finite lattice $\Lambda = (\mathcal{V}, \mathcal{E})$ with $N$ sites, consider a completely general two-body plus Zeeman spin-$1/2$ Hamiltonian $H \in \mathcal{A}_{\mathrm{spin}}$ (with $J_{ii}^{ab} = 0$ and transposition symmetry $\mathbf{J}_{ji} = \mathbf{J}_{ij}^T$, accommodating Heisenberg, Kitaev, $\Gamma, \Gamma'$, and antisymmetric Dzyaloshinskii–Moriya couplings):

$$
H = \frac{1}{2}\sum_{i,j\in\mathcal{V}}\sum_{a,b} J_{ij}^{ab}\,S_i^a S_j^b - \sum_{i\in\mathcal{V}}\sum_a h_i^a S_i^a.
$$

Lifting $S_i^a \mapsto \hat{L}_i^a - \hat{R}_i^a = \frac{\mathrm{i}}{4}\gamma_i^T(\mathsf{L}^a - \mathsf{R}^a)\gamma_i$ via Kitaev's single-pair lift from Part 1 and adding site-resolved gauge Lagrange multipliers $\boldsymbol{\lambda}_i \in \mathbb{R}^3$ produces the quartic extended Hamiltonian $\widehat{H}_\lambda \in \pi_+(H) + \mathcal{I}_{\mathrm{unphys}}$:

$$
\widehat{H}_\lambda = -\frac{1}{32}\sum_{i,j,a,b} J_{ij}^{ab}\bigl(\gamma_i^T(\mathsf{L}^a-\mathsf{R}^a)\gamma_i\bigr)\bigl(\gamma_j^T(\mathsf{L}^b-\mathsf{R}^b)\gamma_j\bigr) - \frac{\mathrm{i}}{4}\sum_{i,a} h_i^a \gamma_i^T(\mathsf{L}^a-\mathsf{R}^a)\gamma_i + \frac{\mathrm{i}}{4}\sum_{i,a}\lambda_i^a \gamma_i^T\mathsf{R}^a\gamma_i.
$$

Collecting all $4N$ Hermitian Majoranas into a global vector $\gamma = (\gamma^1, \dots, \gamma^{4N})^T$, the real skew-symmetric covariance matrix $\Omega_{pq} \equiv \mathrm{i}\langle\gamma^p\gamma^q - \delta_{pq}\mathbf{1}\rangle \in \mathfrak{so}(4N)$ splits naturally into $4\times 4$ blocks:

$$
\mathsf{V}_i \equiv \Omega_{ii} \in \mathfrak{so}(4) \quad\text{(vertex 0-cochain)},
\qquad
\mathsf{U}_{ij} \equiv \Omega_{ij} \in \mathbb{R}^{4\times 4}, \;\; \mathsf{U}_{ji} = -\mathsf{U}_{ij}^T \quad\text{(edge 1-cochain)}.
$$

This lattice-gauge-theory viewpoint is immediately clarifying: under local gauge rotations $\gamma_i \mapsto O_i\gamma_i$ ($O_i \in \mathrm{SO}(4)$), the vertex block transforms covariantly ($\mathsf{V}_i \mapsto O_i \mathsf{V}_i O_i^T$, a $0$-cochain carrying local spin magnetization and gauge leakage) while the directed bond block transforms as a parallel transporter ($\mathsf{U}_{ij} \mapsto O_i \mathsf{U}_{ij} O_j^T$, a $1$-cochain carrying inter-site spinon hopping and pairing).

## 2. Derivation I: Convergent Grassmann Hubbard–Stratonovich path integral {#hs-derivation}

Promote $\gamma^p$ to antiperiodic Grassmann fields $\gamma^p(\tau)$ on $\tau \in [0, \beta)$ (taking $\beta \to \infty$ for $T = 0$) with Euclidean action $S(\gamma, \boldsymbol{\lambda}) = \int_0^\beta \mathrm{d}\tau\,[\frac{1}{4}\gamma^T\partial_\tau\gamma + \widehat{H}_\lambda(\gamma,\boldsymbol{\lambda})]$. Why bother introducing auxiliary Hubbard–Stratonovich (HS) fields? Because the path integral over Grassmann variables can be evaluated **in closed form** if and only if the action is strictly quadratic in $\gamma$.

Any quartic product $g\,O_1 O_2$ of commuting Hermitian bilinears ($g \in \mathbb{R} \setminus \{0\}$) decouples **with zero approximation** at every time slice $\Delta\tau > 0$ using two real integration variables $(u, v) \in \mathbb{R}^2$. Defining two complex-conjugate linear combinations $\phi_1, \phi_2$ whose orientation depends on the **sign of $g$**:

$$
\begin{aligned}
g < 0 \;\text{(attractive/ferromagnetic):}\quad & \phi_1 = u + \mathrm{i}v, & \phi_2 &= u - \mathrm{i}v, \\
g > 0 \;\text{(repulsive/antiferromagnetic):}\quad & \phi_1 = \mathrm{i}u + v, & \phi_2 &= \mathrm{i}u - v,
\end{aligned}
$$

we verify immediately that $\phi_1\phi_2 = \operatorname{sgn}(-g)(u^2 + v^2)$, so the quadratic Gaussian damping factor in the integrand is **strictly negative definite for both signs of $g$**:

$$
+\Delta\tau\,g\,\phi_1\phi_2 = -\Delta\tau\,|g|\,(u^2 + v^2) \;\le\; 0.
$$

Completing the square on $\mathbb{R}^2$ establishes the exact convergent two-real-variable HS identity for arbitrary real $g \neq 0$:

$$
\exp\bigl(-\Delta\tau\,g\,O_1 O_2\bigr)
= \frac{\Delta\tau\,|g|}{\pi}\iint_{\mathbb{R}^2}\mathrm{d}u\,\mathrm{d}v\;
  \exp\Bigl(-\Delta\tau\,g\bigl[\phi_2 O_1 + \phi_1 O_2 - \phi_1\phi_2\bigr]\Bigr).
$$

Notice that the two real degrees of freedom $(u, v)$ play a clear algebraic role: $\phi_1$ and $\phi_2$ are *not* independent complex fields (which would require $4$ real dimensions and diverge), but a single $2$-real-dimensional contour in $\mathbb{C}^2$ on which the real saddle point $\phi_1^* = \langle O_1\rangle$, $\phi_2^* = \langle O_2\rangle$ is reached smoothly by Cauchy contour deformation while the counterterm $-g\phi_1\phi_2$ prevents double-counting automatically.

Decoupling all active vertex (Hartree, $\mathsf{V}_i$) and edge (Fock, $\mathsf{U}_{ij}$) channels symmetrically renders the Grassmann action purely quadratic, $S_{\mathrm{HS}} = \int_0^\beta\mathrm{d}\tau\,[\frac{1}{4}\gamma^T(\partial_\tau + \mathrm{i}\mathbf{A}(\Phi,\boldsymbol{\lambda}))\gamma + E_{\mathrm{const}}(\Phi)]$. Integrating out the Majoranas now collapses the $4N$-body quantum problem into an exact classical effective Pfaffian action for the auxiliary fields alone:

$$
S_{\mathrm{eff}}(\Phi, \boldsymbol{\lambda}) = -\ln\operatorname{Pf}\bigl[\partial_\tau + \mathrm{i}\mathbf{A}(\Phi, \boldsymbol{\lambda})\bigr] + \int_0^\beta\mathrm{d}\tau\,E_{\mathrm{const}}(\Phi).
$$

Zero-temperature sc-MFT is the **static ($\tau$-independent) stationary-phase saddle** of $S_{\mathrm{eff}}$ as $\beta \to \infty$. Letting $\pm\varepsilon_k$ ($\varepsilon_k \ge 0$) be the eigenvalues of the Hermitian matrix $\mathrm{i}\mathbf{A}$, the $T \to 0$ ground-state energy and self-consistent covariance are

$$
E_{\mathrm{MF}}(\Phi, \boldsymbol{\lambda}) = -\frac{1}{2}\sum_{k=1}^{2N}\varepsilon_k + E_{\mathrm{const}}(\Phi),
\qquad
\Omega = \mathrm{i}\operatorname{sgn}\bigl(\mathrm{i}\mathbf{A}(\Phi, \boldsymbol{\lambda})\bigr) = -\mathbf{A}|\mathbf{A}|^{-1}.
$$

(Finite temperature $T = \beta^{-1} > 0$ simply smooths $\operatorname{sgn}(\cdot) \to \tanh(\frac{\beta}{2}\cdot)$ and acts as a convenient mathematical regulator across gap closings.)

## 3. Derivation II: Algebraic quasi-free states, the Grassmannian, and $T = 0$ zero modes {#grassmannian}

Why bother with a second, purely operator-algebraic derivation? Because functional integrals obscure quantum admissibility and zero-mode degeneracies, whereas operator geometry makes them crystal clear. On the CAR algebra $\mathcal{A}_{\mathrm{CAR}}(\mathbb{R}^{4N})$ (Araki 1970; Bach–Lieb–Solovej 1994), a **quasi-free (Gaussian) state** $\omega_\Omega$ is defined by Wick's theorem via its real skew covariance $\Omega \in \mathfrak{so}(4N)$:

$$
\omega_\Omega\bigl(\gamma^{p_1}\cdots\gamma^{p_{2k}}\bigr) = (-\mathrm{i})^k \operatorname{Pf}\bigl[\Omega_{p_r p_s}\bigr]_{1\le r,s\le 2k}.
$$

Positivity ($\omega_\Omega(O^\dagger O) \ge 0$) holds if and only if $\mathbf{1} + \mathrm{i}\Omega \succeq 0 \iff \|\Omega\|_2 \le 1$. Pure Gaussian states saturate $\Omega^2 = -\mathbf{1}$ and form the compact homogeneous manifold known as the **real orthogonal Grassmannian**,

$$
\mathrm{Gr}(2N, 4N) \cong \frac{\mathrm{O}(4N)}{\mathrm{U}(2N)},
\qquad
T_\Omega\mathrm{Gr}(2N, 4N) = \bigl\{\Xi \in \mathfrak{so}(4N) : \Xi\Omega + \Omega\Xi = 0\bigr\},
$$

disconnected into two topological **fermion-parity islands** labeled by $\operatorname{Pf}(\Omega) = +1$ and $\operatorname{Pf}(\Omega) = -1$. Although the covariance ball $\|\Omega\|_2 \le 1$ is convex, the manifold of Gaussian density matrices $\mathcal{M}_{\mathrm{QF}}$ is **non-convex** because the Pfaffian is nonlinear in $\Omega$ (which is why $\rho_{\mathrm{singlet}}$ lies outside $\mathcal{M}_{\mathrm{QF}}$).

Restricting the $T = 0$ Rayleigh–Ritz energy $\mathcal{E}_\lambda(\Omega) \equiv \omega_\Omega(\widehat{H}_\lambda)$ to $\mathcal{M}_{\mathrm{QF}}$ defines the single-particle matrix $\mathbf{A}(\Omega,\boldsymbol{\lambda}) \in \mathfrak{so}(4N)$ uniquely as the skew gradient $\delta\mathcal{E}_\lambda = -\frac{1}{4}\operatorname{Tr}(\mathbf{A}\,\delta\Omega)$. Because the quartic interaction energy $E_{\mathrm{int}}(\Omega)$ is homogeneous of degree $2$ in $\Omega$, Euler's theorem gives $\omega_\Omega(\frac{\mathrm{i}}{4}\gamma^T\mathbf{A}\gamma) = E_{\mathrm{quad}} + 2E_{\mathrm{int}}$, proving that subtracting $E_{\mathrm{const}} = -E_{\mathrm{int}}(\Omega)$ turns $\widehat{H}_{\mathrm{MF}}(\Omega,\boldsymbol{\lambda})$ into the **affine tangent plane** to $\mathcal{E}_\lambda$ on $\mathrm{Gr}(2N, 4N)$. Stationarity along tangent curves $\Omega(t) = e^{t\Xi}\Omega e^{-t\Xi}$ yields the exact commutator equation

$$
\bigl[\mathbf{A}(\Omega, \boldsymbol{\lambda}),\, \Omega\bigr] = 0.
$$

**The three $T = 0$ spectral regimes (gapped, gapless zero modes, and parity crossings):**

1. **Gapped spectrum ($\varepsilon_k > 0$ for all $k$):** $\widehat{H}_{\mathrm{MF}}$ has a unique pure ground state $\Omega = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}) \in \mathrm{Gr}(2N, 4N)$, matching the $T \to 0$ static HS saddle term-by-term.
2. **Gapless / zero-mode degeneracy ($\dim\ker\mathbf{A} = 2m > 0$):** Any skew block $\Omega_0 \in \mathfrak{so}(2m)$ with $\|\Omega_0\|_2 \le 1$ inside $\ker\mathbf{A}$ minimizes the quadratic energy equally! Pure choices trace a lower-dimensional Grassmannian face $\Omega_0 \in \mathrm{Gr}(m, 2m)$ (which can spontaneously break symmetry or select a fixed fermion parity), whereas setting $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ recovers the unique **symmetry-preserving maximally mixed $T \to 0^+$ limit** (assigning occupation $\frac{1}{2}$ to every zero mode without arbitrary tie-breaking, at the cost of zero-mode entropy $m\ln 2$).
3. **Fermion-parity switching across gap closings:** Because $\operatorname{Pf}(\Omega) = +1$ and $-1$ are disconnected components of $\mathrm{Gr}(2N, 4N)$, a pure Gaussian ground state can switch global fermion parity *only* when an odd number of Bogoliubov pairs cross $\varepsilon_k = 0$ simultaneously.

## 4. Closed-form matrix assembly and how the $T = 0$ self-consistent loop works {#assembly}

Evaluating $\mathcal{E}_\lambda(\Omega)$ via Wick's Pfaffian law using $\langle\hat{\mathcal{O}}_i(\mathsf{A})\rangle_\Omega = \frac{1}{4}\langle\mathsf{A}, \mathsf{V}_i\rangle$ gives exact, closed-form assembly rules for arbitrary spin-$1/2$ exchange $\mathbf{J}_{ij}$ under Kitaev's lift $\mathsf{L}^a - \mathsf{R}^a$ (writing matrix functions with clean parentheses and omitting redundant site/bond indices inside arguments):

$$
\begin{aligned}
\mathbf{A}_{ij}(\mathsf{U}) &= +\frac{1}{2}\sum_{a,b} J_{ij}^{ab}\,(\mathsf{L}^a - \mathsf{R}^a)\,\mathsf{U}_{ij}\,(\mathsf{L}^b - \mathsf{R}^b), \\
\mathbf{B}_i(\mathsf{V}, \boldsymbol{\lambda}) &= \frac{1}{4}\sum_{j,a,b} J_{ij}^{ab}\bigl\langle\mathsf{L}^b - \mathsf{R}^b, \mathsf{V}_j\bigr\rangle\,(\mathsf{L}^a - \mathsf{R}^a) - \sum_a h_i^a\,(\mathsf{L}^a - \mathsf{R}^a) + \sum_a \lambda_i^a\,\mathsf{R}^a, \\
E_{\mathrm{const}}(\mathsf{U}, \mathsf{V}) &= -\frac{1}{2}\sum_{i,j,a,b} J_{ij}^{ab}\!\left[\frac{1}{16}\bigl\langle\mathsf{L}^a - \mathsf{R}^a, \mathsf{V}_i\bigr\rangle\bigl\langle\mathsf{L}^b - \mathsf{R}^b, \mathsf{V}_j\bigr\rangle + \frac{1}{8}\operatorname{Tr}\!\Bigl(\mathsf{U}_{ij}^T(\mathsf{L}^a - \mathsf{R}^a)\mathsf{U}_{ij}(\mathsf{L}^b - \mathsf{R}^b)\Bigr)\right].
\end{aligned}
$$

Defining the local effective Weiss field $h_{\mathrm{eff},i}^a \equiv h_i^a - \sum_{j,b} J_{ij}^{ab}\langle\hat{L}_j^b - \hat{R}_j^b\rangle_\Omega$, the on-site matrix splits cleanly along the two commuting $\mathfrak{so}(4)$ ideals:

$$
\mathbf{B}_i(\mathsf{V}, \boldsymbol{\lambda}) = -\sum_a h_{\mathrm{eff},i}^a\,\mathsf{L}^a + \sum_a \bigl(\lambda_i^a + h_{\mathrm{eff},i}^a\bigr)\mathsf{R}^a.
$$

**Putting the pieces together — how $T = 0$ sc-MFT operates in practice:** Starting from an initial trial state $(\mathsf{U}, \mathsf{V}, \boldsymbol{\lambda})$, one assembles the global real skew matrix $\mathbf{A}(\mathsf{U}, \mathsf{V}, \boldsymbol{\lambda})$, extracts its $T = 0$ ground-state covariance $\tilde{\Omega} = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A})$ (handling exact zero modes cleanly), reads off updated vertex and edge blocks $(\tilde{\mathsf{V}}_i, \tilde{\mathsf{U}}_{ij})$, and adjusts $\boldsymbol{\lambda}_i$ so that $\langle\hat{\mathbf{R}}_i\rangle_{\tilde{\Omega}} = \mathbf{0}$ cancels the mirror Weiss leakage $+\mathbf{h}_{\mathrm{eff},i}$ in $\mathbf{B}_i$. Because $\mathcal{M}_{\mathrm{QF}}$ is non-convex, this fixed-point loop finds local stationary points on $\mathrm{Gr}(2N, 4N)$—turning the local gauge constraints into a subtle primal–dual min–max saddle that we analyze next in Part 3.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization](./scmft-part1-so4-spin-representations.html) · **Part 2 (this post)** · [Part 3: KKT Constraints & Lift Selection](./scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers & Certificates](./scmft-part4-solvers-and-certificates.html) · [Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · [Part 6: Klein Duality, RPA & Multi-Cell Phases](./kmf-foundations-part6-symmetry-rpa-and-multicell.html) · [Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
