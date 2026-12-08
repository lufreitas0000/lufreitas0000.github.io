---
id: "scmft-part1-so4-spin-representations"
topic_code: "KMF-101"
track_id: "non-integrable-kitaev-layer"
title: "Majorana Mean-Field Theory (Part 1): Spin-1/2 Fractionalization, SO(4) Algebra, and Projective Symmetries"
subtitle: "From Lie-theoretic constraints, Clifford algebra $\\mathrm{Cl}(4)$, and Abrikosov spinons to constrained kinematics, universal $(L^a, R^a)$ ideals, general spin-$S$ representations, and the $\\mathrm{Spin}(4) \\to \\mathrm{SO}(4) \\to \\mathrm{PSO}(4)$ tower"
revised_at: "2026-12"
order: 10
module_mode: "sequence"
sequence_group: "majorana-scmft-foundations"
sequence_title: "Majorana sc-MFT Foundations"
sequence_index: 1
sequence_total: 4
legacy_redirect_from: "notes/feed/scmft-part1-so4-spin-representations.html"
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "fixed-point-dynamics-and-basins"
visible: true
evidence_status: "expository-synthesis"
prerequisites: ""
conventions: "Microscopic spin-$1/2$ operators $S_i^a = \\sigma_i^a / 2$ act on $\\mathcal{H}_{\\mathrm{spin}}$; on the local four-Majorana Fock space $\\mathcal{F}$, Hermitian Majoranas $\\gamma_i = (\\gamma_i^0, \\gamma_i^x, \\gamma_i^y, \\gamma_i^z)^T$ generate $\\mathrm{Cl}(4)$ with $\\{\\gamma_i^\\mu, \\gamma_j^\\nu\\} = 2\\delta_{ij}\\delta^{\\mu\\nu}\\mathbf{1}$, local parity $D_i = \\gamma_i^x\\gamma_i^y\\gamma_i^z\\gamma_i^0 = +1$, Cartesian indices $a, b, c \\in \\{x, y, z\\}$, inner product $\\langle A, B\\rangle = \\mathrm{Tr}(A^T B)$, and orthonormal $\\mathfrak{so}(4)$ ideals $(L^a, R^a)$ quantizing to $(\\hat{L}_i^a, \\hat{R}_i^a)$."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "parton-theory"
  - "lie-algebra"
  - "projective-groups"
  - "quantum-spin-liquids"
keywords:
  - "SO(4) fractionalization"
  - "Clifford algebra"
  - "Abrikosov fermions"
  - "Kitaev representation"
  - "AQFT constrained kinematics"
  - "Majorana partons"
  - "Hodge duality"
  - "Han Ma higher-spin Majoranas"
  - "projective orthogonal group"
  - "projective symmetry group"
figures:
  - src: "../../assets/img/gallery/feed/scmft-so4-spin-representations.svg"
    alt: "Four-dimensional local Majorana Fock space split into the D_j = +1 physical spin sector and D_j = -1 unphysical gauge mirror, alongside the local embedding pi_{+,j}, global embedding pi_+(H), sitewise chiral lift H_L, and Kitaev's single-pair lift Lhat_j^a - Rhat_j^a"
    caption: "Unified $\\mathrm{SO}(4)$ parton geometry in pure $\\gamma^\\mu$ notation: (a) on one site, Hodge duality splits the four-state Fock space into the $D_j = +1$ physical spin sector ($\\hat{L}_j^a$) and $D_j = -1$ unphysical mirror ($\\hat{R}_j^a$); (b) across an $N$-site lattice, global canonical projection $\\pi_+(\\widehat{H}) = P_G \\widehat{H}_L P_G$, the sitewise chiral lift $\\widehat{H}_L$, and Kitaev's single-pair lift agree on $\\mathcal{F}_+$ while differing inside the unphysical ideal $\\mathcal{I}_{\\mathrm{unphys}}$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/feed/scmft-projective-group-tower.svg"
    alt: "Two-step M=4 covering tower Spin(4) -> SO(4) -> PSO(4) contrasting exact homomorphisms and Kitaev's anti-homomorphism lift, paired with the odd-M vs even-M parity dichotomy for SO(3)-descending and irreducible maps, Pin(4) reflections, and Wen's projective symmetry groups"
    caption: "Projective-group covering tower for $M = 4$ Majoranas alongside the odd-$M$ vs. even-$M$ parity dichotomy governing $\\mathrm{SO}(3)$-descending and irreducible representations, $\\mathrm{Pin}(4)$ reflections, and lattice Projective Symmetry Groups (PSGs)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Why representation theory tightly constrains fermionic spin fractionalization: clarifying physical and even-parity subspaces inside $\\mathrm{Cl}(4)$, organizing Kitaev's single-pair spin lift $\\hat{L}^a - \\hat{R}^a$, contrasting general spin-$S$ Lie theory with $M = 8S$ embeddings, and lifting symmetries to Wen's projective symmetry groups."
glossary_terms:
  - "majorana-clifford"
  - "projective-symmetry-group"
  - "gutzwiller-projection"
---

Why can two physicists studying the exact same spin-$1/2$ Hamiltonian with Majorana mean-field theory arrive at completely different phase diagrams, even though both begin from algebraically exact spin representations? The answer lies in the rigid intersection of representation theory and constrained quantum kinematics.

Before introducing a single creation operator, mathematics itself sharply narrows the menu of possible parton constructions. A microscopic spin-$1/2$ lives in a two-dimensional irreducible $\mathrm{SU}(2)$ module $\mathcal{H}_{\mathrm{spin}} \cong \mathbb{C}^2$ that is too small to split a spin flip into independent emergent quasiparticles. Embedding spin operators as quadratic bilinears in $M$ real Hermitian Majorana fermions maps the spin algebra $\mathfrak{su}(2)$ into the orthogonal Lie algebra $\mathfrak{so}(M)$ and pulls it back onto the $2^{\lfloor M/2\rfloor}$-dimensional Clifford spinor Fock space $\mathcal{S}_M$. Because $\mathfrak{su}(2)$ is semisimple and Clifford spinor weights obey rigid Cartan additivity, only a tiny set of dimensions and embeddings avoid unphysical higher-spin sectors ($j \ge 1$). For spin-$1/2$, choosing $M = 4$ Majoranas per site doubles the local room to $\mathcal{F} \cong \mathbb{C}^4 = \mathcal{F}_+ \oplus \mathcal{F}_-$: one half ($\mathcal{F}_+$, $D = +1$) is the true physical spin-$1/2$ doublet, while the other half ($\mathcal{F}_-$, $D = -1$) is an unphysical mirror doublet governed by an independent $\mathrm{SU}(2)$ gauge algebra.

This self-contained four-part series builds zero-temperature self-consistent Majorana mean-field theory (sc-MFT) from the ground up in a clean, minimal-symbol spin-$1/2$ pure-$\gamma^\mu$ formalism—separating exact operator algebra, variational Gaussian geometry, and algorithmic methodology strictly, with no empirical phase-diagram exposition.

## 1. Abrikosov spinons, the matrix $\mathsf{F}$, and $\mathrm{SU}(2)$ gauge redundancy {#abrikosov}

Omitting site indices while all relations are strictly local, introduce two canonical complex fermions (*Abrikosov spinons*) $f = (f_\uparrow, f_\downarrow)^T$ obeying $\{f_\sigma, f_{\sigma'}^\dagger\} = \delta_{\sigma\sigma'}\mathbf{1}$ and $\{f_\sigma, f_{\sigma'}\} = 0$. The four-dimensional local Fock space $\mathcal{F} \cong \mathbb{C}^4$ splits by total fermion occupation $n_\uparrow + n_\downarrow$ into the singly occupied physical spin doublet $\mathcal{F}_+ = \mathrm{span}\{f_\uparrow^\dagger|0\rangle, f_\downarrow^\dagger|0\rangle\}$ and the unphysical even-occupation doublet $\mathcal{F}_- = \mathrm{span}\{|0\rangle, f_\uparrow^\dagger f_\downarrow^\dagger|0\rangle\}$.

Collecting particles and holes into the $2\times 2$ matrix operator (Affleck–Zou–Hsu–Anderson 1988; Hermele 2007; You–Kimchi–Vishwanath 2012)

$$
\mathsf{F} \equiv \begin{pmatrix} f_\uparrow & -f_\downarrow^\dagger \\ f_\downarrow & f_\uparrow^\dagger \end{pmatrix},
$$

makes the two independent $\mathrm{SU}(2)$ symmetries transparent: left multiplication $\mathsf{F} \mapsto u^\dagger \mathsf{F}$ rotates physical spin, while right multiplication $\mathsf{F} \mapsto \mathsf{F} g$ performs local $\mathrm{SU}(2)$ particle–hole gauge transformations leaving every physical spin observable invariant. Tracing against Pauli matrices $\sigma^a$ ($a, b, c \in \{x, y, z\}$) defines the left (physical spin) and right (gauge) $\mathfrak{su}(2)$ generators on $\mathcal{F}$:

$$
\hat{L}^a \equiv \frac{1}{4}\operatorname{tr}\bigl(\mathsf{F}^\dagger \sigma^a \mathsf{F}\bigr) = \frac{1}{2}f^\dagger \sigma^a f,
\qquad
\hat{R}^a \equiv \frac{1}{4}\operatorname{tr}\bigl(\mathsf{F} \sigma^a \mathsf{F}^\dagger\bigr).
$$

Explicitly, $\hat{R}^x + \mathrm{i}\hat{R}^y = f_\downarrow f_\uparrow$, $\hat{R}^x - \mathrm{i}\hat{R}^y = f_\uparrow^\dagger f_\downarrow^\dagger$, and $\hat{R}^z = \frac{1}{2}(\mathbf{1} - n_\uparrow - n_\downarrow)$. They obey $[\hat{L}^a, \hat{L}^b] = \mathrm{i}\epsilon_{abc}\hat{L}^c$, $[\hat{R}^a, \hat{R}^b] = \mathrm{i}\epsilon_{abc}\hat{R}^c$, and $[\hat{L}^a, \hat{R}^b] = 0$. Physical states in $\mathcal{F}_+$ are singled out equivalently by single occupancy, vanishing gauge generators, or the spin-$1/2$ Casimir:

$$
\begin{aligned}
|\Psi\rangle \in \mathcal{F}_+
&\iff (n_\uparrow + n_\downarrow)|\Psi\rangle = |\Psi\rangle \\
&\iff \hat{R}^a|\Psi\rangle = 0\;(\forall a)
\iff \hat{\mathbf{R}}^2|\Psi\rangle = 0
\iff \hat{\mathbf{L}}^2|\Psi\rangle = \frac{3}{4}|\Psi\rangle.
\end{aligned}
$$

## 2. Clifford algebra $\mathrm{C}\ell(4)$, physical vs. even-parity, and universal $(\mathsf{L}^a, \mathsf{R}^a)$ ideals {#universal-lr}

To make real $\mathrm{SO}(4)$ covariance manifest, split $(f_\uparrow, f_\downarrow)$ into four upward-indexed Hermitian Majorana operators $\gamma = (\gamma^0, \gamma^x, \gamma^y, \gamma^z)^T$ ($\mu, \nu \in \{0, x, y, z\}$; in Kitaev's original notation $\gamma^0 \equiv c$ and $\gamma^a \equiv b^a$) via

$$
\begin{aligned}
\gamma^0 &= -(f_\uparrow + f_\uparrow^\dagger), & \gamma^z &= -\mathrm{i}(f_\uparrow - f_\uparrow^\dagger), \\
\gamma^y &= -(f_\downarrow + f_\downarrow^\dagger), & \gamma^x &= -\mathrm{i}(f_\downarrow - f_\downarrow^\dagger),
\end{aligned}
\qquad
\{\gamma^\mu, \gamma^\nu\} = 2\delta^{\mu\nu}\mathbf{1}.
$$

All complex linear combinations of products of these four generators form the $2^4 = 16$-dimensional associative **Clifford algebra** $\mathrm{C}\ell(4) \cong \mathrm{End}(\mathcal{F}) \cong \mathbb{C}^{4\times 4}$. Counting Majorana factors splits $\mathrm{C}\ell(4) = \mathrm{C}\ell^{\mathrm{even}}(4) \oplus \mathrm{C}\ell^{\mathrm{odd}}(4)$ into two $8$-dimensional halves: the **even-parity subalgebra** $\mathrm{C}\ell^{\mathrm{even}}(4)$ (products of $0, 2, 4$ Majoranas, closed under multiplication) and the odd part $\mathrm{C}\ell^{\mathrm{odd}}(4)$ (products of $1$ or $3$ Majoranas).

In these variables, $\mathsf{F} = -\frac{1}{2}\bigl(\gamma^0\,\mathbf{1}_2 - \mathrm{i}\sum_a \gamma^a \sigma^a\bigr)$ is a real quaternion, and Kitaev's local parity operator $D$ coincides with minus the total fermion parity, defining complementary projectors onto $\mathcal{F} = \mathcal{F}_+ \oplus \mathcal{F}_-$:

$$
D \equiv \gamma^x \gamma^y \gamma^z \gamma^0 = -(-1)^{n_\uparrow + n_\downarrow},
\qquad
D^2 = \mathbf{1},
\qquad
P_\pm \equiv \frac{\mathbf{1} \pm D}{2},
\qquad
\mathcal{F}_\pm = \operatorname{Ran}(P_\pm).
$$

**What "physical" and "even-parity" mean on a single spin site:** Remember that $\mathcal{F} \cong \mathbb{C}^4$ is the enlarged local room for a *single* spin-$1/2$. Saying a state is *physical* means it lies in the two-dimensional $D = +1$ subspace $\mathcal{F}_+ = \operatorname{Ran}(P_+)$ (singly occupied, $n_\uparrow + n_\downarrow = 1$, where $\hat{\mathbf{L}}^2 = \frac{3}{4}$ and $\hat{\mathbf{R}} = \mathbf{0}$). Separately, saying an *operator* $\widehat{X} \in \mathrm{C}\ell^{\mathrm{even}}(4)$ is **even-parity** means it is built from an even number of Majoranas and therefore *commutes* with $D$ ($[D, \widehat{X}] = 0$). Even-parity plays two indispensable roles: (i) on one site, only even-parity operators keep $\mathcal{F}_+$ closed without leaking into the $D = -1$ mirror; (ii) across a lattice, quadratic even-parity operators on distinct sites commute automatically without Jordan–Wigner strings.

Every real skew-symmetric $4\times 4$ matrix $\mathsf{A} \in \mathfrak{so}(4)$ ($\mathsf{A}^T = -\mathsf{A}$) quantizes to a Hermitian even-parity bilinear $\hat{\mathcal{O}}(\mathsf{A}) \equiv \frac{\mathrm{i}}{4}\gamma^T \mathsf{A}\,\gamma \in \operatorname{Herm}(\mathrm{C}\ell^{\mathrm{even}}(4))$, preserving Lie brackets ($[\hat{\mathcal{O}}(\mathsf{A}), \hat{\mathcal{O}}(\mathsf{B})] = \mathrm{i}\hat{\mathcal{O}}([\mathsf{A}, \mathsf{B}])$) and obeying an exact **Hodge–parity duality** under $(\star\mathsf{A})_{\mu\nu} \equiv \frac{1}{2}\epsilon_{\mu\nu\rho\sigma}\mathsf{A}_{\rho\sigma}$ ($\epsilon_{0xyz}=+1$):

$$
D\,\hat{\mathcal{O}}(\mathsf{A}) = +\hat{\mathcal{O}}(\star\mathsf{A}) \qquad \bigl(\mathsf{A} \in \mathfrak{so}(4)\bigr).
$$

**Why Lie-algebra ideals explain commuting spin and gauge halves:** A subspace $\mathfrak{i} \subset \mathfrak{g}$ is an *ideal* if $[\mathfrak{g}, \mathfrak{i}] \subseteq \mathfrak{i}$. Whenever $\mathfrak{g} = \mathfrak{i}_+ \oplus \mathfrak{i}_-$ splits into complementary ideals, $[\mathfrak{i}_+, \mathfrak{i}_-] \subseteq \mathfrak{i}_+ \cap \mathfrak{i}_- = \{0\}$, forcing them to commute automatically. Because $\star^2 = +\mathrm{id}$ and $\star[\mathsf{A}, \mathsf{B}] = [\mathsf{A}, \star\mathsf{B}]$, $\mathfrak{so}(4)$ splits orthogonally under the matrix inner product $\langle\mathsf{A}, \mathsf{B}\rangle \equiv \operatorname{Tr}(\mathsf{A}^T\mathsf{B}) = -\operatorname{Tr}(\mathsf{A}\mathsf{B})$ into two $3$-dimensional ideals—the **self-dual** ideal $\mathfrak{su}(2)_L$ ($\star\mathsf{L}^a = +\mathsf{L}^a$) and the **anti-self-dual** ideal $\mathfrak{su}(2)_R$ ($\star\mathsf{R}^a = -\mathsf{R}^a$):

$$
\begin{aligned}
(\mathsf{L}^a)_{0,a} &= -\frac{1}{2}, & (\mathsf{L}^a)_{a,0} &= +\frac{1}{2}, & (\mathsf{L}^a)_{b,c} &= -\frac{1}{2}\epsilon_{abc}, \\
(\mathsf{R}^a)_{0,a} &= +\frac{1}{2}, & (\mathsf{R}^a)_{a,0} &= -\frac{1}{2}, & (\mathsf{R}^a)_{b,c} &= -\frac{1}{2}\epsilon_{abc}.
\end{aligned}
$$

These six matrices form an orthonormal basis of $\mathfrak{so}(4)$ satisfying $[\mathsf{L}^a,\mathsf{L}^b] = \epsilon_{abc}\mathsf{L}^c$, $[\mathsf{R}^a,\mathsf{R}^b] = \epsilon_{abc}\mathsf{R}^c$, $[\mathsf{L}^a,\mathsf{R}^b] = 0$, and $(2\mathsf{L}^a)^2 = (2\mathsf{R}^a)^2 = -\mathbf{1}_4$. Quantizing them and multiplying through by $2$ yields

$$
\begin{aligned}
2\hat{L}^a &= 2\hat{\mathcal{O}}(\mathsf{L}^a) = \frac{\mathrm{i}}{2}\gamma^T \mathsf{L}^a \gamma = \frac{\mathrm{i}}{2}\Bigl(\gamma^a\gamma^0 - \frac{1}{2}\epsilon_{abc}\gamma^b\gamma^c\Bigr) = P_+\bigl(\mathrm{i}\gamma^a\gamma^0\bigr), \\
2\hat{R}^a &= 2\hat{\mathcal{O}}(\mathsf{R}^a) = \frac{\mathrm{i}}{2}\gamma^T \mathsf{R}^a \gamma = -\frac{\mathrm{i}}{2}\Bigl(\gamma^a\gamma^0 + \frac{1}{2}\epsilon_{abc}\gamma^b\gamma^c\Bigr) = -P_-\bigl(\mathrm{i}\gamma^a\gamma^0\bigr),
\end{aligned}
$$

with exact Casimir identities $(\hat{L}^a)^2 = \frac{1}{4}P_+$, $(\hat{R}^a)^2 = \frac{1}{4}P_-$, $\hat{\mathbf{L}}^2 = \frac{3}{4}P_+$, and $\hat{\mathbf{R}}^2 = \frac{3}{4}P_-$.

## 3. AQFT constrained kinematics and Kitaev's single-pair lift {#aqft-kinematics}

A single microscopic spin observable $S_j^a$ admits infinitely many inequivalent Majorana lifts on the enlarged space $\mathcal{F}_j$—including $\hat{L}_j^a$, Kitaev's $\hat{L}_j^a - \hat{R}_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$, and the three-Majorana $\mathrm{SO}(3)$ lift $\hat{L}_j^a + \hat{R}_j^a$—that act identically inside the physical $D_j = +1$ subspace yet differ starkly on the $D_j = -1$ mirror. A reader familiar with Kitaev (2006) may wonder why we introduce formal algebraic quantum field theory (AQFT) machinery instead of simply writing $\sigma_j^a \mapsto \mathrm{i}\gamma_j^a\gamma_j^0$ and projecting onto $D_j = +1$ at the end. At the *exact* pure Kitaev point, that informal rule works because every link operator commutes with the Hamiltonian. In **general self-consistent mean-field theory** for arbitrary spin interactions, however, an *unprojected* Gaussian state populates the entire extended Fock space $\mathcal{F}_\Lambda$ and feels those unphysical differences directly. Formal constrained kinematics separates choice-free physical content cleanly from unphysical lift choices.

On a single site $j$, identify the microscopic spin space $\mathcal{H}_{\mathrm{spin},j} \cong \mathbb{C}^2$ with the $D_j = +1$ physical subspace $\mathcal{F}_{+,j} \subset \mathcal{F}_j$ via the canonical $\mathrm{SU}(2)$-equivariant **isometric inclusion** (denoted by the Greek letter iota, $\iota$, distinct from a Latin site index):

$$
\iota_j : \mathcal{H}_{\mathrm{spin},j} \hookrightarrow \mathcal{F}_j,
\quad
\iota_j|\,\uparrow\rangle = f_{j\uparrow}^\dagger|0\rangle,
\quad
\iota_j|\,\downarrow\rangle = f_{j\downarrow}^\dagger|0\rangle,
\quad
\iota_j^\dagger\iota_j = \mathbf{1}_{\mathcal{H}_{\mathrm{spin},j}},
\quad
\iota_j\iota_j^\dagger = P_{+,j}.
$$

Its **local** canonical embedding $\pi_{+,j}(S_j^a) \equiv \iota_j S_j^a \iota_j^\dagger = \hat{L}_j^a$ acts as $S_j^a$ on $\mathcal{F}_{+,j}$ and annihilates $\mathcal{F}_{-,j}$. Across an $N$-site lattice $\Lambda = (\mathcal{V}, \mathcal{E})$, the tensor product $\iota \equiv \bigotimes_{j=1}^N \iota_j : \mathcal{H}_{\mathrm{spin}} \hookrightarrow \mathcal{F}_\Lambda$ satisfies $\iota^\dagger\iota = \mathbf{1}$ and $\iota\iota^\dagger = P_G \equiv \prod_{j\in\mathcal{V}} P_{+,j}$ (the global Gutzwiller projector). Let $X \in \mathcal{A}_{\mathrm{spin}}$ denote any microscopic spin observable and $\widehat{X} \in \mathrm{C}\ell^{\mathrm{even}}(4N)$ any even-parity Majorana operator. Physically, $\widehat{X}$ keeps the $D_j = +1$ physical room closed on every site iff it lies in the **local-parity commutant** $\mathcal{B}_{\mathrm{inv}} \equiv \{\widehat{X} \in \mathrm{C}\ell^{\mathrm{even}}(4N) : [D_j, \widehat{X}] = 0\;\forall j\}$. The global isometry $\iota$ induces two choice-free $*$-algebra homomorphisms:

$$
\pi_+ : \mathcal{A}_{\mathrm{spin}} \hookrightarrow \mathcal{B}_{\mathrm{inv}}, \quad \pi_+(X) \equiv \iota X \iota^\dagger,
\qquad
\mathcal{C}_\iota : \mathcal{B}_{\mathrm{inv}} \twoheadrightarrow \mathcal{A}_{\mathrm{spin}}, \quad \mathcal{C}_\iota(\widehat{X}) \equiv \iota^\dagger \widehat{X} \iota.
$$

- The hooked arrow $\hookrightarrow$ denotes an **injection** (one-to-one embedding): zero physical information is lost when placing $X$ inside the top-left $\mathcal{F}_+$ block via $\pi_+(X)$. Notice carefully the difference between local and global embeddings for $N \ge 2$: $\pi_+(S_j^a) = \hat{L}_j^a P_G$ multiplies $\hat{L}_j^a$ by the *global* projector $P_G$, whereas replacing each $S_j^a$ locally by $\hat{L}_j^a$ produces the **sitewise chiral lift** $\widehat{H}_{\mathbf{L}}$ (with $\pi_+(H) = P_G \widehat{H}_{\mathbf{L}} P_G$), which still acts non-trivially on partially physical sectors ($d_j = +1$ on some sites and $-1$ on others).
- The two-headed arrow $\twoheadrightarrow$ denotes a **surjection** (onto **compression map** $\mathcal{C}_\iota$): every physical observable $X$ has infinitely many lifts $\widehat{X} \in \mathcal{B}_{\mathrm{inv}}$ compressing down to it, and $\mathcal{C}_\iota$ preserves operator products ($\mathcal{C}_\iota(\widehat{X}\widehat{Y}) = \iota^\dagger\widehat{X}P_G\widehat{Y}\iota = \mathcal{C}_\iota(\widehat{X})\mathcal{C}_\iota(\widehat{Y})$) *precisely because* every $\widehat{X} \in \mathcal{B}_{\mathrm{inv}}$ commutes with $P_G$.

In the global block basis $\mathcal{F}_\Lambda = \mathcal{F}_+ \oplus \mathcal{F}_+^\perp$, every lift $\widehat{X} \in \mathcal{B}_{\mathrm{inv}}$ with $\mathcal{C}_\iota(\widehat{X}) = X$ is strictly block-diagonal:

$$
\pi_+(X) = \begin{pmatrix} X & 0 \\ 0 & 0 \end{pmatrix},
\qquad
\widehat{X} = \begin{pmatrix} X & 0 \\ 0 & \widehat{X}_\perp \end{pmatrix} = \pi_+(X) + \widehat{X}_\perp,
\qquad
\widehat{X}_\perp \in \mathcal{I}_{\mathrm{unphys}} \equiv \ker\mathcal{C}_\iota,
$$

yielding $\mathcal{B}_{\mathrm{inv}}/\mathcal{I}_{\mathrm{unphys}} \cong \mathcal{A}_{\mathrm{spin}}$. Subtracting the two lines of $(2\hat{L}_j^a, 2\hat{R}_j^a)$ selects **Kitaev's single-pair lift**:

$$
\hat{L}_j^a - \hat{R}_j^a = \hat{\mathcal{O}}_j(\mathsf{L}^a - \mathsf{R}^a) = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0
\in \pi_{+,j}(S_j^a) + \mathcal{I}_{\mathrm{unphys},j} \subset \pi_+(S_j^a) + \mathcal{I}_{\mathrm{unphys}},
\qquad
\bigl(\hat{L}_j^a - \hat{R}_j^a\bigr)^2 = \frac{1}{4}\mathbf{1}.
$$

We fix $\hat{L}_j^a - \hat{R}_j^a$ cleanly throughout the main equations in Parts 2–4, reserving the full $C \in \mathbb{R}^{3\times 3} \to \eta \in [-1, +1]$ reduction, Plücker simple-bivector algebra, and Whitney $K_3$ vs. $K_{1,3}$ line-graph proof for Part 3.

## 4. General Spin-$S$ Lie theory vs. Han Ma's $M = 8S$ construction, and projective groups {#classification}

Stepping back from $M = 4$ to arbitrary spin $S$ and arbitrary Majorana dimension $M$ reveals three sharp representation-theoretic theorems:

- **Exact Lie homomorphisms in arbitrary dimension $M$ (Dynkin 1952; Schaden & Reuther 2023):** Orthogonal homomorphisms $\phi: \mathfrak{su}(2) \to \mathfrak{so}(M)$ split $\mathbb{R}^M$ into real irreps $W_j^{\mathbb{R}}$ (integer spin, $\dim = 2j+1$, FS $+1$; half-integer quaternionic spin, $\dim = 4j+2$, FS $-1$, carrying an automatic $\mathfrak{su}(2)$ gauge commutant). Pulling back to the $2^{\lfloor M/2\rfloor}$-dimensional Clifford spinor space $\mathcal{S}_M$ obeys Cartan's additive highest-spin law:

$$
J_{\max}(\mathcal{S}_M) = \sum_{\text{int } j_\ell}\frac{j_\ell(j_\ell + 1)}{4} + \sum_{\text{half-int } j_\ell}\frac{(j_\ell + \tfrac{1}{2})^2}{2}.
$$

  For $S = \tfrac{1}{2}$ ($J_{\max} = \frac{1}{2}$), **uniquely two exact families** exist: **Family I** ($V = W_1^{\mathbb{R}}\oplus\mathbb{R}^p$, minimal $M=3$ with $\mathcal{S}_3 \cong V_{1/2}$ zero redundancy, and $M=4$ via $\hat{L}^a + \hat{R}^a$) and **Family II** ($V = W_{1/2}^{\mathbb{R}}\oplus\mathbb{R}^p$, minimal $M=4$ via $\hat{L}^a$ with $\mathcal{S}_4 \cong V_{1/2}\oplus 2V_0$). Inside $\mathbb{R}^4$, $\mathsf{L}^a + \sum_b C^{ab}\mathsf{R}^b$ is an exact homomorphism iff $\operatorname{cof}(C) = C \iff C \in \{0\} \cup \mathrm{SO}(3)$; Kitaev's $C = -\mathbf{1}_3$ acts on $\mathcal{F}_-$ as an anti-homomorphism ($-\hat{R}^a$) while keeping the global Casimir $\frac{3}{4}\mathbf{1}$ exact. For higher spin $S \ge 1$, minimal-$M$ irreps include $M=5$ ($W_2^{\mathbb{R}} \to \mathcal{S}_5 = V_{3/2}$, the *only* higher-spin zero-redundancy Majorana embedding), $M=6$ ($J_{\max} = 1$), and $M=8$ ($J_{\max} = 2$, where Cartan weight multiplicities $m_S = n_S - n_{S+1}$ give $\mathcal{S}_8(W_{3/2}^{\mathbb{R}}) = V_2 \oplus 2V_{3/2} \oplus 3V_0$ with both $m_1 = 0$ and $m_{1/2} = 0$).
- **Contrasting general Lie theory with Han Ma's $M = 8S$ construction (PRL 130, 156701, 2023):** Rather than using a higher-spin irrep $W_j^{\mathbb{R}}$, Ma embeds any spin $S$ into $M = 8S$ Majoranas formed from $2S$ copies of the Kitaev spin-$1/2$ quartet, $V = (W_{1/2}^{\mathbb{R}})^{\oplus 2S}$, setting $2\hat{S}_{\mathrm{Ma}}^a = \mathrm{i}\sum_{f=1}^{2S}\gamma_f^a\gamma_f^0$ with local parities $\mathcal{C}_\gamma^f = +1$, symmetric Casimir $\hat{\mathbf{S}}_{\mathrm{Ma}}^2 = S(S+1)$, and flavor gauge group $\mathrm{O}(2S)$. The $\mathrm{SO}(2S)$-singlet composite ("giant") parton $\Gamma^\mu = \mathrm{i}^{S(2S-1)}\prod_{f=1}^{2S}\gamma_f^\mu$ obeys $\Gamma^\mu\Gamma^\nu = (-1)^{2S}\Gamma^\nu\Gamma^\mu$—fermionic deconfined $\mathbb{Z}_2$ charges for half-integer $S$, and bosonic condensable charges for integer $S$.
- **The projective-group ladder $\mathrm{Spin}(4) \twoheadrightarrow \mathrm{SO}(4) \twoheadrightarrow \mathrm{PSO}(4)$ and braided categories (Bargmann 1954; Wen 2002; Kitaev 2006):** Physical rotations form $\mathrm{SO}(3) \cong \mathrm{PSU}(2)$ with $H^2(\mathrm{SO}(3),\mathrm{U}(1)) \cong \mathbb{Z}_2$. For **odd $M$** ($M=3, 5, \dots$), $-\mathbf{1}_M \notin \mathrm{SO}(M)$ forces $\mathrm{PSO}(M) = \mathrm{SO}(M)$ (trivial center), so every representation **descending to $\mathrm{SO}(3)$** (and every irreducible odd-$M$ representation) consists solely of integer-spin blocks $W_j^{\mathbb{R}}$ with the $\mathbb{Z}_2$ sign entering only in $\mathrm{Spin}(M)$ via $w_2 \neq 0$ (whereas reducible $\mathrm{SU}(2)$ actions in odd $M$ can still mix quaternionic blocks, e.g., $W_{1/2}^{\mathbb{R}}\oplus\mathbb{R}$ at $M=5$). For **even $M = 2n \ge 4$**, $\mathrm{SO}(2n)$ carries the nontrivial $\mathbb{Z}_2$ center $\{\pm\mathbf{1}_{2n}\}$ whereas the projective quotient $\mathrm{PSO}(2n) = \mathrm{SO}(2n)/\{\pm\mathbf{1}_{2n}\}$ has trivial center; at $M = 4$, $-\mathbf{1}_4 \in Z(\mathrm{SO}(4))$ lets the projective sign act directly on the Majoranas ($\mathrm{e}^{2\pi\mathsf{L}^z} = -\mathbf{1}_4$), while in $\mathrm{Spin}(4)$ we have $\mathrm{e}^{-2\pi\mathrm{i}\hat{L}^z} = -D$ and $\mathrm{e}^{-2\pi\mathrm{i}\hat{R}^z} = +D$. Improper reflections lift to $\mathrm{Pin}_\pm(M)$ ($P_0\mathsf{L}^a P_0 = +\mathsf{R}^a$), promoting local projective phases across lattice sites generates Wen's **Projective Symmetry Groups (PSGs)** in $H^2(G_{\mathrm{sym}}, \mathcal{G}_{\mathrm{IGG}})$, and gauging $\mathcal{G}_{\mathrm{IGG}} = \mathbb{Z}_2$ turns gapped saddles of Chern parity $\nu$ into either the Abelian Drinfeld center $\mathcal{Z}(\mathrm{Vec}_{\mathbb{Z}_2})$ ($\nu$ even) or Kitaev's non-Abelian Ising anyon category $\{1, \sigma, \psi\}$ ($\nu$ odd).

## 5. Many-site locality and Section 1 symbol summary {#bridge}

On an $N$-site lattice $\Lambda$, every local generator $\hat{\mathcal{O}}_i(\mathsf{A})$ is even-parity (quadratic in local Majoranas), so operators on distinct sites commute automatically without Jordan–Wigner strings.

| Concept | Unified Spin-$1/2$ Formalism (This Series) |
| --- | --- |
| Microscopic spin algebra | $S_i^a \in \mathcal{A}_{\mathrm{spin}}$ on $\mathcal{H}_{\mathrm{spin}} = (\mathbb{C}^2)^{\otimes N}$, $\mathbf{S}_i^2 = \frac{3}{4}\mathbf{1}$ |
| Majorana quartet & $\mathrm{C}\ell(4N)$ | $\gamma_i = (\gamma_i^0, \gamma_i^x, \gamma_i^y, \gamma_i^z)^T$, $\{\gamma_i^\mu,\gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$; even subalgebra $\mathrm{C}\ell^{\mathrm{even}}(4N)$ |
| Local parity & projectors | $D_i = \gamma_i^x\gamma_i^y\gamma_i^z\gamma_i^0 = -(-1)^{n_{i\uparrow}+n_{i\downarrow}}$, $P_{\pm,i} = \frac{1}{2}(\mathbf{1} \pm D_i)$, Gutzwiller $P_G = \prod_i P_{+,i}$ |
| Orthonormal $\mathfrak{so}(4)$ ideals | Self-dual $\mathsf{L}^a$ ($\star\mathsf{L}^a = +\mathsf{L}^a$) and anti-self-dual $\mathsf{R}^a$ ($\star\mathsf{R}^a = -\mathsf{R}^a$), $\langle\mathsf{L}^a,\mathsf{L}^b\rangle = \delta_{ab}$ |
| Quantized Fock generators | $\hat{\mathcal{O}}_i(\mathsf{A}) = \frac{\mathrm{i}}{4}\gamma_i^T\mathsf{A}\gamma_i$; physical spin $\hat{L}_i^a = \hat{\mathcal{O}}_i(\mathsf{L}^a)$ and local gauge $\hat{R}_i^a = \hat{\mathcal{O}}_i(\mathsf{R}^a)$ |
| AQFT constrained kinematics | Isometry $\iota : \mathcal{H}_{\mathrm{spin}} \hookrightarrow \mathcal{F}_\Lambda$, local $\pi_{+,i}(S_i^a) = \hat{L}_i^a$ vs. global $\pi_+(S_i^a) = \hat{L}_i^a P_G$, compression $\mathcal{C}_\iota$ on $\mathcal{B}_{\mathrm{inv}}$, ideal $\mathcal{I}_{\mathrm{unphys}} = \ker\mathcal{C}_\iota$ |
| Fixed Kitaev single-pair lift | $\hat{L}_i^a - \hat{R}_i^a = \hat{\mathcal{O}}_i(\mathsf{L}^a - \mathsf{R}^a) = \frac{\mathrm{i}}{2}\gamma_i^a\gamma_i^0 \in \pi_{+,i}(S_i^a) + \mathcal{I}_{\mathrm{unphys},i}$ |

Inside $\mathcal{F}_+$, every lift in $\pi_+(H) + \mathcal{I}_{\mathrm{unphys}}$ compresses identically to $H$. The moment we restrict many-body trial states to unprojected Gaussian (Wick-factorizing) wavefunctions in Part 2, however, Wick factorization discards all connected four- and higher-Majorana cumulants (such as $\kappa_4 = -1$ in an antiferromagnetic spin singlet) and populates $\mathcal{F}_+^\perp$, making the choice of lift inside $\mathcal{I}_{\mathrm{unphys}}$ dynamically visible.
