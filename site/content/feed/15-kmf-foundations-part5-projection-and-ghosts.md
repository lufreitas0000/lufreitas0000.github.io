---
id: "kmf-foundations-part5-projection-and-ghosts"
title: "Majorana Mean-Field Theory (Part 5): Physical Projection, Leakage Ceilings, and Zero-Weight Ghosts"
subtitle: "The exact local parity leakage identity, triple-oracle Gutzwiller weights, ferromagnetic dimer and six-site Kekulé-O ghosts, and positive-weight PAV ordering reversals"
date: "2026-12-02"
revised_at: "2026-12-06"
order: 95
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–7)"
prerequisites: "Parts 1–4: SO(4) Majorana ideals (L^a, R^a), Kitaev's single-pair lift Lhat^a - Rhat^a, zero-temperature KKT stationarity, and four-gate certification."
conventions: "Canonical spin-1/2 operators S_i^a = sigma_i^a / 2 with Pauli conversion J_spin = 4 J_Pauli, h_spin = 2 h_Pauli (ferromagnetic Kitaev K_Pauli = -1 corresponds to K_spin = -4). Local Majorana quartet gamma_i = (gamma_i^0, gamma_i^x, gamma_i^y, gamma_i^z)^T with {gamma_i^mu, gamma_j^nu} = 2 delta_{ij} delta^{mu nu} 1, local parity D_i = gamma_i^x gamma_i^y gamma_i^z gamma_i^0 = +1, Gutzwiller projector P_G = prod_i (1 + D_i)/2, physical spin expectation m_j = <Lhat_j>, and gauge first moment q_j = <Rhat_j> (denoted g_j in Parts 3–4)."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "gutzwiller-projection"
  - "variational-methods"
  - "quantum-spin-liquids"
keywords:
  - "local parity leakage identity"
  - "Gutzwiller projection weight"
  - "Pfaffian subset sum"
  - "Thouless-Onishi normalization"
  - "zero-weight ghost state"
  - "Kekule-O ghost plaquette"
  - "projection-after-variation reversal"
  - "Zeeman lift absorption"
figures:
  - src: "../../assets/img/gallery/feed/kmf-projection-leakage-and-ghosts.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the exact local gauge leakage parabola l_j = 1/2 - 2|m_j|^2 from the 50 percent spin-liquid ceiling to zero for factorized magnets alongside the six-site decoupled Kekule-O ghost plaquette with odd total parity, and (b) energy-level plots contrasting the ferromagnetic Heisenberg dimer zero-weight ghost (-3J below exact -J) and the positive-weight N=8 torus PAV ordering reversal at h_[111] = 0.38"
    caption: "Why unprojected mean-field energies cannot rank competing phases: (a) enforcing zero gauge first moment ($\\mathbf{q}_j = \\mathbf{0}$) still leaves every zero-magnetization spin liquid with $50\\%$ local unphysical occupancy, while decoupled clusters with odd total parity produce zero-weight ghosts; (b) both zero-weight ghosts and positive-weight leakage asymmetry invert unprojected branch rankings relative to exact Gutzwiller projection."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 5 of the Majorana sc-MFT series: deriving the exact local parity leakage identity and its 50% ceiling for spin liquids, certifying physical projection weights across three independent finite-cluster oracles, exposing both ferromagnetic dimer and six-site Kekulé-O zero-weight ghosts, and demonstrating a positive-weight N=8 ordering reversal cured by exact Gutzwiller projection."
---

A Gaussian Majorana wavefunction can converge to machine precision, satisfy every Karush–Kuhn–Tucker (KKT) gauge-neutrality constraint, clear all four certification gates of Part 4, and achieve an impressively low mean-field energy—while casting literally a **zero shadow** onto the physical spin Hilbert space. Even when its physical shadow is strictly positive, comparing unprojected energies across different phases compares apples with ghosts unless one controls how much unphysical weight each state carries.

Picture the enlarged $4^N$-dimensional Majorana Fock space $\mathcal{F}_\Lambda$ as a vast hall containing the true $2^N$-dimensional physical spin subspace $\mathcal{H}_{\mathrm{spin}} = \operatorname{Ran} P_G$ as a lower-dimensional screen illuminated from above. A factorized classical magnet stands entirely on the screen: its shadow has length $1$, and projecting it changes its energy by nothing. An entangled quantum spin liquid hovers sharply tilted out of the screen: even with zero average gauge charge on every site, half of its local probability sits in the unphysical mirror sector ($D_j = -1$). Under Kitaev's single-pair lift ($\eta = -1$), the unphysical block of non-Kitaev interactions acts directly on that hovering component, either pulling forbidden states below the exact physical ground state or penalizing genuine spin liquids relative to classical magnets.

This post establishes the exact projection diagnostics needed to turn zero-temperature Majorana sc-MFT from an unconstrained auxiliary calculation into a disciplined physical variational method, carefully separating proved operator identities, exact finite-cluster oracles, and variational Gaussian approximations.

## 1. Exact local parity leakage and the $50\%$ spin-liquid ceiling {#local-leakage}

On any site $j$ of an $N$-site lattice, recall from Part 1 and Part 3 that the on-site $4\times 4$ real skew-symmetric covariance block $\mathsf{V}_j = \Omega_{jj}$ expands uniquely in the orthonormal self-dual and anti-self-dual $\mathfrak{so}(4)$ bases $(\mathsf{L}^a, \mathsf{R}^a)$ as

$$
\mathsf{V}_j = 4\sum_{a \in \{x,y,z\}} \bigl(m_j^a\,\mathsf{L}^a + q_j^a\,\mathsf{R}^a\bigr),
\qquad
m_j^a = \langle\hat{L}_j^a\rangle_\Omega,
\qquad
q_j^a = \langle\hat{R}_j^a\rangle_\Omega,
$$

where $\mathbf{m}_j$ is the spin-$1/2$ magnetization ($\|\mathbf{m}_j\|_2 \le \frac{1}{2}$, Pauli magnetization $2\mathbf{m}_j$) and $\mathbf{q}_j$ denotes the local gauge first moment (written $\mathbf{g}_j$ in Parts 3–4). In the canonical quartet $\gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T$, Wick's theorem evaluates the local parity expectation $\langle D_j\rangle_\Omega = \langle\gamma_j^x\gamma_j^y\gamma_j^z\gamma_j^0\rangle_\Omega$ directly as the $4\times 4$ Pfaffian $+\operatorname{Pf}(\mathsf{V}_j)$. Using $\operatorname{Pf}(\mathsf{L}^a) = +\frac{1}{4}$, $\operatorname{Pf}(\mathsf{R}^a) = -\frac{1}{4}$, and the orthogonality of the two $\mathfrak{su}(2)$ ideals yields the exact Gaussian parity identity $\langle D_j\rangle_\Omega = 4(\|\mathbf{m}_j\|_2^2 - \|\mathbf{q}_j\|_2^2)$.

The local probability of occupying the unphysical $D_j = -1$ mirror sector, $\ell_j \equiv \langle P_{-,j}\rangle_\Omega = \frac{1}{2}(1 - \langle D_j\rangle_\Omega)$, therefore obeys a **proved exact algebraic identity** across every pure or mixed Gaussian state:

$$
\begin{aligned}
\ell_j &= \frac{1}{2} - 2\|\mathbf{m}_j\|_2^2 + 2\|\mathbf{q}_j\|_2^2, \\
\langle\hat{\mathbf{R}}_j^2\rangle_\Omega &= \frac{3}{4}\,\ell_j.
\end{aligned}
$$

(In numerical kernels using the parity-reflected basis $c_j^{\mathrm{kmf}} = P_0\gamma_j$ with $P_0 = \operatorname{diag}(-1,1,1,1)$, $\operatorname{Pf}(\mathsf{V}_j)$ flips sign so $\langle D_j\rangle_\Omega = -\operatorname{Pf}(\mathsf{V}_j^{\mathrm{kmf}})$, while $\ell_j$ and $\langle\hat{\mathbf{R}}_j^2\rangle_\Omega$ remain strictly basis-invariant; both forms agree to $< 10^{-14}$ across random pure and mixed states on $N = 1, 2, 4$.)

This one-line formula immediately exposes why enforcing the KKT first-moment constraint $\mathbf{q}_j = \mathbf{0}$ is fundamentally different from enforcing the physical operator constraint $D_j = +1$:

- **Factorized classical magnets** saturate the physical Bloch sphere ($\|\mathbf{m}_j\|_2 = \frac{1}{2}$, $\mathbf{q}_j = \mathbf{0}$), driving $\ell_j = 0$ and $\langle\hat{\mathbf{R}}_j^2\rangle_\Omega = 0$ identically. They sit $100\%$ inside $\mathcal{H}_{\mathrm{spin}}$.
- **Every zero-magnetization spin liquid** ($\mathbf{m}_j = \mathbf{0}$, $\mathbf{q}_j = \mathbf{0}$) is pinned to **exactly $50\%$ local unphysical occupancy** ($\ell_j = \frac{1}{2}$, gauge Casimir $\langle\hat{\mathbf{R}}_j^2\rangle_\Omega = \frac{3}{8}$), regardless of how tightly $\mathbf{q}_j = \mathbf{0}$ is converged.

Even though unrestricted site-resolved KKT multipliers $\boldsymbol{\lambda}_j$ completely absorb arbitrary linear changes in the *Zeeman* spin lift via the exact shift $\boldsymbol{\lambda}_j' = \boldsymbol{\lambda}_j - \Delta C_Z^T\mathbf{h}_j$ (verified to $|\Delta E| < 10^{-12}$ and $\|\Delta\boldsymbol{\lambda}\|_\infty < 10^{-10}$, whereas dropping $\boldsymbol{\lambda}_j$ or restricting to a scalar multiplier breaks invariance immediately), no linear Lagrange multiplier can cancel the *quartic* unphysical exchange terms acting on that $50\%$ leakage fraction.

## 2. Triple-oracle exact Gutzwiller projection weight {#triple-oracle}

Local leakage $\ell_j$ tracks single-site projection, but physical admissibility of an $N$-site Gaussian state $|\Phi(\Omega)\rangle$ depends on the **global Gutzwiller physical weight**:

$$
w(\Omega) \equiv \langle\Phi(\Omega)|P_G|\Phi(\Omega)\rangle,
\qquad
P_G = \prod_{j=1}^N \frac{\mathbf{1} + D_j}{2}.
$$

To eliminate algorithmic or coordinate-chart artifacts when certifying whether a candidate state is physically supported ($w > 10^{-14}$), we cross-lock three mathematically independent finite-cluster oracles:

1. **Exact $2^{2N}\times 2^{2N}$ finite-Fock trace ($N \le 4$):** Build the explicit Jordan–Wigner Majorana matrices and Gaussian density matrix $\rho_\Omega$, and evaluate $w_{\mathrm{Fock}} = \operatorname{Tr}(\rho_\Omega P_G)$ directly with no Pfaffian or Thouless chart assumptions.
2. **Exact Pfaffian subset-sum expansion ($N \le 14$):** Expand $P_G = 2^{-N}\sum_{S\subseteq\{1,\dots,N\}}\prod_{j\in S} D_j$ and evaluate each product by Wick's theorem on the $4|S|\times 4|S|$ principal submatrix $\Omega|_S$:
   $$
   w_{\mathrm{Pfaffian}} = \frac{1}{2^N}\sum_{S \subseteq \{1,\dots,N\}} \operatorname{Pf}\bigl(\Omega|_S\bigr),
   $$
   with factor $(-1)^{|S|}$ in the parity-reflected $c_j^{\mathrm{kmf}}$ basis. This works identically for both pure and mixed Gaussian states and is completely immune to Thouless-chart singularities.
3. **Exact $2^N$ Thouless–Onishi contraction ($N \le 14$):** Express a pure Gaussian state over a spin-aligned reference bitstring $|\mathrm{ref}\rangle$ via its $2N\times 2N$ skew Thouless pairing matrix $Z$, summing squared sub-Pfaffians over all $2^N$ physical spin configurations $\tau \in \{0,1\}^N$ with Onishi's exact normalization:
   $$
   w_{\mathrm{Thouless}}
   = \det\bigl(\mathbf{1}_{2N} + Z^\dagger Z\bigr)^{-1/2}
   \sum_{\tau \in \{0,1\}^N} \bigl|\operatorname{Pf}(Z_\tau)\bigr|^2.
   $$
   Using a spin-aligned reference bitstring avoids artificial chart singularities for $x$- or $y$-aligned magnetic states (such as Stripy or Zigzag product states) and separates a merely singular chart from a genuine zero-weight state.

Across random pure and mixed states on $N = 1, 2, 4$, all three oracles agree to machine precision ($|w_{\mathrm{Fock}} - w_{\mathrm{Pfaffian}}| < 10^{-13}$ and $|w_{\mathrm{Thouless}} - w_{\mathrm{Pfaffian}}| < 10^{-12}$). On the $N = 8$ ($2\times 2$) periodic pure Kitaev zero-flux torus in the physical-parity $(-1,-1)$ boundary sector ($\operatorname{Pf}(\Omega) = +1$), the exact physical weight evaluates to $w = 2^{-(8-1)} = 1/128$ to $< 10^{-12}$ while maintaining zero Gutzwiller energy gap ($E_{\mathrm{PAV}} = E_{\mathrm{MF}} = -(1 + \sqrt{5})/4 \approx -0.809017$ per site in Pauli units).

## 3. Two families of zero-weight ghosts ($w = 0$) {#zero-weight-ghosts}

Because $P_G$ projects onto $D_j = +1$ on *every* site simultaneously, any Gaussian state that factorizes into a decoupled cluster $C$ carrying odd cluster parity $\prod_{j\in C} D_j = -1$ is annihilated identically by $P_G$ ($P_G|\Phi\rangle \equiv 0$, hence $w = 0$)—even when $\mathbf{q}_j = \mathbf{0}$ to $10^{-15}$ on every site. Two concrete counterexamples arise directly in Kitaev–Heisenberg and Kitaev–$\Gamma$ mean-field theory:

- **Ferromagnetic Heisenberg dimer ghost ($N = 2$ odd parity and $N = 4$ two-copy even parity):** Consider a single ferromagnetic Heisenberg bond $H = -J\,\boldsymbol{\sigma}_1\cdot\boldsymbol{\sigma}_2$ ($J > 0$, Pauli normalization), whose exact physical ground-state energy is $E_{\mathrm{phys}}^{\min} = -J$ (triplet). Choose the pure decoupled dimer covariance $\mathsf{U}_{12} = \operatorname{diag}(-1, +1, +1, +1)$ (zero on-site blocks $\mathsf{V}_1 = \mathsf{V}_2 = \mathbf{0}$). Every gauge first moment vanishes identically ($\max|\mathbf{q}_j| < 10^{-15}$), the dimer Casimir is $\sum_{j=1}^2\langle\hat{\mathbf{R}}_j^2\rangle = \frac{3}{4}$, and $\det\mathsf{U}_{12} = -1$ locks $D_1 D_2 = -1$, forcing $w_{\mathrm{Fock}} = w_{\mathrm{Pfaffian}} = 0$. Yet under Kitaev's $\eta = -1$ lift, its unprojected energy plunges to **$-3J$**—violating the exact physical variational bound by a factor of three (while $\eta = 0$ gives $0$ and $\eta = +1$ gives $+3J$). Taking two disjoint copies ($N = 4$) restores **even global fermion parity** ($\prod_{j=1}^4 D_j = (-1)^2 = +1$) while still yielding $w = 0$ and unprojected energy **$-6J < -2J$**, proving that global parity certification alone never guards against decoupled odd-parity ghosts. Across the ferromagnetic Kitaev–Heisenberg and Stripy sectors ($\phi \in [160^\circ, 230^\circ] \cup [290^\circ, 300^\circ]$), unprojected $\eta = -1$ sc-MFT spontaneously converges to such $w = 0$ ghost dimers.
- **Six-site decoupled Kekulé-O ghost plaquette ($\Gamma \ge +0.45$):** On the $6$-site $\sqrt{3}\times\sqrt{3}$ honeycomb cell at $K_{\mathrm{Pauli}} = -1$ and $\Gamma_{\mathrm{Pauli}} \ge +0.45$ (both $\Gamma' = 0$ and $\Gamma' = -0.10$), seeding a $C_3$-symmetric Kekulé-O hexagon ring drives all inter-hexagon bond covariances strictly to zero ($\|\mathsf{U}_{\mathrm{inter}}\|_F = 0$, $\|\mathsf{U}_{\mathrm{ring}}\|_F \approx 1.35$) with machine-precision KKT feasibility ($\max|\mathbf{q}_j| \le 1.4\times 10^{-14}$). Its unprojected energy sits $-0.041$ to $-0.073$ per site *below* the uniform $2$-site spin liquid ($-0.893554$ at $\Gamma = 0.45$ and $-0.977778$ vs. $-0.905268$ at $\Gamma = 0.60$; $-0.900419$ at $\Gamma = 0.45$ and $-1.012524$ vs. $-0.949285$ at $\Gamma = 0.65, \Gamma' = -0.10$). Evaluating the exact $24\times 24$ Pfaffian physical weight of the decoupled hexagon exposes **$w_{\mathrm{hex}} \le 1.1\times 10^{-16} \equiv 0$** (odd plaquette parity $\prod_{j=1}^6 D_j = -1$). Without a mandatory positive-weight gate, unprojected six-site sc-MFT hallucinates a spurious Kekulé-O plaquette crystal living entirely in the unphysical subspace.

By contrast, when an isolated bond dimer carries $\det\mathsf{U}_b = +1$ (as in the antiferromagnetic Heisenberg limit or the large-$\Gamma$ $K$–$\Gamma$ dimer regime $\Gamma \ge +0.45$), it has exact physical weight $w_{\mathrm{dimer}} = \frac{1}{2}$ and reproduces the exact two-site physical bond ground state to $10^{-15}$.

## 4. Positive-weight PAV ordering reversal and the variational sandwich {#pav-reversal}

Eliminating $w = 0$ ghosts is necessary, yet **still not sufficient** to trust unprojected energy rankings. Whenever an entangled spin liquid ($\ell_j \approx 50\%$, $w \ll 1$) competes against a factorized magnetic state ($\ell_j = 0$, $w = 1$), the spin liquid's unprojected energy carries unphysical-sector penalties that vanish upon applying $P_G$, whereas the factorized magnet has $E_{\mathrm{PAV}} \equiv E_{\mathrm{MF}}$.

A clean, fully deterministic finite-cluster witness appears on the $N = 8$ ($2\times 2$) periodic torus in the physical-parity $(-1,-1)$ boundary sector at pure ferromagnetic Kitaev coupling $K_{\mathrm{Pauli}} = -1$ ($K_{\mathrm{spin}} = -4$) in a $[111]$ magnetic field $h_{\mathrm{Pauli}} = 0.38$ ($h_{\mathrm{spin}} = 0.76$). Both the converged spin-liquid branch and the converged polarized branch satisfy KKT gauge neutrality and carry strictly positive physical weights ($w > 10^{-14}$), yet exact projection reverses their ranking decisively:

| Candidate Branch ($N = 8$, $K_{\mathrm{Pauli}} = -1$, $h_{[111]} = 0.38$) | Local Leakage $\ell_j$ | Unprojected $E_{\mathrm{MF}}/N$ | Exact Projected $E_{\mathrm{PAV}}/N$ | Winner |
| --- | :---: | :---: | :---: | --- |
| Converged polarized product branch | $0\%$ ($w = 1$) | **$-0.8800$** | $-0.8800$ | Unprojected only |
| Converged entangled QSL branch | $\sim 50\%$ ($w > 10^{-14}$) | $-0.8656$ | **$-0.9979$** | **Physical ($-0.1179/\text{site}$ lower)** |

Because every physical projected state $P_G|\Phi(\Omega)\rangle / \sqrt{w(\Omega)}$ lies strictly inside $\mathcal{H}_{\mathrm{spin}}$, its projected energy $E_{\mathrm{PAV}}(\Omega)$ is a **rigorous variational upper bound** on the exact spin ground energy $E_{\mathrm{ED}}$. Optimizing $\Omega$ directly after projection (variation-after-projection, VAP) tightens that upper bound further, yielding the deterministic **positive-weight projection gate** and variational sandwich:

$$
E_{\mathrm{ED}} \;\le\; E_{\mathrm{VAP}} \;\le\; E_{\mathrm{PAV}},
\qquad
w(\Omega) > 10^{-14},
\qquad
\max_{j,a}|q_j^a| \le 10^{-10}.
$$

| Result | Epistemic Status | Verification Anchor |
| --- | --- | --- |
| Local leakage identity $\ell_j = \frac{1}{2} - 2\|\mathbf{m}_j\|_2^2 + 2\|\mathbf{q}_j\|_2^2$ and $50\%$ QSL ceiling | Proved exact Gaussian identity | $< 10^{-14}$ vs. $4\times 4$ Pfaffian & $2^{2N}$ Fock ($N = 1, 2, 4$) |
| Triple-oracle weight $w_{\mathrm{Fock}} = w_{\mathrm{Pfaffian}} = w_{\mathrm{Thouless}}$ & Zeeman-lift KKT absorption | Proved exact finite-size theorems | $< 10^{-13}$ (Fock/Pfaffian), $< 10^{-12}$ (Thouless/Pfaffian & Zeeman shift) |
| FM dimer ($N = 2, 4$) and 6-site Kekulé-O ($w_{\mathrm{hex}} \le 1.1\times 10^{-16}$) ghosts | Exact finite-cluster counterexamples | Exact Fock & $24\times 24$ Pfaffian zero-weight certification |
| $N = 8$ ($h_{[111]} = 0.38$) PAV ordering reversal ($-0.9979$ vs. $-0.8800$) | Exact finite-torus variational bound | Exact $2^N$ Thouless contraction + spin-ED; thermodynamic VMC remains separate |

Armed with this positive-weight projection gate, Part 6 moves beyond the two-site unit cell to map competing magnetic and bond-ordered phases across extended Kitaev magnets.

## References

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Wimmer, M. (2012), *Algorithm 923: Efficient numerical computation of the Pfaffian for dense and banded skew-symmetric matrices*, ACM Trans. Math. Softw. **38**, 30.
- Fu, J., Knolle, J., and Perkins, N. B. (2018), *Three types of representation of spin in terms of Majorana fermions and an alternative solution of the Kitaev honeycomb model*, Phys. Rev. B **97**, 115142.
- Saheli, S. G., Lin, J., Hu, H., and Krüger, F. (2024), *Majorana-fermion mean field theories of Kitaev quantum spin liquids*, Phys. Rev. B **109**, 014407.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Part 2: HS Path Integrals & Grassmannian](../../seminars/non-integrable-kitaev-layer/scmft-part2-hs-and-grassmannian.html) · [Part 3: KKT Constraints & Lift Selection](../../seminars/non-integrable-kitaev-layer/scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers & Certificates](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · **Part 5 (this post)** · [Part 6: Klein Duality, RPA & Multi-Cell Phases](./kmf-foundations-part6-symmetry-rpa-and-multicell.html) · [Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).<br>**Related concept notes:** [Plücker Simple Bivectors and Whitney $K_3 / K_{1,3}$ Graphs](plucker-simple-bivectors-and-whitney-graphs.html) · [Low-Energy Projection and Operator Realizability](low-energy-projection-and-operator-realizability.html) · [Gaussian (Quasi-Free) States and Wick Energy](gaussian-wick-energy.html).
