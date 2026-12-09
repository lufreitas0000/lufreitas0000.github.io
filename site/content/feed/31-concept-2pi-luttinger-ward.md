---
id: "two-pi-luttinger-ward-functional"
title: "1PI vs. 2PI Effective Action and the Luttinger–Ward Functional"
subtitle: "Why static Hubbard–Stratonovich decoupling depends on an arbitrary Fierz split, and how first-order 2PI skeleton diagrams match Gaussian Wick theory without equating static mean field to full Luttinger–Ward dynamics"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 202
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "luttinger-ward"
  - "effective-action"
  - "fierz-ambiguity"
keywords:
  - "2PI effective action"
  - "1PI Hubbard-Stratonovich"
  - "Fierz ambiguity"
  - "Luttinger-Ward functional"
  - "first-order skeleton diagrams"
  - "Baym-Kadanoff conserving approximations"
summary: "Static single-channel (1PI) Hubbard–Stratonovich decoupling forces an artificial choice among equivalent four-fermion reorderings, biasing phase boundaries. Passing to the two-particle-irreducible (2PI) Luttinger–Ward functional resolves Fierz bias at one-vertex skeleton order—while remaining strictly richer than static Gaussian mean field once higher dynamical skeletons are included."
---

In interacting fermion models, two people decoupling the *exact same* quartic interaction via a Hubbard–Stratonovich auxiliary boson can obtain completely different mean-field phase diagrams—even opposite signs for critical magnetic fields. This pathology is known as the **Fierz ambiguity**. Understanding why it happens, and how the **two-particle-irreducible (2PI) Luttinger–Ward effective action** eliminates it, clarifies the exact relationship between static Gaussian mean-field theory and full many-body Green's-function theory.

## Why static 1PI Hubbard–Stratonovich decoupling biases phase boundaries {#fierz-bias}

Because four distinct real Majorana operators $A, B, C, D$ anticommute, a single quartic interaction can be rewritten identically in $3!! = 3$ bilinear pairings—direct ($D$), parallel exchange ($F_1$), and crossed exchange ($F_2$)—with arbitrary weights summing to one:

$$\begin{aligned}
V &= g\,(\mathrm{i}AB)(\mathrm{i}CD) \\
  &= g\Bigl[\alpha_D(\mathrm{i}AB)(\mathrm{i}CD)
     - \alpha_{F_1}(\mathrm{i}AC)(\mathrm{i}BD)
     + \alpha_{F_2}(\mathrm{i}AD)(\mathrm{i}BC)\Bigr],
\end{aligned}$$

with $\alpha_D + \alpha_{F_1} + \alpha_{F_2} = 1$.

In an exact path integral over auxiliary bosons $\phi$, the partition function is independent of $(\alpha_D, \alpha_{F_1}, \alpha_{F_2})$ because the channels dropped at tree level reappear inside bosonic loop fluctuations of the one-particle-irreducible (**1PI**) effective action $\Gamma_{1\mathrm{PI}}[\phi]$. Truncating to the static tree-level saddle drops those bosonic loops and freezes the channel weights at $(\alpha_D, \alpha_{F_1}, \alpha_{F_2})$ instead of the exact Gaussian Wick weights $(1, 1, 1)$.

A two-spin antiferromagnetic Kitaev–Zeeman dimer ($H = K S_1^z S_2^z - h(S_1^z + S_2^z)$, $K > 0$) makes this bias stark. Comparing the site-symmetric spin-liquid ($F_1$) and polarized ($D$) branches gives exact critical field $h_c^{\mathrm{exact}} = K/2$, which the Fierz-free Gaussian energy reproduces exactly. Any static 1PI split $(\alpha_D, 1-\alpha_D, 0)$ instead shifts the symmetric crossing to $h_c^{\mathrm{1PI,sym}} = K/4$—**off by an exact factor of $2$ for every $\alpha_D$**—and even drops the polarized saddle below the exact ground-state energy for $\alpha_D < 1$ and $h > K/2$, violating the Rayleigh–Ritz bound.

## The 2PI Luttinger–Ward functional and its first-order skeleton truncation {#luttinger-ward}

The **2PI** (Luttinger–Ward / Cornwall–Jackiw–Tomboulis) formalism promotes the full Euclidean two-point Green's function $G_{pq}(\tau, \tau') = -\langle\mathcal{T}_\tau \gamma^p(\tau)\gamma^q(\tau')\rangle$ itself to the variational argument:

$$\begin{aligned}
\Gamma_{2\mathrm{PI}}[G]
&= \frac{1}{2}\operatorname{Tr}\ln(-G)
   - \frac{1}{2}\operatorname{Tr}\bigl(G_0^{-1}G - \mathbf{1}\bigr)
   + \Phi_{\mathrm{LW}}[G], \\
G^{-1} &= G_0^{-1} - \Sigma[G],
\qquad
\delta\Phi_{\mathrm{LW}}[G]
= \frac{1}{2}\operatorname{Tr}\bigl(\Sigma[G]\,\delta G\bigr).
\end{aligned}$$

Here $\Phi_{\mathrm{LW}}[G]$ is the sum of all closed **two-particle-irreducible vacuum skeleton diagrams** (connected diagrams that cannot be split into two pieces by cutting any two dressed $G$ lines).

**Crucial distinction: static Gaussian mean field versus full Luttinger–Ward.** One must **not** equate the static Gaussian variational energy $\mathcal{E}_\lambda(\Omega)$ with the full Luttinger–Ward functional $\Gamma_{2\mathrm{PI}}[G]$:

- **First-order (one-vertex) skeleton truncation = static Gaussian Wick energy:** Keeping only the one-vertex 2PI vacuum skeletons—the **double-bubble** (Hartree) and the **unified oyster** (Fock)—sets $\Phi_{\mathrm{LW}}^{(1)}[G] = \int_0^\beta \mathrm{d}\tau\,E_{\mathrm{int}}(\Omega[G(\tau)])$, where $G_{\mathrm{sym}} = \mathrm{i}\Omega$ is the equal-time covariance. Cutting one $G$ line yields the exact Fierz-free self-energy $\Sigma_{\mathrm{HF}} = \frac{\mathrm{i}}{2}\mathbf{A}_{\mathrm{int}}(\Omega)$ with weights $(1, 1, 1)$, and the 2PI Legendre subtraction $-\frac{1}{2\beta}\operatorname{Tr}(\Sigma_{\mathrm{HF}} G) + \Phi_{\mathrm{LW}}^{(1)}/\beta$ reproduces the universal Euler double-counting counterterm identically. Thus $\lim_{\beta\to\infty}\Gamma_{2\mathrm{PI}}^{(1)}[G]/\beta = \mathcal{E}_\lambda(\Omega)$: static Gaussian mean-field theory is specifically the **first-order skeleton truncation** of the 2PI functional.
- **Higher skeletons = genuine dynamics beyond Gaussian states:** The full $\Phi_{\mathrm{LW}}[G]$ includes two-vertex (sunset/basketball) and higher multi-loop skeletons, which generate frequency-dependent self-energies $\Sigma(\mathrm{i}\omega_m)$, quasiparticle lifetimes, and non-Gaussian four-point cumulants $\kappa_4 \neq 0$. Any $\Phi$-derivable truncation automatically obeys macroscopic Baym–Kadanoff conservation laws (energy, momentum, particle number), though as van Hees & Knoll (2002) proved, finite 2PI truncations do not automatically preserve every nonperturbative Ward identity or recover exact finite-cluster singlets.

---

**Where this appears across the site:** [Majorana sc-MFT Foundations (Part 2): Gaussian Kinematics and 1PI vs. 2PI Structure](../../seminars/non-integrable-kitaev-layer/scmft-part2-hs-and-grassmannian.html) · [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html) · [kitaev-mf: Majorana mean-field theory](kitaev-mf.html).

**Related concepts:** [Gaussian (Quasi-Free) States and Wick Energy](gaussian-wick-energy.html) · [Picard Iteration and Linear Mixing](picard-iteration-and-linear-mixing.html).

**Verified references:**
- J. M. Luttinger and J. C. Ward, *Ground-State Energy of a Many-Fermion System. II*, Phys. Rev. **118**(5), 1417–1427 (1960), [DOI: 10.1103/PhysRev.118.1417](https://doi.org/10.1103/PhysRev.118.1417).
- G. Baym, *Self-Consistent Approximations in Many-Body Systems*, Phys. Rev. **127**(4), 1391–1401 (1962), [DOI: 10.1103/PhysRev.127.1391](https://doi.org/10.1103/PhysRev.127.1391).
- J. M. Cornwall, R. Jackiw, and E. Tomboulis, *Effective action for composite operators*, Phys. Rev. D **10**(8), 2428–2445 (1974), [DOI: 10.1103/PhysRevD.10.2428](https://doi.org/10.1103/PhysRevD.10.2428).
- H. van Hees and J. Knoll, *Renormalization in self-consistent approximation schemes at finite temperature. III. Global symmetries*, Phys. Rev. D **66**(2), 025028 (2002), [DOI: 10.1103/PhysRevD.66.025028](https://doi.org/10.1103/PhysRevD.66.025028).
- J. Jaeckel and C. Wetterich, *Flow equations without mean field ambiguity*, Phys. Rev. D **68**(2), 025020 (2003), [DOI: 10.1103/PhysRevD.68.025020](https://doi.org/10.1103/PhysRevD.68.025020).
