---
id: "algebraic-projective-and-field-foundations"
sequence_total: 2
sequence_index: 2
sequence_title: "Parton & Spin-Representation Foundations"
sequence_group: "parton-representation-foundations"
topic_code: "FND-102"
track_id: "algebraic-foundations"
title: "Algebraic, Projective, and Field-Theoretic Foundations of Parton Quantum Spin Liquids"
subtitle: "Why Majorana parton counting, projective symmetries, physical projection, and channel-complete effective actions govern quantum spin liquids — an intuition-first overview with self-contained technical appendices"
revised_at: "2026-12"
order: 20
module_mode: "sequence"
visible: true
evidence_status: "expository-synthesis"
pdf_url: "https://github.com/lufreitas0000/lufreitas0000.github.io/releases/download/pedagogy-monographs/QSL-Algebraic-Projective-Foundations.pdf"
prerequisites: ""
legacy_redirect_from: "seminars/non-integrable-kitaev-layer/algebraic-projective-and-field-foundations.html"
conventions: "Finite graph $\\Lambda = (V, E)$ with $N = |V|$ sites; microscopic spin-$S$ operators $[S_j^a, S_k^b] = i\\,\\delta_{jk}\\epsilon_{abc} S_j^c$ on $\\mathcal{H}_{\\mathrm{spin}} = (\\mathbb{C}^{2S+1})^{\\otimes N}$; $M$ Hermitian Majoranas per site $\\{\\gamma_j^\\mu, \\gamma_k^\\nu\\} = 2\\delta_{jk}\\delta^{\\mu\\nu}\\mathbf{1}$ generating $\\mathrm{Cl}(MN)$; Frobenius inner product $\\langle A, B\\rangle = \\mathrm{Tr}(A^T B)$ on $\\mathfrak{so}(M)$; quadratic quantization $\\hat{\\mathcal{O}}(A) = (i/4)\\gamma^T A\\gamma$."
related_modules:
  - "majorana-spin-representation-theory"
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
  - "Majorana partons"
  - "Projective Symmetry Group"
  - "braided anyon categories"
  - "Gutzwiller projection"
  - "Cartan multiplicity"
  - "PSO(2n) trivial center"
  - "2PI Luttinger-Ward functional"
  - "Tasaki-Oshikawa finite-volume rigor"
  - "Klein four-sublattice duality"
figures:
  - src: "../../assets/img/seminars/qsl-functorial-projection-and-howe.svg"
    alt: "Split short exact *-algebra sequence of constrained parton kinematics alongside Clifford-Howe commutant duality and Grassmannian vs physical subspace geometry"
    caption: "How gauge redundancy splits the enlarged parton space: (a) local physical embeddings versus global Gutzwiller projection modulo unphysical mirror states $\\mathcal{I}_{\\mathrm{unphys}}$; (b) Majorana flavour counting $\\mathfrak{su}(2)_{\\mathrm{spin}} \\hookrightarrow \\mathfrak{so}(M)$, fixing spin sectors and emergent gauge groups; (c) why unprojected mean-field states on $\\mathrm{OGr}(2N,4N)$ can satisfy average zero-gauge conditions yet vanish identically under exact projection."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qsl-projective-cohomology-and-2pi.svg"
    alt: "Orthogonal covering tower Spin(2n) -> SO(2n) -> PSO(2n) flowing into Wen's PSG extension and braided anyon categories alongside compact SU(2)R Haar projection and 1PI bias vs 2PI Luttinger-Ward resolution"
    caption: "Symmetry topology and channel-complete field theory: (a) how $2\\pi$ spinor minus signs propagate through $\\mathrm{Spin}(2n) \\twoheadrightarrow \\mathrm{SO}(2n) \\twoheadrightarrow \\mathrm{PSO}(2n)$ into Wen's Projective Symmetry Groups and Abelian vs. non-Abelian anyons; (b) why compact $\\mathrm{SU}(2)_R$ projection and two-particle-irreducible ($2\\mathrm{PI}$) self-consistency cure artificial critical-field halving and variational bound violations."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "An intuition-first overview bridging Xiao-Gang Wen's emergent gauge and projective-symmetry picture with Hal Tasaki and Masaki Oshikawa's finite-lattice rigor—explaining why Majorana flavor counting, $2\\pi$ spinor signs, physical projection, and channel-complete mean-field theory shape spin-liquid observables."
glossary_terms:
  - "majorana-clifford"
  - "projective-symmetry-group"
  - "gutzwiller-projection"
  - "gaussian-wick"
  - "two-pi-luttinger-ward"
  - "low-energy-projection"
---

Splitting a localized quantum spin into fractionalized quasiparticles ("partons") is a little like introducing vector potentials $\mathbf{A}$ in electromagnetism: the mathematical description becomes larger than the physical system itself, introducing fictitious gauge degrees of freedom alongside real magnetic fields. As long as an exact constraint removes all unphysical states at the end, gauge redundancy is a harmless bookkeeping tool. The moment we make approximations—such as decoupling interactions in mean-field theory or truncating perturbation series—those unphysical rules of engagement leak directly into predicted phase diagrams, excitation statistics, energy gaps, and magnetic susceptibilities.

This self-contained course note explains *why* those underlying structural rules matter physically, written in intuitive language for a broad physics audience across condensed matter, materials theory, and quantum information. **Sections 1–5** build physical mental images, concrete small-cluster examples, and six qualitative predictions without requiring specialist Lie-algebra or operator-algebra machinery. **Section 6 (Appendices A–D)** gathers all complete mathematical proofs, finite-cluster and continuum numerical benchmark values, and formal theorem-proving targets into expandable drawers for readers who want full technical derivations.

## 1. Two guiding traditions: emergent gauge physics and honest finite lattices {#two-traditions}

A single spin-$S$ atom at lattice site $j$ occupies a $(2S+1)$-dimensional Hilbert space $\mathcal{H}_{\mathrm{spin},j} \cong \mathbb{C}^{2S+1}$. Inside such a small space, a spin flip simply rotates the local dipole; there is not enough internal room for a spin excitation to break into independently moving fractional pieces such as neutral fermions (*spinons*) and emergent magnetic fluxes (*visons*).

To reveal fractionalized quasiparticles cleanly, parton theory embeds each physical spin space inside a larger fermionic or Majorana Fock space $\mathcal{F}_j$:

$$
\iota_j : \mathcal{H}_{\mathrm{spin},j} \hookrightarrow \mathcal{F}_j,
\qquad
P_{+,j} = \iota_j \iota_j^\dagger,
\qquad
P_G = \prod_{j\in\mathcal{V}} P_{+,j}.
$$

Here $P_{+,j}$ is the local **physical projector** picking out the true spin-$S$ states inside the enlarged room $\mathcal{F}_j$, and $P_G$ is the **global Gutzwiller projector** enforcing that physical condition on every site of an $N$-site lattice simultaneously.

Two complementary traditions keep this construction anchored to reality:

- **Xiao-Gang Wen's emergent gauge and projective framework:** Once spins split into partons, microscopic crystal symmetries (translations, rotations, time reversal) need only be preserved modulo local gauge transformations. Those projective twisting rules—**Projective Symmetry Groups (PSGs)**—act like a fingerprint separating distinct quantum spin liquids that look identical under conventional Landau order parameters, while fixing the braiding and statistics of emergent anyons.
- **Hal Tasaki and Masaki Oshikawa's finite-lattice rigor:** Thermodynamic claims about fractionalization, gaplessness, and topological degeneracy can easily mislead if extrapolated blindly from infinite-lattice mean-field sketches. Checking exact identities on finite periodic clusters, keeping boundary twists explicit, and separating genuine proofs from finite-size heuristics prevents mathematical artifacts from masquerading as new phases.

## 2. Counting Majorana flavours: allowed spins, missing sectors, and emergent gauge symmetries {#parton-counting-and-gauge}

Instead of ordinary complex fermions, it is often natural to split each lattice site into $M$ Hermitian **Majorana operators** $\gamma_j^1, \dots, \gamma_j^M$ obeying $\{\gamma_j^\mu, \gamma_k^\nu\} = 2\delta_{jk}\delta^{\mu\nu}\mathbf{1}$ (just real and imaginary halves of complex fermions). Every pair of Majoranas builds one local two-level qubit ($\mathbb{C}^2$), so $M$ Majoranas per site span a local Hilbert space of dimension $2^{\lfloor M/2\rfloor}$.

Treating bilinear Majorana combinations as spin operators places sharp, unavoidable constraints on what physics can emerge:

- **Only two pure spin-$1/2$ constructions exist:** If we demand that no spurious higher-spin states ($S \ge 1$) appear anywhere in the local parton space, representation theory leaves **only two** minimal Majorana choices. Taking $M = 3$ Majoranas gives a two-dimensional spinor space matching spin-$1/2$ directly with no continuous gauge symmetry ($\mathbb{Z}_2$ parity only). Taking $M = 4$ Majoranas—the Kitaev–Abrikosov representation—doubles the local space to four states: two physical spin-$1/2$ states ($D_j = +1$) and two unphysical "mirror" states ($D_j = -1$) swapped by an emergent $\mathrm{SU}(2)$ gauge symmetry.
- **Why "missing spin sectors" appear at higher spin:** On an $M = 8$ spin-$3/2$ embedding built from an irreducible $8$-component representation, pairing Majoranas builds a $16$-dimensional local space. Naively knowing that the highest reachable total spin is $S_{\max} = 2$ might suggest every integer and half-integer spin up to $2$ shows up inside those $16$ states. Counting states level by level (Appendix A) proves otherwise: the $16$ states split strictly into one $S=2$ quintuplet ($5$ states), two $S=3/2$ quartets ($8$ states), and three $S=0$ singlets ($3$ states)—with **zero** $S=1$ dipolar triplets and **zero** $S=1/2$ doublets!
- **Half-integer vs. integer spin from composite spinons:** Alternatively, one can build spin $S$ by stacking $2S$ parallel copies of Kitaev's $4$-Majorana quartet ($M = 8S$, Han Ma's construction), which carries an automatic $\mathrm{O}(2S)$ flavour gauge symmetry. Forming a gauge-neutral composite ("giant") parton $\Gamma^\mu \propto \prod_{f=1}^{2S}\gamma_f^\mu$ out of all $2S$ flavours flips the exchange sign once for every pair of flavours:

$$
\Gamma^\mu \Gamma^\nu = (-1)^{2S}\,\Gamma^\nu \Gamma^\mu \qquad (\mu \neq \nu).
$$

This single sign explains a striking physical divide: for **half-integer spin** ($S = 1/2, 3/2, \dots$), $(-1)^{2S} = -1$, so the surviving gauge-neutral quasiparticles are anticommuting **fermionic** spinons protected by $\mathbb{Z}_2$ charge parity; for **integer spin** ($S = 1, 2, \dots$), $(-1)^{2S} = +1$, turning those composites into commuting **bosons** that can smoothly condense and confine the spin liquid unless lattice projective symmetries forbid it.

## 3. Spinor minus signs, projective symmetries, and Abelian vs. non-Abelian anyons {#projective-symmetries-and-anyons}

Every student of quantum mechanics learns that rotating a spin-$1/2$ particle by $2\pi$ multiplies its state by $-1$, whereas physical observables such as spin expectation values return unchanged. Inside a parton construction, *where* that $-1$ lives depends dramatically on whether the Majorana count $M$ per site is even or odd.

When **$M$ is even** ($M = 4, 6, 8, \dots$), flipping the sign of every Majorana operator ($\gamma^\mu \mapsto -\gamma^\mu$) has determinant $(-1)^M = +1$. That global sign flip is a genuine continuous rotation inside $\mathrm{SO}(M)$, forming a two-element center $\{\pm\mathbf{1}_M\} \cong \mathbb{Z}_2$ that physical spin bilinears immediately mod out in the centerless quotient $\mathrm{PSO}(M) = \mathrm{SO}(M)/\{\pm\mathbf{1}_M\}$. By contrast, when **$M$ is odd** ($M = 3, 5, \dots$), reversing all Majorana signs has determinant $-1$—an improper reflection outside $\mathrm{SO}(M)$—so $\mathrm{PSO}(M) = \mathrm{SO}(M)$ has trivial center. Consequently, no irreducible odd-$M$ vector rotation can carry the $2\pi$ spinor minus sign natively; that minus sign resides solely in the double-covering quantum group $\mathrm{Spin}(M)$ (whereas a *reducible* $M=5$ construction can still hide a spin-$1/2$ block inside four of its five components).

Because spin observables are quadratic in partons, lattice symmetries only need to leave a mean-field Hamiltonian invariant **up to local gauge transformations**. Classifying those inequivalent gauge-dressed symmetry implementations produces **Wen's Projective Symmetry Groups ($\mathrm{PSG}$s)**: two states can share every ordinary crystal and spin-rotation symmetry yet exhibit distinct physical flux patterns (such as $0$-flux versus $\pi$-flux plaquettes) and distinct degeneracies in dynamic structure factors.

Once $\mathbb{Z}_2$ gauge fluctuations deconfine over a gapped Majorana band structure characterized by an integer **Chern number** $\nu \in \mathbb{Z}$, a single integer parity dictates the topological phase of the resulting spin liquid:

- **Even $\nu$ (Abelian topological order):** Every $\mathbb{Z}_2$ magnetic flux (*vison*) carries trivial braiding statistics or simple mutual semion phases (for $\nu \equiv 0 \pmod 8$, the familiar toric-code excitations $\{1, e, m, \psi\}$), with no protected topologically degenerate zero modes attached to individual fluxes.
- **Odd $\nu$ (non-Abelian Ising topological order):** Every $\pi$-flux vison binds an **unpaired Majorana zero mode** $\gamma_v$. Two visons $\sigma$ then fuse into either the vacuum $1$ or a fermion $\psi$ ($\sigma \times \sigma = 1 + \psi$), giving quantum dimension $d_\sigma = \sqrt{2}$, bulk half-integer chiral central charge $c_- = \nu/2$, and quantized thermal Hall response $\kappa_{xy}/T = (\nu/2)\,\pi k_B^2 / (6\hbar)$.

## 4. Physical projection vs. "ghost" states, and why channel-complete mean-field theory matters {#projection-ghosts-and-channels}

In textbooks, Kitaev's parton substitution is often written casually as $\sigma_j^a \mapsto \mathrm{i}\gamma_j^a\gamma_j^0$ followed by projecting onto $D_j = +1$ at the end. For the *exact* integrable Kitaev model, that shortcut works seamlessly because every link variable commutes with the Hamiltonian. Away from integrability (with Heisenberg $J$, off-diagonal $\Gamma$, or magnetic fields $\mathbf{h}$), approximate Gaussian mean-field states spread across the entire enlarged space—including the unphysical mirror $D_j = -1$—and two sharp pitfalls emerge.

First, **an average gauge constraint does not guarantee physical weight**. Two different Majorana rewritings of the exact same spin operator—say Kitaev's single-pair $\hat{L}_j^a - \hat{R}_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$ versus the purely physical-sector lift $\hat{L}_j^a$—act identically on real spin states ($D_j = +1$) yet differ on unphysical mirror sectors ($D_j = -1$). When we restrict variational wavefunctions to free-fermion Gaussian states (Wick-factorizing states) and only enforce the average Lagrange condition $\langle\hat{\mathbf{R}}_j\rangle = \mathbf{0}$, two striking failures occur (proved explicitly in Appendix B):

1. *Exact spin singlets fall outside all free-fermion states:* Even on a simple two-spin antiferromagnetic Heisenberg dimer ($\mathbf{S}_1\cdot\mathbf{S}_2$), the exact singlet has zero magnetization and zero parity-preserving single-Majorana hopping, so *every* two-point Majorana correlation vanishes ($\Omega \equiv 0$) while spin correlations remain maximal ($\langle\sigma_1^z\sigma_2^z\rangle = -1$).
2. *Zero-weight "ghost" states survive average constraints:* On a four-site pair of dimers, one can construct a pure Gaussian state satisfying average gauge neutrality $\langle\hat{\mathbf{R}}_j\rangle = \mathbf{0}$ on every site and overall even fermion parity, while locking each dimer into opposite local parities ($D_1 D_2 = -1$) so that exact Gutzwiller projection annihilates the state completely ($P_G|\Psi_\Omega\rangle = 0$)!

Second, **naive single-channel Hubbard–Stratonovich decoupling breaks variational bounds**. Any four-Majorana spin interaction $g(\mathrm{i}AB)(\mathrm{i}CD)$ simultaneously encodes three competing physical pairings—direct magnetic Weiss exchange ($D$), spin-liquid bond hopping ($F_1$), and cross-flavour mixing ($F_2$):

$$
(\mathrm{i}AB)(\mathrm{i}CD)
= \alpha_D\,(\mathrm{i}AB)(\mathrm{i}CD)
- \alpha_{F_1}\,(\mathrm{i}AC)(\mathrm{i}BD)
+ \alpha_{F_2}\,(\mathrm{i}AD)(\mathrm{i}BC),
\qquad
\alpha_D + \alpha_{F_1} + \alpha_{F_2} = 1.
$$

In a static one-particle-irreducible ($1\mathrm{PI}$) auxiliary-field saddle approximation, choosing the split parameter $\alpha_D$ arbitrarily biases magnetic order against fractionalized spin liquids, artificially cuts the critical Zeeman field of a two-spin Kitaev dimer in half ($h_c^{\mathrm{1PI,sym}} = K/4$ versus the exact $K/2$), and pushes polarized variational energies *below* the exact ground-state energy! Moving to a **two-particle-irreducible ($2\mathrm{PI}$) Luttinger–Ward** description—equivalently, full Hartree–Fock–Bogoliubov Gaussian variation—retains every Fierz channel symmetrically with weight $(1, 1, 1)$, restores strict Rayleigh–Ritz upper bounds, and guarantees that dynamical RPA stability agrees with the true curvature of the variational free energy (Appendix C).

## 5. Finite-size traps, magnetic supercells, virtual visons, and six physical predictions {#finite-lattices-and-predictions}

Following Tasaki and Oshikawa's insistence on honest finite lattices connects these abstract constraints directly to concrete simulations and real experiments:

- **Finite-torus parity twists:** On any periodic $L_1 \times L_2$ honeycomb torus, physical projection $\prod_j D_j = +1$ locks the product of all $\mathbb{Z}_2$ link signs directly to the fermionic parity of the itinerant Majorana sea. Changing boundary conditions flips which states survive projection: on an $8$-site $2\times 2$ periodic torus, the lowest naive periodic Majorana vacuum is unphysical ($P_G|\Psi_{\mathrm{G}}\rangle = 0$) and has zero physical overlap until boundary conditions are twisted, while true four-fold topological torus degeneracy only stabilizes exponentially as $L \to \infty$.
- **Unbiased magnetic supercells:** Khaliullin's four-sublattice spin rotation maps Zigzag and Stripy magnetic orders onto ordinary ferromagnets and Néel antiferromagnets. Because that duality maps lattice vectors onto the four-element Klein group $K_4 \cong \mathbb{Z}_2 \times \mathbb{Z}_2$, its invariant translation lattice is $2\mathcal{L}$—requiring at least an **$8$-site $2\times 2$ honeycomb supercell** so that $x$-, $y$-, and $z$-bond orders compete on equal footing. A $4$-site rectangular supercell locks $x$ and $y$ bond parities together and distorts magnetic phase boundaries.
- **Soft physical two-vison pairs vs. rigid auxiliary gauge dimers:** In a weak $[111]$ magnetic field, flipping an actual physical spin creates two soft $\mathbb{Z}_2$ visons across an excitation threshold $\Delta_{2v} \approx 0.263\,|K_{\mathrm{Pauli}}|$ (in Pauli units $\sigma_i^a = 2S_i^a$). Unprojected KKT mean-field theory freezes the gauge Majoranas into rigid, immobile bond dimers nearly eight times stiffer ($2E_g \approx 2.100\,|K_{\mathrm{Pauli}}|$)—artificially stiffening zero-field spin susceptibility by roughly a factor of $5$ and suppressing the cubic chiral Dirac gap $\propto |h_x h_y h_z|/K^2$ by two orders of magnitude relative to exact many-body two-vison perturbation theory!

Together, Sections 1–5 yield **six parameter-free physical predictions** before launching any large-scale simulation:

1. **No spurious local spin-$1$ dipoles in $M = 8$ symplectic spin-$3/2$ liquids:** Because $m_1 = 0$ inside the $16$-state $W_{3/2}^{\mathbb{R}}$ module, unprojected gauge fluctuations cannot contaminate spin-$3/2$ mean-field states with fake local $S = 1$ dipolar triplets—leakage enters strictly as scalar spin singlets ($3\,V_0$).
2. **Half-integer vs. integer-$S$ spinon stability:** In stacked $M = 8S$ parton constructions, half-integer-$S$ magnets host fermionic gauge-neutral spinons protected against direct condensation, whereas integer-$S$ counterparts yield commuting bosonic composites prone to Higgs confinement unless lattice projective symmetries ($\mathrm{PSG}$ cohomology) protect fractionalization.
3. **Topologically protected $E = 0$ core modes in vison–vortex hybrids:** Coupling one unpaired Majorana mode $\gamma_v$ from an odd-$\nu$ chiral spin-liquid vison to $N_{\mathrm{core}}$ Caroli–de Gennes–Matricon vortex core states ($2N_{\mathrm{core}}$ real Majoranas) inside an adjacent conventional $s$-wave superconductor produces an *odd*-dimensional antisymmetric Hamiltonian matrix of size $2N_{\mathrm{core}} + 1$. Because every odd-dimensional skew-symmetric matrix has vanishing determinant, an exact zero-energy Majorana mode survives to all orders in coupling—unlike even-dimensional $2N_{\mathrm{core}} + 2$ chiral $p+\mathrm{i}p$ hybrids.
4. **Systematic stiffening of flux-violating perturbations in unprojected KKT sc-MFT:** Whenever a perturbation creates $\mathbb{Z}_2$ visons across $\Delta_{2v} > 0$, replacing dynamical vison pairs with rigid static gauge dimers ($2E_g \gg \Delta_{2v}$) artificially stiffens the spin response, underestimating static spin susceptibility and weak-field cubic chiral Dirac gaps relative to Gutzwiller-projected and exact Feshbach theory.
5. **Channel completeness for thermodynamic spinodals:** Any RPA susceptibility or spinodal stability calculation that omits exchange (Fock) or pairing Fierz channels misplaces magnetic and spin-liquid transition boundaries relative to the true curvature of the variational free energy.
6. **Minimal $8$-site $2\times 2$ periodicity for isotropic Kitaev magnetism:** Unbiased variational comparisons between $x$-, $y$-, and $z$-oriented Zigzag and Stripy orders require at least a $2\times 2$ ($8$-site) supercell; $4$-site rectangular unit cells violate Klein symmetry on $(x, y)$ bonds.

## 6. Technical appendices: mathematical proofs, numerical benchmarks, and formalization {#technical-appendices}

Readers seeking complete operator-algebraic, group-theoretic, and functional-integral proofs—along with exact finite-cluster/continuum numerical benchmark anchors and machine-checked Lean 4 formalization targets—can expand Appendices A–D below.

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

in which $m_1 = 1 - 1 = 0$ and $m_{1/2} = 2 - 2 = 0$ vanish identically. Simultaneously, by **Clifford–Howe duality**, the centralizer $\mathfrak{g}_{\mathrm{gauge}} \equiv \mathcal{C}_{\mathfrak{so}(M)}(\phi(\mathfrak{su}(2)))$ determines the maximal continuous gauge algebra: $\{0\}$ at $M=3$, $\mathfrak{su}(2)_R$ at $M=4$, $\{0\}$ on $W_2^{\mathbb{R}}$ ($M=5$, $\mathcal{S}_5 \cong V_{3/2}$), and $\mathfrak{so}(2S)_{\mathrm{flavor}}$ on Han Ma's $M = 8S$ space $(W_{1/2}^{\mathbb{R}})^{\oplus 2S}$, where the $\mathrm{SO}(2S)$-singlet composite partons $\Gamma^\mu \equiv \mathrm{i}^{S(2S-1)}\prod_{f=1}^{2S}\gamma_f^\mu$ obey $(\Gamma^\mu)^2 = \mathbf{1}$ and $\Gamma^\mu\Gamma^\nu = (-1)^{(2S)^2}\Gamma^\nu\Gamma^\mu = (-1)^{2S}\Gamma^\nu\Gamma^\mu$ ($\mu \neq \nu$).

### A.2 Covering-group centers, odd-$M$ descent, PSGs, and modular categories

Along the orthogonal covering tower $\mathrm{Spin}(M) \twoheadrightarrow \mathrm{SO}(M) \twoheadrightarrow \mathrm{PSO}(M) \equiv \mathrm{SO}(M)/Z(\mathrm{SO}(M))$:

- **Even $M = 2n \ge 4$:** Because $\det(-\mathbf{1}_{2n}) = +1$, $Z(\mathrm{SO}(2n)) = \{\pm\mathbf{1}_{2n}\} \cong \mathbb{Z}_2$. Any lift $O \in \mathrm{SO}(2n)$ of a central element of $\mathrm{PSO}(2n)$ satisfies $O R O^{-1} = \eta(R) R$ with $\eta(R) \in \{\pm 1\}$; continuity on the connected group $\mathrm{SO}(2n)$ forces $\eta(R) = \eta(\mathbf{1}_{2n}) = +1$ everywhere, so $O \in \{\pm\mathbf{1}_{2n}\}$ and therefore **$Z(\mathrm{PSO}(2n)) = \{1\}$ is trivial**. At $M=4$, $\mathrm{e}^{2\pi\mathsf{L}^z} = -\mathbf{1}_4 \in Z(\mathrm{SO}(4))$, while in $\mathrm{Spin}(4)$ one obtains $\mathrm{e}^{-2\pi\mathrm{i}\hat{L}^z} = -D$ and $\mathrm{e}^{-2\pi\mathrm{i}\hat{R}^z} = +D$.
- **Odd $M = 2n+1 \ge 3$:** Because $\det(-\mathbf{1}_{2n+1}) = -1$, $-\mathbf{1}_{2n+1} \notin \mathrm{SO}(2n+1)$, forcing $Z(\mathrm{SO}(2n+1)) = \{+\mathbf{1}_{2n+1}\}$ and $\mathrm{PSO}(2n+1) = \mathrm{SO}(2n+1)$. Every homomorphism $\mathrm{SU}(2) \to \mathrm{SO}(2n+1)$ descending to $\mathrm{SO}(3)$—and every irreducible odd-$M$ module—decomposes purely into integer-spin blocks $W_j^{\mathbb{R}}$ with nontrivial Stiefel–Whitney class $w_2 \neq 0$ in $\mathrm{Spin}(2n+1)$; reducible $\mathrm{SU}(2)$ actions can still avoid $\mathrm{SO}(3)$ descent via $W_{1/2}^{\mathbb{R}} \oplus \mathbb{R} \subset \mathbb{R}^5$ ($-\mathbf{1}_2 \mapsto \operatorname{diag}(-1,-1,-1,-1,+1) \in \mathrm{SO}(5)$).

On a lattice mean-field saddle $\mathbf{A}_0$, the Invariant Gauge Group $\mathcal{G}_{\mathrm{IGG}} \equiv \{W \in \mathcal{G}_{\mathrm{gauge}} : W\mathbf{A}_0 W^T = \mathbf{A}_0\}$ fits into Wen's group extension

$$
1 \;\longrightarrow\; \mathcal{G}_{\mathrm{IGG}} \;\longrightarrow\; \mathrm{PSG} \;\longrightarrow\; G_{\mathrm{sym}} \;\longrightarrow\; 1,
\qquad
W_{s_1}\,s_1(W_{s_2}) = \omega(s_1, s_2)\,W_{s_1 s_2},
$$

classified by $[\omega] \in H^2(G_{\mathrm{sym}}, \mathcal{G}_{\mathrm{IGG}})$ when $\mathcal{G}_{\mathrm{IGG}}$ is Abelian; spatial reflections lift to $\mathrm{Pin}_\pm(M)$ (at $M=4$, $P_0 = \operatorname{diag}(-1,+1,+1,+1)$ exchanges $\mathsf{L}^a$ and $\mathsf{R}^a$ via $P_0\mathsf{L}^a P_0 = +\mathsf{R}^a$). Gauging $\mathcal{G}_{\mathrm{IGG}} = \mathbb{Z}_2$ over a gapped Majorana band of Chern number $\nu \in \mathbb{Z}$ produces Kitaev's $16$-fold modular tensor category classification ($\nu \bmod 16$): **even $\nu$** yields an Abelian topological order of quantum dimension $\mathcal{D} = 2$ (toric code $\mathcal{Z}(\mathrm{Vec}_{\mathbb{Z}_2})$ at $\nu \equiv 0 \pmod 8$), while **odd $\nu$** binds a Majorana zero mode to each $\pi$-flux vison, giving non-Abelian Ising anyons ($d_\sigma = \sqrt{2}$, $c_- = \nu/2$, topological spin $\theta_\sigma = \mathrm{e}^{\mathrm{i}\pi\nu/8}$).

</details>

<details class="seminar-appendix-drawer" id="appendix-b-functorial-kinematics" markdown="1">
<summary>Appendix B — Functorial *-Algebra Compression, Operator Lifts, and Zero-Weight Ghost Proof</summary>

### B.1 Split short exact $*$-algebra sequence and global vs. local lifts

At $M = 4$ with $\gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T$ and $D_j = \gamma_j^x\gamma_j^y\gamma_j^z\gamma_j^0$, Hodge duality $\star$ splits $\mathfrak{so}(4) = \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ into orthonormal self-dual ($\hat{L}_j^a$) and anti-self-dual ($\hat{R}_j^a$) ideals. Gauge-invariant even Majorana observables form the local-parity commutant $\mathcal{B}_{\mathrm{inv}} \equiv \{\widehat{X} \in \mathrm{C}\ell^{\mathrm{even}}(4N) : [D_j, \widehat{X}] = 0\;\forall j\}$, in which $P_G = \prod_{j\in\mathcal{V}} P_{+,j}$ is central.

The global isometry $\iota : \mathcal{H}_{\mathrm{spin}} \hookrightarrow \mathcal{F}_\Lambda$ induces a unital surjective $*$-algebra homomorphism $\mathcal{C}_\iota(\widehat{X}) \equiv \iota^\dagger\widehat{X}\iota$ and a non-unital injective splitting $\pi_+(X) \equiv \iota X\iota^\dagger$, giving the **split short exact sequence of $*$-algebras**:

$$
0 \;\longrightarrow\; \mathcal{I}_{\mathrm{unphys}} \;\longrightarrow\; \mathcal{B}_{\mathrm{inv}} \;\stackrel{\mathcal{C}_\iota}{\longrightarrow}\; \mathcal{A}_{\mathrm{spin}} \;\longrightarrow\; 0,
\qquad
\mathcal{B}_{\mathrm{inv}} = \pi_+(\mathcal{A}_{\mathrm{spin}}) \oplus \mathcal{I}_{\mathrm{unphys}},
$$

where $\mathcal{I}_{\mathrm{unphys}} \equiv \ker\mathcal{C}_\iota = (\mathbf{1} - P_G)\mathcal{B}_{\mathrm{inv}}$. For $N \ge 2$, the local canonical lift at vertex $j$ is $\pi_{+,j}(S_j^a) = \hat{L}_j^a$, whereas the global canonical embedding is $\pi_+(S_j^a) = \hat{L}_j^a P_G = \hat{L}_j^a \prod_{k \neq j} P_{+,k}$, differing by $\hat{L}_j^a(\mathbf{1} - P_G) \in \mathcal{I}_{\mathrm{unphys}} \setminus \{0\}$. Within $\mathfrak{so}(4)$, $\mathsf{L}^a + \sum_b C^{ab}\mathsf{R}^b$ defines an exact Lie-algebra homomorphism iff $\operatorname{cof}(C) = C \iff C \in \{0\} \cup \mathrm{SO}(3)$; Kitaev's single-pair lift $C = -\mathbf{1}_3$ ($\hat{L}_j^a - \hat{R}_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$) acts on $\mathcal{F}_-$ as $-\hat{R}^a$ while guaranteeing $(\hat{L}_j^a - \hat{R}_j^a)^2 = \frac{1}{4}\mathbf{1}$.

### B.2 Analytical Gaussian singlet obstruction and $N = 4$ zero-weight ghost witness

On the pure Gaussian manifold $\mathrm{OGr}(2N, 4N) = \{\Omega \in \mathfrak{so}(4N) : \Omega^2 = -\mathbf{1}_{4N}\}$, two exact analytical witnesses establish why linear neutrality $\langle\hat{\mathbf{R}}_j\rangle_\Omega = \mathbf{0}$ is strictly weaker than $P_G|\Psi_\Omega\rangle \neq 0$:

1. **Exact singlet vanishing covariance:** On the embedded $N=2$ spin-$1/2$ singlet $|\Psi_{\mathrm{sing}}\rangle = \iota\,\tfrac{1}{\sqrt{2}}(|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle)$, every inter-site bilinear $\gamma_1^\mu\gamma_2^\nu$ flips $(D_1, D_2) = (+1,+1) \to (-1,-1)$, every on-site $\hat{\mathbf{L}}_j$ vanishes by $\mathrm{SU}(2)$ invariance, and $\hat{\mathbf{R}}_j|\Psi_{\mathrm{sing}}\rangle = 0$. Therefore $\Omega_{pq} \equiv 0$ identically despite $\langle\sigma_1^z\sigma_2^z\rangle = -1$ (connected fourth cumulant $\kappa_4 = -1$).
2. **Explicit $N = 4$ zero-weight KKT ghost:** On $N = 2$ sites, take $\Omega'_{11} = \Omega'_{22} = 0$ and $\Omega'_{12} = \operatorname{diag}(-1, +1, +1, +1)$, stabilizing $\mathrm{i}\gamma_1^0\gamma_2^0 = -1$ and $\mathrm{i}\gamma_1^a\gamma_2^a = +1$ ($a \in \{x, y, z\}$). Although $\langle\hat{\mathbf{R}}_j\rangle_{\Omega'} = \mathbf{0}$, reordering yields $D_1 D_2|\Psi_{\Omega'}\rangle = -|\Psi_{\Omega'}\rangle$, forcing $P_{+,1}P_{+,2}|\Psi_{\Omega'}\rangle = 0$. Tensoring two identical dimers on $N = 4$ sites gives $\Omega = \Omega' \oplus \Omega' \in \mathrm{OGr}(8, 16)$ with $\langle\hat{\mathbf{R}}_j\rangle_\Omega = \mathbf{0}$ everywhere, global even parity $\operatorname{Pf}(\Omega) = (-1)^2 = +1$, and **total Gutzwiller annihilation**:

$$
P_G |\Psi_\Omega\rangle = \Bigl(\prod_{j=1}^4 P_{+,j}\Bigr)|\Psi_\Omega\rangle = 0
\qquad
\bigl(w_{\mathrm{phys}}(\Omega) \equiv \langle\Psi_\Omega| P_G |\Psi_\Omega\rangle = 0\bigr).
$$

</details>

<details class="seminar-appendix-drawer" id="appendix-c-measures-and-2pi" markdown="1">
<summary>Appendix C — Path-Integral Measures, Compact SU(2) Haar Projection, and 2PI / RPA Proofs</summary>

### C.1 Time-sliced Fourier measure and compact $\mathrm{SU}(2)_R$ Haar singlet projection

In the Euclidean functional integral ($\beta = M_\tau \Delta\tau$), introducing auxiliary fields $\phi_I(\tau_m)$ for bilinears $\hat{O}_I(\tau_m)$ requires the dimensionless Fourier normalization $\Delta\tau\,\mathrm{d}\tilde{\mu}_I/(2\pi)$:

$$
\int_{-\infty}^{+\infty}\!\mathrm{d}\phi_I(\tau_m)
\int_{-\infty}^{+\infty}\!\frac{\Delta\tau\,\mathrm{d}\tilde{\mu}_I(\tau_m)}{2\pi}\;
\exp\!\Bigl[-\mathrm{i}\Delta\tau\,\tilde{\mu}_I(\tau_m)\bigl(\hat{O}_I(\tau_m) - \phi_I(\tau_m)\bigr)\Bigr] = \mathbf{1}.
$$

Enforcing non-commuting $\mathrm{SU}(2)_R$ gauge neutrality on $\mathcal{F}_j = \mathcal{F}_{+,j} \oplus \mathcal{F}_{-,j}$ integrates $U_R(g_j) = \exp(-\mathrm{i}\theta_j\hat{\mathbf{n}}_j\cdot\hat{\mathbf{R}}_j)$ against the normalized compact Haar measure $\mathrm{d}\mu_{\mathrm{Haar}}$ ($\int_{\mathrm{SU}(2)_R}\mathrm{d}\mu_{\mathrm{Haar}} = 1$). By Schur–Peter–Weyl orthogonality, the spin-$1/2$ doublet $\mathcal{F}_{-,j}$ integrates to zero while the singlet $\mathcal{F}_{+,j}$ integrates to unity, giving $P_{+,j} = \int_{\mathrm{SU}(2)_R}\mathrm{d}\mu_{\mathrm{Haar}}(g_j)\,U_R(g_j)$ identically.

### C.2 Fierz channel bias in $1\mathrm{PI}$ decoupling vs. $2\mathrm{PI}$ Luttinger–Ward and matched-kernel RPA

On the antiferromagnetic two-site Kitaev–Zeeman model $H = K S_1^z S_2^z - h(S_1^z + S_2^z)$ ($K > 0$, $h \ge 0$, exact crossing $h_c^{\mathrm{exact}} = K/2$), any tree-level $1\mathrm{PI}$ Hubbard–Stratonovich split $(\alpha_D, 1 - \alpha_D, 0)$ yields $E_{1\mathrm{PI}}^{\mathrm{QSL}} = -(1 - \alpha_D)K/4$ and $E_{1\mathrm{PI}}^{\mathrm{pol}} = +\alpha_D K/4 - h$, proving

$$
h_c^{\mathrm{1PI,sym}} = \frac{K}{4} = \frac{1}{2}\,h_c^{\mathrm{exact}},
\qquad
E_{1\mathrm{PI}}^{\mathrm{pol}}(h) - E_0^{\mathrm{exact}}(h) = (\alpha_D - 1)\frac{K}{4} < 0 \quad \bigl(h > \tfrac{K}{2},\; \alpha_D < 1\bigr),
$$

halving the symmetric critical field for *any* $\alpha_D$ and violating the Rayleigh–Ritz lower bound. Passing to the $2\mathrm{PI}$ Luttinger–Ward functional $\Gamma_{2\mathrm{PI}}[G] = \frac{1}{2}\operatorname{Tr}\ln(-G) - \frac{1}{2}\operatorname{Tr}(G_0^{-1}G - \mathbf{1}) + \Phi_{\mathrm{LW}}[G]$ with all one-vertex vacuum skeletons $\Phi_{\mathrm{LW}}^{\mathrm{HF}}[G] = \int_0^\beta \mathrm{d}\tau\sum_{r=2}^R E^{(r)}(\Omega[G(\tau)])$ restores all Fierz channels with unit weight $(1, 1, 1)$ and reproduces the universal Euler Legendre counterterm at $\beta \to \infty$:

$$
E_{\mathrm{const}}(\Omega) = -\frac{1}{2\beta}\operatorname{Tr}\bigl(\Sigma_{\mathrm{HF}} G\bigr) + \frac{\Phi_{\mathrm{LW}}^{\mathrm{HF}}}{\beta} = -\sum_{r=2}^R (r - 1)\,E^{(r)}(\Omega),
$$

which for six-Majorana three-spin interactions ($r = 3$, $5!! = 15$ Wick pairings per monomial) gives $\mathbf{A}^{(3)}(\Omega) = 4\nabla_\Omega E^{(3)}(\Omega)$ and $E_{\mathrm{const}}^{(3)}(\Omega) = -2\,E^{(3)}(\Omega)$. Along any smooth gapped saddle $\Omega^*(\bm{\lambda})$ with positive tangent-space Grassmannian Hessian $H \succ 0$ and tangent-multiplier coupling $B$, implicit differentiation gives $\chi^{\mathrm{branch}}_{IJ} = -(B^T H^{-1} B)_{IJ} \preceq 0$; applying the Schur complement and Woodbury identity to the auxiliary-field RPA Hessian $\mathbf{M}_{\phi\phi}$ proves $\chi^{RR}_{\mathrm{HS}}(0) = \chi^{\mathrm{branch}}$ **if and only if** the auxiliary fields decouple the complete Fierz-free Hartree–Fock–Bogoliubov kernel ($\mathbf{A}_{\mathrm{HS}} = \mathbf{A}_{\mathrm{MF}}$).

</details>

<details class="seminar-appendix-drawer" id="appendix-d-numerics-and-formalization" markdown="1">
<summary>Appendix D — Finite-Volume Proofs, Numerical Benchmark Anchors, and Lean 4 Blueprint</summary>

### D.1 Finite-torus gauge-matter parity and Klein four-sublattice cohomology

On an $L_1 \times L_2$ periodic honeycomb torus with bipartite links $\hat{u}_{ij}^\alpha = \mathrm{i}\gamma_i^\alpha\gamma_j^\alpha$ and non-local matter parity $\hat{\pi}_{\mathrm{matter}}$, reordering Majorana strings establishes the Pedrocchi–Chesi–Loss / Zschocke–Vojta parity identity

$$
\prod_{j\in\mathcal{V}} D_j = (-1)^{\theta(L_1, L_2)}\,\hat{\pi}_{\mathrm{matter}} \prod_{\langle ij\rangle_\alpha \in \mathcal{E}} \hat{u}_{ij}^\alpha,
$$

where $(-1)^{\theta(L_1, L_2)}$ counts finite-torus permutation inversions. Because $D_j = +1$ physically and $\prod_j D_j |\Psi_{\Omega}\rangle = \operatorname{Pf}(\Omega)|\Psi_{\Omega}\rangle$ on pure Gaussian states, switching torus holonomies flips the admissible matter parity and breaks finite-size spectral twin degeneracies until the $\mathcal{O}(\mathrm{e}^{-L/\xi})$ four-fold $\mathbb{Z}_2$ torus degeneracy emerges as $L \to \infty$.

For the Khaliullin–Chaloupka–Jackeli four-sublattice transformation $U_j = \exp(-\mathrm{i}\pi S_j^a)$ on $\Lambda_a$ ($a \in \{x, y, z\}$), Bravais translations $(\mathbf{a}_1, \mathbf{a}_2)$ project onto the Klein four-group $K_4 = \{0, x, y, z\} \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ via $\varphi(\mathbf{a}_1) = x$, $\varphi(\mathbf{a}_2) = y$, and $\varphi(\mathbf{a}_1 + \mathbf{a}_2) = z \neq 0$. Its invariant translation kernel is $\ker\varphi = 2\mathcal{L}$ (index $4$, minimally the $8$-site $2\times 2$ honeycomb supercell); an index-$2$ rectangular $4$-site cell generated by $(\mathbf{a}_1 + \mathbf{a}_2, \mathbf{a}_1 - \mathbf{a}_2)$ evaluates $\varphi(\mathbf{a}_1 \pm \mathbf{a}_2) = z$ and confines exact periodic Klein duality solely to the $O_Z$-block-diagonal ($z$-axis) sector.

### D.2 Exact finite-cluster and continuum numerical benchmark anchors

Strict **epistemic status separation** keeps analytical proofs cleanly separated from numerical checks:

- **Pure-Kitaev ground-state energy density:** Using Borwein's $3$-step planar random-walk constant $W_3(1) = 1.574597237551894\dots$, the exact Kitaev energy density is $E_0/N = -\frac{1}{8}W_3(1)\,|K_{\mathrm{spin}}| \approx -0.196825\,|K_{\mathrm{spin}}|$ (or $-0.787299\,|K_{\mathrm{Pauli}}|$ in Pauli units $\bm{\sigma}_i = 2\mathbf{S}_i$).
- **Periodic $2 \times 2$ honeycomb torus ($N = 8$, isotropic $K_{\mathrm{spin}} = 1$):** Exact spin-space diagonalization gives $E_0(\mathbf{d} = +\mathbf{1}) = -\sqrt{3} \approx -1.73205$ in the physical parity sector versus $-1.57313$ with one flipped local parity ($d_0 = -1$), while the unconstrained uniform periodic Gaussian vacuum lies at $\operatorname{Pf}(\Omega) = -1$ and suffers $P_G|\Psi_{\mathrm{G}}\rangle = 0$ until physical parity selection or twisted boundary conditions are enforced.
- **Weak-$[111]$-field continuum elliptic benchmarks vs. exact many-body benchmarks ($|K_{\mathrm{Pauli}}| = 1$):** Auxiliary KKT sc-MFT freezes gauge Majoranas into rigid flat dimers at excitation energy $2E_g = 4|K|v \approx 2.099463\,|K|$ (versus the physical two-vison threshold $\Delta_{2v} \approx 0.2633\,|K|$). Exact continuum honeycomb elliptic integration gives auxiliary Pauli susceptibility $\chi_{\mathrm{MF}}^{\mathrm{Pauli}} = 0.753620\,|K|^{-1}$ (versus $3\times 3$, $N=18$ exact spin diagonalization $\chi_{\mathrm{ED}}^{[111]} = 3.343039\,|K|^{-1}$ and bulk $\approx 4.11\,|K|^{-1}$) and exact continuum auxiliary cubic Dirac gap slope $c_{\mathrm{MF}}^{\mathrm{cont}} = \Delta_{\mathrm{can}}/h^3 = 10.641800\,|K|^{-2}$ (canonical spin-$1/2$ units $21.283600$)—roughly $140\times$ to $320\times$ smaller than exact full-$Q$ two-vison perturbation theory ($1477\text{--}3430\,|K|^{-2}$).
- **Two-sided variational bracketing:** Pairing variational Gaussian upper bounds $E_{\mathrm{var}}$ on $\mathrm{OGr}(2N, 4N)$ with convex two-body reduced-density-matrix ($2$-RDM) / sum-of-squares semidefinite programming (SDP) relaxations gives rigorous finite-cluster brackets $E_{\mathrm{SDP}} \le E_0 \le E_{\mathrm{var}}$.

### D.3 Self-contained Lean 4 / Mathlib4 formalization targets

Because all structural theorems in Appendices A–D.1 are finite-dimensional algebraic and combinatorial statements with explicit hypotheses, they map directly onto self-contained interactive theorem-proving targets:

| Foundational Result | Mathematical Structure | Self-Contained Lean 4 Target & Anti-Vacuity Witness |
| --- | --- | --- |
| Appendix A.1 (Cartan weights) | $\mathfrak{su}(2) \to \mathfrak{so}(M)$ spinor weights | Prove $m_S = n_S - n_{S+1}$ and construct $W_{3/2}^{\mathbb{R}}$ ($M=8$) witness with $m_1 = m_{1/2} = 0$. |
| Appendix A.1 ($\mathrm{C}\ell(8S)$ composite) | Giant partons $\Gamma^\mu$ | Prove $(\Gamma^\mu)^2 = \mathbf{1}$ and $\Gamma^\mu\Gamma^\nu = (-1)^{2S}\Gamma^\nu\Gamma^\mu$ for all $2S \ge 1$. |
| Appendix A.2 (Covering centers) | $\mathrm{SO}(M)$ vs. $\mathrm{PSO}(M)$ | Prove $Z(\mathrm{SO}(2n)) = \{\pm\mathbf{1}_{2n}\}$, $Z(\mathrm{PSO}(2n)) = \{1\}$ ($n \ge 2$), and $Z(\mathrm{SO}(2n+1)) = \{+\mathbf{1}\}$. |
| Appendix B.1 (Compression sequence) | Split $*$-algebra compression | Formalize $\iota^\dagger\iota = \mathbf{1}$, $P_G \in Z(\mathcal{B}_{\mathrm{inv}})$, $\mathcal{B}_{\mathrm{inv}}/\mathcal{I}_{\mathrm{unphys}} \cong \mathcal{A}_{\mathrm{spin}}$, and $\operatorname{cof}(C) = C$. |
| Appendix B.2 (Ghost witness) | Grassmannian null norm | Construct explicit $\Omega \in \mathrm{OGr}(8,16)$ with $\Omega_{jj}=0$, $\operatorname{Pf}(\Omega)=+1$, and $P_G|\Psi_\Omega\rangle = 0$. |
| Appendix C.2 ($2\mathrm{PI}$ Euler term) | Degree-$r$ Pfaffian homogeneity | Prove $-\frac{1}{4}\operatorname{Tr}(\mathbf{A}^{(r)}\Omega) = r E^{(r)}(\Omega) \implies E_{\mathrm{const}} = -\sum_{r\ge 2}(r-1)E^{(r)}$. |
| Appendix D.1 (Torus parity & Klein) | Finite graph cohomology | Prove $\ker(\mathcal{L} \twoheadrightarrow K_4) = 2\mathcal{L}$ and finite-torus parity sign identity. |

</details>
