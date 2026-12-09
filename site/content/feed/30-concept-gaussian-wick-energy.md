---
id: "gaussian-wick-energy"
title: "Gaussian (Quasi-Free) States and Wick Energy"
subtitle: "Why mean-field decoupling is a restriction on quantum states—not an operator identity—and where the double-counting counterterm comes from"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 201
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "mean-field"
  - "majorana-fermions"
  - "variational-methods"
keywords:
  - "Gaussian fermionic state"
  - "quasi-free state"
  - "Wick theorem"
  - "Majorana covariance matrix"
  - "orthogonal Grassmannian"
  - "Euler double-counting counterterm"
summary: "Mean-field decoupling does not approximate four operators by two; it restricts the variational energy to Gaussian (quasi-free) fermionic states whose higher correlations factorize via Wick's theorem, leaving an exact Euler double-counting remainder."
---

Mean-field decoupling is often written in textbooks as a quick algebraic substitution, $O_1 O_2 \approx \langle O_1\rangle O_2 + O_1\langle O_2\rangle - \langle O_1\rangle\langle O_2\rangle$. Taken literally as an operator relation, that shorthand is false: a product of four fermion operators does not equal a quadratic operator. What self-consistent mean-field theory actually does is far cleaner conceptually: it keeps the exact interacting Hamiltonian $H$, and **restricts the set of allowed trial quantum states** from all density matrices $\mathcal{S}$ to the smaller manifold of **Gaussian (quasi-free) fermionic states** $\mathcal{M}_{\mathrm{QF}}$.

## Covariance matrix and exact Wick factorization {#definition}

Collect all $4N$ Hermitian Majorana fermion operators on an $N$-site lattice into a vector $\gamma = (\gamma^1, \dots, \gamma^{4N})^T$ obeying $\{\gamma^p, \gamma^q\} = 2\delta_{pq}\mathbf{1}$. Any quantum state $\omega$ determines a real $4N \times 4N$ skew-symmetric **Majorana covariance matrix**

$$
\Omega_{pq} \equiv \mathrm{i}\,\omega\bigl(\gamma^p \gamma^q - \delta_{pq}\mathbf{1}\bigr) \in \mathbb{R},
\qquad
\Omega^T = -\Omega,
\qquad
\mathbf{1} + \mathrm{i}\Omega \succeq 0.
$$

A state $\omega_\Omega$ is **Gaussian (quasi-free)** if every odd product of Majorana operators has zero expectation value and every even product of pairwise distinct Majorana operators factorizes into two-point expectations via Wick's theorem (a Pfaffian):

$$\begin{aligned}
\omega_\Omega\bigl(\gamma^{p_1}\gamma^{p_2}\gamma^{p_3}\gamma^{p_4}\bigr)
&= -\bigl(\Omega_{p_1 p_2}\Omega_{p_3 p_4}
   - \Omega_{p_1 p_3}\Omega_{p_2 p_4} \\
&\qquad + \Omega_{p_1 p_4}\Omega_{p_2 p_3}\bigr).
\end{aligned}$$

Evaluating a quartic spin interaction in $\omega_\Omega$ therefore produces a polynomial **Gaussian Wick energy** $\mathcal{E}(\Omega) \equiv \omega_\Omega(\widehat{H})$ that automatically retains all three contraction channels—direct (Hartree) and both exchange (Fock) channels—with exact unit weight. For pure zero-temperature Gaussian states, $\Omega^2 = -\mathbf{1}$, so $\Omega$ lives on the **isotropic orthogonal Grassmannian** $\mathrm{OGr}(2N, 4N)$, a smooth but **non-convex** manifold split into two fermion-parity islands $\operatorname{Pf}(\Omega) = \pm 1$.

## Tangent Hamiltonian and the Euler counterterm {#counterterm}

To minimize $\mathcal{E}(\Omega)$ over $\mathcal{M}_{\mathrm{QF}}$, define the real skew-symmetric effective single-particle matrix $\mathbf{A}(\Omega) = 4\nabla_\Omega \mathcal{E}(\Omega)$ via $\delta\mathcal{E} = -\frac{1}{4}\operatorname{Tr}(\mathbf{A}\,\delta\Omega)$. Because an $r$-body interaction term $E^{(r)}(\Omega)$ is homogeneous of degree $r$ in $\Omega$, Euler's homogeneous function theorem gives $-\frac{1}{4}\operatorname{Tr}(\mathbf{A}^{(r)}\Omega) = r\,E^{(r)}(\Omega)$. Simply summing the quasiparticle energies of the quadratic Hamiltonian $\frac{\mathrm{i}}{4}\gamma^T \mathbf{A}\gamma$ therefore overcounts every $r$-body interaction by a factor of $r$. Subtracting the **universal Euler counterterm**

$$
E_{\mathrm{const}}(\Omega) = -\sum_{r \ge 2} (r - 1)\,E^{(r)}(\Omega)
$$

restores exact energy equality at self-consistency: $\omega_\Omega(\widehat{H}_{\mathrm{MF}}) = \mathcal{E}(\Omega)$ for $\widehat{H}_{\mathrm{MF}} = \frac{\mathrm{i}}{4}\gamma^T\mathbf{A}\gamma + E_{\mathrm{const}}(\Omega)$.

## A crucial counterexample: why Gaussian states miss pure entanglement {#counterexample}

Because $\mathcal{M}_{\mathrm{QF}}$ is strictly smaller than the full state space, even simple exact ground states can lie outside it. Take a two-spin antiferromagnetic Heisenberg dimer $H = J\,\mathbf{S}_1 \cdot \mathbf{S}_2$ ($J > 0$). Its exact singlet ground state $|\psi_s\rangle = \frac{1}{\sqrt{2}}(|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle)$ has energy $E_0 = -\frac{3}{4}J$, yet when embedded into the eight-Majorana physical subspace ($D_1 = D_2 = +1$), *every* two-point Majorana covariance vanishes identically ($\Omega \equiv 0$). Wick factorization then predicts $\langle \sigma_1^z \sigma_2^z\rangle_{\mathrm{Wick}} = 0$ instead of $-1$, because all spin correlation sits in the irreducible four-point cumulant ($\kappa_4 = -1$). Furthermore, in Majorana parton representations an *unprojected* Gaussian state can leak into unphysical gauge sectors ($D_i = -1$), so unprojected Wick energy is not automatically a variational upper bound on exact spin ground-state energy unless physical projection is checked separately.

---

**Where this appears across the site:** [kitaev-mf: Majorana mean-field theory](kitaev-mf.html) · [Majorana sc-MFT Foundations (Part 2): Gaussian Kinematics and 1PI vs. 2PI Structure](../../seminars/non-integrable-kitaev-layer/scmft-part2-hs-and-grassmannian.html) · [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html).

**Related concepts:** [1PI vs. 2PI Effective Action and the Luttinger–Ward Functional](two-pi-luttinger-ward-functional.html) · [Degenerate Zero-Temperature Spectral Projectors](degenerate-zero-temperature-projectors.html) · [Low-Energy Projection and Operator Realizability](low-energy-projection-and-operator-realizability.html).

**Verified references:**
- H. Araki, *On Quasifree States of CAR and Bogoliubov Automorphisms*, Publ. RIMS **6**(3), 385–442 (1970), [DOI: 10.2977/prims/1195193913](https://doi.org/10.2977/prims/1195193913).
- V. Bach, E. H. Lieb, and J. P. Solovej, *Generalized Hartree–Fock Theory and the Hubbard Model*, J. Stat. Phys. **76**, 3–90 (1994), [DOI: 10.1007/BF02188656](https://doi.org/10.1007/BF02188656).
