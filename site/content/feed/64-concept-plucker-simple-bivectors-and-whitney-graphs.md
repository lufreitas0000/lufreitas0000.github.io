---
id: "plucker-simple-bivectors-and-whitney-graphs"
title: "Plücker Simple Bivectors and Whitney K3 / K1,3 Graphs"
subtitle: "How algebraic simplicity conditions and Whitney's line-graph exception distinguish star vs. triangle Majorana lifts in self-consistent mean-field theory"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 235
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "kkt"
  - "scmft"
  - "graph-theory"
keywords:
  - "Plucker identity"
  - "simple bivector"
  - "Whitney isomorphism theorem"
  - "K3 triangle vs K1,3 claw"
  - "Majorana lift selection"
summary: "In four-Majorana spin-1/2 representations, the Plucker simplicity condition separates single-pair bilinears from generic sums, while Whitney's line-graph theorem explains why the triangle K3 and claw K1,3 are the unique distinct graphs sharing the same commutation graph."
---

In Kitaev's four-Majorana representation $\gamma = (b^x, b^y, b^z, c)$, a physical spin operator $\sigma^a$ can be written in **two distinct ways** on the $D_4 = +1$ subspace: either as the **claw ($K_{1,3}$)** bilinear $\mathrm{i} b^a c$ (all three spins sharing the central $c$ Majorana) or as the **triangle ($K_3$)** bilinear $-\frac{\mathrm{i}}{2}\epsilon_{abc} b^b b^c$ (using only the three $b$ Majoranas). Why are those the *only* two single-bilinear spin lifts, and why does choosing between them dramatically change mean-field energetics? The answer combines **Plücker's bivector simplicity condition** with **Whitney's graph-isomorphism theorem**.

Think of connecting four dots with three edges so that every pair of edges shares exactly one dot (which encodes the spin anticommutation $\{\sigma^a, \sigma^b\} = 2\delta_{ab}$): you can draw either a three-spoke star ($K_{1,3}$) or a closed triangle ($K_3$), and Whitney's theorem guarantees no other graph produces that exact edge-incidence pattern.

## Plücker quadratic identity and the $K_3 \leftrightarrow K_{1,3}$ dichotomy {#plucker-whitney}

Identifying each real skew-symmetric $4 \times 4$ matrix with a bivector $\omega = \sum_{\mu<\nu} \omega_{\mu\nu} \gamma^\mu \wedge \gamma^\nu \in \Lambda^2(\mathbb{R}^4)$, $\omega$ represents a **single Majorana bilinear** (decomposable/simple bivector) if and only if its Plücker Pfaffian vanishes (**[Theorem / E1]**):

$$
\begin{aligned}
\omega \wedge \omega = 0
  &\iff \operatorname{Pf}(\omega)
  = \omega_{01}\omega_{23} - \omega_{02}\omega_{13} + \omega_{03}\omega_{12} = 0, \\
\sigma^a(\eta)
  &= \frac{1 - \eta}{2}\, (\mathrm{i} b^a c)
  + \frac{1 + \eta}{2}\, \Bigl(-\frac{\mathrm{i}}{2}\epsilon_{abc} b^b b^c\Bigr)
  = 2(\hat{L}^a + \eta \hat{R}^a).
\end{aligned}
$$

- **Whitney's unique exception ($K_3$ vs. $K_{1,3}$):** Whitney's theorem states that two connected simple graphs have isomorphic line graphs if and only if they are isomorphic—with the **single exception** of the triangle $K_3$ and the star/claw $K_{1,3}$. In `sc-MFT` (`KMF-103`), $\operatorname{Pf} = 0$ selects exactly $\eta = \pm 1$: the Kitaev $K_{1,3}$ lift ($\eta = -1$) isolates $c$ as an itinerant band, whereas the $\mathrm{SO}(3)$ $K_3$ lift ($\eta = +1$) decouples $c$ completely, and intermediate lifts $\eta \neq \pm 1$ violate $\omega \wedge \omega = 0$ and mix both sectors (**[Theorem / E1]**).
- **Variational consequence:** Although $\sigma^a(\eta) = \sigma_{\mathrm{phys}}^a$ is **identical** on the projected physical subspace $D_4 = +1$ for every $\eta \in \mathbb{R}$, its unprojected Wick mean-field energy depends on $\eta$ because $K_{1,3}$ and $K_3$ weight the direct, exchange, and pairing Fierz channels differently unless the channel-complete `2PI` functional is used (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: projected equivalence vs. unprojected bias {#boundary}

Any dependence of a physical observable on the lift parameter $\eta$ (or on choosing $K_{1,3}$ vs. $K_3$) is strictly an artifact of omitting exact Gutzwiller projection $P_G$ (**[Boundary / E3]**). Thus, tracking lift sensitivity in `KMF-103` acts as an internal self-consistency diagnostic measuring how strongly an unprojected mean-field saddle suffers from gauge-sector mixing (**[Numerical / E2]**).

---

**Where this appears across the site:** [Constraint Geometry & Lift Selection (`KMF-103`)](../../seminars/non-integrable-kitaev-layer/scmft-part3-kkt-constraints-and-models.html) · [Spin-1/2 Fractionalization & Gauge Symmetry (`KMF-101`)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Clifford Algebras & Majorana Embeddings (`FND-102`)](../../seminars/algebraic-foundations/clifford-algebras-and-majorana-embeddings.html).

**Related concepts:** [Orthogonal Grassmannian Variational Manifold](orthogonal-grassmannian-variational-manifold.html) · [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [1PI vs. 2PI Luttinger–Ward Functional](two-pi-luttinger-ward-functional.html).

**Verified references:**

- S. G. Saheli, J. Lin, H. Hu, and F. Krüger, *Majorana-fermion mean field theories of Kitaev quantum spin liquids*, Phys. Rev. B **109**, 014407 (2024), [arXiv:2310.10230](https://arxiv.org/abs/2310.10230).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes $S > 1/2$*, Phys. Rev. Research **5**, 023067 (2023), [arXiv:2212.07837](https://arxiv.org/abs/2212.07837).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
