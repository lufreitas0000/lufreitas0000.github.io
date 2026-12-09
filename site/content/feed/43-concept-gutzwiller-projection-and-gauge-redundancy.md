---
id: "gutzwiller-projection-and-gauge-redundancy"
title: "Gutzwiller Projection and Local Gauge Redundancy"
subtitle: "How local parity projectors remove unphysical mirror states from enlarged parton Fock spaces—and why Elitzur's theorem forbids spontaneous gauge breaking"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 214
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "gutzwiller"
  - "projection"
  - "representation-theory"
  - "majorana-mean-field"
keywords:
  - "Gutzwiller projection"
  - "gauge redundancy"
  - "Elitzur theorem"
  - "local fermion parity"
  - "parton constraint"
summary: "Enlarging a local spin Hilbert space into Majorana or complex-fermion partons introduces redundant gauge copies; the Gutzwiller projector enforces local parity constraints on every site to recover exact physical states and observables."
---

Every parton representation of a quantum magnet trades a constrained spin algebra for unconstrained fermions on a larger Hilbert space. For Kitaev's four-Majorana spin-$1/2$ representation on $N$ sites, the enlarged Fock space has dimension $4^N = 2^N \cdot 2^N$—an exponential factor of $2^N$ larger than the true physical spin space. **Gutzwiller projection** is the exact orthogonal projection back onto the physical gauge-invariant subspace, where every local parity constraint $D_j = +1$ holds simultaneously.

Think of drawing a three-dimensional map on transparent tracing sheets stacked one per lattice site: flipping a sheet upside down changes the sheet's private label ($D_j \mapsto -D_j$) without changing any physical spin measurement on the lattice. The Gutzwiller projector stacks all $2^N$ equivalent labelings into one canonical physical state so no unphysical mirror sheet ever contaminates an energy or correlation function.

## The local projector and physical-subspace identity {#projector-definition}

On an $N$-site lattice with local Majorana parity operators $D_j$ ($D_j^\dagger = D_j$, $D_j^2 = \mathbf{1}$, $[D_i, D_j] = 0$), the physical subspace $\mathcal{H}_{\mathrm{phys}} = \{|\Psi\rangle \in \mathcal{H}_{\mathrm{ext}} : D_j|\Psi\rangle = +|\Psi\rangle\;\forall j\}$ is selected by the exact **Gutzwiller projector** (**[Theorem / E1]**):

$$
\begin{aligned}
P_G &= \prod_{j=1}^{N} \frac{\mathbf{1} + D_j}{2}
  = \frac{1}{2^N} \sum_{g \in \mathbb{Z}_2^N} U(g), \\
[H_{\mathrm{phys}}, D_j] &= 0 \;\; \forall j
  \implies P_G H_{\mathrm{ext}} P_G = H_{\mathrm{phys}} \oplus 0.
\end{aligned}
$$

Each $D_j$ generates a local $\mathbb{Z}_2$ gauge transformation $\gamma_{j,p} \mapsto D_j \gamma_{j,p} D_j = -\gamma_{j,p}$ on site $j$ while leaving every physical spin bilinear $\mathrm{i}\gamma_{j,p}\gamma_{j,q}$ strictly invariant. Because $P_G$ averages over the full local gauge group $\mathbb{Z}_2^N$, two parton wavefunctions differing only by local sign flips on sites project onto the *same* physical spin state.

## Elitzur's theorem and mean-field vs. projected states {#elitzur-vs-mf}

Local gauge redundancy is not a physical symmetry of nature; it is a bookkeeping redundancy of the parton variables (**[Theorem / E1]**):

- **Elitzur's theorem:** No gauge-non-invariant local operator $\hat{O}_j$ (such as a single Majorana $\gamma_{j,p}$ or a bare link variable $\hat{u}_{ij}$) can acquire a nonzero expectation value in any finite-temperature or exact ground state: $\langle \hat{O}_j \rangle_{\mathrm{phys}} \equiv 0$.
- **Unprojected mean-field artifact:** Self-consistent Majorana mean-field theory (`sc-MFT`) replaces the exact operator constraint $D_j|\Psi\rangle = +|\Psi\rangle$ by an average $\mathrm{SU}(2)_R$ gauge-neutrality constraint $\langle \hat{\mathbf{R}}_j \rangle = \mathbf{0}$ (equivalently average single occupancy $\langle n_{j\uparrow} + n_{j\downarrow}\rangle = 1$, which leaves $\langle D_j \rangle = 0$ in a spin liquid with $50\%$ local unphysical weight). Its unprojected Gaussian ground state $|\Psi_{\mathrm{MF}}\rangle$ mixes physical ($D_j = +1$) and unphysical ($D_j = -1$) sectors and violates the exact variational Rayleigh–Ritz bound unless projected via $P_G|\Psi_{\mathrm{MF}}\rangle$.
- **Exact parity selection on a torus:** On a finite torus with periodic boundary conditions, Pedrocchi, Chesi, and Loss showed that $P_G|\Psi_{\mathrm{MF}}\rangle$ vanishes identically whenever the total fermion parity of the flux-sector ground state mismatches the global gauge-parity constraint $\prod_j D_j = +1$—an exact finite-size selection rule verified numerically (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: computational cost of exact projection {#boundary}

While $P_G$ is exact in principle, evaluating projected observables $\langle \Psi_{\mathrm{MF}} | P_G \mathcal{O} P_G | \Psi_{\mathrm{MF}} \rangle$ sums over $2^N$ gauge configurations, making exact analytical projection intractable once non-Kitaev interactions couple different flux sectors (**[Boundary / E3]**). In practice, projected variational energies require variational Monte Carlo (VMC) sampling over gauge configurations or comparison against exact diagonalization on small clusters (**[Numerical / E2]**).

---

**Where this appears across the site:** [Gutzwiller Projection & 2PI Actions (`FND-202`)](../../seminars/algebraic-foundations/gutzwiller-projection-and-2pi-actions.html) · [Majorana Representations & $\mathrm{SO}(4)$ Gauge Structure (`KMF-101`)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Bulk Phases, Projection & RPA (`KMF-106`)](../../seminars/non-integrable-kitaev-layer/bulk-phases-projection-and-rpa.html) · [Clifford Algebras & Majorana Embeddings (`FND-102`)](../../seminars/algebraic-foundations/clifford-algebras-and-majorana-embeddings.html).

**Related concepts:** [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Projective Symmetry Groups (PSG)](projective-symmetry-groups.html) · [Low-Energy Projection and Operator Realizability](low-energy-projection-and-operator-realizability.html).

**Verified references:**

- S. Elitzur, *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982 (1975), [DOI: 10.1103/PhysRevD.12.3978](https://doi.org/10.1103/PhysRevD.12.3978).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- F. L. Pedrocchi, S. Chesi, and D. Loss, *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414 (2011), [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
