---
id: "spin-three-halves-integrability-and-qsl"
sequence_total: 3
sequence_index: 3
sequence_title: "Representation Theory of Spins & Majoranas"
sequence_group: "spin-majorana-representations"
topic_code: "FND-103"
track_id: "algebraic-foundations"
title: "Spin-3/2 Integrability & Quadrupolar Liquids"
subtitle: "Many-body $3+9+3=15$ integrability classification, de Farias quadrupolar quantum spin-orbital liquids, and spectator-Majorana coupling to superconductors"
revised_at: "2026-12-08"
order: 30
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/Majorana-Spin-Representation-Course_v1.6.pdf"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$, $M = 6$ Majoranas $(\\eta^x,\\eta^y,\\eta^z,\\theta^x,\\theta^z,\\theta^y)$ per site with $D_6 = +\\mathrm{i}\\eta^x\\eta^y\\eta^z\\theta^x\\theta^y\\theta^z = +1$ physically, primitive honeycomb vectors $\\mathbf{n}_1, \\mathbf{n}_2$, and $[111]$ spin component $J^c = (J^x+J^y+J^z)/\\sqrt{3}$."
related_modules:
  - "majorana-spin-representation-theory"
  - "clifford-algebras-and-majorana-embeddings"
  - "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
  - "microscopic-spin-three-halves-quartets-and-materials"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Natori, Daghofer & Pereira (2017), Phys. Rev. B 96, 125109"
    url: "https://arxiv.org/abs/1704.06134"
  - label: "de Farias et al. (2020), Phys. Rev. B 102, 075110"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Jin, Natori, Pollmann & Knolle (2022), Nat. Commun. 13, 3813"
    url: "https://arxiv.org/abs/2107.13364"
  - label: "Natori, Jin & Knolle (2023), Phys. Rev. B 108, 075111"
    url: "https://arxiv.org/abs/2304.13378"
tags:
  - "quantum-spin-liquids"
  - "spin-3-2-kitaev"
  - "cubic-symmetry"
  - "qsl-superconductor"
keywords:
  - "3+9+3=15 Master Box integrability"
  - "spin-3/2 Wilson loop"
  - "de Farias quadrupolar QSL"
  - "odd-frequency triplet pairing"
  - "spectator Majorana Kondo"
figures:
  - src: "../../assets/img/seminars/cover-fnd-spin32-quartet.svg"
    alt: "Minimalist warm-vellum triptych of a spin-3/2 Kitaev honeycomb lattice with conserved sage plaquettes, an octahedral dual-triad quadrupolar quartet, and three decoupled static bond dimers threaded by an itinerant Majorana wave."
    caption: "Spin-$3/2$ integrability and quadrupolar fractionalization: at left, bond-directional $x$ (red), $y$ (green), and $z$ (blue) honeycomb links surround sage-shaded plaquettes carrying conserved $\\mathbb{Z}_2$ fluxes $W_p^S$; at center, three $120^\\circ$ sage $E_g$ quadrupolar lobes frame the solid foreground gauge triad (red, green, blue) and dashed recessed matter triad (ochre, sage, crimson) of the $M = 6$ $\\Gamma_8^+$ quartet; at right, three horizontal red, green, and blue bars depict decoupled static bond dimers threaded orthogonally by the dashed sage itinerant Majorana wave."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/majorana-spin32-oh-and-box15.svg"
    alt: "Three-panel diagram showing the spin-3/2 symmetry tower from SU(4) through Sp(2) and SU(2) to cubic O_h and D_3d, the 120-degree E_g Majorana triads u^a and v^a, and the 3+9+3=15 integrability master box of Lambda^2(R^6)."
    caption: "From continuous rotational symmetry to honeycomb integrability: (a) symmetry hierarchy $\\mathrm{SU}(2)_{\\mathrm{prin}} \\subset \\mathrm{Sp}(2) \\simeq \\mathrm{Spin}(5) \\subset \\mathrm{SU}(4) \\simeq \\mathrm{Spin}(6)$ branching under $O_h \\supset D_{3d}$ (where the panel writes $S^c \\equiv J^c = (J^x + J^y + J^z)/\\sqrt{3}$ for $[111]$ single-ion anisotropy and $-\\mathrm{i}\\theta^y$ for the $\\mathbf{4} \\leftrightarrow \\overline{\\mathbf{4}}$ outer automorphism); (b) $120^\\circ$ $E_g$ Majorana triads $u^a \\equiv u_\\theta^a$ and $v^a \\equiv v_\\theta^a$ rotated by $120^\\circ$ in the $(\\theta^z, \\theta^x)$ plane (with $u_\\theta^a$ entering $2J^a - T_{\\Gamma_4}^a = \\frac{5}{2}\\mathrm{i}\\eta^a u_\\theta^a$ and $v_\\theta^a$ entering the $\\Gamma_5$ octupoles $T_{\\Gamma_5}^a = \\mathrm{i}\\eta^a v_\\theta^a$); (c) the $3 + 9 + 3 = 15$ partition of $\\Lambda^2(\\mathbb{R}^6)$ separating quartic Box-1 pairs from free-Majorana Box-2 bond channels (including $2J^a - T_{\\Gamma_4}^a = \\frac{5}{2}\\mathrm{i}\\eta^a u_\\theta^a$) and flux-preserving Box-3 fields."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Many-body 3+9+3=15 honeycomb integrability classification on six Majoranas per site, exact quadrupolar quantum spin-orbital liquids, and solvable spectator-Majorana coupling to a superconductor."
glossary_terms:
  - "majorana-clifford"
  - "spin-three-halves-clifford-dynkin"
  - "gamma8-quartet"
  - "z2-vison"
  - "octupolar-kondo"
  - "mzm-cdgm"
  - "gutzwiller-projection"
  - "kitaev-honeycomb-model"
---

On an $N$-site honeycomb lattice carrying $6N$ Majorana fermions ($\vec{\eta}_j \in \mathbb{R}^3_\eta$, $\vec{\theta}_j \in \mathbb{R}^3_\theta$), inter-site anticommutation implements the graded tensor product on $\mathbb{C}^{8^N}$ via Jordan–Wigner strings $D_{6,1}\cdots D_{6,i-1}$. Individual link operators $\hat{u}_{ij}^a = -\mathrm{i}\eta_i^a\eta_j^a$ are gauge-dependent, whereas outward-leg $\pi$-rotations $R_k^a = \mathrm{e}^{\mathrm{i}\pi S_{\mathrm{bilin},k}^a} = +\eta_k^b\eta_k^c$ compose around every hexagon $p$ into the strictly gauge-invariant **Wilson loop** $W_p^S = -\prod_{k=1}^6 R_k^{a_{\mathrm{out}}(k)} = +\prod_{A\to B}\hat{u}_{ij}^a$, guaranteeing exact extinction of static dipole correlators beyond nearest neighbors whenever $[W_p^S, H] = 0$.

<details class="tufte-sidenote" id="sn-fnd103-z2-vison" markdown="1">
<summary>Wiki note · $\mathbb{Z}_2$ vison flux &amp; Wilson loops</summary>

Gauge-invariant hexagonal plaquette products $W_p^S = \pm 1$ partition the many-body Hilbert space into static $\mathbb{Z}_2$ flux sectors and enforce ultra-short-range spin correlators whenever $[W_p^S, H] = 0$. <span class="glossary-wiki-planned" data-glossary-term="z2-vison" data-wiki-slug="z2-vison-flux-and-wilson-loops">Concept Wiki note planned</span>

</details>

Partitioning the $15$-dimensional antisymmetric square $\Lambda^2(\mathbb{R}^3_\eta \oplus \mathbb{R}^3_\theta)$ solves spin-$3/2$ honeycomb integrability—and reveals an untouched matter Majorana flavor capable of coupling directly to a superconductor without destroying static flux conservation.

## 1. Many-body Wilson loops and the $3+9+3=15$ classification {#many-body-solvability}

<details class="tufte-sidenote" id="sn-fnd103-box15" markdown="1">
<summary>Wiki note · Spin-$3/2$ $\mathrm{Cl}(5,0)$ &amp; $3+9+3=15$ box</summary>

Inside the unique $M = 6$ Majorana embedding, Hodge duality separates the $15$ spin-$3/2$ multipoles into $3$ quartic Box-1 pairs, $9$ free-Majorana Box-2 bond channels, and $3$ flux-preserving Box-3 fields. <span class="glossary-wiki-planned" data-glossary-term="spin-three-halves-clifford-dynkin" data-wiki-slug="spin-three-halves-clifford-and-dynkin">Concept Wiki note planned</span>

</details>

Decomposing $\Lambda^2(\mathbb{R}^3_\eta \oplus \mathbb{R}^3_\theta)$ splits all $15$ single-site spin-$3/2$ multipoles into three algebraically distinct boxes (**[Theorem]**):

- **Box 1 ($\Lambda^2\mathbb{R}^3_\eta$, 3 gauge–gauge pairs $\mathrm{i}\eta^b\eta^c$):** Under $6-2=4$ Hodge duality on $D_6=+1$, $\frac{\mathrm{i}}{2}\eta^b\eta^c = +\frac{\mathrm{i}}{2}D_6\eta^a\theta^{xyz}$ ($\theta^{xyz} := -\mathrm{i}\theta^x\theta^y\theta^z$) maps to a **degree-$4$** fermion string. Because the linear relation expressing the dipole $J^a$ and $\Gamma_4$ octupole $T_{\Gamma_4}^a$ in the basis $(\mathrm{i}\eta^a\theta^{xyz},\, \mathrm{i}\eta^a u_\theta^a)$ has coefficient matrix $\bigl(\begin{smallmatrix}2 & -2 \\ 1 & 4\end{smallmatrix}\bigr)$ with $\det = +10 \neq 0$, both standalone dipole bonds $J_i^z J_j^z$ and standalone $\Gamma_4$-octupole bonds $T_{\Gamma_4,i}^z T_{\Gamma_4,j}^z$ retain quartic $\theta\theta^{xyz}$ and $\theta^{xyz}\theta^{xyz}$ vertices; only the cross-combination $2J^a - T_{\Gamma_4}^a = \frac{5}{2}\mathrm{i}\eta^a u_\theta^a$ (Natori, Jin & Knolle 2023) cancels Box 1 identically.
- **Box 2 ($\mathbb{R}^3_\eta \otimes \mathbb{R}^3_\theta$, 9 cross-bilinears $\mathrm{i}\eta^a\theta^\beta$):** Purely quadratic bond channels. Any coupling $\mathcal{O}_i^a = \mathrm{i}\eta_i^a(\alpha\theta_i^y + \beta u_{\theta,i}^a + \gamma v_{\theta,i}^a)$ freezes static $\hat{u}_{ij}^a$ and yields free Majorana hopping $\hat{u}_{ij}^a(\mathrm{i}M_i^a M_j^a)$.
- **Box 3 ($\Lambda^2\mathbb{R}^3_\theta$, 3 pure-matter pairs $O_{3z^2-r^2}, O_{x^2-y^2}, T^{xyz}$):** Flux-preserving on-site fields commuting with all $\hat{u}_{ij}^a$ and $W_p^S$ (whereas $T_i^{xyz} T_j^{xyz} = 4\tau_i^y\tau_j^y$ on a bond is quartic in Majoranas yet acts as a trivially commuting classical Ising model—reminding us that failure of free-Majorana quadratic reduction does not establish general quantum nonintegrability).

## 2. Quadrupolar quantum spin-orbital liquid {#quadrupolar-qsl}

<details class="tufte-sidenote" id="sn-fnd103-gamma8" markdown="1">
<summary>Wiki note · Octahedral $\Gamma_8^+$ quartets &amp; multipoles</summary>

Spin–orbit-entangled $j_{\mathrm{eff}}=3/2$ quartets carry $\Gamma_5$ bond quadrupoles ($O_{yz}, O_{zx}, O_{xy}$) and $E_g$ crystal-field quadrupoles ($O_{3z^2-r^2}, O_{x^2-y^2}$) that drive pure Box-2 + Box-3 quadrupolar spin liquids. <span class="glossary-wiki-planned" data-glossary-term="gamma8-quartet" data-wiki-slug="octahedral-gamma8-quartets-and-multipoles">Concept Wiki note planned</span>

</details>

Restricting to time-reversal-invariant Box-2 $\Gamma_5$ quadrupoles ($O_{yz}, O_{zx}, O_{xy}$) plus Box-3 $[001]$ crystal-field anisotropy $\lambda$ defines de Farias *et al.*'s (2020) exact $j_{\mathrm{eff}}=3/2$ quadrupolar QSL (**[Projected $D=+1$]**):

$$
\begin{aligned}
H_s
&= \sum_{\langle jl\rangle_\gamma} K_\gamma O_{ab,j} O_{ab,l}
  - \lambda \sum_j O_{3z^2-r^2,j} \\
&= \sum_{\langle jl\rangle_\gamma} K_\gamma \hat{u}_{jl}^\gamma
  \bigl(\mathrm{i}\theta_j^y\theta_l^y\bigr)
  + \mathrm{i}\lambda \sum_j \theta_j^x\theta_j^y,
\end{aligned}
$$

where bond $\gamma \in \{x, y, z\}$ couples the complementary $\Gamma_5$ quadrupole pair $ab \in \{yz, zx, xy\}$. In the Lieb zero-flux sector ($u_{jl}^\gamma = +1$), Fourier-transforming along primitive honeycomb vectors $\mathbf{n}_1, \mathbf{n}_2$ yields a $4\times 4$ Bloch matrix for $(\theta_A^x,\theta_B^x,\theta_A^y,\theta_B^y)$ with exact positive branches $E_\pm(\mathbf{k}) = \frac{1}{2}\bigl(\sqrt{|g(\mathbf{k})|^2 + 4\lambda^2} \pm |g(\mathbf{k})|\bigr)$, where $g(\mathbf{k}) = K_x\mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_1} + K_y\mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_2} + K_z$.

For $\lambda \neq 0$, both $(\theta^x,\theta^y)$ bands gap cleanly; at isotropy ($K_x = K_y = K_z = K$) and weak anisotropy ($|\lambda| \ll 3|K|$), expanding $E_-(\Gamma)$ gives the minimum gap $E_-(\Gamma) \approx \lambda^2/(3|K|)$ (**[Asymptotic approximation]**), while the Box-3 spectator flavor $\theta_j^z$ stays strictly dispersionless at $E = 0$. Contrasting single-ion anisotropies illustrates Box separation directly: $[O_{3z^2-r^2, 1}, \hat{u}_{12}^z] = 0$ preserves all fluxes, whereas $[111]$ trigonal strain along $J^c = (J^x+J^y+J^z)/\sqrt{3}$ obeys $(J_1^c)^2 - \frac{5}{4}\mathbf{1}_4 = \frac{\mathrm{i}}{\sqrt{3}}(\eta_1^x+\eta_1^y+\eta_1^z)\theta_1^y$, satisfying $\bigl[(J_1^c)^2 - \frac{5}{4}\mathbf{1}_4, \hat{u}_{12}^z\bigr] = -\frac{2}{\sqrt{3}}\theta_1^y\eta_2^z \neq 0$ and flipping plaquette fluxes dynamically.

## 3. Coupling the QSL to a superconductor via spectator Majoranas {#qsl-sc-kondo}

Can that untouched $\theta_j^z$ flat band couple to an itinerant superconducting layer while staying exactly solvable? Yes—provided the superconductor itself decouples two conduction Majoranas $(\zeta_j^1, \zeta_j^2)$ from its BdG gap (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**).

<details class="tufte-sidenote" id="sn-fnd103-octupolar-kondo" markdown="1">
<summary>Wiki note · Octupolar Kondo &amp; odd-frequency pairing</summary>

Coupling the Box-3 rank-$3$ octupole $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$ to itinerant electrons preserves all $\mathbb{Z}_2$ fluxes while inducing thresholdless $\mathcal{T}$-breaking odd-frequency spin-triplet pairing. <span class="glossary-wiki-planned" data-glossary-term="octupolar-kondo" data-wiki-slug="octupolar-kondo-and-odd-frequency-pairing">Concept Wiki note planned</span>

</details>

In a generic $s$-wave BCS superconductor ($-t\sum c_\sigma^\dagger c_\sigma + \Delta c_\uparrow^\dagger c_\downarrow^\dagger + \mathrm{h.c.}$), hopping mixes $\zeta^1\leftrightarrow\zeta^3$ and $\zeta^2\leftrightarrow\zeta^4$ while pairing mixes $\zeta^1\leftrightarrow\zeta^4$ and $\zeta^2\leftrightarrow\zeta^3$, leaving every octupolar Kondo coupling quartic. By contrast, de Farias *et al.*'s noncentrosymmetric triplet/mixed BdG Hamiltonian $H_c$ in the four-component Nambu basis $\Psi_j = (c_{j\uparrow}, c_{j\downarrow}, c_{j\downarrow}^\dagger, -c_{j\uparrow}^\dagger)^T$ (spin Pauli $\sigma^y$, particle–hole Pauli $\rho^y$) gaps $(\zeta^3,\zeta^4)$ cleanly whenever $t, t' \neq 0$ while leaving $(\zeta^1,\zeta^2)$ at $E=0$ and filtering the low-energy Kondo coupling to purely Box-3 $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$:

$$
\begin{aligned}
H_K
&= \frac{J_K}{2}\sum_j \Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j\,T_j^{xyz} \\
&= J_K\sum_j \zeta_j^1\zeta_j^2\theta_j^x\theta_j^z \\
&= +J_K\sum_j \hat{v}_j(\phi_j)\,
  \bigl(\mathrm{i}\tilde{\zeta}_j^\perp\theta_j^x\bigr),
\end{aligned}
$$

where $\tilde{\zeta}_j^\perp = -\sin\phi_j\,\zeta_j^1 + \cos\phi_j\,\zeta_j^2$ is the orthogonal conduction Majorana partner. Because every local pairing $\hat{v}_j(\phi_j) = -\mathrm{i}(\cos\phi_j\,\zeta_j^1 + \sin\phi_j\,\zeta_j^2)\theta_j^z = \pm 1$ commutes with $H_{\mathrm{tot}}$ and $\hat{u}_{jl}^\gamma$ while shifting under time reversal as $\mathcal{T}\hat{v}_j(\phi_j)\mathcal{T}^{-1} = \hat{v}_j(\phi_j + \pi/2)$, selecting any $\hat{v}_j = \pm 1$ produces **thresholdless ($J_c = 0^+$) $\mathcal{T}$-breaking Kondo condensation** with identically zero local dipole magnetization ($\langle\mathbf{J}_j\rangle = \langle\mathbf{s}_{c,j}\rangle = 0$). Integrating out the gapped $(\theta^x,\theta^y)$ modes with bulk spin-liquid Bloch matrix $\mathcal{H}_s(\mathbf{k})$ and hybridization matrix $V$ yields the closed-form Matsubara conduction self-energy $\Sigma_c(\mathrm{i}\omega_n,\mathbf{k}) = V(\mathrm{i}\omega_n\mathbf{1}_4 - \mathcal{H}_s(\mathbf{k}))^{-1}V^\dagger$, directly inducing odd-frequency ($\propto \mathrm{i}\omega_n$) spin-triplet pairing alongside even-frequency inter-sublattice hybridization before generic symmetry-breaking perturbations $\delta H_c$ select chiral $|C|=1$ or Bogoliubov-Fermi topological phases (for $6N\times 6N$ bilayer numerics and vortex-core diagnostics, see the companion Spin Liquid–Superconductor Hybrids track).

## References {#references}

- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- W. M. H. Natori, M. Daghofer, and R. G. Pereira, *Dynamics of a $j=3/2$ quantum spin liquid*, Phys. Rev. B **96**, 125109 (2017), [arXiv:1704.06134](https://arxiv.org/abs/1704.06134).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- H.-K. Jin, W. M. H. Natori, F. Pollmann, and J. Knolle, *Unveiling the $S=3/2$ Kitaev honeycomb spin liquids*, Nat. Commun. **13**, 3813 (2022), [arXiv:2107.13364](https://arxiv.org/abs/2107.13364).
- W. M. H. Natori, H.-K. Jin, and J. Knolle, *Quantum liquids of the $S=3/2$ Kitaev honeycomb and related models*, Phys. Rev. B **108**, 075111 (2023), [arXiv:2304.13378](https://arxiv.org/abs/2304.13378).
