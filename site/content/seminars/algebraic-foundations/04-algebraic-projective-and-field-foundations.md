---
id: "algebraic-projective-and-field-foundations"
sequence_total: 3
sequence_index: 1
sequence_title: "Parton Gauge Theory & Effective Actions"
sequence_group: "parton-gauge-and-field-foundations"
topic_code: "FND-201"
track_id: "algebraic-foundations"
title: "Parton Counting & Projective Symmetries"
subtitle: "Majorana flavor counting, Cartan weight multiplicities, $\\mathrm{Spin}(M) \\to \\mathrm{SO}(M) \\to \\mathrm{PSO}(M)$ centers, Wen's PSGs, and Abelian vs. non-Abelian anyons"
revised_at: "2026-12-08"
order: 40
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/QSL-Algebraic-Projective-Foundations.pdf"
prerequisites: ""
legacy_redirect_from: "seminars/non-integrable-kitaev-layer/algebraic-projective-and-field-foundations.html"
conventions: "Natural units $\\hbar = k_B = 1$; finite graph $\\Lambda = (V, E)$ with $N = |V|$ sites; microscopic spin-$S$ operators $[S_j^a, S_k^b] = i\\,\\delta_{jk}\\epsilon_{abc} S_j^c$ on $\\mathcal{H}_{\\mathrm{spin}} = (\\mathbb{C}^{2S+1})^{\\otimes N}$; $M$ Hermitian Majoranas per site $\\{\\gamma_j^\\mu, \\gamma_k^\\nu\\} = 2\\delta_{jk}\\delta^{\\mu\\nu}\\mathbf{1}$ generating $\\mathrm{Cl}_{MN,0}(\\mathbb{R})$."
related_modules:
  - "gutzwiller-projection-and-2pi-actions"
  - "finite-lattice-rigor-and-benchmarks"
  - "majorana-spin-representation-theory"
  - "scmft-part1-so4-spin-representations"
source_links:
  - label: "Wen (2002), Phys. Rev. B 65, 165113"
    url: "https://arxiv.org/abs/cond-mat/0107071"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Ma (2023), Phys. Rev. Lett. 130, 156701"
    url: "https://arxiv.org/abs/2212.00053"
  - label: "Schaden & Reuther (2023), Phys. Rev. Research 5, 023067"
    url: "https://arxiv.org/abs/2212.07837"
tags:
  - "quantum-spin-liquids"
  - "representation-theory"
  - "projective-symmetry-groups"
  - "category-theory"
keywords:
  - "Majorana partons"
  - "Projective Symmetry Group"
  - "braided anyon categories"
  - "Cartan multiplicity"
  - "PSO(2n) trivial center"
figures:
  - src: "../../assets/img/seminars/cover-fnd-parton-gauge.svg"
    alt: "Minimalist warm-vellum triptych showing two non-contractible torus Wilson loops on a honeycomb patch, a Gutzwiller projection funnel filtering unphysical ghost states, and a closed 2PI skeleton loop with three Kitaev interaction rungs."
    caption: "Parton gauge structure and topological sectors: at left, a solid sage arrow and a dashed cobalt arrow wind along the two non-contractible cycles of a dashed periodic honeycomb torus, encoding global $\\mathbb{Z}_2$ holonomies and Wen's projective symmetry twists; at center, dashed sage projection rays map the enlarged pale-sage Fock disk onto the charcoal-outlined physical spin subspace (red, green, blue dots) while filtering out unphysical mirror states (open dashed circles); at right, a closed sage loop crossed by red, green, and blue interaction rungs depicts the Fierz-symmetric $2\\mathrm{PI}$ skeleton."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qsl-functorial-projection-and-howe.svg"
    alt: "Three-panel overview of constrained Majorana parton kinematics: (a) split short exact *-algebra sequence modulo unphysical mirror states, (b) Clifford-Howe flavor counting su(2) into so(M), and (c) orthogonal Grassmannian OGr(2N, 4N) versus physical subspace geometry."
    caption: "Constrained Majorana parton kinematics across the sequence: panel (b) summarizes the Clifford–Howe flavor counting $\\mathfrak{su}(2)_{\\mathrm{spin}} \\hookrightarrow \\mathfrak{so}(M)$ and centralizer gauge algebras derived in Section 2 and Appendix A of this module, while panels (a) (split $*$-algebra compression modulo unphysical mirror states $\\mathcal{I}_{\\mathrm{unphys}}$) and (c) (unprojected Gaussian states on $\\mathrm{OGr}(2N, 4N)$ and zero-weight ghosts) bridge directly forward to Part 2 (Gutzwiller Projection & Effective Actions)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Three-part foundation linking Majorana flavor counting and projective symmetries to physical Gutzwiller projection, two-particle-irreducible effective actions, and finite-lattice rigor."
glossary_terms:
  - "majorana-clifford"
  - "projective-symmetry-group"
  - "gutzwiller-projection"
  - "su2-so3-representations"
  - "z2-vison"
  - "chern-topology-sixteenfold-way"
  - "plucker-whitney-graphs"
  - "mott-insulators-local-moments"
---

Every parton rewriting $\widehat{H}$ on an enlarged Fock space $\mathcal{F}_\Lambda$ built via the physical embedding isometry $\iota: \mathcal{H}_{\mathrm{spin}} = (\mathbb{C}^{2S+1})^{\otimes N} \hookrightarrow \mathcal{F}_\Lambda$ and its projector $P_G = \iota\iota^\dagger$ yields identical exact physics whenever $\iota^\dagger \widehat{H}\iota = H$. Yet as soon as mean-field theory or finite-cluster numerics relax $P_G$, the Majorana flavor count $M$ per site, the center of the covering group $\mathrm{Spin}(M) \twoheadrightarrow \mathrm{SO}(M) \twoheadrightarrow \mathrm{PSO}(M)$, and the projective symmetry group ($\mathrm{PSG}$) dictate which spin sectors, anyons, and gauge fluctuations enter the approximation.

## 1. Two guiding traditions: emergent gauge physics and honest finite lattices {#two-traditions}

A single spin-$S$ atom at lattice site $j$ occupies a $(2S+1)$-dimensional Hilbert space $\mathcal{H}_{\mathrm{spin},j} \cong \mathbb{C}^{2S+1}$. Inside such a small space, a spin flip simply rotates the local dipole; there is not enough internal room for a spin excitation to break into independently moving fractional pieces such as neutral fermions (*spinons*) and emergent magnetic fluxes (*visons*).

To reveal fractionalized quasiparticles cleanly, parton theory embeds each physical spin space inside a larger fermionic or Majorana Fock space $\mathcal{F}_j$:

$$
\iota_j : \mathcal{H}_{\mathrm{spin},j} \hookrightarrow \mathcal{F}_j,
\qquad
P_{+,j} = \iota_j \iota_j^\dagger,
\qquad
P_G = \prod_{j\in V} P_{+,j}.
$$

Here $P_{+,j}$ is the local **physical projector** picking out the true spin-$S$ states inside the enlarged room $\mathcal{F}_j$, and $P_G$ is the **global Gutzwiller projector** enforcing that physical condition on every site of an $N$-site lattice simultaneously (**[Definition]**).

Two complementary traditions keep this construction anchored to reality:

- **Xiao-Gang Wen's emergent gauge and projective framework:** Once spins split into partons, microscopic crystal symmetries (translations, rotations, time reversal) need only be preserved modulo local gauge transformations. Those projective twisting rules—**Projective Symmetry Groups (PSGs)**—act like a fingerprint separating distinct quantum spin liquids that look identical under conventional Landau order parameters, while fixing the braiding and statistics of emergent anyons.
- **Hal Tasaki and Masaki Oshikawa's finite-lattice rigor:** Thermodynamic claims about fractionalization, gaplessness, and topological degeneracy can easily mislead if extrapolated blindly from infinite-lattice mean-field sketches. Checking exact identities on finite periodic clusters, keeping boundary twists explicit, and separating genuine proofs from finite-size heuristics prevents mathematical artifacts from masquerading as new phases.

## 2. Counting Majorana flavours: allowed spins, missing sectors, and emergent gauge symmetries {#parton-counting-and-gauge}

<details class="tufte-sidenote" id="sn-fnd201-plucker-whitney" markdown="1">
<summary>Wiki note · Plücker bivectors &amp; Whitney $K_3 \leftrightarrow K_{1,3}$ graphs</summary>

Quadratic Majorana spin bilinears live in $\Lambda^2\mathbb{R}^M \simeq \mathfrak{so}(M)$, where Plücker simplicity ($\omega \wedge \omega = 0$) and Whitney's triangle-versus-claw line-graph duality separate factorizable bond couplings from obstructed multi-spin blocks. <span class="glossary-wiki-planned" data-glossary-term="plucker-whitney-graphs" data-wiki-slug="plucker-simple-bivectors-and-whitney-graphs">Concept Wiki note planned</span>

</details>

Instead of ordinary complex fermions, it is often natural to split each lattice site into $M$ Hermitian **Majorana operators** $\gamma_j^1, \dots, \gamma_j^M$ obeying $\{\gamma_j^\mu, \gamma_k^\nu\} = 2\delta_{jk}\delta^{\mu\nu}\mathbf{1}$ (real and imaginary halves of complex fermions). Every pair of Majoranas builds one local two-level qubit ($\mathbb{C}^2$), so $M$ Majoranas per site span a local Hilbert space of dimension $2^{\lfloor M/2\rfloor}$.

Treating bilinear Majorana combinations as spin operators places sharp, unavoidable constraints on what physics can emerge (**[Theorem]**):

- **Only two pure spin-$1/2$ constructions exist:** If we demand that no spurious higher-spin states ($S \ge 1$) appear anywhere in the local parton space, representation theory leaves **only two** minimal Majorana choices. Taking $M = 3$ Majoranas gives a two-dimensional spinor space matching spin-$1/2$ directly with no continuous gauge symmetry ($\mathbb{Z}_2$ parity only). Taking $M = 4$ Majoranas—the Kitaev–Abrikosov representation—doubles the local space to four states: two physical spin-$1/2$ states ($D_j = +1$) and two unphysical "mirror" states ($D_j = -1$) swapped by an emergent $\mathrm{SU}(2)$ gauge symmetry.
- **Why "missing spin sectors" appear at higher spin:** On an $M = 8$ spin-$3/2$ embedding built from an irreducible $8$-component representation, pairing Majoranas builds a $16$-dimensional local space. Counting states level by level via Cartan weight subtraction (Appendix A) proves that those $16$ states split strictly into one $S=2$ quintuplet ($5$ states), two $S=3/2$ quartets ($8$ states), and three $S=0$ singlets ($3$ states)—with **zero** $S=1$ dipolar triplets and **zero** $S=1/2$ doublets.
- **Half-integer vs. integer spin from composite spinons:** Alternatively, stacking $2S$ parallel copies of Kitaev's $4$-Majorana quartet ($M = 8S$, Ma 2023) carries an automatic $\mathrm{O}(2S)$ flavour gauge symmetry. Forming a gauge-neutral composite parton $\Gamma^\mu \propto \prod_{f=1}^{2S}\gamma_f^\mu$ out of all $2S$ flavours flips the exchange sign once for every pair of flavours:

$$
\Gamma^\mu \Gamma^\nu = (-1)^{2S}\,\Gamma^\nu \Gamma^\mu \qquad (\mu \neq \nu).
$$

This single sign explains a striking physical divide: for **half-integer spin** ($S = 1/2, 3/2, \dots$), $(-1)^{2S} = -1$, so the surviving gauge-neutral quasiparticles are anticommuting **fermionic** spinons protected by $\mathbb{Z}_2$ charge parity; for **integer spin** ($S = 1, 2, \dots$), $(-1)^{2S} = +1$, turning those composites into commuting **bosons** that can condense and confine the spin liquid unless lattice projective symmetries forbid it.

## 3. Spinor minus signs, projective symmetries, and Abelian vs. non-Abelian anyons {#projective-symmetries-and-anyons}

Rotating a spin-$1/2$ state by $2\pi$ multiplies it by $-1$, whereas physical observables return unchanged. Inside a parton construction, *where* that $-1$ lives depends on whether the Majorana count $M$ per site is even or odd (**[Theorem]**).

When **$M$ is even** ($M = 4, 6, 8, \dots$), flipping the sign of every Majorana operator ($\gamma^\mu \mapsto -\gamma^\mu$) has determinant $(-1)^M = +1$. That global sign flip is a continuous rotation inside $\mathrm{SO}(M)$, forming a two-element center $\{\pm\mathbf{1}_M\} \cong \mathbb{Z}_2$ that physical spin bilinears mod out in the centerless quotient $\mathrm{PSO}(M) = \mathrm{SO}(M)/\{\pm\mathbf{1}_M\}$. By contrast, when **$M$ is odd** ($M = 3, 5, \dots$), reversing all Majorana signs has determinant $-1$—an improper reflection outside $\mathrm{SO}(M)$—so $\mathrm{PSO}(M) = \mathrm{SO}(M)$ has trivial center. Consequently, no irreducible odd-$M$ vector rotation can carry the $2\pi$ spinor minus sign natively; that minus sign resides solely in the double-covering group $\mathrm{Spin}(M)$ (whereas a reducible $M=5$ construction can still hide a spin-$1/2$ block inside four of its five components).

<details class="tufte-sidenote" id="sn-fnd201-psg" markdown="1">
<summary>Wiki note · Projective Symmetry Groups ($\mathrm{PSG}$)</summary>

Microscopic crystal and time-reversal symmetries act on parton wavefunctions only modulo the invariant gauge group $\mathcal{G}_{\mathrm{IGG}}$, classifying distinct quantum spin liquids by group extensions $H^2(G_{\mathrm{sym}}, \mathcal{G}_{\mathrm{IGG}})$. <span class="glossary-wiki-planned" data-glossary-term="projective-symmetry-group" data-wiki-slug="projective-symmetry-groups">Concept Wiki note planned</span>

</details>

Because spin observables are quadratic in partons, lattice symmetries only need to leave a mean-field Hamiltonian invariant **up to local gauge transformations**. Classifying those inequivalent gauge-dressed symmetry implementations produces **Wen's Projective Symmetry Groups ($\mathrm{PSG}$s)**: two states can share every ordinary crystal and spin-rotation symmetry yet exhibit distinct physical flux patterns ($0$-flux versus $\pi$-flux plaquettes) and distinct degeneracies in dynamic structure factors.

<details class="tufte-sidenote" id="sn-fnd201-sixteenfold-way" markdown="1">
<summary>Wiki note · Majorana Chern topology &amp; $16$-fold way</summary>

Gauging $\mathbb{Z}_2$ parity over a gapped 2D Majorana band of Chern number $\nu \in \mathbb{Z}$ fixes topological order modulo $16$: even $\nu$ yields Abelian phases, whereas odd $\nu$ binds an unpaired Majorana zero mode to every vison. <span class="glossary-wiki-planned" data-glossary-term="chern-topology-sixteenfold-way" data-wiki-slug="chern-topology-sixteenfold-way">Concept Wiki note planned</span>

</details>

Once $\mathbb{Z}_2$ gauge fluctuations deconfine over a gapped Majorana band structure characterized by an integer **Chern number** $\nu \in \mathbb{Z}$, a single integer parity dictates the topological phase of the resulting spin liquid (**[Theorem]**, Kitaev 2006):

- **Even $\nu$ (Abelian topological order):** Every $\mathbb{Z}_2$ magnetic flux (*vison*) carries trivial braiding statistics or simple mutual semion phases (for $\nu \equiv 0 \pmod 8$, the familiar toric-code excitations $\{1, e, m, \psi\}$), with no protected zero modes attached to individual fluxes.
- **Odd $\nu$ (non-Abelian Ising topological order):** Every $\pi$-flux vison binds an **unpaired Majorana zero mode** $\gamma_v$. Two visons $\sigma$ then fuse into either the vacuum $1$ or a fermion $\psi$ ($\sigma \times \sigma = 1 + \psi$), giving quantum dimension $d_\sigma = \sqrt{2}$, bulk half-integer chiral central charge $c_- = \nu/2$, and quantized thermal Hall response $\kappa_{xy}/T = (\nu/2)\,\pi k_B^2 / (6\hbar)$.

<details class="seminar-appendix-drawer" id="appendix-a-representation-and-centers" markdown="1">
<summary>Appendix A — Representation Theory, Cartan Weight Multiplicities, and Covering-Group Centers</summary>

### A.1 Real orthogonal spin embeddings and exact Cartan multiplicities

Every quadratic Majorana spin embedding on a single site is specified by a Lie-algebra homomorphism $\phi : \mathfrak{su}(2) \to \mathfrak{so}(M)$. Over $\mathbb{R}$, $\mathbb{R}^M$ decomposes orthogonally into real irreducible $\mathfrak{su}(2)$-modules $W_j^{\mathbb{R}}$ distinguished by their Frobenius–Schur indicator $\varsigma(V_j) = (-1)^{2j}$: integer-spin orthogonal blocks ($j \in \mathbb{Z}_{\ge 0}$, $\dim_{\mathbb{R}} W_j^{\mathbb{R}} = 2j+1$, $\mathrm{End}_{\mathfrak{su}(2)}(W_j^{\mathbb{R}}) \cong \mathbb{R}$) and half-integer quaternionic blocks ($k \in \mathbb{Z}_{\ge 0} + \tfrac{1}{2}$, $\dim_{\mathbb{R}} W_k^{\mathbb{R}} = 4k+2$, $W_k^{\mathbb{R}} \otimes_{\mathbb{R}} \mathbb{C} \cong V_k \oplus V_k^*$, $\mathrm{End}_{\mathfrak{su}(2)}(W_k^{\mathbb{R}}) \cong \mathbb{H}$).

Block-diagonalizing $\mathsf{J}^z = \phi(e_z)$ into $2\times 2$ blocks of positive skew-weights $m_\ell > 0$ ($\ell = 1, \dots, r$) and forming Dirac modes $c_\ell = \frac{1}{2}(\gamma^{2\ell-1} + \mathrm{i}\gamma^{2\ell})$ yields $\hat{J}^z = \frac{1}{2}\sum_{\ell=1}^r m_\ell(2c_\ell^\dagger c_\ell - \mathbf{1})$. Summing positive skew-weights proves the **highest-spin additivity law** on the $2^{\lfloor M/2\rfloor}$-dimensional spinor space $\mathcal{S}_M$:

$$
J_{\max}(\mathcal{S}_M)
= \sum_{\alpha} \frac{j_\alpha(j_\alpha + 1)}{4}
+ \sum_{\beta} \frac{\bigl(k_\beta + \tfrac{1}{2}\bigr)^2}{2}.
$$

Because every non-trivial block contributes at least $\frac{1}{2}$ (and any $j \ge 2$ or $k \ge \frac{3}{2}$ contributes $\ge \frac{3}{2}$), demanding $J_{\max} = \frac{1}{2}$ permits **uniquely two families**: **Family I** ($W_1^{\mathbb{R}} \oplus \mathbb{R}^{M-3}$, minimal $M=3$ with zero redundancy $\mathcal{S}_3 \cong V_{1/2}$) and **Family II** ($W_{1/2}^{\mathbb{R}} \oplus \mathbb{R}^{M-4}$, minimal Kitaev–Abrikosov $M=4$ with $\mathcal{S}_4 \cong V_{1/2} \oplus 2V_0$).

To extract exact spin multiplicities $m_S$ below $J_{\max}$, write $n_w \equiv \dim\ker(\hat{J}^z - w\mathbf{1})$ for the weight-$w$ multiplicity ($w \in \frac{1}{2}\mathbb{Z}_{\ge 0}$). Each $\mathrm{SU}(2)$ irrep $V_J$ contributes weight $w$ once iff $J - w \in \mathbb{Z}_{\ge 0}$, so $n_w = \sum_{r=0}^\infty m_{w+r}$ and inversion gives the exact **Cartan subtraction formula**:

$$
m_S = n_S - n_{S+1} \ge 0,
\qquad
V_S \text{ occurs in } \mathcal{S}_M \iff n_S > n_{S+1}.
$$

For the irreducible quaternionic spin-$3/2$ embedding $\mathbb{R}^8 \cong W_{3/2}^{\mathbb{R}}$ ($M = 8$), the positive skew-weights $(m_1, m_2, m_3, m_4) = (\frac{3}{2}, \frac{3}{2}, \frac{1}{2}, \frac{1}{2})$ yield $\hat{J}^z = \frac{3}{4}(\sigma_1 + \sigma_2) + \frac{1}{4}(\sigma_3 + \sigma_4)$ ($\sigma_\ell \in \{\pm 1\}$). Resolving the $16$-dimensional spinor space by chirality $\Gamma_8 = \sigma_1\sigma_2\sigma_3\sigma_4 = \pm 1$ produces $(n_2, n_1, n_0) = (1, 1, 4)$ on $\mathcal{S}_8^+$ and $(n_{3/2}, n_{1/2}) = (2, 2)$ on $\mathcal{S}_8^-$, proving

$$
\mathcal{S}_8^+ \cong V_2 \oplus 3\,V_0,
\qquad
\mathcal{S}_8^- \cong 2\,V_{3/2},
\qquad
\mathcal{S}_8 \cong V_2 \oplus 2\,V_{3/2} \oplus 3\,V_0,
$$

in which $m_1 = 1 - 1 = 0$ and $m_{1/2} = 2 - 2 = 0$ vanish identically. Simultaneously, by **Clifford–Howe duality**, the centralizer $\mathfrak{g}_{\mathrm{gauge}} \equiv \mathcal{C}_{\mathfrak{so}(M)}(\phi(\mathfrak{su}(2)))$ determines the maximal continuous gauge algebra: $\{0\}$ at $M=3$, $\mathfrak{su}(2)_R$ at $M=4$, $\{0\}$ on $W_2^{\mathbb{R}}$ ($M=5$, $\mathcal{S}_5 \cong V_{3/2}$), and $\mathfrak{so}(2S)_{\mathrm{flavor}}$ on Ma's $M = 8S$ space $(W_{1/2}^{\mathbb{R}})^{\oplus 2S}$, where the $\mathrm{SO}(2S)$-singlet composite partons $\Gamma^\mu \equiv \mathrm{i}^{S(2S-1)}\prod_{f=1}^{2S}\gamma_f^\mu$ obey $(\Gamma^\mu)^2 = \mathbf{1}$ and $\Gamma^\mu\Gamma^\nu = (-1)^{2S}\Gamma^\nu\Gamma^\mu$ ($\mu \neq \nu$).

### A.2 Covering-group centers, odd-$M$ descent, PSGs, and modular categories

Along the orthogonal covering tower $\mathrm{Spin}(M) \twoheadrightarrow \mathrm{SO}(M) \twoheadrightarrow \mathrm{PSO}(M) \equiv \mathrm{SO}(M)/Z(\mathrm{SO}(M))$:

- **Even $M = 2n \ge 4$:** Because $\det(-\mathbf{1}_{2n}) = +1$, $Z(\mathrm{SO}(2n)) = \{\pm\mathbf{1}_{2n}\} \cong \mathbb{Z}_2$. Any lift $O \in \mathrm{SO}(2n)$ of a central element of $\mathrm{PSO}(2n)$ satisfies $O R O^{-1} = \eta(R) R$ with $\eta(R) \in \{\pm 1\}$; continuity on the connected group $\mathrm{SO}(2n)$ forces $\eta(R) = \eta(\mathbf{1}_{2n}) = +1$ everywhere, so $O \in \{\pm\mathbf{1}_{2n}\}$ and therefore **$Z(\mathrm{PSO}(2n)) = \{1\}$ is trivial**. At $M=4$, $\mathrm{e}^{2\pi\mathsf{L}^z} = -\mathbf{1}_4 \in Z(\mathrm{SO}(4))$, while in $\mathrm{Spin}(4)$ one obtains $\mathrm{e}^{-2\pi\mathrm{i}\hat{L}^z} = -D$ and $\mathrm{e}^{-2\pi\mathrm{i}\hat{R}^z} = +D$.
- **Odd $M = 2n+1 \ge 3$:** Because $\det(-\mathbf{1}_{2n+1}) = -1$, $-\mathbf{1}_{2n+1} \notin \mathrm{SO}(2n+1)$, forcing $Z(\mathrm{SO}(2n+1)) = \{+\mathbf{1}_{2n+1}\}$ and $\mathrm{PSO}(2n+1) = \mathrm{SO}(2n+1)$. Every homomorphism $\mathrm{SU}(2) \to \mathrm{SO}(2n+1)$ descending to $\mathrm{SO}(3)$—and every irreducible odd-$M$ module—decomposes purely into integer-spin blocks $W_j^{\mathbb{R}}$ with nontrivial Stiefel–Whitney class $w_2 \neq 0$ in $\mathrm{Spin}(2n+1)$; reducible $\mathrm{SU}(2)$ actions can still avoid $\mathrm{SO}(3)$ descent via $W_{1/2}^{\mathbb{R}} \oplus \mathbb{R} \subset \mathbb{R}^5$ ($-\mathbf{1}_2 \mapsto \operatorname{diag}(-1,-1,-1,-1,+1) \in \mathrm{SO}(5)$).

On a lattice mean-field saddle $\mathbf{A}_0$, the Invariant Gauge Group $\mathcal{G}_{\mathrm{IGG}} \equiv \{W \in \mathcal{G}_{\mathrm{gauge}} : W\mathbf{A}_0 W^T = \mathbf{A}_0\}$ fits into Wen's group extension

$$
\begin{aligned}
1 \;\longrightarrow\; \mathcal{G}_{\mathrm{IGG}}
&\;\longrightarrow\; \mathrm{PSG}
  \;\longrightarrow\; G_{\mathrm{sym}}
  \;\longrightarrow\; 1, \\
W_{s_1}\,s_1(W_{s_2})
&= \omega(s_1, s_2)\,W_{s_1 s_2},
\end{aligned}
$$

classified by $[\omega] \in H^2(G_{\mathrm{sym}}, \mathcal{G}_{\mathrm{IGG}})$ when $\mathcal{G}_{\mathrm{IGG}}$ is Abelian; spatial reflections lift to $\mathrm{Pin}_\pm(M)$ (at $M=4$, $P_0 = \operatorname{diag}(-1,+1,+1,+1)$ exchanges $\mathsf{L}^a$ and $\mathsf{R}^a$ via $P_0\mathsf{L}^a P_0 = +\mathsf{R}^a$). Gauging $\mathcal{G}_{\mathrm{IGG}} = \mathbb{Z}_2$ over a gapped Majorana band of Chern number $\nu \in \mathbb{Z}$ produces Kitaev's $16$-fold modular tensor category classification ($\nu \bmod 16$): **even $\nu$** yields an Abelian topological order of quantum dimension $\mathcal{D} = 2$ (toric code $\mathcal{Z}(\mathrm{Vec}_{\mathbb{Z}_2})$ at $\nu \equiv 0 \pmod 8$), while **odd $\nu$** binds a Majorana zero mode to each $\pi$-flux vison, giving non-Abelian Ising anyons ($d_\sigma = \sqrt{2}$, $c_- = \nu/2$, topological spin $\theta_\sigma = \mathrm{e}^{\mathrm{i}\pi\nu/8}$).

</details>

## References {#references}

- X.-G. Wen, *Quantum orders and symmetric spin liquids*, Phys. Rev. B **65**, 165113 (2002), [arXiv:cond-mat/0107071](https://arxiv.org/abs/cond-mat/0107071).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- H. Ma, *$\mathbb{Z}_2$ spin liquids in the higher spin-$S$ Kitaev honeycomb model: An exact deconfined $\mathbb{Z}_2$ gauge structure in a nonintegrable model*, Phys. Rev. Lett. **130**, 156701 (2023), [arXiv:2212.00053](https://arxiv.org/abs/2212.00053).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes $S > 1/2$*, Phys. Rev. Research **5**, 023067 (2023), [arXiv:2212.07837](https://arxiv.org/abs/2212.07837).
