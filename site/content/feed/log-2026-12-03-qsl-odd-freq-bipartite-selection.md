---
id: "log-2026-12-03-qsl-odd-freq-bipartite-selection"
title: "Odd-Frequency Pairing Without Magnetism and a Bipartite Selection Rule"
subtitle: "Why octupolar Kondo stitching hides time-reversal breaking from every local dipole and on-site composite operator—yet still imprints exact odd-frequency spin-triplet pairing in the Matsubara self-energy"
date: "2026-12-03"
revised_at: "2026-12-08"
event_date: "2026-12-03"
publish_after: "2026-12-08"
embargo_days: 0
embargo_status: "published"
order: 100
visible: true
kind: "daily-log"
domain: "qsl"
thread_id: "quadrupolar-qsl-sc-bilayer"
lang: "en"
evidence_status: "expository-synthesis"
tags:
  - "daily-log"
  - "qsl"
  - "kitaev-spin-liquid"
  - "odd-frequency-superconductivity"
  - "matsubara-self-energy"
keywords:
  - "odd-frequency spin-triplet pairing"
  - "Matsubara Schur complement"
  - "bipartite Majorana selection rule"
  - "quadrupolar spin liquid"
  - "noncentrosymmetric superconductor"
figures:
  - src: "../../assets/img/daily-log/2026-12-03-qsl-odd-freq-bipartite-selection.svg"
    alt: "Two-panel parchment diagram illustrating how integrating out the four-component spin-liquid Majorana sector via an exact Matsubara Schur complement generates odd-frequency intra-sublattice spin-triplet pairing and even-frequency inter-sublattice pairing despite vanishing magnetic dipoles and vanishing equal-time on-site composite order."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Top: exact Matsubara Schur complement eliminates the spin-liquid block $G_{\mathrm{QSL}}(\mathbf{k}, \mathrm{i}\omega_n)$ to yield $\Sigma_{\mathrm{F}/\mathrm{AF}}(\mathbf{k}, \mathrm{i}\omega_n)$ matching the full $6 \times 6$ resolvent to $8.88 \times 10^{-16}$. Bottom: how bipartite graph parity sends equal-time on-site composite order to zero while locking intra-sublattice pairing strictly odd in frequency and inter-sublattice pairing strictly even."
summary: "Integrating out the spin-liquid Majoranas in the integrable spin-3/2 quadrupolar Kitaev bilayer via an exact Matsubara Schur complement—after resolving a subtle matrix-row alignment mismatch against Appendix C of de Farias et al. (PRB 102, 075110, 2020)—clarifies how time-reversal breaking produces odd-frequency spin-triplet pairing without any local magnetism."
---

In conventional heterostructures between a ferromagnet and a superconductor, generating odd-frequency spin-triplet pairing is straightforward: a Zeeman exchange field breaks spin rotation and time-reversal symmetry directly, splitting the Fermi surface and mixing singlet and triplet Cooper pairs. So how can an insulating $j_{\mathrm{eff}} = 3/2$ quadrupolar spin liquid coupled to a noncentrosymmetric superconductor (de Farias, de Carvalho, Miranda, and Pereira, *Phys. Rev. B* **102**, 075110, 2020) imprint robust odd-frequency spin-triplet pairing on conduction electrons when every single local magnetic dipole vanishes identically ($\langle \mathbf{J}_j \rangle = \langle \Psi_j^\dagger \boldsymbol{\sigma} \Psi_j \rangle = 0$)?

We hit two distinct obstructions while re-deriving that mechanism from scratch. First, substituting the Appendix C hybridization rows directly into the Bloch self-energy formula initially coupled electrons to $\theta_j^y$ instead of $\theta_j^x$ and drifted by a factor of $4$ from the normalized spin-raising/lowering conventions $\sigma^\pm = (\sigma^x \pm \mathrm{i}\sigma^y)/2$. Aligning the coupling matrix cleanly to the $\theta^x$ block restored exact numerical equivalence. Second, checking the natural on-site composite order candidate $\langle O_j^{x^2-y^2}\Psi_j^\dagger \sigma^y \Psi_j \rangle \propto \langle \hat{v}_j \rangle \langle \mathrm{i}\zeta_j^2 \theta_j^y \rangle$ on our 1024-dimensional Clifford oracle returned zero to machine precision (`< 10^{-15}`) at every parameter point, even in gapped phases.

The obstruction behind that vanishing on-site correlator is a crisp **bipartite Majorana selection rule**. In the bare integrable bilayer, the six itinerant Majoranas per unit cell partition into two disjoint graph colors, $\{\theta_A^x, \theta_B^y, \zeta_B^2\}$ and $\{\theta_A^y, \theta_B^x, \zeta_A^2\}$, with every Hamiltonian bond connecting opposite colors. Because $\zeta_j^2$ and $\theta_j^y$ on the same site belong to the *same* color—separated by two hops—any equal-time static correlator between them vanishes identically by chiral symmetry. Static symmetry breaking therefore hides completely from single-site local probes and moves onto nearest-neighbor inter-sublattice bonds connecting opposite colors.

Shifting from equal time to Matsubara frequency $\mathrm{i}\omega_n$ makes the physical mechanism transparent. Because the bilayer is quadratic inside each static $(\{u\}, \{v\})$ gauge sector, integrating out the four-component spin-liquid block $(\theta_A^x, \theta_A^y, \theta_B^x, \theta_B^y)$ via an exact $2 \times 2$ **Matsubara Schur complement** yields:

$$\begin{aligned}
\Sigma_{\mathrm{F}/\mathrm{AF}}(\mathbf{k}, \mathrm{i}\omega_n)
&= J_K^2\, \mathcal{V}_{\mathrm{F}/\mathrm{AF}}^\dagger
\left[\mathrm{i}\omega_n \mathbb{1}_4 - \mathcal{H}_{\mathrm{QSL}}(\mathbf{k})\right]^{-1}
\mathcal{V}_{\mathrm{F}/\mathrm{AF}}.
\end{aligned}$$

Numerical verification against the full $6 \times 6$ Green-function resolvent matches all eight anomalous and normal amplitudes to $8.88 \times 10^{-16}$ across the Brillouin zone and Matsubara axis. Because $\mathcal{H}_{\mathrm{QSL}}(\mathbf{k})$ is purely off-diagonal between the two bipartite colors, expanding $(\mathrm{i}\omega_n \mathbb{1}_4 - \mathcal{H}_{\mathrm{QSL}})^{-1}$ locks frequency parity to sublattice parity automatically: diagonal intra-sublattice paths require an even number of hops and carry strictly **odd** powers of $\mathrm{i}\omega_n$—generating odd-frequency spin-triplet pairing $F_{\mathrm{intra}}(-\omega_n) = -F_{\mathrm{intra}}(\omega_n)$ that vanishes at $\omega_n = 0$ and peaks at the Kondo scale—whereas off-diagonal inter-sublattice paths require an odd number of hops and carry **even-frequency** components whose matrix sign distinguishes uniform $\mathrm{F}$ ($+\mathrm{i}\tau_y$) from staggered $\mathrm{AF}$ ($+\tau_z$) hybridization.

**Cross-domain connection:** Whereas spin-$1/2$ dipolar Kondo bilayers break static flux conservation and require uncontrolled mean-field approximations to capture odd-frequency pairing, octupolar stitching in the $j_{\mathrm{eff}} = 3/2$ bilayer provides a benchmark-exact Berezinskii pairing mechanism—and shows why detecting time-reversal breaking without magnetic dipoles demands dynamical or bond-resolved probes.
