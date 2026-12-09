---
id: "majorana-zero-modes-and-cdgm-vortex-cores"
title: "Majorana Zero Modes and CdGM Vortex Cores"
subtitle: "Why conventional superconducting vortices host a half-integer Caroli–de Gennes–Matricon ladder while topological vortices and odd-Chern visons trap exact zero-energy Majorana modes"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 219
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "qsl-superconductor"
  - "vortices"
  - "superconductivity"
  - "anyons"
keywords:
  - "Majorana zero mode"
  - "Caroli-de Gennes-Matricon states"
  - "vortex core"
  - "BdG particle-hole symmetry"
  - "Ising anyon"
summary: "Superconducting vortices suppress the pairing gap locally and trap discrete subgap Caroli-de Gennes-Matricon bound states; in odd-Chern topological superconductors or Kitaev spin liquids, particle-hole parity pins an unpaired Majorana mode strictly at zero energy."
---

When a magnetic flux quantum $\Phi_0 = h/(2e)$ pierces a type-II superconductor, the pairing amplitude $\Delta(r)$ vanishes at the vortex center and winds by $2\pi$ around the core. This local potential well traps discrete subgap Bogoliubov quasiparticles—the **Caroli–de Gennes–Matricon (CdGM)** states. Whether the lowest bound state sits at finite energy $\pm \frac{1}{2}\Delta^2/E_F$ or is pinned strictly at **$E = 0$** as a topologically protected **Majorana zero mode (MZM)** depends entirely on the integer vs. half-integer angular-momentum quantization of the core.

Think of a spiral staircase inside a lighthouse tower: in a conventional $s$-wave superconductor, the steps are placed at half-integer floors ($\pm \frac{1}{2}, \pm \frac{3}{2}, \dots$), so there is never a step at ground level; in a chiral $p$-wave superconductor or an odd-Chern Kitaev vison, the extra $\pi$ Berry phase shifts every step by half a floor ($\dots, -1, 0, +1, \dots$), locking one unpaired Majorana step right at $E = 0$.

## Particle–hole parity and the odd-dimensional skew-symmetric zero mode {#cdgm-and-mzm}

In the Bogoliubov–de Gennes (BdG) formalism, particle–hole symmetry $\mathcal{C} H_{\mathrm{BdG}} \mathcal{C}^{-1} = -H_{\mathrm{BdG}}$ pairs every nonzero eigenvalue $+E$ with $-E$. Writing $H_{\mathrm{BdG}}$ in a real Majorana basis yields a real skew-symmetric matrix $\mathrm{i} A$ ($A^T = -A$), whose spectral parity obeys (**[Theorem / E1]**):

$$
\begin{aligned}
E_\mu^{\mathrm{s\text{-}wave}}
  &\approx \mu\,\frac{\Delta_0^2}{E_F},
  \qquad \mu \in \mathbb{Z} + \frac{1}{2} \quad (\text{gapped CdGM ladder}), \\
E_m^{\mathrm{topo}}
  &\approx m\,\frac{\Delta_0^2}{E_F},
  \qquad m \in \mathbb{Z} \quad (m = 0 \implies \gamma_0 = \gamma_0^\dagger), \\
\det A_{2N_{\mathrm{core}}+1} &\equiv 0
  \qquad (\text{odd-dimensional skew-symmetric invariant}).
\end{aligned}
$$

- **Why a single MZM cannot lift:** Any local perturbation that preserves particle–hole symmetry can only move levels in $\pm E$ pairs. An isolated zero mode $\gamma_0$ bound to a vortex or odd-Chern Kitaev vison therefore cannot acquire a nonzero energy unless it hybridizes with a second zero mode $\gamma_0'$ at distance $R$, producing an exponentially small splitting $\delta E(R) \propto e^{-R/\xi}$ (**[Theorem / E1]**; verified on finite honeycomb lattices with period-3 intervalley oscillations **[Numerical / E2]**).
- **Non-Abelian exchange:** Two well-separated vortices carrying zero modes $\gamma_1, \gamma_2$ define one nonlocal complex fermion $f = \frac{1}{2}(\gamma_1 + \mathrm{i}\gamma_2)$ with degenerate parity states $n_f \in \{0, 1\}$. Adiabatically braiding vortices implements Ivanov's unitary transformation $U_{12} = \exp(\frac{\pi}{4}\gamma_1\gamma_2)$ on the degenerate ground-state manifold (**[Theorem / E1]**).

## Breakdown boundary: minigap crowding and thermal poisoning {#boundary}

In clean conventional superconductors with large Fermi energy $E_F \gg \Delta_0$, the CdGM minigap $\delta E_{\mathrm{CdGM}} \sim \Delta_0^2/E_F$ can be orders of magnitude smaller than $\Delta_0$, causing trivial low-energy CdGM states to crowd near zero bias and mimic a zero-bias conductance peak at finite temperature or instrumental broadening (**[Boundary / E3]**). Moreover, in hybrid QSL–SC bilayers, an even number of Majorana zero modes on the same defect (such as a composite vortex binding both a superconducting MZM and a spin-liquid vison MZM) can hybridize and gap out unless an additional symmetry or spatial separation protects them (**[Theorem / E1]** / **[Numerical / E2]**).

---

**Where this appears across the site:** [Superconducting Vortices & Proximity (`KSL-SC-102`)](../../seminars/qsl-superconductor/qsl-sc-course-part2-superconducting-vortices-and-proximity.html) · [Bilayer With Vortices (`KSL-SC-202`)](../../seminars/qsl-superconductor/qsl-sc-bilayer-with-vortices.html) · [Vortex Properties, LDOS & Interactions (`KMF-107`)](../../seminars/non-integrable-kitaev-layer/vortex-properties-ldos-and-interactions.html) · [Electron Detection & Host Parity (`KSL-SC-204`)](../../seminars/qsl-superconductor/qsl-sc-course-part5-electron-detection-and-host-parity.html).

**Related concepts:** [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [Octupolar Kondo Coupling and Odd-Frequency Pairing](octupolar-kondo-and-odd-frequency-pairing.html) · [Degenerate Zero-Temperature Projectors and KKT Kinks](degenerate-zero-temperature-projectors.html).

**Verified references:**

- C. Caroli, P. G. de Gennes, and J. Matricon, *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309 (1964), [DOI: 10.1016/0031-9163(64)90375-0](https://doi.org/10.1016/0031-9163(64)90375-0).
- N. Read and D. Green, *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297 (2000), [arXiv:cond-mat/9906453](https://arxiv.org/abs/cond-mat/9906453).
- D. A. Ivanov, *Non-Abelian statistics of half-quantum vortices in $p$-wave superconductors*, Phys. Rev. Lett. **86**, 268–271 (2001), [arXiv:cond-mat/0005069](https://arxiv.org/abs/cond-mat/0005069).
- L. Fu and C. L. Kane, *Superconducting proximity effect and Majorana fermions at the surface of a topological insulator*, Phys. Rev. Lett. **100**, 096407 (2008), [arXiv:0707.1692](https://arxiv.org/abs/0707.1692).
