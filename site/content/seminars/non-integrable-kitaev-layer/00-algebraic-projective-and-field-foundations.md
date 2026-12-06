---
id: "algebraic-projective-and-field-foundations"
track_id: "non-integrable-kitaev-layer"
title: "Algebraic, Projective, and Field-Theoretic Foundations of Parton Quantum Spin Liquids"
subtitle: "Representation multiplicity, Spin/SO/PSO covering centers, Wen's PSGs and braided categories, functorial constrained kinematics, 2PI effective actions, and Tasaki–Oshikawa finite-volume rigor"
revised_at: "2026-12"
order: 5
module_mode: "standalone"
visible: true
evidence_status: "expository-synthesis"
prerequisites: "Finite-dimensional Lie and Clifford algebras, canonical fermionic anticommutation relations, and elementary path-integral / Rayleigh–Ritz variational principles."
conventions: "Finite graph Lambda = (V, E) with N = |V| sites; microscopic spin-S operators [S_j^a, S_k^b] = i delta_{jk} epsilon_{abc} S_j^c on H_spin = (C^{2S+1})^{otimes N}; M Hermitian Majoranas per site {gamma_j^mu, gamma_k^nu} = 2 delta_{jk} delta^{mu nu} 1 generating Cl(MN); Frobenius inner product <A, B> = Tr(A^T B) on so(M); spin quantization Ohat(A) = (i/4) gamma^T A gamma."
related_modules:
  - "scmft-part1-so4-spin-representations"
  - "scmft-part2-hs-and-grassmannian"
  - "scmft-part3-kkt-constraints-and-models"
  - "fixed-point-dynamics-and-basins"
source_links:
  - label: "kitaev-mf repository"
    url: "https://github.com/lufreitas0000/kitaev-mf"
tags:
  - "quantum-spin-liquids"
  - "representation-theory"
  - "projective-symmetry-groups"
  - "category-theory"
  - "luttinger-ward"
  - "many-body-rigor"
keywords:
  - "Cartan weight multiplicity"
  - "Howe commutant duality"
  - "orthogonal covering tower"
  - "PSO(2n) trivial center"
  - "Projective Symmetry Group"
  - "braided fusion category"
  - "functorial operator compression"
  - "2PI Luttinger-Ward functional"
  - "Tasaki-Oshikawa finite-volume rigor"
  - "Klein four-sublattice duality"
figures:
  - src: "../../assets/img/seminars/qsl-functorial-projection-and-howe.svg"
    alt: "Split short exact *-algebra sequence of constrained parton kinematics alongside Clifford-Howe commutant duality and Grassmannian vs physical subspace geometry"
    caption: "Constrained parton kinematics and local representation duality: (a) the split short exact $*$-algebra sequence $0 \\to \\mathcal{I}_{\\mathrm{unphys}} \\to \\mathcal{B}_{\\mathrm{inv}} \\twoheadrightarrow \\mathcal{A}_{\\mathrm{spin}} \\to 0$ separates global canonical embeddings $\\pi_+(S_j^a) = \\hat{L}_j^a P_G$ from local lifts $\\pi_{+,j}(S_j^a) = \\hat{L}_j^a$; (b) $\\mathfrak{su}(2)_{\\mathrm{spin}} \\hookrightarrow \\mathfrak{so}(M)$ fixes spin multiplicities $m_S = n_S - n_{S+1}$ and maximal gauge commutants; (c) pure Gaussian states on $\\mathrm{OGr}(2N,4N)$ split into $\\operatorname{Pf}(\\Omega) = \\pm 1$ islands and can annihilate $P_G$ despite $\\langle \\hat{\\mathbf{R}}_j\\rangle_\\Omega = \\mathbf{0}$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qsl-projective-cohomology-and-2pi.svg"
    alt: "Orthogonal covering tower Spin(2n) -> SO(2n) -> PSO(2n) flowing into Wen's PSG extension and braided anyon categories alongside compact SU(2)R Haar projection and 1PI bias vs 2PI Luttinger-Ward resolution"
    caption: "Projective topology and field-theoretic measure discipline: (a) for $2n \\ge 4$, $\\mathrm{SO}(2n)$ carries the nontrivial $\\mathbb{Z}_2$ center $\\{\\pm \\mathbf{1}_{2n}\\}$ while $\\mathrm{PSO}(2n)$ has trivial center, feeding into Wen's $\\mathrm{PSG}$ cohomology $H^2(G_{\\mathrm{sym}}, \\mathcal{G}_{\\mathrm{IGG}})$ and braided anyon categories under $\\mathbb{Z}_2$ gauging; (b) compact $\\mathrm{SU}(2)_R$ Haar projection and one-vertex $2\\mathrm{PI}$ Luttinger–Ward skeletons cure static $1\\mathrm{PI}$ Fierz bias and Rayleigh–Ritz bound violations."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "A standalone, purely analytical synthesis bridging Xiao-Gang Wen's algebraic, projective, and categorical framework with Hal Tasaki and Masaki Oshikawa's finite-volume many-body rigor: proving Cartan spin-multiplet selection, SO(2n) vs PSO(2n) center topology, functorial operator compression, compact SU(2)R Haar and 2PI Luttinger–Ward uniqueness, finite-torus parity twists, six parameter-free theoretical predictions, and a Lean 4 formalization blueprint."
---

Why do seemingly formal mathematical structures—Cartan weight multiplicities inside $\mathfrak{su}(2) \hookrightarrow \mathfrak{so}(M)$, the center dichotomy between $\mathrm{SO}(2n)$ and $\mathrm{PSO}(2n)$, split short exact sequences of constrained $*$-algebras, compact $\mathrm{SU}(2)_R$ Haar path-integral measures, two-particle-irreducible ($2\mathrm{PI}$) Luttinger–Ward functionals, and finite-torus Pfaffian parity constraints—directly control observable quantum spin liquid phases, excitation statistics, and thermodynamic stability?

This self-contained theoretical module answers that question purely analytically, placing two complementary traditions side by side: **Xiao-Gang Wen's** algebraic, projective-cohomological, and categorical classification of emergent gauge orders, and **Hal Tasaki and Masaki Oshikawa's** finite-volume mathematical rigor on honest finite Hilbert spaces. Rather than treating numerical computation as an equal partner to proof, we organize the subject strictly around definitions, theorems, exact algebraic counterexamples, and parameter-free theoretical predictions—leaving numerical algorithms and software regression checks solely in their proper subordinate role as auxiliary execution hygiene.

## 1. Fractionalization between two traditions: Wen's categorical algebra and Tasaki–Oshikawa rigor {#two-traditions}

A localized spin-$S$ degree of freedom at lattice site $j \in \mathcal{V}$ acts irreducibly on $\mathcal{H}_{\mathrm{spin},j} \cong \mathbb{C}^{2S+1}$. Because a single irreducible $\mathrm{SU}(2)_{\mathrm{spin}}$ module cannot factorize internally into independent fractionalized excitations, every parton construction begins with an **isometric Hilbert-space extension**

$$
\iota_j : \mathcal{H}_{\mathrm{spin},j} \hookrightarrow \mathcal{F}_j,
\qquad
\iota_j^\dagger \iota_j = \mathbf{1}_{\mathcal{H}_{\mathrm{spin},j}},
\qquad
\iota_j \iota_j^\dagger = P_{+,j},
$$

into an enlarged parton Fock space $\mathcal{F}_j$, where $P_{+,j} = P_{+,j}^\dagger = P_{+,j}^2$ projects orthogonally onto the physical subspace $\mathcal{F}_{+,j} \equiv \operatorname{Ran}(P_{+,j}) \cong \mathbb{C}^{2S+1}$. Across a finite lattice $\Lambda = (\mathcal{V}, \mathcal{E})$ with $N = |\mathcal{V}|$ vertices, the global inclusion is $\iota \equiv \bigotimes_{j\in\mathcal{V}} \iota_j : \mathcal{H}_{\mathrm{spin}} \hookrightarrow \mathcal{F}_\Lambda$, with global Gutzwiller projector $P_G \equiv \iota\iota^\dagger = \prod_{j\in\mathcal{V}} P_{+,j}$.

From this single embedding, five mathematical structures interlock to determine the physics:

- **Clifford multiplicity and Howe commutants:** Choosing $M$ real Majorana fermions $\gamma_j^1, \dots, \gamma_j^M$ per site maps $\mathfrak{su}(2)_{\mathrm{spin}} \hookrightarrow \mathfrak{so}(M)$, fixing both the spin content of the $2^{\lfloor M/2\rfloor}$-dimensional spinor space $\mathcal{S}_M$ and the emergent gauge algebra commutant.
- **Orthogonal covering towers and braided categories:** Lifting physical symmetries through $\mathrm{Spin}(M) \twoheadrightarrow \mathrm{SO}(M) \twoheadrightarrow \mathrm{PSO}(M)$ and $\mathrm{Pin}_\pm(M)$ governs Projective Symmetry Groups ($\mathrm{PSG}$s) in $H^2(G_{\mathrm{sym}}, \mathcal{G}_{\mathrm{IGG}})$ and braided anyon categories once $\mathbb{Z}_2$ gauge links deconfine.
- **Functorial operator compression:** Gauge-invariant Majorana observables $\mathcal{B}_{\mathrm{inv}}$ form a split short exact $*$-algebra extension of $\mathcal{A}_{\mathrm{spin}}$ modulo an unphysical ideal $\mathcal{I}_{\mathrm{unphys}}$, explaining global vs. local lifts and Gaussian ``ghost'' annihilation.
- **Path-integral measures and $2\mathrm{PI}$ uniqueness:** Proper time-sliced Fourier normalizations, compact $\mathrm{SU}(2)_R$ Haar integrals, and $2\mathrm{PI}$ Luttinger–Ward skeletons eliminate static $1\mathrm{PI}$ Fierz bias and Rayleigh–Ritz violations.
- **Finite-volume topological twists:** On finite tori $\Lambda$, global gauge-matter parity ties $\mathbb{Z}_2$ Wilson loops to boundary twists, translation cohomology restricts magnetic dualities, and dynamic virtual-flux resolvents separate auxiliary mean-field gaps from physical spin gaps.

Throughout, microscopic spin-$S$ operators satisfy $[S_j^a, S_k^b] = \mathrm{i}\delta_{jk}\epsilon_{abc} S_j^c$ ($a, b, c \in \{x, y, z\}$, $\epsilon_{xyz} = +1$), while on-site Majoranas generate $\mathrm{C}\ell(M)$ with $\{\gamma^\mu, \gamma^\nu\} = 2\delta^{\mu\nu}\mathbf{1}$. Real skew-symmetric matrices $\mathsf{A} \in \mathfrak{so}(M)$ carry inner product $\langle \mathsf{A}, \mathsf{B}\rangle \equiv \operatorname{Tr}(\mathsf{A}^T\mathsf{B}) = -\operatorname{Tr}(\mathsf{A}\mathsf{B})$ and quantize faithfully via $\hat{\mathcal{O}}(\mathsf{A}) \equiv \frac{\mathrm{i}}{4}\gamma^T \mathsf{A}\gamma$, satisfying $[\hat{\mathcal{O}}(\mathsf{A}), \hat{\mathcal{O}}(\mathsf{B})] = \mathrm{i}\hat{\mathcal{O}}([\mathsf{A}, \mathsf{B}])$.

## 2. Clifford modules, Cartan weight multiplicities, and Howe commutant duality {#cartan-and-howe}

Any bilinear Majorana spin representation is specified by a Lie-algebra homomorphism $\phi : \mathfrak{su}(2) \to \mathfrak{so}(M)$. Over $\mathbb{R}$, $\mathbb{R}^M$ decomposes orthogonally into real irreducible $\mathfrak{su}(2)$-modules $W_j^{\mathbb{R}}$ distinguished by their Frobenius–Schur indicator $\varsigma(V_j) = (-1)^{2j}$: integer-spin blocks ($j \in \mathbb{Z}_{\ge 0}$, orthogonal, $\dim_{\mathbb{R}} W_j^{\mathbb{R}} = 2j+1$, $\mathrm{End}_{\mathfrak{su}(2)}(W_j^{\mathbb{R}}) \cong \mathbb{R}$) and half-integer blocks ($k \in \mathbb{Z}_{\ge 0} + \tfrac{1}{2}$, quaternionic, $\dim_{\mathbb{R}} W_k^{\mathbb{R}} = 4k+2$, $W_k^{\mathbb{R}} \otimes_{\mathbb{R}} \mathbb{C} \cong V_k \oplus V_k^*$, $\mathrm{End}_{\mathfrak{su}(2)}(W_k^{\mathbb{R}}) \cong \mathbb{H}$).

Block-diagonalizing $\mathsf{J}^z = \phi(e_z)$ into $2\times 2$ blocks of positive weights $m_\ell > 0$ ($\ell = 1, \dots, r$) and forming Dirac operators $c_\ell = \frac{1}{2}(\gamma^{2\ell-1} + \mathrm{i}\gamma^{2\ell})$ yields $\hat{J}^z = \frac{1}{2}\sum_{\ell=1}^r m_\ell(2 c_\ell^\dagger c_\ell - \mathbf{1})$. Summing positive skew-weights proves the exact **highest-spin additivity law**:

$$
J_{\max}(\mathcal{S}_M)
= \sum_{\alpha} \frac{j_\alpha(j_\alpha + 1)}{4}
+ \sum_{\beta} \frac{\bigl(k_\beta + \tfrac{1}{2}\bigr)^2}{2}.
$$

Because every non-trivial summand contributes at least $\frac{1}{2}$ (and any $j \ge 2$ or $k \ge \frac{3}{2}$ contributes $\ge \frac{3}{2}$), avoiding higher-spin contamination at $S = \frac{1}{2}$ permits **uniquely two families**: **Family I** ($W_1^{\mathbb{R}} \oplus \mathbb{R}^{M-3}$, minimal $M=3$ with zero redundancy $\mathcal{S}_3 \cong V_{1/2}$) and **Family II** ($W_{1/2}^{\mathbb{R}} \oplus \mathbb{R}^{M-4}$, minimal Kitaev–Abrikosov $M=4$ with $\mathcal{S}_4 \cong V_{1/2} \oplus 2V_0$).

Crucially, knowing $J_{\max}(\mathcal{S}_M)$ does not determine which spins $S < J_{\max}$ actually exist inside $\mathcal{S}_M$; naive dimension counting fails whenever higher irreps saturate lower weight spaces. Writing $n_w \equiv \dim\ker(\hat{J}^z - w\mathbf{1})$ for the dimension of the weight-$w$ subspace ($w \in \frac{1}{2}\mathbb{Z}_{\ge 0}$), each irrep $V_J$ contributes weight $w$ once iff $J - w \in \mathbb{Z}_{\ge 0}$, so $n_w = \sum_{r=0}^\infty m_{w+r}$ and therefore exact spin multiplicities satisfy

$$
m_S = n_S - n_{S+1} \ge 0,
\qquad
V_S \text{ occurs in } \mathcal{S}_M \iff n_S > n_{S+1}.
$$

Take the irreducible quaternionic spin-$3/2$ embedding $\mathbb{R}^8 \cong W_{3/2}^{\mathbb{R}}$ ($M = 8$). Its four positive skew-weights $(m_1, m_2, m_3, m_4) = (\frac{3}{2}, \frac{3}{2}, \frac{1}{2}, \frac{1}{2})$ give $\hat{J}^z = \frac{3}{4}(\sigma_1 + \sigma_2) + \frac{1}{4}(\sigma_3 + \sigma_4)$ ($\sigma_\ell \in \{\pm 1\}$). Separating the $16$-dimensional spinor space by chirality $\Gamma_8 = \sigma_1\sigma_2\sigma_3\sigma_4 = \pm 1$ yields $(n_2, n_1, n_0) = (1, 1, 4)$ on $\mathcal{S}_8^+$ and $(n_{3/2}, n_{1/2}) = (2, 2)$ on $\mathcal{S}_8^-$, forcing the exact decomposition

$$
\mathcal{S}_8^+ \cong V_2 \oplus 3\,V_0,
\qquad
\mathcal{S}_8^- \cong 2\,V_{3/2},
\qquad
\mathcal{S}_8 \cong V_2 \oplus 2\,V_{3/2} \oplus 3\,V_0,
$$

in which **both** $V_1$ ($m_1 = 1 - 1 = 0$) and $V_{1/2}$ ($m_{1/2} = 2 - 2 = 0$) vanish identically despite $J_{\max} = 2$.

Simultaneously, the orthogonal centralizer $\mathfrak{g}_{\mathrm{gauge}} \equiv \mathcal{C}_{\mathfrak{so}(M)}(\phi(\mathfrak{su}(2)))$ determines the maximal continuous gauge algebra via Clifford–Howe duality: $M=3$ ($W_1^{\mathbb{R}}$) has $\mathfrak{g}_{\mathrm{gauge}} = \{0\}$, $M=4$ ($W_{1/2}^{\mathbb{R}}$) has $\mathfrak{g}_{\mathrm{gauge}} = \mathfrak{su}(2)_R$, $M=5$ ($W_2^{\mathbb{R}}$) gives the *unique* higher-spin zero-redundancy embedding $\mathcal{S}_5 \cong V_{3/2}$, and Han Ma's $M = 8S$ construction $(W_{1/2}^{\mathbb{R}})^{\oplus 2S}$ pairs $(\mathfrak{su}(2)_L, \mathfrak{so}(2S)_{\mathrm{flavor}})$ with $\mathrm{O}(2S)$ flavor gauge symmetry. Inside $\mathrm{C}\ell(8S)$, the $\mathrm{SO}(2S)$-singlet composite ("giant") partons $\Gamma^\mu \equiv \mathrm{i}^{S(2S-1)}\prod_{f=1}^{2S}\gamma_f^\mu$ obey

$$
\Gamma^\mu \Gamma^\nu = (-1)^{(2S)^2}\Gamma^\nu\Gamma^\mu = (-1)^{2S}\,\Gamma^\nu\Gamma^\mu
\qquad (\mu \neq \nu),
$$

establishing algebraically why $\mathrm{SO}(2S)$-singlet excitations are **fermionic** deconfined $\mathbb{Z}_2$ charges for half-integer spin $S$ yet **bosonic** condensable operators for integer $S$.

## 3. Orthogonal covering towers, centers, Wen's PSGs, and braided anyon categories {#projective-and-categories}

Physical spin rotations form $\mathrm{SO}(3) \cong \mathrm{SU}(2)/\{\pm\mathbf{1}_2\} = \mathrm{PSU}(2)$, with $H^2(\mathrm{SO}(3), \mathrm{U}(1)) \cong \mathbb{Z}_2$. Inside an $M$-Majorana parton representation, symmetries act along the covering sequence

$$
\mathrm{Spin}(M) \;\twoheadrightarrow\; \mathrm{SO}(M) \;\twoheadrightarrow\; \mathrm{PSO}(M) \equiv \mathrm{SO}(M)/Z\bigl(\mathrm{SO}(M)\bigr).
$$

Determining the center $Z$ of every group in this tower separates genuine projective signs from false center attributions:

- **Even $M = 2n \ge 4$:** Since $\det(-\mathbf{1}_{2n}) = +1$, the vector orthogonal group $\mathrm{SO}(2n)$ possesses a **nontrivial $\mathbb{Z}_2$ center** $Z(\mathrm{SO}(2n)) = \{\pm\mathbf{1}_{2n}\} \cong \mathbb{Z}_2$, whereas the projective quotient $\mathrm{PSO}(2n) = \mathrm{SO}(2n)/\{\pm\mathbf{1}_{2n}\}$ has **trivial center** $Z(\mathrm{PSO}(2n)) = \{1\}$ (by continuity on connected $\mathrm{SO}(2n)$, any lift of a central element satisfies $O R O^{-1} = \eta(R) R$ with $\eta \equiv +1$). On $M = 4$ Majoranas, a $2\pi$ spin rotation under $\mathsf{L}^z$ acts as $\mathrm{e}^{2\pi\mathsf{L}^z} = -\mathbf{1}_4 \in Z(\mathrm{SO}(4))$ directly on $\gamma$, while in $\mathrm{Spin}(4)$ one obtains $\mathrm{e}^{-2\pi\mathrm{i}\hat{L}^z} = -D$ and $\mathrm{e}^{-2\pi\mathrm{i}\hat{R}^z} = +D$.
- **Odd $M = 2n+1 \ge 3$:** Because $\det(-\mathbf{1}_{2n+1}) = -1$, $-\mathbf{1}_{2n+1} \notin \mathrm{SO}(2n+1)$, forcing $Z(\mathrm{SO}(2n+1)) = \{+\mathbf{1}_{2n+1}\}$ and $\mathrm{PSO}(2n+1) = \mathrm{SO}(2n+1)$. Therefore, every homomorphism $\mathrm{SU}(2) \to \mathrm{SO}(2n+1)$ descending to $\mathrm{SO}(3)$—as well as every irreducible odd-$M$ representation—contains exclusively integer-spin blocks $W_j^{\mathbb{R}}$, with the projective sign residing solely in $\mathrm{Spin}(2n+1)$ via $w_2 \neq 0$. Reducible $\mathrm{SU}(2)$ actions can nevertheless avoid $\mathrm{SO}(3)$ descent inside $\mathrm{SO}(2n+1)$, as witnessed by $W_{1/2}^{\mathbb{R}} \oplus \mathbb{R} \subset \mathbb{R}^5$ sending $-\mathbf{1}_2 \mapsto \operatorname{diag}(-1,-1,-1,-1,+1) \in \mathrm{SO}(5)$.

Following Xiao-Gang Wen, a symmetric parton saddle $\mathbf{A}_0$ need only be invariant modulo the local gauge group $\mathcal{G}_{\mathrm{gauge}}$, defining its **Invariant Gauge Group** $\mathcal{G}_{\mathrm{IGG}} \equiv \{W \in \mathcal{G}_{\mathrm{gauge}} : W\mathbf{A}_0 W^T = \mathbf{A}_0\}$ and **Projective Symmetry Group** extension

$$
1 \;\longrightarrow\; \mathcal{G}_{\mathrm{IGG}} \;\longrightarrow\; \mathrm{PSG} \;\longrightarrow\; G_{\mathrm{sym}} \;\longrightarrow\; 1,
\qquad
W_{s_1}\,s_1(W_{s_2}) = \omega(s_1, s_2)\,W_{s_1 s_2},
$$

classified cohomologically by $[\omega] \in H^2(G_{\mathrm{sym}}, \mathcal{G}_{\mathrm{IGG}})$ for Abelian $\mathcal{G}_{\mathrm{IGG}}$, while spatial reflections and time reversal lift to $\mathrm{Pin}_\pm(M)$ (at $M=4$, $P_0 = \operatorname{diag}(-1,+1,+1,+1)$ exchanges $\mathsf{L}^a$ and $\mathsf{R}^a$ via $P_0\mathsf{L}^a P_0 = +\mathsf{R}^a$). When fluctuations leave $\mathcal{G}_{\mathrm{IGG}} = \mathbb{Z}_2$ deconfined over a gapped Majorana band structure of Chern number $\nu \in \mathbb{Z}$, gauging fermion parity turns the parton state into a unitary modular tensor category governed by $\nu \bmod 16$: **even $\nu$** yields an Abelian topological order of quantum dimension $\mathcal{D} = 2$ (including the toric-code Drinfeld center $\mathcal{Z}(\mathrm{Vec}_{\mathbb{Z}_2}) = \{1, e, m, \psi\}$ at $\nu \equiv 0 \pmod 8$), whereas **odd $\nu$** binds an unpaired Majorana zero mode to every $\pi$-flux vison, promoting it to a non-Abelian Ising anyon $\sigma$ ($d_\sigma = \sqrt{2}$, $\sigma \times \sigma = 1 + \psi$, chiral central charge $c_- = \nu/2$, topological spin $\theta_\sigma = \mathrm{e}^{\mathrm{i}\pi\nu/8}$).

## 4. Functorial constrained kinematics, global projection, and ghost annihilation {#functorial-projection}

Specializing to spin-$1/2$ ($M = 4$ with $\gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T$ and $D_j = \gamma_j^x\gamma_j^y\gamma_j^z\gamma_j^0$), Hodge duality $\star$ splits $\mathfrak{so}(4) = \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ into orthonormal self-dual ($\hat{L}_j^a$) and anti-self-dual ($\hat{R}_j^a$) ideals. On an $N$-site lattice, gauge-invariant even Majorana observables form the commutant $\mathcal{B}_{\mathrm{inv}} \equiv \{\widehat{X} \in \mathrm{C}\ell^{\mathrm{even}}(4N) : [D_j, \widehat{X}] = 0\;\forall j\}$, in which $P_G = \prod_{j\in\mathcal{V}} P_{+,j}$ is central.

The global isometry $\iota : \mathcal{H}_{\mathrm{spin}} \hookrightarrow \mathcal{F}_\Lambda$ induces a unital surjective $*$-algebra homomorphism (operator compression) $\mathcal{C}_\iota(\widehat{X}) \equiv \iota^\dagger\widehat{X}\iota$ and a non-unital injective splitting $\pi_+(X) \equiv \iota X\iota^\dagger$, fitting into the **split short exact sequence of $*$-algebras**

$$
0 \;\longrightarrow\; \mathcal{I}_{\mathrm{unphys}} \;\longrightarrow\; \mathcal{B}_{\mathrm{inv}} \;\stackrel{\mathcal{C}_\iota}{\longrightarrow}\; \mathcal{A}_{\mathrm{spin}} \;\longrightarrow\; 0,
\qquad
\mathcal{B}_{\mathrm{inv}} = \pi_+(\mathcal{A}_{\mathrm{spin}}) \oplus \mathcal{I}_{\mathrm{unphys}},
$$

with two-sided ideal $\mathcal{I}_{\mathrm{unphys}} \equiv \ker\mathcal{C}_\iota = (\mathbf{1} - P_G)\mathcal{B}_{\mathrm{inv}}$.

This exact sequence enforces a sharp distinction for $N \ge 2$: while the **local** canonical lift at vertex $j$ is $\pi_{+,j}(S_j^a) = \iota_j S_j^a \iota_j^\dagger = \hat{L}_j^a$, the **global** canonical spin-algebra embedding is

$$
\pi_+(S_j^a) = \hat{L}_j^a P_G = \hat{L}_j^a \prod_{k \neq j} P_{+,k},
\qquad
\hat{L}_j^a - \pi_+(S_j^a) = \hat{L}_j^a(\mathbf{1} - P_G) \in \mathcal{I}_{\mathrm{unphys}} \setminus \{0\}.
$$

Consequently, $\pi_+(H) = P_G \widehat{H}_{\mathbf{L}} P_G$, the sitewise chiral lift $\widehat{H}_{\mathbf{L}}$, and Kitaev's single-pair lift $\widehat{H}_{\mathbf{L}-\mathbf{R}}$ ($\hat{L}_j^a - \hat{R}_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$) inhabit the same physical coset $\pi_+(H) + \mathcal{I}_{\mathrm{unphys}}$ while differing on $\mathcal{F}_+^\perp$. Within $\mathfrak{so}(4)$, $\mathsf{L}^a + \sum_b C^{ab}\mathsf{R}^b$ defines an exact Lie-algebra homomorphism iff $\operatorname{cof}(C) = C \iff C \in \{0\} \cup \mathrm{SO}(3)$; Kitaev's $C = -\mathbf{1}_3$ fails homomorphism on $\mathcal{F}_-$ (acting as $-\hat{R}^a$) while selecting the unique single-pair operator with uniform square $(\hat{L}_j^a - \hat{R}_j^a)^2 = \frac{1}{4}\mathbf{1}$.

Why does linear gauge neutrality $\langle \hat{\mathbf{R}}_j\rangle_\Omega = \mathbf{0}$ on the pure Gaussian manifold $\mathrm{OGr}(2N, 4N) = \{\Omega \in \mathfrak{so}(4N) : \Omega^2 = -\mathbf{1}_{4N}\}$ fail to guarantee physical admissibility? Two analytical witnesses prove the obstruction:

1. **Gaussian inaccessibility of exact spin singlets:** On the embedded $N=2$ spin-$1/2$ singlet $\lvert\Psi_{\mathrm{sing}}\rangle = \iota\,\tfrac{1}{\sqrt{2}}(\lvert\uparrow\downarrow\rangle - \lvert\downarrow\uparrow\rangle)$, inter-site bilinears flip $(D_1, D_2) = (+1,+1) \to (-1,-1)$ while $\hat{\mathbf{R}}_j\lvert\Psi_{\mathrm{sing}}\rangle = 0$ and $\langle\hat{\mathbf{L}}_j\rangle = \mathbf{0}$, forcing $\Omega_{pq} \equiv 0$ identically even though $\langle \sigma_1^z \sigma_2^z\rangle = -1$ (connected fourth cumulant $\kappa_4 = -1$).
2. **Zero-weight KKT ghost witness:** On $N=2$, choosing $\Omega'_{11} = \Omega'_{22} = 0$ and $\Omega'_{12} = \operatorname{diag}(-1,+1,+1,+1)$ stabilizes $\mathrm{i}\gamma_1^0\gamma_2^0 = -1$ and $\mathrm{i}\gamma_1^a\gamma_2^a = +1$ ($a\in\{x,y,z\}$). Although $\langle\hat{\mathbf{R}}_j\rangle_{\Omega'} = \mathbf{0}$, reordering shows $D_1 D_2\lvert\Psi_{\Omega'}\rangle = -\lvert\Psi_{\Omega'}\rangle$, so $P_{+,1}P_{+,2}\lvert\Psi_{\Omega'}\rangle = 0$. Tensoring two such dimers on $N=4$ sites yields $\Omega = \Omega' \oplus \Omega' \in \mathrm{OGr}(8,16)$ with $\langle\hat{\mathbf{R}}_j\rangle_\Omega = \mathbf{0}$ everywhere, global even parity $\operatorname{Pf}(\Omega) = (-1)^2 = +1$, and **total Gutzwiller annihilation**

$$
P_G \lvert\Psi_\Omega\rangle = \Bigl(\prod_{j=1}^4 P_{+,j}\Bigr)\lvert\Psi_\Omega\rangle = 0
\qquad \bigl(w_{\mathrm{phys}}(\Omega) \equiv \langle\Psi_\Omega\vert P_G \vert\Psi_\Omega\rangle = 0\bigr).
$$

## 5. Path-integral measures, compact SU(2) Haar projection, and 1PI vs. 2PI uniqueness {#measures-and-2pi}

In the Euclidean functional integral at inverse temperature $\beta = M_\tau \Delta\tau$, enforcing auxiliary identities and non-Abelian singlet constraints requires exact measure discipline. Inserting an auxiliary real variable $\phi_I(\tau_m)$ for bilinear $\hat{O}_I(\tau_m)$ requires the dimensionless Fourier factor $\Delta\tau\,\mathrm{d}\tilde{\mu}_I/(2\pi)$:

$$
\int_{-\infty}^{+\infty}\!\mathrm{d}\phi_I(\tau_m)
\int_{-\infty}^{+\infty}\!\frac{\Delta\tau\,\mathrm{d}\tilde{\mu}_I(\tau_m)}{2\pi}\;
\exp\!\Bigl[-\mathrm{i}\Delta\tau\,\tilde{\mu}_I(\tau_m)\bigl(\hat{O}_I(\tau_m) - \phi_I(\tau_m)\bigr)\Bigr] = \mathbf{1},
$$

and enforcing non-commuting $\mathrm{SU}(2)_R$ neutrality on $\mathcal{F}_j = \mathcal{F}_{+,j} \oplus \mathcal{F}_{-,j}$ requires integrating $U_R(g_j) = \exp(-\mathrm{i}\theta_j\hat{\mathbf{n}}_j\cdot\hat{\mathbf{R}}_j)$ over the **compact** group $\mathrm{SU}(2)_R$ with normalized Haar measure $\mathrm{d}\mu_{\mathrm{Haar}}$ ($\int_{\mathrm{SU}(2)_R}\mathrm{d}\mu_{\mathrm{Haar}} = 1$). By Schur–Peter–Weyl orthogonality, the spin-$1/2$ doublet $\mathcal{F}_{-,j}$ integrates to zero while the singlet $\mathcal{F}_{+,j}$ integrates to unity, giving $P_{+,j} = \int_{\mathrm{SU}(2)_R}\mathrm{d}\mu_{\mathrm{Haar}}(g_j)\,U_R(g_j)$ identically.

Turning to two-body interactions of four distinct Majoranas $A, B, C, D$, anticommutation generates $3!! = 3$ exact Fierz reorderings (Direct $D$, Parallel Fock $F_1$, Crossed Fock $F_2$):

$$
V = g\,(\mathrm{i}AB)(\mathrm{i}CD)
= g\Bigl[\alpha_D(\mathrm{i}AB)(\mathrm{i}CD) - \alpha_{F_1}(\mathrm{i}AC)(\mathrm{i}BD) + \alpha_{F_2}(\mathrm{i}AD)(\mathrm{i}BC)\Bigr]
\qquad (\alpha_D + \alpha_{F_1} + \alpha_{F_2} = 1).
$$

Truncating a $1\mathrm{PI}$ Hubbard–Stratonovich action $\Gamma_{1\mathrm{PI}}[\phi; \bm{\alpha}]$ at tree level drops the one-boson-loop Fierz partners and breaks physical bounds. On the antiferromagnetic two-site Kitaev–Zeeman model $H = K S_1^z S_2^z - h(S_1^z + S_2^z)$ ($K > 0$, $h \ge 0$, exact crossing at $h_c^{\mathrm{exact}} = K/2$), any $1\mathrm{PI}$ split $(\alpha_D, 1-\alpha_D, 0)$ yields $E_{1\mathrm{PI}}^{\mathrm{QSL}} = -(1-\alpha_D)K/4$ and $E_{1\mathrm{PI}}^{\mathrm{pol}} = +\alpha_D K/4 - h$, giving

$$
h_c^{\mathrm{1PI,sym}} = \frac{K}{4} = \frac{1}{2}\,h_c^{\mathrm{exact}},
\qquad
E_{1\mathrm{PI}}^{\mathrm{pol}}(h) - E_0^{\mathrm{exact}}(h) = (\alpha_D - 1)\frac{K}{4} < 0 \quad \bigl(h > \tfrac{K}{2},\; \alpha_D < 1\bigr),
$$

which halves the critical field regardless of $\alpha_D$ and **violates the Rayleigh–Ritz lower bound**.

Passing to the Cornwall–Jackiw–Tomboulis / Luttinger–Ward $2\mathrm{PI}$ functional $\Gamma_{2\mathrm{PI}}[G] = \frac{1}{2}\operatorname{Tr}\ln(-G) - \frac{1}{2}\operatorname{Tr}(G_0^{-1}G - \mathbf{1}) + \Phi_{\mathrm{LW}}[G]$ resolves the ambiguity identically: retaining all one-vertex $2\mathrm{PI}$ vacuum skeletons fixes $\Phi_{\mathrm{LW}}^{\mathrm{HF}}[G] = \int_0^\beta \mathrm{d}\tau\sum_{r=2}^R E^{(r)}(\Omega[G(\tau)])$, restores all Fierz channels with unit weight $(1, 1, 1)$, and at $\beta \to \infty$ reproduces $\mathcal{E}_\lambda(\Omega)$ with the universal Euler Legendre counterterm

$$
E_{\mathrm{const}}(\Omega) = -\frac{1}{2\beta}\operatorname{Tr}\bigl(\Sigma_{\mathrm{HF}} G\bigr) + \frac{\Phi_{\mathrm{LW}}^{\mathrm{HF}}}{\beta} = -\sum_{r=2}^R (r - 1)\,E^{(r)}(\Omega),
$$

which for six-Majorana three-spin interactions ($r = 3$, spanning $5!! = 15$ Wick pairings per monomial) yields $\mathbf{A}^{(3)}(\Omega) = 4\nabla_\Omega E^{(3)}(\Omega)$ and $E_{\mathrm{const}}^{(3)}(\Omega) = -2\,E^{(3)}(\Omega)$. Furthermore, differentiating tangent-space stationarity along a smooth gapped saddle $\Omega^*(\bm{\lambda})$ with Grassmannian Hessian $H \succ 0$ gives $\chi^{\mathrm{branch}}_{IJ} = -(B^T H^{-1} B)_{IJ} \preceq 0$; applying the Schur complement and Woodbury identity to an auxiliary-field $\mathrm{RPA}$ Hessian $\mathbf{M}_{\phi\phi}$ proves that $\chi^{RR}_{\mathrm{HS}}(0) = \chi^{\mathrm{branch}}$ **if and only if** the auxiliary fields decouple the complete Fierz-free Hartree–Fock–Bogoliubov kernel ($\mathbf{A}_{\mathrm{HS}} = \mathbf{A}_{\mathrm{MF}}$).

## 6. Tasaki–Oshikawa finite-volume rigor: torus parity twists, Klein supercells, and Feshbach vs. KKT gaps {#finite-volume-rigor}

In the spirit of Tasaki and Oshikawa, global properties of parton phases must first be verified on finite lattices with explicit boundary conditions.

- **Finite-torus gauge-matter parity selection (Pedrocchi–Chesi–Loss / Zschocke–Vojta):** On an $L_1 \times L_2$ honeycomb torus with bipartite links $\hat{u}_{ij}^\alpha = \mathrm{i}\gamma_i^\alpha\gamma_j^\alpha$ and non-local matter parity $\hat{\pi}_{\mathrm{matter}}$, sorting Majoranas proves the exact identity

$$
\prod_{j\in\mathcal{V}} D_j = (-1)^{\theta(L_1, L_2)}\,\hat{\pi}_{\mathrm{matter}} \prod_{\langle ij\rangle_\alpha \in \mathcal{E}} \hat{u}_{ij}^\alpha,
$$

where $(-1)^{\theta(L_1,L_2)}$ counts finite-torus permutation inversions. Because $D_j = +1$ physically, changing torus holonomies $(w_1, w_2) \in \{\pm 1\}^2$ flips the admissible matter parity $\hat{\pi}_{\mathrm{matter}}$ and shifts Dirac nodes, refuting universal finite-torus ``spectral twin'' degeneracies: on small periodic tori such as $2\times 2$ ($N = 8$), the unconstrained periodic ground state falls into $\operatorname{Pf}(\Omega) = -1$ and is annihilated by $P_G$, while physical parity selects twisted holonomy sectors until the $\mathcal{O}(\mathrm{e}^{-L/\xi})$ four-fold $\mathbb{Z}_2$ torus degeneracy emerges as $L \to \infty$.

- **Translation-subgroup cohomology of Klein duality:** The Khaliullin–Chaloupka–Jackeli four-sublattice transformation $U_j = \exp(-\mathrm{i}\pi S_j^a)$ on $\Lambda_a$ ($a \in \{x,y,z\}$) maps Bravais steps $\mathbf{a}_1, \mathbf{a}_2$ onto characters of the Klein four-group $K_4 = \{0, x, y, z\} \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ via $\varphi(\mathbf{a}_1) = x$, $\varphi(\mathbf{a}_2) = y$, and $\varphi(\mathbf{a}_1 + \mathbf{a}_2) = z \neq 0$. Its invariant translation kernel is $\ker\varphi = 2\mathcal{L}$ (index $4$, minimally the $8$-site $2\times 2$ honeycomb supercell). On an index-$2$ rectangular $4$-site cell generated by $(\mathbf{a}_1 + \mathbf{a}_2, \mathbf{a}_1 - \mathbf{a}_2)$, $\varphi(\mathbf{a}_1 \pm \mathbf{a}_2) = z$ identifies $x$- and $y$-bond translation parities, restricting exact periodic Klein duality strictly to the $O_Z$-block-diagonal ($z$-axis) sector.

- **Physical Feshbach resolvent vs. auxiliary KKT cubic gap:** Under a weak Zeeman field $H_{\mathrm{Z}} = -\sum_{j,a} h_a S_j^a$ around pure Kitaev ($h_x h_y h_z \neq 0$), every spin flip creates two adjacent visons ($P_0 H_{\mathrm{Z}} P_0 = 0$). In exact perturbation theory, chiral mass generation proceeds via $H_{\mathrm{eff}}^{(3)} = P_0 H_{\mathrm{Z}} R_{Q_0}(E_0) H_{\mathrm{Z}} R_{Q_0}(E_0) H_{\mathrm{Z}} P_0$ with $R_{Q_0}(E_0) = Q_0(E_0 - Q_0 H_0 Q_0)^{-1} Q_0$, weighting virtual states by **interacting two-vison energy denominators** above $\Delta_{2v} > 0$. By contrast, unprojected KKT sc-MFT replaces discrete flux recoil by continuous Grassmannian covariances, reducing the thermodynamic-limit weak-field gap slope analytically to a gapless honeycomb Brillouin-zone particle–hole bubble (evaluated via Watson/Borwein elliptic integrals). Thus $c_{\mathrm{MF}} \neq C_{\mathrm{phys}}$ is a **structural theorem distinguishing static KKT dressing from dynamic $\mathbb{Z}_2$ flux creation**, not a finite-mesh artifact.

## 7. General theoretical predictions, Lean 4 formalization blueprint, and epistemic hierarchy {#predictions-and-epistemology}

Synthesizing Sections 2–6 produces six **parameter-free theoretical predictions** ahead of simulation:

1. **Absence of local dipolar triplets in symplectic $M=8$ spin liquids:** Inside $\mathcal{S}_8^+(W_{3/2}^{\mathbb{R}}) \cong V_2 \oplus 3V_0$, $m_1 = 0$ forbids spurious local $S=1$ dipolar contaminants; unprojected fluctuations leak solely into scalar singlets ($3V_0$).
2. **Half-integer vs. integer-$S$ deconfinement asymmetry:** Half-integer-$S$ $M=8S$ magnets protect fermionic $\Gamma^\mu\Gamma^\nu = -\Gamma^\nu\Gamma^\mu$ $\mathbb{Z}_2$ charges, whereas integer-$S$ counterparts yield commuting bosonic $\Gamma^\mu$ vulnerable to smooth Higgs condensation absent nontrivial $H^2(G_{\mathrm{sym}}, \mathbb{Z}_2)$ projective protection.
3. **Odd-dimensional core zero-mode protection in vison–vortex hybrids:** Coupling one chiral-QSL vison Majorana $\gamma_v$ ($\nu$ odd) to $N_{\mathrm{core}}$ gapped Caroli–de Gennes–Matricon core levels ($2N_{\mathrm{core}}$ real Majoranas) in an $s$-wave vortex produces an odd-dimensional skew matrix $\mathbf{A}_{\mathrm{core}} \in \mathfrak{so}(2N_{\mathrm{core}} + 1)$ with $\det\mathbf{A}_{\mathrm{core}} = 0$ identically, guaranteeing an exact $E = 0$ mode to all coupling orders (in contrast to even-dimensional $2N_{\mathrm{core}} + 2$ chiral $p+\mathrm{i}p$ hybridization).
4. **Systematic over-softening of flux-violating perturbations in auxiliary sc-MFT:** Because KKT sc-MFT omits $\Delta_{2v} > 0$ from virtual denominators whenever $P_0 V P_0 = 0$, it systematically overestimates weak-field chiral gap slopes and susceptibility enhancements relative to Gutzwiller-projected and Feshbach theory.
5. **Mandatory $2\mathrm{PI}$ / matched-kernel criterion for spinodal stability:** Any $\mathrm{RPA}$ stability analysis omitting Fock or pairing Fierz channels mislocates thermodynamic spinodals relative to the true curvature of the variational functional on $\mathrm{OGr}(2N, 4N)$.
6. **Minimal $2\times 2$ Bravais periodicity for isotropic magnetic competition:** Variational ansätze testing competing Stripy and Zigzag orders across $(x, y, z)$ bond directions require translation kernels $\subseteq 2\mathcal{L}$ ($8$-site supercells or larger); $4$-site rectangular cells forbid $x$- and $y$-axis Klein duals.

Because all structural theorems above are finite-dimensional algebraic and combinatorial statements with explicit hypotheses, they map directly onto self-contained interactive theorem-proving targets (Lean 4 / Mathlib4):

| Foundational Result | Mathematical Structure | Self-Contained Lean 4 Target & Anti-Vacuity Witness |
| :--- | :--- | :--- |
| Section 2 (Additivity & Cartan) | $\mathfrak{su}(2) \to \mathfrak{so}(M)$ spinor weights | Prove $m_S = n_S - n_{S+1}$ and construct $W_{3/2}^{\mathbb{R}}$ ($M=8$) witness with $m_1 = m_{1/2} = 0$. |
| Section 2 ($\mathrm{C}\ell(8S)$ composite) | Giant partons $\Gamma^\mu$ | Prove $(\Gamma^\mu)^2 = \mathbf{1}$ and $\Gamma^\mu\Gamma^\nu = (-1)^{2S}\Gamma^\nu\Gamma^\mu$ for all $2S \ge 1$. |
| Section 3 (Covering centers) | $\mathrm{SO}(M)$ vs. $\mathrm{PSO}(M)$ | Prove $Z(\mathrm{SO}(2n)) = \{\pm\mathbf{1}_{2n}\}$, $Z(\mathrm{PSO}(2n)) = \{1\}$ ($n \ge 2$), and $Z(\mathrm{SO}(2n+1)) = \{+\mathbf{1}\}$. |
| Section 4 (Compression sequence) | Split $*$-algebra compression | Formalize $\iota^\dagger\iota = \mathbf{1}$, $P_G \in Z(\mathcal{B}_{\mathrm{inv}})$, $\mathcal{B}_{\mathrm{inv}}/\mathcal{I}_{\mathrm{unphys}} \cong \mathcal{A}_{\mathrm{spin}}$, and $\operatorname{cof}(C) = C$. |
| Section 4 (Ghost witness) | Grassmannian null norm | Construct explicit $\Omega \in \mathrm{OGr}(8,16)$ with $\Omega_{jj}=0$, $\operatorname{Pf}(\Omega)=+1$, and $P_G\lvert\Psi_\Omega\rangle = 0$. |
| Section 5 ($2\mathrm{PI}$ Euler term) | Degree-$r$ Pfaffian homogeneity | Prove $-\frac{1}{4}\operatorname{Tr}(\mathbf{A}^{(r)}\Omega) = r E^{(r)}(\Omega) \implies E_{\mathrm{const}} = -\sum_{r\ge 2}(r-1)E^{(r)}$. |
| Section 6 (Torus parity & Klein) | Finite graph cohomology | Prove $\ker(\mathcal{L} \twoheadrightarrow K_4) = 2\mathcal{L}$ and finite-torus parity sign identity. |

Finally, maintaining **strict epistemic status separation** keeps this theoretical foundation honest: **Tier 1** comprises universal analytical proofs such as those above; **Tier 2** comprises exact finite-dimensional oracles and counterexamples (the $2$-site singlet, $4$-site $\operatorname{Pf}(\Omega)=+1$ ghost, $2\times 2$ torus parity witness, exact small-cluster diagonalizations, and sum-of-squares semidefinite-programming lower bounds $E_{\mathrm{SDP}} \le E_0 \le E_{\mathrm{var}}$) that refute false generalizations and verify non-vacuity; and **Tier 3** comprises numerical solvers, quadratures, and automated test suites, which verify software contracts on tested finite inputs without ever substituting for mathematical proof.
