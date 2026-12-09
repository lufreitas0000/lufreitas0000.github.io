---
id: "spin-three-halves-integrability-and-qsl"
sequence_total: 3
sequence_index: 3
sequence_title: "Representation Theory of Spins & Majoranas"
sequence_group: "spin-majorana-representations"
topic_code: "FND-103"
track_id: "algebraic-foundations"
title: "Spin-3/2 Integrability & Quadrupolar Liquids"
subtitle: "Many-body Wilson loops, $3+9+3=15$ integrability classification, de Farias quadrupolar quantum spin-orbital liquids, and spectator-Majorana coupling to superconductors"
revised_at: "2026-12-09"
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
  - label: "Natori, Andrade & Pereira (2018), Phys. Rev. B 98, 195113"
    url: "https://arxiv.org/abs/1802.00044"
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

Passing from a single spin-$3/2$ site ($M = 6$ Majoranas) to an $N$-site honeycomb lattice ($6N$ Majoranas) requires three sharp structural tools: separating **gauge-dependent link variables** from **gauge-invariant Wilson loops**, sorting all $15$ single-site multipoles into the **$3 + 9 + 3 = 15$ Master Box**, and watching how an untouched spectator Majorana flavor turns an otherwise quartic spin–superconductor Kondo exchange into an exact quadratic hybrid band (complete derivations and symbolic oracles live in Chapters 5–7 of the Companion PDF v1.6 linked above).

Think of the lattice as a **two-layer switchboard**: the outer gauge triad $\vec{\eta}_j = (\eta_j^x, \eta_j^y, \eta_j^z)$ wires nearest-neighbor honeycomb bonds into static $\mathbb{Z}_2$ flux dials $W_p^S = \pm 1$, while the inner matter triad $\vec{\theta}_j = (\theta_j^x, \theta_j^y, \theta_j^z)$ carries itinerant fermionic excitations across that flux background. Whether a multipolar Hamiltonian collapses to free fermions depends entirely on which boxes of $\Lambda^2(\mathbb{R}^3_\eta \oplus \mathbb{R}^3_\theta)$ it touches.

## 1. Many-body Wilson loops and the $3+9+3=15$ classification {#many-body-solvability}

### 1.1 Graded tensor products, link variables, and gauge-invariant Wilson loops

<details class="tufte-sidenote" id="sn-fnd103-z2-vison" markdown="1">
<summary>Wiki note · $\mathbb{Z}_2$ vison flux &amp; Wilson loops</summary>

Gauge-invariant hexagonal plaquette products $W_p^S = \pm 1$ partition the many-body Hilbert space into static $\mathbb{Z}_2$ flux sectors and enforce ultra-short-range spin correlators whenever $[W_p^S, H] = 0$. <span class="glossary-wiki-planned" data-glossary-term="z2-vison" data-wiki-slug="z2-vison-flux-and-wilson-loops">Concept Wiki note planned</span>

</details>

Because Majorana operators on distinct sites anticommute ($\{\gamma_{i,p}, \gamma_{j,q}\} = 2\delta_{ij}\delta_{pq}\mathbf{1}$), the global algebra $\mathrm{Cl}_{6N,0}(\mathbb{R}) \simeq \widehat{\bigotimes}_{i=1}^N \mathrm{Cl}_{6,0}(\mathbb{R})$ is a **graded tensor product**, represented on $\mathbb{C}^{8^N}$ via Jordan–Wigner strings $D_{6,1}\cdots D_{6,i-1}$. Every physical single-site multipole has even Majorana degree, so those strings cancel identically across distinct sites ($[\mathcal{O}_i, \mathcal{O}_j] = 0$), and the global projector $\mathcal{P} = \prod_{i=1}^N \frac{1}{2}(\mathbf{1} + D_{6,i})$ recovers $\mathcal{H}_{\mathrm{phys}} \simeq (\mathbb{C}^4)^{\otimes N}$ (**[Theorem / E1]**).

On each bond $\langle ij\rangle_a$ ($i \in A$, $j \in B$), the spin-$3/2$ link operator $\hat{u}_{ij}^a = -\mathrm{i}\eta_i^a\eta_j^a$ (carrying the opposite sign convention from spin-$1/2$ $\hat{u}_{\langle ij\rangle_a} = +\mathrm{i}\gamma_i^a\gamma_j^a$, matching de Farias *et al.* 2020) is **gauge-dependent** because $\{D_{6,i}, \hat{u}_{ij}^a\} = 0$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$ / E1]**). By contrast, along any closed plaquette $p$, every vertex contributes two links so $D_{6,k}^2 = +\mathbf{1}$ cancels out. Decomposing $S_{\mathrm{bilin},k}^a = -s_k^a + \mathrm{i}\eta_k^a u_{\theta,k}^a$ (whose two pieces commute) gives Euler's identity for spin-$3/2$ outward-leg $\pi$-rotations (**[Theorem / E1]**):

$$
\begin{aligned}
R_k^a &:= \mathrm{e}^{\mathrm{i}\pi S_{\mathrm{bilin},k}^a}
  = \mathrm{e}^{-\mathrm{i}\pi s_k^a}\,
    \mathrm{e}^{-\pi\eta_k^a u_{\theta,k}^a}
  = +\eta_k^b\eta_k^c, \\
W_p^S &:= -\prod_{k=1}^6 R_k^{a_{\mathrm{out}}(k)}
  = +\prod_{\langle ij\rangle_a \in p\,(i\in A,\,j\in B)} \hat{u}_{ij}^a.
\end{aligned}
$$

Every closed Wilson loop satisfies $[W_p^S, D_{6,k}] = 0$ and $(W_p^S)^2 = +\mathbf{1}$. Whenever $[W_p^S, H] = 0$, $W_p^S$ block-diagonalizes $\mathcal{H}_{\mathrm{phys}}$ into static $\mathbb{Z}_2$ flux sectors and proves **exact extinction of static dipole correlators** $\langle S_i^a S_k^b\rangle = 0$ beyond nearest neighbors (since $S_i^a$ anticommutes with an adjacent $W_p^S$ that commutes with $S_k^b$, Baskaran–Sen–Shankar 2008).

### 1.2 The $3+9+3=15$ Master Box and $4-2=2$ vs. $6-2=4$ Hodge duality

<details class="tufte-sidenote" id="sn-fnd103-box15" markdown="1">
<summary>Wiki note · Spin-$3/2$ $\mathrm{Cl}(5,0)$ &amp; $3+9+3=15$ box</summary>

Inside the unique $M = 6$ Majorana embedding, Hodge duality separates the $15$ spin-$3/2$ multipoles into $3$ quartic Box-1 pairs, $9$ free-Majorana Box-2 bond channels, and $3$ flux-preserving Box-3 fields. <span class="glossary-wiki-planned" data-glossary-term="spin-three-halves-clifford-dynkin" data-wiki-slug="spin-three-halves-clifford-and-dynkin">Concept Wiki note planned</span>

</details>

Splitting $\mathbb{R}^6 = \mathbb{R}^3_\eta \oplus \mathbb{R}^3_\theta$ partitions all $15$ single-site spin-$3/2$ multipoles in $\Lambda^2(\mathbb{R}^6)$ into three functional boxes (**[Theorem / E1]**):

$$
\Lambda^2(\mathbb{R}^3_\eta \oplus \mathbb{R}^3_\theta)
= \underbrace{\Lambda^2(\mathbb{R}^3_\eta)}_{\text{Box 1 (3)}}
  \;\oplus\;
  \underbrace{(\mathbb{R}^3_\eta \otimes \mathbb{R}^3_\theta)}_{\text{Box 2 (9)}}
  \;\oplus\;
  \underbrace{\Lambda^2(\mathbb{R}^3_\theta)}_{\text{Box 3 (3)}}.
$$

Why does a pure dipolar bond $S_i^a S_j^a$ yield free fermions for $S = 1/2$ ($M = 4$) yet fail to become quadratic for $S = 3/2$ ($M = 6$)? By **Hodge duality** on $D_{2m} = +1$, multiplying a degree-$2$ gauge–gauge bilinear by $D_{2m}$ maps degree $2$ to degree $2m - 2$: for $M = 4$, $4 - 2 = 2$ stays quadratic ($\frac{\mathrm{i}}{2}b^a c$), whereas for $M = 6$, $6 - 2 = 4$ jumps to a **degree-$4$** fermion string:

$$
\frac{\mathrm{i}}{2}\eta^b\eta^c
= +\frac{\mathrm{i}}{2}D_6\,\eta^a\theta^{xyz},
\qquad
\theta^{xyz} := -\mathrm{i}\theta^x\theta^y\theta^z.
$$

- **Box 1 ($\Lambda^2\mathbb{R}^3_\eta$, 3 gauge–gauge pairs $\mathrm{i}\eta^b\eta^c$):** Inverting $\mathcal{B}_1^a = \frac{1}{5}(J^a + 2T_{\Gamma_4}^a)$ and $\mathcal{B}_2^a = \frac{2}{5}(2J^a - T_{\Gamma_4}^a)$ gives $J^a = \mathcal{B}_1^a + \mathcal{B}_2^a$ and $T_{\Gamma_4}^a = 2\mathcal{B}_1^a - \frac{1}{2}\mathcal{B}_2^a$. The $(\theta\theta^{xyz}, \theta^{xyz}\theta^{xyz})$ coefficient matrix of $(J_i^z J_j^z,\, T_{\Gamma_4,i}^z T_{\Gamma_4,j}^z)$ is $\bigl(\begin{smallmatrix}2 & -2 \\ 1 & 4\end{smallmatrix}\bigr)$ with $\det = +10 \neq 0$, proving that neither standalone dipoles nor standalone $\Gamma_4$-octupoles become quadratic; only the cross-combination $2J^a - T_{\Gamma_4}^a = \frac{5}{2}\mathrm{i}\eta^a u_\theta^a$ (Natori, Jin & Knolle 2023) cancels Box 1 identically.
- **Box 2 ($\mathbb{R}^3_\eta \otimes \mathbb{R}^3_\theta$, 9 cross-bilinears $\mathrm{i}\eta^a\theta^\beta$):** Purely quadratic bond channels—comprising the $3$ $\Gamma_5$ quadrupoles ($\mathrm{i}\eta^a\theta^y$), $3$ $\Gamma_5$ octupoles ($\mathrm{i}\eta^a v_\theta^a$, with $v_\theta^z = \theta^x$ and $v_\theta^{x,y} = -\frac{1}{2}\theta^x \mp \frac{\sqrt{3}}{2}\theta^z$), and $3$ tuned dipole–octupole hybrids ($\mathrm{i}\eta^a u_\theta^a$). Any pure Box-2 bond freezes $\hat{u}_{ij}^a$ and leaves free-Majorana hopping $\hat{u}_{ij}^a(\mathrm{i}M_i^a M_j^a)$.
- **Box 3 ($\Lambda^2\mathbb{R}^3_\theta$, 3 pure-matter pairs $O_{3z^2-r^2}, O_{x^2-y^2}, T^{xyz}$):** Zero $\vec{\eta}$ content, so they act as flux-preserving on-site fields commuting with every $\hat{u}_{ij}^a$ and $W_p^S$.

> **Epistemic hierarchy of solvability (five distinct levels):** Keep (1) *conserved quantities* ($[W_p^S, H] = 0$), (2) *static gauge sectors* ($[\hat{u}_{ij}^a, H] = 0$, gauge-dependent), (3) *quadratic Majorana reduction*, (4) *exact diagonalization*, and (5) *general quantum integrability* sharply separated. For instance, the Box-3 bond term $T_i^{xyz} T_j^{xyz} = -\theta_i^z\theta_i^x\theta_j^z\theta_j^x = 4\tau_i^y\tau_j^y$ is quartic in Majoranas yet acts as a trivially commuting classical Ising model—reminding us that failure of free-Majorana quadratic reduction does **not** prove general quantum nonintegrability (**[Boundary]**).

<details class="seminar-appendix-drawer" id="drawer-box15-models" markdown="1">
<summary>Worked Classification Table — Seven S = 1/2 and S = 3/2 Honeycomb Models by Box Anatomy</summary>

| Model | Box Anatomy | Bond Operators $\mathcal{O}_i^a$ | Conserved Fluxes / Quadratic? | Excitation Structure |
| --- | --- | --- | --- | --- |
| 1. $S=1/2$ Dipolar Kitaev | $V_1 \otimes V_0$ | $S^a = \frac{\mathrm{i}}{2}b^a c$ ($4-2=2$) | Static $\hat{u}_{ij}^a, W_p$; **Quadratic** | $1$ gapless Dirac cone $c$ ($A/B$ phases) |
| 2. $S=3/2$ Dipolar Kitaev (Jin *et al.*) | Box 1 $+$ Box 2 | $J^a = \frac{\mathrm{i}}{2}\eta^b\eta^c + \mathrm{i}\eta^a u_\theta^a$ | Static $\hat{u}_{ij}^a, W_p$; **Interacting $\theta^{xyz}$** | Flat $\theta^y$ ($D_z=0$); $D_z\to\infty$ recovers $S=1/2$ |
| 3. Pure $\Gamma_4$-Octupole | Box 1 $+$ Box 2 | $T_{\Gamma_4}^a = \mathrm{i}\eta^b\eta^c - \frac{\mathrm{i}}{2}\eta^a u_\theta^a$ | Static $\hat{u}_{ij}^a, W_p$; **Interacting $\theta^{xyz}$** | $2\times$ quartic/sextic $\theta^{xyz}$ coupling |
| 4. $S=3/2$ Quadrupolar (de Farias *et al.*) | Box 2 ($+$ Box 3) | $O_{\Gamma_5}^a = \mathrm{i}\eta^a\theta^y$ ($-\lambda O_{3z^2-r^2}$) | Static $\hat{u}_{ij}^a, W_p$; **Quadratic** | Dispersing $(\theta^y,\theta^x)$; spectator $\theta^z$ |
| 5. Pure $\Gamma_5$-Octupole | Box 2 | $T_{\Gamma_5}^a = \mathrm{i}\eta^a v_\theta^a$ | Static $\hat{u}_{ij}^a, W_p$; **Quadratic** | Dispersing $E_g$ $(\theta^x,\theta^z)$; $\theta^y$ flat band |
| 6. Tuned Dipole–Octupole (Natori *et al.*) | Pure Box 2 | $2J^a - T_{\Gamma_4}^a = \frac{5}{2}\mathrm{i}\eta^a u_\theta^a$ | Static $\hat{u}_{ij}^a, W_p$; **Quadratic** | Cancels Box 1 ($\det=10$ bypass); $E_g$ cones |
| 7. Yao–Lee Spin-Orbital | All $9$ of Box 2 | Equal-weight $\mathrm{i}\eta^a\theta^{x,y,z}$ | Static $\hat{u}_{ij}^a, W_p$; **Quadratic** | $3$ degenerate Dirac cones $(\theta^x,\theta^y,\theta^z)$ |

</details>

## 2. Quadrupolar quantum spin-orbital liquid {#quadrupolar-qsl}

### 2.1 Exact Majorana reduction, Lieb flux ground state, and dispersions

<details class="tufte-sidenote" id="sn-fnd103-gamma8" markdown="1">
<summary>Wiki note · Octahedral $\Gamma_8^+$ quartets &amp; multipoles</summary>

Spin–orbit-entangled $j_{\mathrm{eff}}=3/2$ quartets carry $\Gamma_5$ bond quadrupoles ($O_{yz}, O_{zx}, O_{xy}$) and $E_g$ crystal-field quadrupoles ($O_{3z^2-r^2}, O_{x^2-y^2}$) that drive pure Box-2 + Box-3 quadrupolar spin liquids. <span class="glossary-wiki-planned" data-glossary-term="gamma8-quartet" data-wiki-slug="octahedral-gamma8-quartets-and-multipoles">Concept Wiki note planned</span>

</details>

Selecting time-reversal-invariant Box-2 $\Gamma_5$ quadrupoles ($O_{yz}, O_{zx}, O_{xy}$) plus Box-3 $[001]$ tetragonal crystal-field anisotropy $\lambda$ defines de Farias *et al.*'s (2020) exact $j_{\mathrm{eff}}=3/2$ quadrupolar QSL (**[Projected $D=+1$ / E1]**):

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

where bond $\gamma \in \{x, y, z\}$ couples the complementary $\Gamma_5$ quadrupole pair $ab \in \{yz, zx, xy\}$. Because $\hat{u}_{jl}^\gamma = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$ commutes with $H_s$, Lieb's theorem (**[Theorem / E1]**) on the bipartite $(\theta^y, \theta^x)$ hopping graph—corroborated by finite-cluster exact diagonalization (**[Numerical / E2]**, de Farias *et al.* 2020)—selects the uniform zero-flux sector $W_p = +1$. Setting $u_{jl}^\gamma = +1$ and Fourier-transforming $\Upsilon_s(\mathbf{k}) = (\theta_A^x, \theta_B^x, \theta_A^y, \theta_B^y)^T$ along primitive honeycomb vectors $\mathbf{n}_1, \mathbf{n}_2$ gives the exact $4\times 4$ Bloch matrix

$$
\begin{aligned}
\mathcal{H}_s(\mathbf{k})
&= \begin{pmatrix}
  0 & 0 & \mathrm{i}\lambda & 0 \\
  0 & 0 & 0 & \mathrm{i}\lambda \\
  -\mathrm{i}\lambda & 0 & 0 & \mathrm{i}g(\mathbf{k}) \\
  0 & -\mathrm{i}\lambda & -\mathrm{i}g^*(\mathbf{k}) & 0
\end{pmatrix}, \\
E_\pm(\mathbf{k})
&= \frac{1}{2}\Bigl(\sqrt{|g(\mathbf{k})|^2 + 4\lambda^2} \pm |g(\mathbf{k})|\Bigr),
\end{aligned}
$$

with $g(\mathbf{k}) = K_x\mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_1} + K_y\mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_2} + K_z$. At $\lambda = 0$, $\theta^y$ forms a gapless graphene-like Dirac semimetal while $(\theta^x, \theta^z)$ sit at $E = 0$. For $\lambda \neq 0$, $-\lambda O_{3z^2-r^2}$ hybridizes $\theta^x$ and $\theta^y$ to gap both dispersive branches cleanly—at isotropy ($K_x = K_y = K_z = K$) and $|\lambda| \ll 3|K|$, expanding $E_-(\Gamma)$ yields the minimum gap $E_-(\Gamma) \approx \lambda^2/(3|K|)$ (**[Asymptotic approximation]**; in de Farias *et al.*'s $1/\sqrt{2}$ Majorana Fourier normalization, half the canonical BdG single-fermion gap $2E_-(\Gamma)$)—while the solitary spectator flavor $\theta_j^z$ remains strictly dispersionless at $E = 0$ ($[\theta_j^z, H_s] = 0$, leaving a $2^{N/2-1}$-fold parity-projected degeneracy on fixed flux sectors).

### 2.2 Parity projection, $[001]$ vs. $[111]$ strain, and the chiral $|C|=1$ phase

Projecting any fixed-gauge free-fermion state back to $\mathcal{H}_{\mathrm{phys}}$ via $\mathcal{P} = \prod_j \frac{1}{2}(\mathbf{1} + D_{6,j})$ enforces global fermion-parity matching between total bond parity $\prod_{\langle jl\rangle} u_{jl}^\gamma$ and the Pfaffian sign $\operatorname{sgn}\operatorname{Pf}(A_{\theta\text{-band}}[u])$ across torus cycles (**[Theorem / E1]**).

Contrasting two physical crystal-field distortions illustrates Box separation immediately:

- **$[001]$ tetragonal strain ($-\lambda O_{3z^2-r^2}$, Box 3):** Shares zero Majorana indices with $\hat{u}_{12}^z = -\mathrm{i}\eta_1^z\eta_2^z$, so $[O_{3z^2-r^2, 1}, \hat{u}_{12}^z] = 0$ preserves all fluxes cleanly.
- **$[111]$ trigonal strain ($D_c[(J^c)^2 - \frac{5}{4}\mathbf{1}_4]$, Box 2):** On $\mathcal{H}_{\mathrm{ext}}$, $(J_1^c)^2 - \frac{5}{4}\mathbf{1}_4 = +\frac{\mathrm{i}}{\sqrt{3}} D_{6,1}(\eta_1^x + \eta_1^y + \eta_1^z)\theta_1^y$. Because $\{D_{6,1}, \hat{u}_{12}^z\} = 0$ and $\{\eta_1^z, \hat{u}_{12}^z\} = 0$, the $z$-term commutes ($[D_{6,1}\eta_1^z\theta_1^y, \hat{u}_{12}^z] = 0$), whereas $(\eta_1^x + \eta_1^y)\theta_1^y$ fails to commute via $D_{6,1}$: $\bigl[(J_1^c)^2 - \frac{5}{4}\mathbf{1}_4, \hat{u}_{12}^z\bigr] = \frac{2\mathrm{i}}{\sqrt{3}} D_{6,1}(\eta_1^x + \eta_1^y)\theta_1^y \hat{u}_{12}^z \neq 0$, dynamically flipping plaquette fluxes and driving a transition out of the static-flux QSL above a critical $D_c$.

Finally, adding integrable time-reversal-breaking terms $\delta H_s = 2\kappa\sum O_i^{\beta\gamma} s_j^\gamma O_k^{\alpha\gamma} - \kappa'\sum_j T_j^{xyz} = \mathrm{i}\kappa\sum \hat{u}_{ij}^\alpha \hat{u}_{jk}^\beta \theta_i^y\theta_k^y + \mathrm{i}\kappa'\sum_j \theta_j^z\theta_j^x$ preserves every $\hat{u}_{jl}^\gamma$, gaps out $(\theta^z, \theta^x)$, and endows $\theta^y$ with a Haldane mass carrying bulk Chern number $|C| = 1$ and one chiral Majorana edge mode ($\kappa_{xy}/T = \pi/12$ in units of $k_B^2/\hbar$, **[Theorem / E1]**).

## 3. Coupling the QSL to a superconductor via spectator Majoranas {#qsl-sc-kondo}

### 3.1 Why generic $s$-wave BCS fails vs. fine-tuned Majorana decoupling

<details class="tufte-sidenote" id="sn-fnd103-octupolar-kondo" markdown="1">
<summary>Wiki note · Octupolar Kondo &amp; odd-frequency pairing</summary>

Coupling the Box-3 rank-$3$ octupole $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$ to itinerant electrons preserves all $\mathbb{Z}_2$ fluxes while inducing thresholdless $\mathcal{T}$-breaking odd-frequency spin-triplet pairing. <span class="glossary-wiki-planned" data-glossary-term="octupolar-kondo" data-wiki-slug="octupolar-kondo-and-odd-frequency-pairing">Concept Wiki note planned</span>

</details>

Can the untouched $\theta_j^z$ flat band couple to an itinerant superconducting layer on top of the honeycomb lattice without destroying static flux conservation? Pack the itinerant spin-$1/2$ electrons $\psi_j = (\psi_{j\uparrow}, \psi_{j\downarrow})^T$ into a four-component Balian–Werthamer Nambu spinor $\Psi_j = (\psi_j,\, -\mathrm{i}\sigma^y(\psi_j^\dagger)^T)^T$ and four Hermitian conduction Majoranas $\zeta_j^{1..4}$ ($\zeta_j^1 = \psi_{j\uparrow} + \psi_{j\uparrow}^\dagger$, $\zeta_j^3 = -\mathrm{i}(\psi_{j\uparrow} - \psi_{j\uparrow}^\dagger)$, and similarly for $\downarrow$).

> **Instructive counterexample (generic $s$-wave BCS $\neq$ free spectator Majoranas):** Placing the QSL in contact with an *ordinary* $s$-wave BCS superconductor does **not** produce a quadratic bilayer (**[Theorem / E1]**). Expanding standard hopping and on-site $s$-wave pairing in $\zeta_j^{1..4}$ gives
> $-t\sum_{\langle jl\rangle,\sigma}(\psi_{j\sigma}^\dagger\psi_{l\sigma} + \mathrm{h.c.}) = -\frac{\mathrm{i}t}{2}\sum_{\langle jl\rangle}(\zeta_j^1\zeta_l^3 - \zeta_j^3\zeta_l^1 + \zeta_j^2\zeta_l^4 - \zeta_j^4\zeta_l^2)$
> and $\Delta(\psi_{j\uparrow}^\dagger\psi_{j\downarrow}^\dagger + \mathrm{h.c.}) = -\frac{\mathrm{i}\Delta}{2}(\zeta_j^1\zeta_j^4 - \zeta_j^2\zeta_j^3)$. Every conduction Majorana disperses whenever $t \neq 0$ or $\Delta \neq 0$, leaving any octupolar Kondo vertex $J_K\zeta_j^1\zeta_j^2\theta_j^x\theta_j^z$ strictly quartic!

By contrast, de Farias *et al.*'s fine-tuned time-reversal-invariant noncentrosymmetric BdG Hamiltonian $H_c$ (built from equal-magnitude triplet/mixed hopping-pairing $t, w$ and next-nearest-neighbor Haldane arrows $t'$) gaps $(\zeta^3, \zeta^4)$ cleanly whenever $t, t' \neq 0$ while leaving $(\zeta^1, \zeta^2)$ strictly at $E = 0$, and projects the interlayer exchange onto the Box-3 octupolar Kondo channel $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$ / E1]**):

$$
\begin{aligned}
H_K
&= \frac{J_K}{2}\sum_j \Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j\,T_j^{xyz} \\
&= J_K\sum_j \zeta_j^1\zeta_j^2\theta_j^x\theta_j^z \\
&= +J_K\sum_j \hat{v}_j(\phi_j)\,
  \bigl(\mathrm{i}\tilde{\zeta}_j^\perp\theta_j^x\bigr),
\end{aligned}
$$

where $\tilde{\zeta}_j^\perp = -\sin\phi_j\,\zeta_j^1 + \cos\phi_j\,\zeta_j^2$ is the orthogonal conduction Majorana partner. Notice why dipolar Kondo $\mathbf{s}_{c,j}\cdot\mathbf{J}_j$ would fail here: $\mathbf{J}_j$ contains $\vec{\eta}_j$ (Boxes 1 and 2) and flips adjacent link operators $\hat{u}_{jl}^\gamma$, whereas Box-3 $T_j^{xyz}$ contains zero $\vec{\eta}_j$ and preserves every plaquette flux $W_p^S$ identically.

### 3.2 Thresholdless Kondo condensation and odd-frequency spin-triplet pairing

Because neither $\zeta_j^1$, $\zeta_j^2$, nor $\theta_j^z$ appears in $H_s + H_c$, every on-site pairing operator $\hat{v}_j(\phi_j) = -\mathrm{i}(\cos\phi_j\,\zeta_j^1 + \sin\phi_j\,\zeta_j^2)\theta_j^z = \pm 1$ is a conserved local $\mathbb{Z}_2$ invariant ($[\hat{v}_j, H_{\mathrm{tot}}] = [\hat{v}_j, \hat{u}_{jl}^\gamma] = 0$) carrying a local $\mathrm{SO}(2)$ angle $\phi_j$. Under antiunitary time reversal, $\mathcal{T}\hat{v}_j(\phi_j)\mathcal{T}^{-1} = \hat{v}_j(\phi_j + \pi/2)$: selecting any sector $\hat{v}_j = \pm 1$ therefore produces **thresholdless ($J_c = 0^+$ in the exact integrable lattice limit where $[H_K, \hat{u}_{jl}^\gamma] = 0$) $\mathcal{T}$-breaking Kondo condensation** with identically zero local magnetic dipole moment ($\langle\mathbf{J}_j\rangle = \langle\mathbf{s}_{c,j}\rangle = 0$): symmetry breaking resides purely in composite multipole–electron order (**[Theorem / E1]**; dispersive continuum-SC core wetting restores a finite threshold $J_c^{\mathrm{Fock}} > 0$).

Integrating out the four gapped $(\theta^x, \theta^y)$ QSL modes via the exact $2\times 2$ Schur complement of the $6\times 6$ bilayer Bloch matrix $\mathcal{H}_{\mathrm{tot}}(\mathbf{k})$ (with hybridization $V = +\mathrm{i}J_K(\mathbf{1}_2, \mathbf{0}_2)$ at $\hat{v}_j = +1$) yields the closed-form Matsubara conduction self-energy $\Sigma_c(\mathrm{i}\omega_n, \mathbf{k}) = V(\mathrm{i}\omega_n\mathbf{1}_4 - \mathcal{H}_s(\mathbf{k}))^{-1}V^\dagger$:

$$
\begin{aligned}
\Sigma_c(\mathrm{i}\omega_n, \mathbf{k})
&= \frac{J_K^2}{\Delta(\omega_n, \mathbf{k})}
  \begin{pmatrix}
    -\mathrm{i}\omega_n\bigl(|g|^2 + \omega_n^2 + \lambda^2\bigr)
      & \mathrm{i}\lambda^2 g(\mathbf{k}) \\
    -\mathrm{i}\lambda^2 g^*(\mathbf{k})
      & -\mathrm{i}\omega_n\bigl(|g|^2 + \omega_n^2 + \lambda^2\bigr)
  \end{pmatrix}, \\
\Delta(\omega_n, \mathbf{k})
&= \omega_n^4 + \bigl(|g(\mathbf{k})|^2 + 2\lambda^2\bigr)\omega_n^2 + \lambda^4,
\end{aligned}
$$

directly generating **odd-frequency** ($\propto \mathrm{i}\omega_n$) spin-triplet pairing alongside even-frequency inter-sublattice hybridization $\propto \lambda^2 g(\mathbf{k})$. Away from this fine-tuned solvable point, generic electronic hopping/pairing perturbations $\delta H_c$ lift the local $\mathrm{SO}(2)$ degeneracy between uniform and staggered $\phi_j$ sectors—selecting at first order either a gapped $|C| = 1$ chiral topological superconductor or a gapless Bogoliubov Fermi surface (**[Boundary / E3]**; for $6N\times 6N$ bilayer numerics and vortex-core diagnostics, see the companion Spin Liquid–Superconductor Hybrids track).

## References {#references}

- E. H. Lieb, *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158–2161 (1994), [doi:10.1103/PhysRevLett.73.2158](https://doi.org/10.1103/PhysRevLett.73.2158).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- G. Baskaran, S. Mandal, and R. Shankar, *Exact results for spin dynamics and fractionalization in the Kitaev model*, Phys. Rev. Lett. **98**, 247201 (2007), [arXiv:cond-mat/0611547](https://arxiv.org/abs/cond-mat/0611547).
- G. Baskaran, D. Sen, and R. Shankar, *Spin-$S$ Kitaev model: Classical ground states, order from disorder, and exact correlation functions*, Phys. Rev. B **78**, 115116 (2008), [arXiv:0806.1588](https://arxiv.org/abs/0806.1588).
- F. L. Pedrocchi, S. Chesi, and D. Loss, *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414 (2011), [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
- W. M. H. Natori, M. Daghofer, and R. G. Pereira, *Dynamics of a $j=3/2$ quantum spin liquid* (fcc double perovskites), Phys. Rev. B **96**, 125109 (2017), [arXiv:1704.06134](https://arxiv.org/abs/1704.06134).
- W. M. H. Natori, E. C. Andrade, and R. G. Pereira, *$\mathrm{SU}(4)$-symmetric spin-orbital liquids on the hyperhoneycomb lattice* (tricoordinated edge-sharing $d^1$ superexchange), Phys. Rev. B **98**, 195113 (2018), [arXiv:1802.00044](https://arxiv.org/abs/1802.00044).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- H.-K. Jin, W. M. H. Natori, F. Pollmann, and J. Knolle, *Unveiling the $S=3/2$ Kitaev honeycomb spin liquids*, Nat. Commun. **13**, 3813 (2022), [arXiv:2107.13364](https://arxiv.org/abs/2107.13364).
- W. M. H. Natori, H.-K. Jin, and J. Knolle, *Quantum liquids of the $S=3/2$ Kitaev honeycomb and related models*, Phys. Rev. B **108**, 075111 (2023), [arXiv:2304.13378](https://arxiv.org/abs/2304.13378).
