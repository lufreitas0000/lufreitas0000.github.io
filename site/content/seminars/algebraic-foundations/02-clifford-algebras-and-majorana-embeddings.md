---
id: "clifford-algebras-and-majorana-embeddings"
sequence_total: 3
sequence_index: 2
sequence_title: "Representation Theory of Spins & Majoranas"
sequence_group: "spin-majorana-representations"
topic_code: "FND-102"
track_id: "algebraic-foundations"
title: "Clifford Algebras & Majorana Embeddings"
subtitle: "Constructive $\\mathrm{Cl}_{4,0}$ and $\\mathrm{Cl}_{6,0}$ embeddings, Kramers $\\mathrm{Cl}_{5,0}$ proof, Schaden–Reuther uniqueness, Dynkin classification of $\\mathfrak{su}(2) \\hookrightarrow \\mathfrak{su}(4)$, and Cartan Fock ladders"
revised_at: "2026-12-09"
order: 20
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/Majorana-Spin-Representation-Course_v1.6.pdf"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$, condensed-matter Clifford signature $\\mathrm{Cl}_{M,0}(\\mathbb{R})$ with Hermitian Majoranas $\\gamma_i^\\mu = (\\gamma_i^\\mu)^\\dagger$, $\\{\\gamma_i^\\mu, \\gamma_j^\\nu\\} = 2\\delta_{ij}\\delta^{\\mu\\nu}\\mathbf{1}$. For $M = 4$, sitewide canonical $(\\gamma_i^0, \\gamma_i^x, \\gamma_i^y, \\gamma_i^z)$ translates to Kitaev's legacy $(c_i, b_i^x, b_i^y, b_i^z)$. Global chirality $D_{2m} = -\\mathrm{i}^m \\gamma_1\\cdots\\gamma_{2m}$ gives $D_4 = +\\gamma^x\\gamma^y\\gamma^z\\gamma^0 = +b^x b^y b^z c$ and $D_6 = +\\mathrm{i}\\eta^x\\eta^y\\eta^z\\theta^x\\theta^y\\theta^z$. Quadrupole tuple $\\boldsymbol{\\gamma} = (\\eta^x,\\eta^y,\\eta^z,\\theta^x,\\theta^z,\\theta^y)$ satisfies $\\mathrm{i}\\gamma_1\\cdots\\gamma_6 = -D_6$. On honeycomb $A \\to B$ bonds, spin-$1/2$ uses $\\hat{u}_{\\langle ij\\rangle_a} = +\\mathrm{i}\\gamma_i^a\\gamma_j^a$ whereas spin-$3/2$ uses $\\hat{u}_{\\langle jl\\rangle_\\gamma} = -\\mathrm{i}\\eta_j^\\gamma\\eta_l^\\gamma$."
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
summary: "Constructive Clifford algebras and intruder-free Majorana embeddings for spin-1/2 (M = 4) and spin-3/2 (M = 6), Kramers Cl(5,0) derivation, Schaden-Reuther uniqueness, Dynkin classification, and Cartan Fock ladders."
glossary_terms:
  - "majorana-clifford"
  - "gutzwiller-projection"
  - "gaussian-wick"
  - "spin-three-halves-clifford-dynkin"
  - "su2-so3-representations"
  - "gamma8-quartet"
  - "low-energy-projection"
---

Instead of postulating four or six Majorana operators out of thin air and guessing spin formulas, we start purely from the physical multipolar algebras on $\mathbb{C}^2$ and $\mathbb{C}^4$ established in Part 1 (`FND-101`), watch real Clifford algebras $\mathrm{Cl}_{3,0}(\mathbb{R})$ and $\mathrm{Cl}_{5,0}(\mathbb{R})$ emerge directly from Kramers time reversal, and lift them constructively to locally factorizable even-Majorana representations on $\mathrm{Cl}_{4,0}(\mathbb{R})$ and $\mathrm{Cl}_{6,0}(\mathbb{R})$ (with complete proofs and symbolic oracles gathered in the Companion PDF v1.6 linked above).

The central geometric mental image is a **doubled chiral room**: embedding a $(2S+1)$-dimensional physical spin space $\mathcal{H}_v \cong \mathbb{C}^{2S+1}$ into an enlarged even-Majorana Fock space $\mathcal{H}_{\mathrm{ext}, v} = \mathbb{C}^{2^m}$ ($M = 2m$) splits the auxiliary space into two mirror rooms labeled by local fermion parity $D_{2m} = \pm 1$. Almost every choice of $(M, S)$ crowds those rooms with unwanted intruder spin multiplets ($S' \neq S$); **only two single-site spins avoid intruders with a quadratic Majorana representation inside the even subalgebra $\mathrm{Cl}_{M,0}^0(\mathbb{R})$**: spin-$1/2$ on $M = 4$ Majoranas and spin-$3/2$ on $M = 6$ Majoranas (**[Theorem / E1]**).

## 1. Real Clifford algebras, odd vs. even $M$, and the spin-$1/2$ funnel {#clifford-parity}

### 1.1 Why odd $M = 2m+1$ fails single-site factorization

<details class="tufte-sidenote" id="sn-fnd102-clifford-majorana" markdown="1">
<summary>Wiki note · Majorana fermions &amp; Clifford algebras</summary>

Hermitian Majorana operators $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$ generate $\mathrm{Cl}_{M,0}(\mathbb{R})$ on each site, placing all physical spin observables inside the commuting even subalgebra $\mathrm{Cl}_{M,0}^0(\mathbb{R})$. <span class="glossary-wiki-planned" data-glossary-term="majorana-clifford" data-wiki-slug="majorana-fermions-and-clifford-algebras">Concept Wiki note planned</span>

</details>

On a single spin-$1/2$ site $\mathbb{C}^2$, the three Pauli matrices already satisfy $\{\sigma^a, \sigma^b\} = 2\delta_{ab}\mathbf{1}_2$, generating the Euclidean real Clifford algebra $\mathrm{Cl}_{3,0}(\mathbb{R})$ (distinct from the negative-signature $\mathrm{Cl}_{0,M}$ of differential topology). Why can we not simply place $M = 3$ anticommuting Majorana operators $(b_i^x, b_i^y, b_i^z)$ on each lattice site $i$ and stop there?

Because inter-site Majorana fermions anticommute ($\{\gamma_{i,p}, \gamma_{j,q}\} = 0$ for $i \neq j$), every physical single-site observable must have **even Majorana degree** ($k \bmod 2 = 0$) so that operators on distinct sites commute—confining physical observables to the even subalgebra $\mathrm{Cl}_{M,0}^0(\mathbb{R})$ of real dimension $2^{M-1}$. For any odd count $M = 2m+1$ ($M = 3$ for $S = 1/2$, or $M = 5$ for $S = 3/2$), the central volume element $\tau_i = \mathrm{i}^m \gamma_{i,1}\cdots\gamma_{i,2m+1}$ ($\tau_i^2 = +\mathbf{1}$) has **odd** degree, so $\{\tau_i, \tau_j\} = 0$ across distinct sites (**[Theorem / E1]**). An unpaired Majorana per site forces cross-site pairing and prevents a local single-site Fock tensor product.

Appending one spin-singlet Majorana $\gamma_{i,0}$ produces an even count $M = 2m$ ($M = 4$ or $6$), a genuine local Fock space $\mathbb{C}^{2^m}$ per site, and a strictly commuting local $\mathbb{Z}_2$ chirality (gauge parity) operator built from the volume element $\omega_{2m} = \gamma_1\cdots\gamma_{2m}$ (**[Theorem / E1]**):

$$
\begin{aligned}
D_{2m} &:= -\mathrm{i}^m \gamma_1\cdots\gamma_{2m},
  \qquad D_{2m}^2 = +\mathbf{1}, \\
[D_{2m,i}, D_{2m,j}] &= 0,
  \qquad P_\pm = \frac{1}{2}\bigl(\mathbf{1} \pm D_{2m}\bigr).
\end{aligned}
$$

Explicitly, $D_4 = +\gamma^x\gamma^y\gamma^z\gamma^0 = +b^x b^y b^z c$ (matching Kitaev's legacy $(b^x, b^y, b^z, c) \equiv (\gamma^x, \gamma^y, \gamma^z, \gamma^0)$) and $D_6 = +\mathrm{i}\eta^x\eta^y\eta^z\theta^x\theta^y\theta^z$. When lifting these single-site embeddings onto honeycomb $A \to B$ bonds (`FND-103`, `KSL-SC-101`–`203`), note the opposite standard link-operator sign convention: spin-$1/2$ uses $\hat{u}_{\langle ij\rangle_a} = +\mathrm{i}\gamma_i^a\gamma_j^a$ (Kitaev 2006), whereas spin-$3/2$ uses $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$ (de Farias *et al.* 2020).

### 1.2 Algebraic exhaustion of spin-$1/2$ on $M = 4$

For $M = 4$, the six Majorana bilinears span $\mathrm{Cl}_{4,0}^{(2)}(\mathbb{R}) \simeq \mathfrak{so}(4) \simeq \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$. Defining the $\mathrm{SO}(3)$ and Kitaev bilinears and their chiral projections,

$$
\begin{aligned}
S_{\mathrm{SO}(3)}^a &= -\frac{\mathrm{i}}{4}\epsilon_{abc} b^b b^c,
  \qquad S_{\mathrm{Kit}}^a = \frac{\mathrm{i}}{2} b^a c, \\
J_{L,R}^a &= \frac{1}{2}\bigl(S_{\mathrm{SO}(3)}^a \pm S_{\mathrm{Kit}}^a\bigr),
\end{aligned}
$$

we obtain $[J_L^a, J_R^b] = 0$, $\mathbf{J}_L^2 = \frac{3}{4}P_+$, and $\mathbf{J}_R^2 = \frac{3}{4}P_-$. Fixing the physical sector $D_4 = +1$ to carry spin-$1/2$ ($\mathbf{J}_L$), every $\mathrm{SO}(3)$-covariant quadratic extension takes the one-parameter form $\mathbf{S}(\alpha) = \mathbf{J}_L + \alpha\,\mathbf{J}_R$ ($\alpha \in \mathbb{R}$) and obeys on all of $\mathbb{C}^4$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$ / E1]**):

$$
\begin{aligned}
[S^x(\alpha), S^y(\alpha)] - \mathrm{i} S^z(\alpha)
  &= \mathrm{i}(\alpha^2 - \alpha) J_R^z = 0
  \iff \alpha \in \{0, +1\}, \\
\mathbf{S}(\alpha)^2
  &= \frac{3}{4}(P_+ + \alpha^2 P_-) = \frac{3}{4}\mathbf{1}_4
  \iff \alpha \in \{+1, -1\}.
\end{aligned}
$$

Semisimplicity of $\mathfrak{so}(4)$ therefore leaves exactly **three** canonical realizations (**[Choice]**): $\alpha = +1$ ($\mathrm{SO}(3)$ Majorana, $c \in V_0$ spectator), $\alpha = 0$ (Abrikosov $\mathrm{SO}(4)$, with continuous $\mathfrak{su}(2)_R$ gauge redundancy), and $\alpha = -1$ (Kitaev, exploiting the $4 - 2 = 2$ Hodge identity $D_4 S_{\mathrm{SO}(3)}^a = \frac{\mathrm{i}}{2}b^a c$ to keep $\mathbf{S}^2 = \frac{3}{4}\mathbf{1}_4$ globally at the cost of anti-$\mathfrak{su}(2)$ commutators on $D_4 = -1$).

## 2. Why $\mathrm{Cl}_{5,0}$ and $\mathrm{Cl}_{6,0}$ emerge for spin-$3/2$ {#cl5-cl6-spin32}

### 2.1 Basis-independent Kramers proof of $\mathrm{Cl}_{5,0}(\mathbb{R})$

<details class="tufte-sidenote" id="sn-fnd102-gutzwiller" markdown="1">
<summary>Wiki note · Gutzwiller projection &amp; gauge redundancy</summary>

Enlarging each site to an even Majorana Fock space doubles its dimension into physical ($D_i = +1$) and unphysical mirror ($D_i = -1$) sectors; exact Gutzwiller projection $P_G = \prod_i P_{+,i}$ restores the physical spin Hilbert space. <span class="glossary-wiki-planned" data-glossary-term="gutzwiller-projection" data-wiki-slug="gutzwiller-projection-and-gauge-redundancy">Concept Wiki note planned</span>

</details>

Turn now to $S = 3/2$ on $\mathbb{C}^4$—where a real Clifford algebra emerges **before mentioning any Majorana fermion** (**[Theorem / E1]**). Under Kramers time reversal $\mathcal{T} = \exp(-\mathrm{i}\pi J^y)\mathcal{K}$ ($\mathcal{T}^2 = -\mathbf{1}_4$), the $15$ traceless Hermitian multipoles split into a $5$-dimensional $\mathcal{T}$-even quadrupole subspace $V_{\mathcal{T}=+1}$ and a $10$-dimensional $\mathcal{T}$-odd dipole-plus-octupole subspace $V_{\mathcal{T}=-1}$.

Take *any* traceless Hermitian $\mathcal{T}$-even operator $A \in V_{\mathcal{T}=+1}$. By Kramers' theorem, every eigenstate $|\psi\rangle$ of $A$ is orthogonal to $\mathcal{T}|\psi\rangle$ with the same eigenvalue $\lambda$, so every eigenvalue is at least doubly degenerate. On $\mathbb{C}^4$, $A$ has spectrum $(\lambda_1, \lambda_1, \lambda_2, \lambda_2)$; tracelessness $2(\lambda_1 + \lambda_2) = 0$ forces $\lambda_2 = -\lambda_1$, hence $A^2 = \lambda_1^2\mathbf{1}_4 = \frac{1}{4}\operatorname{Tr}(A^2)\mathbf{1}_4$ in *every* basis! Polarizing $A = \Gamma^a + \Gamma^b$ for any orthonormal basis $\{\Gamma^a\}_{a=1}^5$ of $V_{\mathcal{T}=+1}$ normalized by $\frac{1}{4}\operatorname{Tr}(\Gamma^a\Gamma^b) = \delta_{ab}$ yields the Euclidean Clifford algebra $\mathrm{Cl}_{5,0}(\mathbb{R})$ identically:

$$
\begin{aligned}
\{\Gamma^a, \Gamma^b\} &= 2\delta_{ab}\,\mathbf{1}_4
  \qquad (a, b = 1, \dots, 5), \\
\Gamma^{ab} &:= -\frac{\mathrm{i}}{2}[\Gamma^a, \Gamma^b]
  = -\mathrm{i}\Gamma^a\Gamma^b \in \mathfrak{so}(5) \simeq \mathfrak{sp}(2).
\end{aligned}
$$

Because antiunitary $\mathcal{T}$ flips $\mathrm{i} \mapsto -\mathrm{i}$ while fixing $\Gamma^a$, the ten commutators $\Gamma^{ab}$ are $\mathcal{T}$-odd and span all $3$ dipoles plus $7$ octupoles—closing Wu, Hu, and Zhang's $\mathfrak{so}(5) \simeq \mathfrak{sp}(2)$ algebra, while adjoining $\Gamma^a$ closes the Cartan decomposition $\mathfrak{so}(6) = \mathfrak{so}(5) \oplus \mathbf{5} \simeq \mathfrak{su}(4)$ (**[Theorem / E1]**).

### 2.2 Singlet lift to $\mathrm{Cl}_{6,0}(\mathbb{R})$ and the $\theta^y$ outer automorphism

Because $M = 5$ is odd, $\mathrm{Cl}_{5,0}(\mathbb{R}) \simeq M_2(\mathbb{H}) \oplus M_2(\mathbb{H})$ lacks a single-site Fock factorization. Pairing each quadrupole with one $\mathfrak{so}(5)$-singlet Majorana $\xi_6 = \theta^y$ inside the quadrupole-adapted tuple $\boldsymbol{\xi} = (\eta^x, \eta^y, \eta^z, -\theta^x, \theta^z; \theta^y)$ lifts $\mathrm{Cl}_{5,0}$ onto $\mathcal{H}_{\mathrm{ext}} = \mathbb{C}^8$ (**[Theorem / E1]**):

$$
\begin{aligned}
\Gamma^a &\longmapsto \mathrm{i}\xi_a\xi_6
  \quad \Longrightarrow \quad
  \{\mathrm{i}\xi_a\xi_6, \mathrm{i}\xi_b\xi_6\} = 2\delta_{ab}\,\mathbf{1}_8, \\
\Gamma^1\cdots\Gamma^5
  &= (\mathrm{i}\xi_1\xi_6)\cdots(\mathrm{i}\xi_5\xi_6)
  = +\mathrm{i}\xi_1\cdots\xi_6 = +D_6.
\end{aligned}
$$

Thus the $5$-quadrupole volume sign selects the physical chiral sector $D_6 = +1$ directly! Globally, $\mathrm{Cl}_{6,0}(\mathbb{R}) \simeq M_4(\mathbb{H})$ ($\dim_{\mathbb{R}} 64$) has simple even subalgebra $\mathrm{Cl}_{6,0}^0(\mathbb{R}) \simeq M_4(\mathbb{C})$ ($\dim_{\mathbb{R}} 32$), whose complexification splits via $P_\pm = \frac{1}{2}(\mathbf{1}_8 \pm D_6)$ into two conjugate Weyl quartets $\mathbb{C}^8 = \mathbf{4} \oplus \overline{\mathbf{4}}$. Meanwhile, $\xi_6 = \theta^y$ commutes with all of $\mathfrak{so}(5)$ (including physical $\mathrm{SU}(2)$ rotations) while anticommuting with $D_6$ and all five quadrupoles, acting as the unitary intertwiner $\mathbf{4} \leftrightarrow \overline{\mathbf{4}}$.

## 3. Schaden–Reuther uniqueness, Dynkin $(4)$, and the $\mathrm{SO}(3) \to O_h$ chain {#uniqueness-dynkin}

### 3.1 Why only $S = 1/2$ ($M=4$) and $S = 3/2$ ($M=6$) are intruder-free

<details class="tufte-sidenote" id="sn-fnd102-spin32-dynkin" markdown="1">
<summary>Wiki note · Spin-$3/2$ $\mathrm{Cl}(5,0)$ &amp; Dynkin uniqueness</summary>

Matching chiral spinor dimension $2^j$ to an irreducible multiplet $2S_{\max}+1$ isolates $M=4$ ($S=1/2$) and the zero-centralizer principal Dynkin embedding $M=6$ ($S=3/2$) as the only intruder-free quadratic Majorana embeddings. <span class="glossary-wiki-planned" data-glossary-term="spin-three-halves-clifford-dynkin" data-wiki-slug="spin-three-halves-clifford-and-dynkin">Concept Wiki note planned</span>

</details>

Requiring every quadratic spin bilinear $S^a = \frac{\mathrm{i}}{4}\sum_{p,q=1}^M L_{pq}^a \gamma_p\gamma_q$ to furnish a single intruder-free irreducible spin-$S$ multiplet inside the chiral Fock sector $\mathcal{H}_+$ imposes two rigid obstructions (**[Theorem / E1]**, Schaden & Reuther 2023):

1. **Single spinful block:** The real antisymmetric rotation generator $L^a \in \mathfrak{so}(M)$ must act on $\mathbb{R}^M$ as a single integer-spin irrep $V_j$ plus at most one singlet $V_0$. Stacking two spinful blocks such as $V_1 \oplus V_1$ triggers the quartic Casimir obstruction $\mathbf{S}_{\mathrm{diag}}^2 = \frac{3}{2}\mathbf{1}_8 + 2\mathbf{s}\cdot\boldsymbol{\tau}$, mixing $S = 1$ and $S = 0$ inside $\mathcal{H}_+$ instead of yielding a scalar Casimir.
2. **Exponential vs. quadratic dimension counting:** For nontrivial spinful blocks $j \ge 1$ ($S \ge 1/2$, excluding the trivial $j = 0$ singlet), matching chiral spinor dimension $2^j$ to the highest-weight multiplet size $2S_{\max} + 1 = \frac{j(j+1)}{2} + 1$ yields the Diophantine equation

$$
2^{j+1} = j^2 + j + 2
\quad (j \ge 1)
\quad \Longleftrightarrow \quad
j \in \{1, 2\},
$$

with $2^{j+1} > j^2 + j + 2$ strictly for every $j \ge 3$ by elementary induction. The only two intruder-free solutions are $j = 1 \implies S = 1/2$ ($M = 4$, semisimple $\mathfrak{so}(4)$ with the $\alpha$-knob) and $j = 2 \implies S = 3/2$ ($M = 6$, simple $\mathfrak{so}(6) \simeq \mathfrak{su}(4)$ with **no** $\alpha$-knob). Inside $\mathfrak{su}(4)$, Dynkin's classification admits four nontrivial $\mathfrak{su}(2)$ embeddings labeled by partitions of $4$; only the **principal partition $(4)$** acts irreducibly on $\mathbf{4} \downarrow V_{3/2}$, forcing $\mathbf{6} = \Lambda^2\mathbf{4} = V_2 \oplus V_0$ and a **strictly vanishing continuous gauge centralizer** $\mathfrak{z}_{\mathfrak{so}(6)}(\mathfrak{su}(2)) = 0$ (leaving only discrete $\mathbb{Z}_2$ parity $D_6 = +1$).

### 3.2 Chain of decompositions: $6 \xrightarrow{\mathrm{SO}(3)} 5 + 1 \xrightarrow{O_h} 3 + 2 + 1$

Identifying the five $V_2$ Majoranas with the five real $d$-orbitals $\psi_{1..5} = \{yz, zx, xy, -\frac{3z^2-r^2}{2\sqrt{3}}, \frac{x^2-y^2}{2}\}$ fixes $L_{pq}^a = -\mathrm{i}\langle\psi_p|\mathcal{L}_a|\psi_q\rangle$ and yields Jin *et al.*'s bilinear spin formula (**[Choice]**):

$$
\begin{aligned}
S_{\mathrm{bilin}}^a
  &= \frac{\mathrm{i}}{4}\epsilon_{abc}\eta^b\eta^c
     + \mathrm{i}\eta^a u_\theta^a, \\
u_\theta^z &= \theta^z,
  \qquad u_\theta^{x,y} = -\frac{1}{2}\theta^z \pm \frac{\sqrt{3}}{2}\theta^x.
\end{aligned}
$$

Restricting continuous $\mathrm{SO}(3)$ down to octahedral $O_h$ splits the six Majoranas into three invariant cubic blocks:

$$
\mathbb{R}^6
\;\xrightarrow{\;\mathrm{SO}(3)\;}\;
V_2 \oplus V_0
\;\xrightarrow{\;O_h\;}\;
\underbrace{\Gamma_5\,(T_{2g})}_{\vec{\eta}=(\eta^x,\eta^y,\eta^z)}
\;\oplus\;
\underbrace{\Gamma_3\,(E_g)}_{(\theta^x,\theta^z)}
\;\oplus\;
\underbrace{\Gamma_1\,(A_{1g})}_{\theta^y}.
$$

**Why $O_h$—not $\mathrm{SO}(3)$—separates gauge $\vec{\eta}$ from matter $\vec{\theta}$:** Under continuous $\mathrm{SO}(3)$, $V_2$ is irreducible. In particular, $\mathcal{L}_z$ couples $d_{xy}$ ($\eta^z$) to $d_{x^2-y^2}$ ($\theta^z$) via $L_{35}^z = +2$, so a $45^\circ$ rotation around $\hat{\mathbf{z}}$ mixes $\eta^z \mapsto +\theta^z$ and $\theta^z \mapsto -\eta^z$ directly! Only restricting to discrete octahedral spinors $U_h \in O^*$ (where $90^\circ$ rotations have $2\alpha = \pi$) locks $R_6(h) = D_{\Gamma_5}(h) \oplus D_{\Gamma_3}(h) \oplus D_{\Gamma_1}(h)$ with zero $\vec{\eta} \leftrightarrow \vec{\theta}$ mixing and $\det D_{\Gamma_5}\det D_{\Gamma_3} = +1 \implies [U_h, D_6] = 0$ (**[Theorem / E1]**).

## 4. Necessity vs. convention, $(\mathbf{s}, \boldsymbol{\tau})$ factorization, and Cartan ladders {#cartan-ladders}

<details class="tufte-sidenote" id="sn-fnd102-gaussian-wick" markdown="1">
<summary>Wiki note · Gaussian states &amp; Wick static correlations</summary>

Unprojected free-fermion variational states are determined entirely by their antisymmetric matrix of static two-point correlations $\Omega$, so two operators agreeing on $D_6 = +1$ diverge under Wick factorization whenever $|\langle D_6\rangle| < 1$. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a>

</details>

Three sharp conceptual distinctions prevent the most common pitfalls in $S = 3/2$ parton calculations:

1. **Basis changes never remove gauge redundancy (**[Theorem / E1]**):** Any $\mathrm{SO}(6)$ rotation $\tilde{\gamma}_p = O_{pq}\gamma_q$ leaves $D_6 \mapsto (\det O)D_6 = D_6$ invariant. Re-pairing Majoranas into different complex fermions merely relabels which Fock states satisfy $D_6 = +1$; the doubled dimension $8 = 4 + 4$ and mandatory $\mathbb{Z}_2$ projection remain untouched.
2. **Pseudospin–pseudo-orbital factorization is not Clebsch–Gordan addition (**[Exact on $\mathcal{H}_{\mathrm{ext}}$ / E1]**):** Defining $s^a = -\frac{\mathrm{i}}{4}\epsilon_{abc}\eta^b\eta^c$ and $\tau^a = -\frac{\mathrm{i}}{4}\epsilon_{abc}\theta^b\theta^c$ factors the chiral quartet as $\mathbf{4} \simeq \mathbb{C}_s^2 \otimes \mathbb{C}_\tau^2$ via the universal bridge

$$
-4\,s^a\tau^b = +\mathrm{i}\,D_6\,\eta^a\theta^b
\qquad (a, b \in \{x, y, z\}).
$$

> **Pedagogical distinction ($\mathbf{J} \neq \mathbf{s} + \boldsymbol{\tau}$):** Ordinary angular-momentum addition $\mathbf{s} + \boldsymbol{\tau}$ gives the reducible $(3, 1)$ embedding $V_{1/2} \otimes V_{1/2} = V_1 \oplus V_0$, *not* spin-$3/2$. Instead, $(\mathbf{s}, \boldsymbol{\tau})$ sit inside the $(2, 2)$ subalgebra $\mathfrak{su}(2)_s \oplus \mathfrak{su}(2)_\tau \subset \mathfrak{su}(4)$, and the physical spin-$3/2$ dipole is the nonlinear polynomial $J^a = -s^a(\mathbf{1} + 4\mathbf{u}^a\cdot\boldsymbol{\tau})$, whose cubic combination $\frac{7}{6}J^a - \frac{2}{3}(J^a)^3$ reproduces Chen–Pereira–Balents' hidden $\mathrm{SU}(2)$ generator $G^a = +s^a$ identically on $D_6 = +1$.

3. **Exact $D_6 = +1$ support vs. approximate mean-field projection (**[Theorem (Gaussian Wick) / E1]**):** Because $D_6$ has eigenvalues $\pm 1$, an exact expectation value $\langle D_6 \rangle = +1$ guarantees $P_-|\Psi\rangle = 0$. In contrast, an unprojected Gaussian state with $|\langle D_6 \rangle| < 1$ leaks into the $D_6 = -1$ mirror sector: two operators that agree identically on $D_6 = +1$—such as bilinear $S_{\mathrm{bilin}}^a$ versus quartic $D_6$-twisted $S_{\mathrm{Jin}}^a = \frac{\mathrm{i}}{2}\eta^a(\theta^{xyz} + 2u_\theta^a)$, or $(S_{\mathrm{bilin}}^z)^2 - \frac{5}{4} = -\mathrm{i}D_6\theta^x\theta^y$ versus $-\mathrm{i}\theta^x\theta^y$—necessarily diverge in unprojected Wick decouplings (see the worked Cartan ladder below).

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

Pairing $d_1 = (\eta^x + \mathrm{i}\eta^y)/2$, $d_2 = (\theta^x + \mathrm{i}\theta^y)/2$, and $d_3 = (\eta^z + \mathrm{i}\theta^z)/2$ diagonalizes $D_6 = (-1)^{n_1+n_2+n_3}$ and $S_{\mathrm{bilin}}^z = n_1 + 2n_3 - \frac{3}{2}$, with $\mathfrak{so}(6)$ cubic Casimir $C_3 \equiv -\frac{1}{720}\epsilon_{abcdef} L_{ab} L_{cd} L_{ef} = +\frac{1}{8}D_6$ and unitary $\theta^y$ intertwiner $|m_S\rangle_- = (-\mathrm{i}\theta^y)|m_S\rangle_+$:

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

</details>

## References {#references}

- M. F. Atiyah, R. Bott, and A. Shapiro, *Clifford modules*, Topology **3** (Suppl. 1), 3–38 (1964), [doi:10.1016/0040-9383(64)90003-5](https://doi.org/10.1016/0040-9383(64)90003-5).
- E. B. Dynkin, *Semisimple subalgebras of semisimple Lie algebras*, Mat. Sb. **30**, 349–462 (1952).
- C. Wu, J.-p. Hu, and S.-c. Zhang, *Exact $\mathrm{SO}(5)$ symmetry in the spin-$3/2$ fermionic system*, Phys. Rev. Lett. **91**, 186402 (2003), [arXiv:cond-mat/0302165](https://arxiv.org/abs/cond-mat/0302165).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- H. Yao, S.-C. Zhang, and S. A. Kivelson, *Algebraic spin liquid in an exactly solvable spin model*, Phys. Rev. Lett. **102**, 217202 (2009), [arXiv:0810.5347](https://arxiv.org/abs/0810.5347).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- H.-K. Jin, W. M. H. Natori, F. Pollmann, and J. Knolle, *Unveiling the $S=3/2$ Kitaev honeycomb spin liquids*, Nat. Commun. **13**, 3813 (2022), [arXiv:2107.13364](https://arxiv.org/abs/2107.13364).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes $S > 1/2$*, Phys. Rev. Research **5**, 023067 (2023), [arXiv:2212.07837](https://arxiv.org/abs/2212.07837).
- H. Ma, *$\mathbb{Z}_2$ spin liquids in the higher spin-$S$ Kitaev honeycomb model*, Phys. Rev. Lett. **130**, 156701 (2023), [arXiv:2212.00053](https://arxiv.org/abs/2212.00053).
