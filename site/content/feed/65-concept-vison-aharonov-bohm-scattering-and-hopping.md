---
id: "vison-aharonov-bohm-scattering-and-hopping"
title: "Vison Aharonov–Bohm Scattering and Hopping Interference"
subtitle: "How mutual pi-statistics between itinerant Majorana fermions and mobile Z2 visons produces destructive hopping interference and suppresses vison mobility"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 236
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "vison"
  - "scattering"
  - "mobility"
keywords:
  - "Aharonov-Bohm scattering"
  - "vison mobility"
  - "mutual pi-statistics"
  - "destructive hopping interference"
  - "transport cross section"
summary: "Because itinerant Majorana fermions acquire a pi phase when circling a Z2 vison, mobile visons experience strong Aharonov-Bohm scattering and field-dependent Berry-phase interference that can suppress vison hopping and flatten vison bands."
---

When a weak magnetic field $\mathbf{h}$ or $\Gamma$ exchange makes $\mathbb{Z}_2$ visons mobile in a Kitaev spin liquid, one might expect them to hop freely across the honeycomb lattice like ordinary magnons. Instead, vison bands are extraordinarily flat and strongly sensitive to the sign of the Kitaev coupling ($K > 0$ vs. $K < 0$): **mutual $\pi$-statistics** between visons and itinerant Majorana fermions drives both **Aharonov–Bohm scattering** of thermal Majoranas and **destructive two-path hopping interference** of the visons themselves.

Think of a heavy buoy drifting through a pond filled with fast ripples that flip sign every time they pass around the buoy: the ripples scatter strongly off the buoy (creating drag), while the buoy's own step to a neighboring honeycomb cell interferes destructively between clockwise and counterclockwise paths around the shared vertex.

## Aharonov–Bohm transport cross section and vison Berry phase {#ab-scattering}

At low energy, an itinerant Majorana fermion with wavevector $k$ scatters off an isolated $\pi$-flux vison with the universal two-dimensional Aharonov–Bohm differential cross section, while a mobile vison hopping around a closed dual-lattice triangle encloses a statistical Berry phase $\Phi$ (**[Theorem / E1]** for the continuum AB cross section; **[Numerical / E2]** for lattice vison bands):

$$
\begin{aligned}
\frac{\mathrm{d}\sigma_{\mathrm{AB}}}{\mathrm{d}\theta}
  &= \frac{1}{2\pi k \sin^2(\theta / 2)}, \qquad
\sigma_{\mathrm{tr}}(k)
  = \int_0^{2\pi} (1 - \cos\theta)\,\frac{\mathrm{d}\sigma_{\mathrm{AB}}}{\mathrm{d}\theta}\,\mathrm{d}\theta
  = \frac{2}{k}, \\
t_{\mathrm{eff}} &\propto \sum_{\text{paths } \gamma}
  t_\gamma\, e^{\mathrm{i}\Phi_\gamma}
  \qquad (\text{destructive interference at }\Phi = \pm\pi/2\text{ per triangle}).
\end{aligned}
$$

- **Suppression of antiferromagnetic vison hopping:** Joy and Rosch (2022) and Chen, Rao, and Sodemann (2022) showed that in the **antiferromagnetic** Kitaev model ($K < 0$ in $H_0 = -K\sum \sigma_i^\alpha\sigma_j^\alpha$), two-path vison hopping suffers exact destructive interference at $\kappa = 0$ and encloses a $-\pi/2$ projective Berry flux per dual triangle ($\pi$ flux per rhombic cell), suppressing vison dispersion and stabilizing the AFM spin liquid relative to the **ferromagnetic** sign ($K > 0$), where zero dual-triangle flux ($\Phi_\triangle = 0$) yields constructive hopping, wide vison bands, and earlier vison condensation (**[Numerical / E2]**).
- **Thermal transport drag:** Even at low vison density $n_v \propto e^{-\Delta_v / T}$, the $1/k$ Aharonov–Bohm transport cross section $\sigma_{\mathrm{tr}}(k) = 2/k$ makes thermally excited visons potent scatterers of itinerant Majorana heat carriers (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: dense vison gas and chiral gap closing {#boundary}

Single-vison scattering and perturbative hopping formulas apply only in the dilute, gapped vison regime ($n_v \xi^2 \ll 1$, $|\mathbf{h}| \ll \Delta_{2v}$) (**[Boundary / E3]**). Once vison density becomes appreciable or the magnetic field approaches the confinement transition, multi-vison interactions, bound vison pairs, and Majorana gap renormalization dominate and require full many-body numerics (**[Numerical / E2]**).

---

**Where this appears across the site:** [Mobile Visons, Bands & Lifetimes (`KMF-108`)](../../seminars/non-integrable-kitaev-layer/vortex-dynamics-mobility-and-scattering.html) · [Static Visons, Core Spectra & Disorder (`KMF-107`)](../../seminars/non-integrable-kitaev-layer/vortex-properties-ldos-and-interactions.html) · [Exact Sum Rules & Topological Constraints (`KMF-109`)](../../seminars/non-integrable-kitaev-layer/exact-sum-rules-and-topological-constraints.html).

**Related concepts:** [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Majorana Chern Topology and the Kitaev 16-Fold Way](chern-topology-sixteenfold-way.html) · [Two-Scale Thermal Fractionalization](thermal-fractionalization.html).

**Verified references:**

- A. P. Joy and A. Rosch, *Dynamics of visons and thermal Hall effect in perturbed Kitaev models*, Phys. Rev. X **12**, 041004 (2022), [arXiv:2109.00250](https://arxiv.org/abs/2109.00250).
- C. Chen, P. Rao, and I. Sodemann, *Berry phases of vison transport in $\mathbb{Z}_2$ topologically ordered states from exact fermion-flux lattice dualities*, Phys. Rev. Research **4**, 043003 (2022), [arXiv:2202.01238](https://arxiv.org/abs/2202.01238).
- S.-S. Zhang, G. B. Halász, and C. D. Batista, *Theory of the Kitaev model in a $[111]$ magnetic field*, Nat. Commun. **13**, 399 (2022), [arXiv:2104.02892](https://arxiv.org/abs/2104.02892).
