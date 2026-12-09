---
id: "clifford-algebras-and-majorana-embeddings"
sequence_total: 3
sequence_index: 2
sequence_title: "Representation Theory of Spins & Majoranas"
sequence_group: "spin-majorana-representations"
topic_code: "FND-102"
track_id: "algebraic-foundations"
title: "Clifford Algebras & Majorana Embeddings"
subtitle: "Constructive $\\mathrm{Cl}_{4,0}$ and $\\mathrm{Cl}_{6,0}$ embeddings, Schaden–Reuther uniqueness, Dynkin classification of $\\mathfrak{su}(2) \\hookrightarrow \\mathfrak{su}(4)$, and Cartan Fock ladders"
revised_at: "2026-12-08"
order: 20
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/Majorana-Spin-Representation-Course_v1.6.pdf"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$, condensed-matter Clifford signature $\\mathrm{Cl}_{M,0}(\\mathbb{R})$ with Hermitian Majoranas $\\gamma_i^\\mu = (\\gamma_i^\\mu)^\\dagger$, $\\{\\gamma_i^\\mu, \\gamma_j^\\nu\\} = 2\\delta_{ij}\\delta^{\\mu\\nu}\\mathbf{1}$. For $M = 4$, sitewide canonical $(\\gamma_i^0, \\gamma_i^x, \\gamma_i^y, \\gamma_i^z)$ translates to Kitaev's legacy $(c_i, b_i^x, b_i^y, b_i^z)$. Global chirality $D_{2m} = -\\mathrm{i}^m \\gamma_1\\cdots\\gamma_{2m}$ gives $D_4 = +\\gamma^x\\gamma^y\\gamma^z\\gamma^0 = +b^x b^y b^z c$ and $D_6 = +\\mathrm{i}\\eta^x\\eta^y\\eta^z\\theta^x\\theta^y\\theta^z$. Quadrupole tuple $\\boldsymbol{\\gamma} = (\\eta^x,\\eta^y,\\eta^z,\\theta^x,\\theta^z,\\theta^y)$ satisfies $\\mathrm{i}\\gamma_1\\cdots\\gamma_6 = -D_6$."
related_modules:
  - "majorana-spin-representation-theory"
  - "spin-three-halves-integrability-and-qsl"
  - "scmft-part1-so4-spin-representations"
  - "algebraic-projective-and-field-foundations"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Wu, Hu & Zhang (2003), Phys. Rev. Lett. 91, 186402"
    url: "https://arxiv.org/abs/cond-mat/0302165"
  - label: "Yao, Zhang & Kivelson (2009), Phys. Rev. Lett. 102, 217202"
    url: "https://arxiv.org/abs/0810.5347"
  - label: "de Farias et al. (2020), Phys. Rev. B 102, 075110"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Jin, Natori, Pollmann & Knolle (2022), Nat. Commun. 13, 3813"
    url: "https://arxiv.org/abs/2107.13364"
  - label: "Schaden & Reuther (2023), Phys. Rev. Research 5, 023067"
    url: "https://arxiv.org/abs/2212.07837"
  - label: "Ma (2023), Phys. Rev. Lett. 130, 156701"
    url: "https://arxiv.org/abs/2212.00053"
tags:
  - "quantum-spin-liquids"
  - "representation-theory"
  - "clifford-algebras"
  - "spin-3-2-kitaev"
keywords:
  - "Clifford algebra Cl(M,0)"
  - "Kramers time-reversal Cl(5,0)"
  - "Schaden-Reuther uniqueness theorem"
  - "Dynkin embeddings in su(4)"
  - "Cartan Fock ladder"
figures:
  - src: "../../assets/img/seminars/majorana-spin-cover-art.svg"
    alt: "Minimalist warm-parchment illustration of a single quantum spin on a lattice vertex fractionalizing into four-Majorana (M = 4) and six-Majorana (M = 6) geometric constellations."
    caption: "Fractionalizing a localized quantum spin into the two intruder-free Majorana embeddings: at left, the $M = 4$ ($S = 1/2$) tetrahedron pairs three bond-directional gauge Majoranas $\\gamma^x, \\gamma^y, \\gamma^z$ (red, green, blue outer vertices) with one central matter Majorana $\\gamma^0$ (navy); at right, the $M = 6$ ($S = 3/2$) dual-triad octahedron pairs the outer red–green–blue gauge triad $\\vec{\\eta} = (\\eta^x, \\eta^y, \\eta^z)$ with the inner matter triad $\\vec{\\theta} = (\\theta^x, \\theta^y, \\theta^z)$ (ochre, teal, crimson)."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/majorana-spin-clifford-tetrahedra.svg"
    alt: "Three-panel diagram showing (a) graded slices of the real Clifford algebra Cl(M,0), (b) odd M = 2m+1 versus even M = 2m Fock-space factorization, and (c) the M = 6 Cartan weight cube splitting into dual 4 and 4-bar chiral tetrahedra."
    caption: "Clifford grading, odd-versus-even Majorana factorization, and Cartan weight geometry: (a) graded slices of $\\mathrm{Cl}_{M,0}(\\mathbb{R})$ up to the chirality volume element $D_{2m} = -\\mathrm{i}^m \\gamma_1\\cdots\\gamma_{2m}$ (panel (a) prints the unsigned volume factor $+\\mathrm{i}^m\\gamma_1\\cdots\\gamma_{2m}$; the global minus sign sets physical parity $D_4 = +\\gamma^x\\gamma^y\\gamma^z\\gamma^0$ and $D_6 = +\\mathrm{i}\\eta^x\\eta^y\\eta^z\\theta^x\\theta^y\\theta^z$); (b) why odd $M = 2m+1$ fails single-site tensor factorization while even $M = 4, 6$ yield commuting local $\\mathbb{Z}_2$ parity projectors; (c) the eight-state $M = 6$ Cartan weight cube splitting into dual chiral tetrahedra $\\mathbf{4}$ ($D_6 = +1$, solid teal) and $\\overline{\\mathbf{4}}$ ($D_6 = -1$, dashed rust)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Constructive Clifford algebras and intruder-free Majorana embeddings for spin-1/2 (M = 4) and spin-3/2 (M = 6), Schaden-Reuther uniqueness, Dynkin classification, and Cartan Fock ladders."
glossary_terms:
  - "majorana-clifford"
  - "gutzwiller-projection"
  - "gaussian-wick"
  - "spin-three-halves-clifford-dynkin"
  - "su2-so3-representations"
  - "gamma8-quartet"
  - "low-energy-projection"
---

Embedding a $(2S+1)$-dimensional local spin space $\mathcal{H}_v \cong \mathbb{C}^{2S+1}$ into an enlarged Majorana Fock space $\mathcal{H}_{\mathrm{ext}, v} = \mathbb{C}^{2^{\lfloor M/2\rfloor}}$ turns bilinear spin operators into free-fermion bilinears—yet almost every choice of $M$ and $S$ injects unwanted intruder multiplets ($S' \neq S$) into the physical gauge sector.

Only two single-site spins avoid intruders with a quadratic spin representation inside the even Clifford subalgebra $\mathrm{Cl}_{M,0}^0(\mathbb{R})$: spin-$1/2$ on $M = 4$ Majoranas and spin-$3/2$ on $M = 6$ Majoranas.

## 1. Real Clifford algebras and local $\mathbb{Z}_2$ parity {#clifford-parity}

<details class="tufte-sidenote" id="sn-fnd102-clifford-majorana" markdown="1">
<summary>Wiki note · Majorana fermions &amp; Clifford algebras</summary>

Hermitian Majorana operators $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$ generate $\mathrm{Cl}_{M,0}(\mathbb{R})$ on each site, placing all physical spin observables inside the commuting even subalgebra $\mathrm{Cl}_{M,0}^0(\mathbb{R})$. <span class="glossary-wiki-planned" data-glossary-term="majorana-clifford" data-wiki-slug="majorana-fermions-and-clifford-algebras">Concept Wiki note planned</span>

</details>

Because inter-site Majorana fermions anticommute ($\{\gamma_{i,p}, \gamma_{j,q}\} = 0$ for $i \neq j$), single-site physical spin observables must live inside the **even subalgebra** $\mathrm{Cl}_{M,0}^0(\mathbb{R})$ of dimension $2^{M-1}$, built over the condensed-matter real Clifford algebra $\mathrm{Cl}_{M,0}(\mathbb{R})$ with $\{\gamma_p, \gamma_q\} = 2\delta_{pq}\mathbf{1}$ (distinct from the negative-signature $\mathrm{Cl}_{0,M}$ of differential topology).

Odd Majorana counts $M = 2m+1$ fail to factorize across lattice sites as a commuting local tensor product because their central volume product $\tau_i = \mathrm{i}^m \gamma_{i,1}\cdots\gamma_{i,2m+1}$ carries odd fermion parity and anticommutes between distinct sites (**[Theorem]**). Adding one spin-singlet Majorana to form an even number $M = 2m$ turns the chirality operator $D_{2m} = -\mathrm{i}^m \gamma_1\cdots\gamma_{2m}$—explicitly $D_4 = +\gamma^x\gamma^y\gamma^z\gamma^0$ (matching Kitaev's legacy $(b^x, b^y, b^z, c) \equiv (\gamma^x, \gamma^y, \gamma^z, \gamma^0)$ as $D_4 = +b^x b^y b^z c$) and $D_6 = +\mathrm{i}\eta^x\eta^y\eta^z\theta^x\theta^y\theta^z$—into a strictly commuting local $\mathbb{Z}_2$ gauge constraint satisfying $[D_i, D_j] = 0$ and $D_i^2 = +\mathbf{1}$.

## 2. Why $\mathrm{Cl}_{5,0}$ and $\mathrm{Cl}_{6,0}$ emerge for spin-$3/2$ {#cl5-cl6-spin32}

<details class="tufte-sidenote" id="sn-fnd102-gutzwiller" markdown="1">
<summary>Wiki note · Gutzwiller projection &amp; gauge redundancy</summary>

Enlarging each site to an even Majorana Fock space doubles its dimension into physical ($D_i = +1$) and unphysical mirror ($D_i = -1$) sectors; exact Gutzwiller projection $P_G = \prod_i P_{+,i}$ restores the physical spin Hilbert space. <span class="glossary-wiki-planned" data-glossary-term="gutzwiller-projection" data-wiki-slug="gutzwiller-projection-and-gauge-redundancy">Concept Wiki note planned</span>

</details>

For $S = 3/2$, the $15$ traceless Hermitian observables on $\mathbb{C}^4$ split under Kramers time reversal ($\mathcal{T}^2 = -\mathbf{1}_4$) into five $\mathcal{T}$-even electric quadrupoles $Q_{1..5}$ and ten $\mathcal{T}$-odd magnetic dipoles and octupoles (**[Theorem]**).

Taking the anticommutator $\{Q_a, Q_b\}$ of any two quadrupoles preserves $\mathcal{T}$-evenness and yields a symmetric traceless-plus-scalar $4\times 4$ Hermitian matrix. Because no nontrivial $\mathcal{T}$-even trace-free combination survives rotational covariance on the symmetric square of the rank-$2$ space $V_2$, the five normalized quadrupoles satisfy $\{Q_a, Q_b\} = 2\delta_{ab}\mathbf{1}_4$ identically—generating $\mathrm{Cl}_{5,0}(\mathbb{R})$ directly from spin-$3/2$ quantum mechanics, while their commutators $\Gamma^{ab} = \frac{1}{2\mathrm{i}}[Q_a, Q_b]$ close the ten-dimensional dipole-plus-octupole algebra $\mathfrak{so}(5) \simeq \mathfrak{sp}(2)$. Lifting $Q_a \mapsto \mathrm{i}\xi_a\xi_6$ with one $\mathfrak{so}(5)$ singlet $\xi_6 = \theta^y$ yields $\mathrm{Cl}_{6,0}(\mathbb{R}) \simeq M_4(\mathbb{H})$ ($\dim_{\mathbb{R}} 64$), whose even subalgebra $\mathrm{Cl}_{6,0}^0(\mathbb{R}) \simeq M_4(\mathbb{C})$ ($\dim_{\mathbb{R}} 32$) splits under $P_\pm = \frac{1}{2}(\mathbf{1}_8 \pm D_6)$ into two conjugate Weyl quartets $\mathbb{C}^8 = \mathbf{4} \oplus \overline{\mathbf{4}}$.

## 3. Schaden–Reuther uniqueness and Dynkin classification {#uniqueness-dynkin}

<details class="tufte-sidenote" id="sn-fnd102-spin32-dynkin" markdown="1">
<summary>Wiki note · Spin-$3/2$ $\mathrm{Cl}(5,0)$ &amp; Dynkin uniqueness</summary>

Matching chiral spinor dimension $2^j$ to an irreducible multiplet $2S_{\max}+1$ isolates $M=4$ ($S=1/2$) and the zero-centralizer principal Dynkin embedding $M=6$ ($S=3/2$) as the only intruder-free quadratic Majorana embeddings. <span class="glossary-wiki-planned" data-glossary-term="spin-three-halves-clifford-dynkin" data-wiki-slug="spin-three-halves-clifford-and-dynkin">Concept Wiki note planned</span>

</details>

Requiring every quadratic spin bilinear $S^a = \frac{\mathrm{i}}{4}\sum_{p,q=1}^M L_{pq}^a \gamma_p\gamma_q$ to furnish an intruder-free irreducible spin-$S$ multiplet inside the chiral Fock sector $\mathcal{H}_+$ severely restricts $(M, S)$ (**[Theorem]**, Schaden & Reuther 2023):

1. **Single spinful block:** The generator matrix $L^a \in \mathfrak{so}(M)$ must act on $\mathbb{R}^M$ as a single real integer-spin irrep $V_j$ plus at most one singlet $V_0$; stacking two spinful blocks such as $V_1 \oplus V_1$ triggers the quartic Casimir obstruction $\mathbf{S}_{\mathrm{diag}}^2 = \frac{3}{2}\mathbf{1}_8 + 2\mathbf{s}\cdot\boldsymbol{\tau}$ instead of a scalar Casimir.
2. **Dimension counting:** Matching chiral spinor dimension to the multiplet size ($2^j = 2S_{\max} + 1 = \frac{j(j+1)}{2} + 1 \iff 2^{j+1} = j^2 + j + 2$) admits **only two integer solutions**: $j = 1 \implies S = 1/2$ ($M = 4$, where semisimple $\mathfrak{so}(4) \simeq \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ permits the discrete family $\alpha \in \{+1, 0, -1\}$) and $j = 2 \implies S = 3/2$ ($M = 6$, where simple $\mathfrak{so}(6) \simeq \mathfrak{su}(4)$ selects the unique principal Dynkin partition $(4)$ with zero continuous centralizer $\mathfrak{z}_{\mathfrak{so}(6)}(\mathfrak{su}(2)) = 0$). By induction, $2^{j+1} > j^2 + j + 2$ strictly for every $j \ge 3$.

Ordering $\boldsymbol{\gamma} = (\eta^x,\eta^y,\eta^z,\theta^x,\theta^z,\theta^y)$ ($\mathrm{i}\gamma_1\cdots\gamma_6 = -D_6$) splits $\mathbb{R}^6 = V_2 \oplus V_0 \xrightarrow{O_h} \Gamma_5(\vec{\eta}) \oplus \Gamma_3(\theta^x,\theta^z) \oplus \Gamma_1(\theta^y)$. Continuous $\mathrm{SO}(3)$ rotations such as $45^\circ$ around $\hat{\mathbf{z}}$ mix $\eta^z \leftrightarrow \theta^z$ via the $m_z = \pm 2$ off-diagonal block $L_{35}^z = +2$; only restricting to octahedral spinors $U_h \in O^*$ locks $\vec{\eta} \in T_{2g}$ strictly separate from $\vec{\theta} \in E_g \oplus A_{1g}$.

## 4. Two-spin-$1/2$ factorization and Cartan Fock ladders {#cartan-ladders}

<details class="tufte-sidenote" id="sn-fnd102-gaussian-wick" markdown="1">
<summary>Wiki note · Gaussian states &amp; Wick static correlations</summary>

Unprojected free-fermion variational states are determined entirely by their antisymmetric matrix of static two-point correlations $\Omega$, so two operators agreeing on $D_6 = +1$ diverge under Wick factorization whenever $|\langle D_6\rangle| < 1$. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a>

</details>

Inside the $4$-dimensional chiral quartet $\mathbf{4} \simeq \mathbb{C}^2_s \otimes \mathbb{C}^2_\tau$, the de Farias–Natori factorization $s^a = -\frac{\mathrm{i}}{4}\epsilon_{abc}\eta^b\eta^c$, $\tau^a = -\frac{\mathrm{i}}{4}\epsilon_{abc}\theta^b\theta^c$ constructs directly from the five physical quadrupoles ($\rho^x = Q_4, \rho^z = Q_5, \rho^y = +\mathrm{i}Q_4 Q_5, \sigma^a = -\frac{\mathrm{i}}{2}\epsilon_{abc}Q_b Q_c$) and links to Majorana bilinears via $-4s^a\tau^b = +\mathrm{i}D_6\eta^a\theta^b$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**).

<details class="seminar-appendix-drawer" id="drawer-embeddings-m4-m6" markdown="1">
<summary>Worked Tables — Spin-1/2 (M = 4) Funnel vs. Spin-3/2 (M = 6) Dynkin Uniqueness</summary>

### Three discrete realizations of spin-$1/2$ on $M = 4$ ($\mathfrak{so}(4) \simeq \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$)

With sitewide canonical Majoranas $(\gamma^0, \gamma^x, \gamma^y, \gamma^z)$—matching Kitaev's legacy $(c, b^x, b^y, b^z)$—and $D_4 = +\gamma^x\gamma^y\gamma^z\gamma^0 = +b^x b^y b^z c$, set $\mathbf{S}(\alpha) = \mathbf{J}_L + \alpha\,\mathbf{J}_R$:

| Representation | $\alpha$ | Spin Generator | $\mathbb{C}^4 = P_+ \oplus P_-$ | $\mathbf{S}^2$ on $\mathbb{C}^4$ | Gauge Algebra in $\mathfrak{so}(4)$ |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{SO}(3)$ Majorana | $+1$ | $\mathbf{J}_L + \mathbf{J}_R$ | $V_{1/2} \oplus V_{1/2}$ | $\frac{3}{4}\mathbf{1}_4$ | $0$ ($\gamma^0 \equiv c \in V_0$ spectator) |
| Abrikosov $\mathrm{SO}(4)$ | $0$ | $\mathbf{J}_L$ | $V_{1/2} \oplus 2V_0$ | $\frac{3}{4}P_+$ | $\mathfrak{su}(2)_R$ ($\dim 3$, continuous) |
| Kitaev | $-1$ | $\mathbf{J}_L - \mathbf{J}_R = D_4 \mathbf{S}_{\mathrm{SO}(3)}$ | $V_{1/2} \oplus \text{anti-}\mathfrak{su}(2)\text{ doublet}$ | $\frac{3}{4}\mathbf{1}_4$ | $\mathbb{Z}_2$ ($D_4=+1$ only) |

### Complete Dynkin classification of $\mathfrak{su}(2) \hookrightarrow \mathfrak{su}(4) \simeq \mathfrak{so}(6)$

| Partition | $j_{\mathrm{emb}}$ | $\mathbf{4}\downarrow\mathfrak{su}(2)$ | $\mathbf{6} = \Lambda^2\mathbf{4}$ | $\mathbf{15} = \mathrm{adj}$ | Centralizer $\mathfrak{z}_{\mathfrak{su}(4)}$ |
| --- | --- | --- | --- | --- | --- |
| $(4)$ Principal | $10$ | $V_{3/2}$ | $V_2 \oplus V_0$ | $V_3 \oplus V_2 \oplus V_1$ | $0$ ($\dim 0$) |
| $(3,1)$ | $4$ | $V_1 \oplus V_0$ | $2V_1$ | $V_2 \oplus 3V_1 \oplus V_0$ | $\mathfrak{u}(1)$ ($\dim 1$) |
| $(2,2)$ | $2$ | $2V_{1/2}$ | $V_1 \oplus 3V_0$ | $4V_1 \oplus 3V_0$ | $\mathfrak{su}(2)$ ($\dim 3$) |
| $(2,1,1)$ | $1$ | $V_{1/2} \oplus 2V_0$ | $2V_{1/2} \oplus 2V_0$ | $V_1 \oplus 4V_{1/2} \oplus 4V_0$ | $\mathfrak{u}(2)$ ($\dim 4$) |

</details>

<details class="seminar-appendix-drawer" id="drawer-fock-ladders-spin32" markdown="1">
<summary>Complete 8-State Cartan-Aligned Fock Ladder for M = 6</summary>

Pairing $d_1 = (\eta^x + \mathrm{i}\eta^y)/2$, $d_2 = (\theta^x + \mathrm{i}\theta^y)/2$, and $d_3 = (\eta^z + \mathrm{i}\theta^z)/2$ diagonalizes $D_6 = (-1)^{n_1+n_2+n_3}$ and $S_{\mathrm{bilin}}^z = n_1 + 2n_3 - \frac{3}{2}$, with cubic Casimir $C_3 = +\frac{1}{8}D_6$ and unitary $\theta^y$ intertwiner $|m_S\rangle_- = (-\mathrm{i}\theta^y)|m_S\rangle_+$:

| State | Weight $(H_1,H_2,H_3)$ | $D_6$ | Sector | $m_S$ | Condon–Shortley Eigenstate and $S_+$ Action |
| --- | --- | --- | --- | --- | --- |
| $\|101\rangle$ | $(+\frac{1}{2},-\frac{1}{2},+\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $+\frac{3}{2}$ | $\|+\frac{3}{2}\rangle_+ = -\|101\rangle$, $S_+\|101\rangle = 0$ |
| $\|011\rangle$ | $(-\frac{1}{2},+\frac{1}{2},+\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $+\frac{1}{2}$ | $\|+\frac{1}{2}\rangle_+ = \mathrm{i}\|011\rangle$, $S_+\|011\rangle = \mathrm{i}\sqrt{3}\|101\rangle$ |
| $\|110\rangle$ | $(+\frac{1}{2},+\frac{1}{2},-\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $-\frac{1}{2}$ | $\|-\frac{1}{2}\rangle_+ = \mathrm{i}\|110\rangle$, $S_+\|110\rangle = 2\|011\rangle$ |
| $\|000\rangle$ | $(-\frac{1}{2},-\frac{1}{2},-\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $-\frac{3}{2}$ | $\|-\frac{3}{2}\rangle_+ = \|000\rangle$, $S_+\|000\rangle = \mathrm{i}\sqrt{3}\|110\rangle$ |
| $\|111\rangle$ | $(+\frac{1}{2},+\frac{1}{2},+\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $+\frac{3}{2}$ | $\|+\frac{3}{2}\rangle_- = \|111\rangle$, $S_+\|111\rangle = 0$ |
| $\|001\rangle$ | $(-\frac{1}{2},-\frac{1}{2},+\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $+\frac{1}{2}$ | $\|+\frac{1}{2}\rangle_- = -\mathrm{i}\|001\rangle$, $S_+\|001\rangle = \mathrm{i}\sqrt{3}\|111\rangle$ |
| $\|100\rangle$ | $(+\frac{1}{2},-\frac{1}{2},-\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $-\frac{1}{2}$ | $\|-\frac{1}{2}\rangle_- = \mathrm{i}\|100\rangle$, $S_+\|100\rangle = -2\|001\rangle$ |
| $\|010\rangle$ | $(-\frac{1}{2},+\frac{1}{2},-\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $-\frac{3}{2}$ | $\|-\frac{3}{2}\rangle_- = \|010\rangle$, $S_+\|010\rangle = \mathrm{i}\sqrt{3}\|100\rangle$ |

Notice the algebraic gauge-projection theorem (**[Theorem (Gaussian Wick)]**): operators that agree identically on $D_6 = +1$—such as $S_{\mathrm{bilin}}^a$ versus $S_{\mathrm{Jin}}^a = \frac{\mathrm{i}}{2}\eta^a(\theta^{xyz} + 2u_\theta^a)$, or $(S_{\mathrm{bilin}}^z)^2 - \frac{5}{4} = -\mathrm{i}D_6\theta^x\theta^y$ versus $-\mathrm{i}\theta^x\theta^y$—necessarily diverge in unprojected Gaussian Wick expectation values (computed from the static two-point correlation matrix $\Omega$) whenever $|\langle D_6\rangle| < 1$.

</details>

## References {#references}

- M. F. Atiyah, R. Bott, and A. Shapiro, *Clifford modules*, Topology **3** (Suppl. 1), 3–38 (1964), [doi:10.1016/0040-9383(64)90003-5](https://doi.org/10.1016/0040-9383(64)90003-5).
- E. B. Dynkin, *Semisimple subalgebras of semisimple Lie algebras*, Mat. Sb. **30**, 349–462 (1952).
- C. Wu, J.-p. Hu, and S.-c. Zhang, *Exact $\mathrm{SO}(5)$ symmetry in the spin-$3/2$ fermionic system*, Phys. Rev. Lett. **91**, 186402 (2003), [arXiv:cond-mat/0302165](https://arxiv.org/abs/cond-mat/0302165).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- H. Yao, S.-C. Zhang, and S. A. Kivelson, *Algebraic spin liquid in an exactly solvable spin model*, Phys. Rev. Lett. **102**, 217202 (2009), [arXiv:0810.5347](https://arxiv.org/abs/0810.5347).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- H.-K. Jin, W. M. H. Natori, F. Pollmann, and J. Knolle, *Unveiling the $S=3/2$ Kitaev honeycomb spin liquids*, Nat. Commun. **13**, 3813 (2022), [arXiv:2107.13364](https://arxiv.org/abs/2107.13364).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes*, Phys. Rev. Research **5**, 023067 (2023), [arXiv:2212.07837](https://arxiv.org/abs/2212.07837).
- H. Ma, *$\mathbb{Z}_2$ spin liquids in the higher spin-$S$ Kitaev honeycomb model*, Phys. Rev. Lett. **130**, 156701 (2023), [arXiv:2212.00053](https://arxiv.org/abs/2212.00053).
