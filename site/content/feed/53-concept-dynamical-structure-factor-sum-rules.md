---
id: "dynamical-structure-factor-sum-rules"
title: "Dynamical Spin Structure Factor and Hohenberg–Brinkman Sum Rules"
subtitle: "How inelastic neutron scattering probes fractionalized Majorana continua—and why exact frequency-moment sum rules constrain both static flux selection and numerical solvers"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 224
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "dynamical-structure-factor"
  - "sum-rules"
  - "pure-kitaev"
keywords:
  - "dynamical spin structure factor"
  - "Hohenberg-Brinkman sum rule"
  - "inelastic neutron scattering"
  - "Majorana continuum"
  - "flux selection rule"
summary: "The dynamical spin structure factor resolves momentum- and frequency-dependent spin excitations in quantum magnets; on the pure Kitaev honeycomb lattice, ultra-short-range flux selection and exact first-moment sum rules provide strict benchmarks for spectral solvers."
---

In a conventional ordered magnet, inelastic neutron scattering sees sharp magnon spin-wave branches. In a Kitaev quantum spin liquid, flipping a single spin injects both a pair of static $\mathbb{Z}_2$ visons and an itinerant Majorana fermion, smearing the sharp spin-wave peak into a broad, gapped **fractionalized continuum**. The **dynamical spin structure factor** $S^{\alpha\beta}(\mathbf{q}, \omega)$ measures this full response, while **Hohenberg–Brinkman frequency-moment sum rules** lock its integrated spectral weight to exact equal-time commutators.

Think of striking a drumhead covered in hidden weights: even before computing every overtone frequency, conservation of energy and momentum fixes both the total loudness (zeroth moment $M_0$) and the average pitch weighted by loudness (first moment $M_1$) strictly from the local tension of the drumhead.

## Exact flux selection and frequency-moment identities {#sum-rules}

At zero temperature, the dynamical spin structure factor and its $n$-th frequency moments $M_n(\mathbf{q})$ are defined by (**[Theorem / E1]**):

$$
\begin{aligned}
S^{\alpha\beta}(\mathbf{q}, \omega)
  &= \frac{1}{N} \sum_{i,j} e^{-\mathrm{i}\mathbf{q}\cdot(\mathbf{r}_i - \mathbf{r}_j)}
    \int_{-\infty}^{\infty} \frac{\mathrm{d}t}{2\pi}\, e^{\mathrm{i}\omega t}\,
    \langle S_i^\alpha(t) S_j^\beta(0) \rangle, \\
M_0^{\alpha\beta}(\mathbf{q})
  &= \int_{-\infty}^{\infty} \mathrm{d}\omega\, S^{\alpha\beta}(\mathbf{q}, \omega)
  = \langle S_{-\mathbf{q}}^\alpha S_{\mathbf{q}}^\beta \rangle, \\
M_1^{\alpha\alpha}(\mathbf{q})
  &= \int_{-\infty}^{\infty} \mathrm{d}\omega\, \omega\, S^{\alpha\alpha}(\mathbf{q}, \omega)
  = \frac{1}{2} \bigl\langle \bigl[[S_{-\mathbf{q}}^\alpha, H], S_{\mathbf{q}}^\alpha\bigr] \bigr\rangle.
\end{aligned}
$$

- **Ultra-short-range Kitaev selection:** Because $S_i^\alpha$ flips the exact two plaquettes sharing bond $\langle ij\rangle_\alpha$, $S_{ij}^{\alpha\beta}(t) = 0$ identically unless $i = j$ or $\langle ij\rangle$ is an $\alpha$-bond with $\alpha = \beta$ (**[Theorem / E1]**). Consequently, $S^{\alpha\alpha}(\mathbf{q}, \omega)$ is strictly gapped by the two-vison energy $\Delta_{2v}$ even in the gapless Majorana $B$ phase (Knolle *et al.* 2014).
- **Vanishing nearest-neighbor first moment:** Decomposing $S^{\alpha\alpha}(\mathbf{q}, \omega) = S_0^\alpha(\omega) + \cos(\mathbf{q}\cdot\boldsymbol{\delta}_\alpha) S_1^\alpha(\omega)$ (with $S_{\mathbf{q}}^\alpha = N^{-1/2}\sum_j e^{\mathrm{i}\mathbf{q}\cdot\mathbf{r}_j} S_j^\alpha$) on the triangle-free honeycomb lattice in the pure Kitaev limit, the nearest-neighbor double-commutator contribution $M_1(S_1^\alpha)$ vanishes identically—providing an exact machine-precision audit for Krylov, KPM, and exact-diagonalization spectral pipelines (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: broadened continua in real magnets {#boundary}

A broad neutron continuum by itself does not prove a quantum spin liquid (**[Boundary / E3]**): strong anharmonic magnon decay, bond disorder, and multi-magnon continua in proximate ordered phases can also produce broad spectral weight. Separating fractionalized Majorana–vison continua from incoherent magnons requires checking the sharp vison threshold, momentum-form-factor modulation, and nonlinear probes such as two-dimensional coherent spectroscopy (**[Numerical / E2]**).

---

**Where this appears across the site:** [Dynamical Structure Factors & Solvers (`KSL-104`)](../../seminars/pure-kitaev-layer/pure-kitaev-numerical-dynamics.html) · [Exact Quenches & Nonlinear Spectroscopy (`KSL-103`)](../../seminars/pure-kitaev-layer/pure-kitaev-exact-dynamics.html) · [Exact Sum Rules & Topological Constraints (`KMF-109`)](../../seminars/non-integrable-kitaev-layer/exact-sum-rules-and-topological-constraints.html).

**Related concepts:** [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html) · [Krylov, Jackson-KPM, and Orthogonalized FTLM Solvers](krylov-kpm-ftlm.html) · [Two-Dimensional Coherent Spectroscopy (2DCS)](2d-coherent-spectroscopy.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html).

**Verified references:**

- G. Baskaran, S. Mandal, and R. Shankar, *Exact Results for Spin Dynamics and Fractionalization in the Kitaev Model*, Phys. Rev. Lett. **98**, 247201 (2007), [arXiv:cond-mat/0611547](https://arxiv.org/abs/cond-mat/0611547).
- J. Knolle, D. L. Kovrizhin, J. T. Chalker, and R. Moessner, *Dynamics of a Two-Dimensional Quantum Spin Liquid: Signatures of Emergent Majorana Fermions and Fluxes*, Phys. Rev. Lett. **112**, 207203 (2014), [arXiv:1308.4336](https://arxiv.org/abs/1308.4336).
- M. Gohlke, R. Moessner, and F. Pollmann, *Dynamical and topological properties of the Kitaev model in a $[111]$ magnetic field*, Phys. Rev. B **98**, 014418 (2018), [arXiv:1804.06811](https://arxiv.org/abs/1804.06811).
