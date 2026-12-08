---
id: "majorana-spin-representation-theory"
track_id: "non-integrable-kitaev-layer"
title: "Constructive Representation Theory of Spins in Majorana Fermions"
subtitle: "From Clifford algebras and real $\\mathfrak{so}(M)$ embeddings to $\\mathrm{SO}(3)$, cubic $O_h$, and the $\\Lambda^2(\\mathbb{R}^M)$ integrability master key for spin-$1/2$ and spin-$3/2$ Kitaev models"
revised_at: "2026-12"
order: 7
visible: true
module_mode: "standalone"
evidence_status: "expository-synthesis"
prerequisites: ""
conventions: "Majorana Clifford signature $\\mathrm{Cl}_{M,0}(\\mathbb{R})$ with $\\{\\gamma_p, \\gamma_q\\} = 2\\delta_{pq}\\mathbf{1}$ ($\\gamma_p^\\dagger = \\gamma_p$, $\\gamma_p^2 = +\\mathbf{1}$); Majorana-operator spin $j$ and irreps $V_j$ ($\\dim V_j = 2j+1$) distinguished from physical state spin $S$ on $\\mathbb{C}^{2S+1}$; bilinear spin ansatz $S^a = \\frac{i}{4}\\sum_{p,q} L^a_{pq}\\gamma_p\\gamma_q$ with real antisymmetric $L^a \\in \\mathfrak{so}(M)$ satisfying $[L^a, L^b] = \\epsilon_{abc}L^c$."
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "scmft-part1-so4-spin-representations"
  - "scmft-part3-kkt-constraints-and-models"
tags:
  - "quantum-spin-liquids"
  - "representation-theory"
  - "clifford-algebras"
  - "spin-3-2-kitaev"
  - "cubic-symmetry"
keywords:
  - "Clifford algebra Cl(M,0)"
  - "Bilinear Majorana spin representations"
  - "Schaden-Reuther uniqueness theorem"
  - "Dynkin embeddings in su(4)"
  - "so(5) symplectic symmetry"
  - "Cartan-aligned Fock ladders"
  - "cubic O_h and D_3d branching"
  - "3+9+3=15 integrability table"
figures:
  - src: "../../assets/img/seminars/majorana-spin-clifford-tetrahedra.svg"
    alt: "Three-panel diagram showing graded slices of Cl(M,0), why adding one spin-singlet Majorana upgrades odd-M non-local algebras to even-M local Fock spaces, and the eight weights of M=6 splitting into two dual inscribed tetrahedra 4 and 4bar."
    caption: "Constructive Clifford architecture: (a) graded vector-space slices of $\\mathrm{Cl}_{M,0}(\\mathbb{R})$; (b) adding one spin-singlet Majorana upgrades non-local odd-$M$ spaces to tensor-product local Fock spaces with commuting chiral projectors $P_\\pm$; (c) the eight weights of $M = 6$ in our Cartan-aligned fermion basis $(d_1, d_2, d_3)$, splitting into two dual inscribed tetrahedra $\\mathbf{4}$ ($D_6 = +1$) and $\\overline{\\mathbf{4}}$ ($D_6 = -1$)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/majorana-spin32-oh-and-box15.svg"
    alt: "Three-panel diagram showing the spin-3/2 symmetry tower from SU(4) through Sp(2) and SU(2) to cubic O_h and D_3d, the 120-degree E_g Majorana triads u^a and v^a, and the 3+9+3=15 integrability master box of Lambda^2(R^6)."
    caption: "From continuous rotational symmetry to honeycomb integrability: (a) symmetry containment $\\mathrm{SU}(2)_{\\mathrm{prin}} \\subset \\mathrm{Sp}(2) \\simeq \\mathrm{Spin}(5) \\subset \\mathrm{SU}(4) \\simeq \\mathrm{Spin}(6)$ branching under $O_h \\supset D_{3d}$; (b) $120^\\circ$ $E_g$ triads $u_\\theta^a$ and $v_\\theta^a$; (c) the $3 + 9 + 3 = 15$ partition of $\\Lambda^2(\\mathbb{R}^6)$ governing pure dipolar, quadrupolar-Kondo, and dipole-octupole honeycomb models."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "A nine-stage constructive graduate course module deriving why Majorana spin representations work cleanly only for S = 1/2 and S = 3/2, classifying all embeddings in so(4) and so(6), and showing how cubic O_h symmetry and the 15 bilinears of Lambda^2(R^6) control integrability in spin-3/2 Kitaev magnets."
---

When physicists represent a quantum spin-$S$ operator as a quadratic form in $M$ Majorana fermions, $S^a = \frac{i}{4}\sum_{p,q=1}^M L^a_{pq}\gamma_p\gamma_q$, it is easy to treat the flavor count $M$, the decomposition $\mathbb{R}^6 = V_2 \oplus V_0$, and the $120^\circ$ cubic combinations appearing in spin-$3/2$ Kitaev models as lucky recipes. None of them are arbitrary. Every ingredient follows constructively from Clifford algebras, real orthogonal Lie algebras $\mathfrak{so}(M)$, and cubic point groups $O_h \supset D_{3d}$.

This self-contained course module develops that story from first principles, treating both the Majorana flavor count $M$ and the extended Hilbert space $\mathcal{H}_{\mathrm{ext}}$ as unknowns to be determined. Throughout, we separate mathematical theorems (**[Theorem]**), convention or basis choices (**[Choice]**), identities exact on the full extended space $\mathcal{H}_{\mathrm{ext}}$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**), identities valid only after physical projection (**[Projected $D=+1$]**), and unprojected mean-field statements (**[MF / Conjecture]**). We also keep $j$ and $V_j$ ($\dim V_j = 2j+1$) strictly for the spin carried by Majorana operators inside $\mathbb{R}^M$, reserving $S$ for physical spin states in $\mathbb{C}^{2S+1}$.

## 1. Physical motivation: from a Mott insulator to $M$ neutral Majoranas {#motivation}

In a Mott insulator, large on-site Coulomb repulsion opens a charge gap and locks each lattice site $i$ to an integer electron count, leaving only charge-neutral magnetic degrees of freedom on a $(2S+1)$-dimensional local Hilbert space $\mathcal{H}_{\mathrm{phys},i} = \mathbb{C}^{2S+1}$. Spin operators obey $[S_i^a, S_j^b] = i\delta_{ij}\epsilon_{abc} S_i^c$ rather than canonical Wick algebra, so interacting spin models do not admit direct band diagonalization.

Parton decompositions embed $\mathbb{C}^{2S+1}$ into an auxiliary Fock space where Wick's theorem applies. Schwinger bosons allow unbounded local occupation and naturally favor ordered condensates, while complex Abrikosov fermions ($S^a = \frac{1}{2}f_\alpha^\dagger \sigma^a_{\alpha\beta} f_\beta$) enforce Pauli exclusion at the cost of introducing an artificial $\mathrm{U}(1)$ gauge charge that must be constrained away. Splitting each complex fermion into two self-adjoint Majoranas ($\gamma_p^\dagger = \gamma_p$, $\{\gamma_p, \gamma_q\} = 2\delta_{pq}\mathbf{1}$ for $p = 1, \dots, M$) strips off that artificial $\mathrm{U}(1)$ charge, leaving only real orthogonal rotations $\mathrm{O}(M)$ and discrete $\mathbb{Z}_2$ (or, for special spin-$1/2$ embeddings, $\mathrm{SU}(2)_R$) gauge constraints. Our constructive question is therefore simple: given a physical spin $S$, which integers $M$, which embeddings into $\mathfrak{so}(M)$, and which Fock spaces $\mathcal{H}_{\mathrm{ext}}$ realize $S$ cleanly?

## 2. Clifford algebras $\mathrm{Cl}_{M,0}(\mathbb{R})$, graded slices, and building $\mathcal{H}_{\mathrm{ext}}$ {#clifford-and-fock}

Starting from $\mathbb{R}^M$ with Euclidean inner product, the real Clifford algebra $\mathrm{Cl}_{M,0}(\mathbb{R})$ is generated by Hermitian Majoranas satisfying $\{\gamma_p, \gamma_q\} = 2\delta_{pq}\mathbf{1}$ and $\gamma_p^2 = +\mathbf{1}$ (**[Choice]**). Note the signature warning relative to mathematical topology: Atiyah, Bott, and Shapiro (1964) and Lawson and Michelsohn (1989) use $e_p^2 = -\mathbf{1}$ ($\mathrm{Cl}_{0,M}$), whereas Majorana physics (Lounesto 2001; Kitaev 2006) uses $\gamma_p^2 = +\mathbf{1}$ ($\mathrm{Cl}_{M,0}$). Because $\mathrm{Cl}_{6,0}(\mathbb{R}) \simeq M_4(\mathbb{H})$ while $\mathrm{Cl}_{0,6}(\mathbb{R}) \simeq M_8(\mathbb{R})$, signature signs must never be mixed blindly.

As a vector space, $\mathrm{Cl}_{M,0}(\mathbb{R}) \simeq \Lambda^\bullet \mathbb{R}^M$ has real dimension $2^M$ and splits into graded degree slices $\bigoplus_{k=0}^M \mathrm{Cl}^{(k)}$: scalars $\mathrm{Cl}^{(0)} = \mathbb{R}\cdot\mathbf{1}$, single Majoranas $\mathrm{Cl}^{(1)} \simeq \mathbb{R}^M$, antisymmetric bilinears $\mathrm{Cl}^{(2)} \simeq \Lambda^2(\mathbb{R}^M) \simeq \mathfrak{so}(M)$, up to the pseudoscalar $\omega_M = \gamma_1\cdots\gamma_M$ spanning $\mathrm{Cl}^{(M)}$. Because Majoranas on distinct sites $i \neq j$ anticommute ($\{\gamma_{i,p}, \gamma_{j,q}\} = 0$) whereas physical local observables must commute across sites, every physical single-site operator must reside inside the **even subalgebra** $\mathrm{Cl}_{M,0}^0(\mathbb{R})$ of dimension $2^{M-1}$, which satisfies the universal isomorphism $\mathrm{Cl}_{M,0}^0(\mathbb{R}) \simeq \mathrm{Cl}_{0,M-1}(\mathbb{R})$ via $\tilde{e}_a \mapsto \gamma_a\gamma_M$ (**[Theorem]**).

Comparing odd $M = 2m+1$ against even $M = 2m$ explains why we append a spin-singlet Majorana:

- **Odd $M = 2m+1$ ($M=3$ for $S=1/2$, $M=5$ for $S=3/2$):** The pseudoscalar gives a central Hermitian operator $\tau_i = i^m \gamma_{i,1}\cdots\gamma_{i,2m+1}$ commuting with all $\gamma_{i,p}$. Fixing $\tau_i = +1$ yields an irreducible $2^m$-dimensional representation directly ($\mathbb{C}^2$ for $M=3$, $\mathbb{C}^4$ for $M=5$) with minimal logarithmic redundancy $(N/2)\ln 2$. However, $\tau_i$ is an *odd* product of Majoranas, so $\{\tau_i, \tau_j\} = 0$ for $i \neq j$: odd-$M$ flavors cannot build a local tensor-product Fock space per site without non-local site pairing.
- **Even $M = 2m$ ($M=4$ for $S=1/2$, $M=6$ for $S=3/2$):** Pairing $2m$ Majoranas into $m$ complex fermions $f_k = \frac{1}{2}(\gamma_{2k-1} + i\gamma_{2k})$ builds a genuine local Fock space $\mathcal{H}_{\mathrm{ext},i} = \Lambda^\bullet\mathbb{C}^m \simeq \mathbb{C}^{2^m}$. The normalized chirality $D_{2m} = i^m \gamma_1\cdots\gamma_{2m} = \prod_{k=1}^m (2n_k - 1)$ is even (hence $[D_{2m,i}, D_{2m,j}] = 0$ across sites) and satisfies $D_{2m}^2 = +\mathbf{1}$, splitting $\mathcal{H}_{\mathrm{ext}} = \mathcal{H}_+ \oplus \mathcal{H}_-$ into two $2^{m-1}$-dimensional **Weyl spinor** sectors via $P_\pm = \frac{1}{2}(\mathbf{1} \pm D_{2m})$.

Specifically, for $M=4$ we have $\mathrm{Cl}_{4,0} \simeq M_2(\mathbb{H})$ with $\omega_4^2 = (-1)^6 = +1$, so $P_\pm$ split $\mathrm{Cl}_{4,0}^0 \simeq \mathbb{H}\oplus\mathbb{H}$ already over $\mathbb{R}$. For $M=6$ we have $\mathrm{Cl}_{6,0} \simeq M_4(\mathbb{H})$ with $\omega_6^2 = (-1)^{15} = -1$, so $Z(\mathrm{Cl}_{6,0}^0) \simeq \mathbb{C}$ makes $\mathrm{Cl}_{6,0}^0 \simeq M_4(\mathbb{C})$ a *simple real associative algebra* that splits into $M_4(\mathbb{C}) \oplus M_4(\mathbb{C})$ ($\mathbf{4} \oplus \overline{\mathbf{4}}$) upon complexification. Note also the terminology distinction: Weyl spinors are continuous representation spaces $\mathcal{H}_\pm$, whereas the **Weyl group** $W(\mathfrak{g})$ is the finite reflection group acting on root weights (for $D_m = \mathfrak{so}(2m)$, $W(D_m) \simeq (\mathbb{Z}_2)^{m-1}\rtimes S_m$ preserves chirality and acts transitively within $\mathcal{H}_+$ and $\mathcal{H}_-$ separately).

## 3. The bilinear spin ansatz: $\mathfrak{so}(M)$ and real vs. complex structure {#bilinear-ansatz}

Make the general quadratic spin ansatz in $\mathrm{Cl}^{(2)}$:

$$
S^a = \frac{i}{4}\sum_{p,q=1}^M L^a_{pq}\,\gamma_p\gamma_q \qquad (a = x, y, z).
$$

Every prefactor is forced: symmetric parts of $L^a$ yield c-number traces that drop out of commutators, so antisymmetry $L^a = -(L^a)^T$ divides the double sum by $1/2$; Hermiticity $(S^a)^\dagger = S^a$ requires the factor $i$ (since $(\gamma_p\gamma_q)^\dagger = -\gamma_p\gamma_q$ for $p \neq q$) and forces $L^a$ to be real ($L^a \in \mathfrak{so}(M)$); and the Clifford commutator $[\gamma_p\gamma_q, \gamma_r\gamma_s]$ produces four contractions summing to $4[L^a, L^b]$ after antisymmetrization, canceling $1/4$ inside $1/16$ to give **[Exact on $\mathcal{H}_{\mathrm{ext}}$]**:

$$
[S^a, S^b] = i\epsilon_{abc} S^c \iff [L^a, L^b] = \epsilon_{abc} L^c.
$$

This clarifies three standard conceptual questions (**[Theorem]**): First, the matrices $L^a$ play a dual role—they are elements of $\mathfrak{so}(M)$ and simultaneously define an $M$-dimensional *real representation* of $\mathfrak{so}(3)$ acting on $\mathrm{Cl}^{(1)} \simeq \mathbb{R}^M$. Second, $\mathfrak{so}(3)$ and $\mathfrak{su}(2)$ are identical as 3-dimensional *real* Lie algebras (both complexify to $\mathfrak{sl}(2,\mathbb{C})$), differing only in whether they act on the real space $\mathbb{R}^M$ (integer or realified spins) or on the complex Fock space $\mathcal{H}_{\mathrm{ext}} = \mathbb{C}^{2^m}$ (supporting half-integer spinors). Third, four global phenomena transcend the Lie algebra and depend on the **Lie group**: $2\pi$-spinor signs distinguishing $\mathrm{SO}(M)$ from $\mathrm{Spin}(M)$; finite $\pi$-rotations $e^{i\pi S^a}$; disconnected reflections in $\mathrm{Pin}_+(M)\setminus\mathrm{Spin}(M)$ such as $\theta^y$ swapping $\mathbf{4} \leftrightarrow \overline{\mathbf{4}}$; and discrete $\mathbb{Z}_2$ gauge symmetries and Projective Symmetry Groups.

## 4. Induced linear rotation on Majoranas and finite $\pi$-rotations {#induced-rotations}

Evaluating $[S^a, \gamma_r] = i\sum_p L^a_{pr}\gamma_p$ and exponentiating via Hadamard's lemma yields the workhorse rotation identity **[Exact on $\mathcal{H}_{\mathrm{ext}}$]**:

$$
U(\boldsymbol{\theta})^\dagger \gamma_r\, U(\boldsymbol{\theta}) = \sum_{p=1}^M \bigl(e^{+\boldsymbol{\theta}\cdot\mathbf{L}}\bigr)_{rp}\,\gamma_p, \qquad U(\boldsymbol{\theta}) = e^{-i\boldsymbol{\theta}\cdot\mathbf{S}}.
$$

This theorem buys four immediate payoffs: conjugating single Majoranas never spreads into degree-$3$ or degree-$5$ strings; $\det R(\boldsymbol{\theta}) = +1$ guarantees $[U(\boldsymbol{\theta}), D_{2m}] = 0$ so $\mathcal{H}_\pm$ stay invariant; block-diagonalizing $L^z$ immediately yields Fock weights $S^z = \sum_k m_k(n_k - \frac{1}{2})$; and products transform cleanly by exterior powers. On multi-site lattices, even parity guarantees $[S_i^a, S_j^b] = 0$ ($i \neq j$), so independent $\pi$-rotations $e^{i\pi S_i^a}$ establish Baskaran–Sen–Shankar's conserved plaquette fluxes $W_p^S = -\exp[i\pi(S_1^z + S_2^x + S_3^y + S_4^z + S_5^x + S_6^y)]$ and the four-sublattice Klein duality. Specifically for our spin-$3/2$ representation in Section 6, $\exp(\pi L^z) = \operatorname{diag}(-1, -1, +1, +1, +1, +1)$ flips $(\eta^x, \eta^y)$ while leaving $(\eta^z, \theta^x, \theta^y, \theta^z)$ invariant.

## 5. Reducibility, Casimir constraints, and why $S = 1/2, 3/2$ are unique {#casimir-uniqueness}

Closing $[L^a, L^b] = \epsilon_{abc}L^c$ alone does not guarantee that $\mathbf{S}^2$ is a scalar on $\mathcal{H}_{\mathrm{ext}}$. Expanding $\sum_a (S^a)^2$ directly by index overlap gives the exact Casimir identity (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**):

$$
\mathbf{S}^2 = -\frac{1}{8}\sum_{a=1}^3 \operatorname{Tr}\bigl((L^a)^2\bigr)\,\mathbf{1} - \frac{1}{16}\sum_{\substack{p,q,r,s \\ \text{distinct}}} \left(\sum_{a=1}^3 L^a_{pq} L^a_{rs}\right)\gamma_p\gamma_q\gamma_r\gamma_s,
$$

because all single-overlap terms contract the symmetric matrix $\sum_a (L^a)^2$ against antisymmetric $\gamma_p\gamma_s$ and vanish identically. Moreover, under orthogonal direct sums $W_1 \oplus W_2 \subset \mathbb{R}^M$, Fock spaces **tensor-multiply**: $\mathcal{F}(W_1 \oplus W_2) \simeq \mathcal{F}(W_1) \otimes \mathcal{F}(W_2)$ (**[Theorem]**). Adding a spin-$0$ singlet $V_0$ ($L^a = 0$) is harmless ($V_S \otimes V_0 = V_S$), whereas stacking two spinful blocks triggers Clebsch–Gordan addition and nonzero quartic Casimir splitting—for instance, $\mathbb{R}^6 = V_1 \oplus V_1$ yields $V_{1/2}\otimes V_{1/2} = V_1 \oplus V_0$, mixing spin-$1$ and spin-$0$ sectors.

Schaden and Reuther (2023) classified all real irreducible representations of $\mathfrak{su}(2)$ into **Type I** ($V_j \oplus \overline{V_j}$, $M = 4j+2$, Abrikosov fermions—e.g. $M=8$ for $j=3/2$ yields even $V_2 \oplus 3V_0$ and odd $2V_{3/2}$, with zero $S=1$ and $S=1/2$ states) and **Type II** (real integer irreps $V_j$, $M = 2j+1$ or $2j+2$ with one singlet $V_0$, whose $2^j$-dimensional spinor has positive Cartan weights $\{1,\dots,j\}$ and highest spin $S_{\max}(j) = \frac{1}{2}\sum_{m=1}^j m = \frac{j(j+1)}{4}$). Demanding an uncontaminated single multiplet $2^j = 2S_{\max}(j) + 1$ gives (**[Theorem]**):

$$
2^{j+1} = j^2 + j + 2.
$$

Because $2^{j+1}$ grows exponentially, **$j = 1 \implies S = 1/2$ ($M=3,4$)** and **$j = 2 \implies S = 3/2$ ($M=5,6$)** are the **only** solutions in mathematics! For $j=3$ ($M=7,8$), $\Delta_7 = V_3 \oplus V_0$; even for $S=7/2$ ($2S+1 = 8 = 2^3$), $\mathfrak{so}(8)$ lacks $V_{7/2}$, so realizing $S=7/2$ requires quartic Majorana operators or Han Ma's (2023) $M=8S=28$ symmetrized composite spin-$1/2$ partons.

## 6. How the dipole formula determines $\mathrm{Cl}^{(1)} \simeq \mathbb{R}^M$ {#embeddings-m4-m6}

Rather than assuming how $\mathbb{R}^M$ transforms under physical rotations, we read the $M\times M$ matrices $L^a$ directly off the commutator $[S^a, \gamma_r] = i\sum_p L^a_{pr}\gamma_p$. For $M = 4$ ($S = 1/2$), this separates the $\mathrm{SO}(3)$ Majorana, Abrikosov $\mathrm{SO}(4)$, and Kitaev representations; for $M = 6$ ($S = 3/2$), six lines of commutators prove $\mathbb{R}^6 = V_2 \oplus V_0$ and Dynkin's classification of partitions of $4$ isolates the principal embedding $(4)$ as unique.

<details class="seminar-appendix-drawer" id="drawer-embeddings-m4-m6" markdown="1">
<summary>Section 6 Worked Tables — Classification of All Embeddings for M = 4 and M = 6, plus the 6-Line Derivation of R^6 = V_2 + V_0</summary>

### 6.1 Three spin-$1/2$ setups on $M = 4$ ($\mathfrak{so}(4) \simeq \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$)

With Majoranas $(b^x, b^y, b^z, c)$ and $D_4 = b^x b^y b^z c$, define $S_{\mathrm{SO}(3)}^a = -\frac{i}{4}\epsilon_{abc}b^b b^c$, $S_{\mathrm{Kit}}^a = \frac{i}{2}b^a c$, and $J_{L,R}^a = \frac{1}{2}(S_{\mathrm{SO}(3)}^a \pm S_{\mathrm{Kit}}^a)$:

| Representation | Spin Generator | $\mathbb{C}^4 = P_+ \oplus P_-$ | $\mathbf{S}^2$ on $\mathbb{C}^4$ | Gauge Algebra in $\mathfrak{so}(4)$ |
| --- | --- | --- | --- | --- |
| $\mathrm{SO}(3)$ Majorana | $S_{\mathrm{SO}(3)}^a = \mathbf{J}_L + \mathbf{J}_R$ | $V_{1/2} \oplus V_{1/2}$ | $\frac{3}{4}\mathbf{1}_4$ | $0$ ($c \in V_0$ spectator) |
| Abrikosov $\mathrm{SO}(4)$ | $S_{\mathrm{Abr}}^a = \mathbf{J}_L$ | $V_{1/2} \oplus 2V_0$ | $\frac{3}{4}P_+$ | $\mathfrak{su}(2)_R$ ($\dim 3$, continuous) |
| Kitaev | $S_{\mathrm{Kit}}^a = \mathbf{J}_L - \mathbf{J}_R$ | $V_{1/2} \oplus \overline{V_{1/2}}^{\,\text{anti}}$ | $\frac{3}{4}\mathbf{1}_4$ | $\mathbb{Z}_2$ ($D_4=+1$ only) |

Crucially, $[S_{\mathrm{Kit}}^x, S_{\mathrm{Kit}}^y] = +i S_{\mathrm{SO}(3)}^z = +i S_{\mathrm{Kit}}^z + 2i J_R^z$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**): Kitaev's operator closes $\mathfrak{su}(2)$ only after projection onto $D_4 = +1$, flipping bracket sign to $-i\epsilon_{abc} S_{\mathrm{Kit}}^c$ on $D_4 = -1$.

### 6.2 Six-line commutator derivation of $\mathbb{R}^6 = V_2 \oplus V_0$ from the spin-$3/2$ dipole formula

Starting from $S_{\mathrm{bilin}}^a = \frac{i}{4}\epsilon_{abc}\eta^b\eta^c + i\,\eta^a u_\theta^a$ with $u_\theta^z = \theta^z$ and $u_\theta^{x,y} = -\frac{1}{2}\theta^z \pm \frac{\sqrt{3}}{2}\theta^x$:

1. $[S_{\mathrm{bilin}}^a, \theta^y] = 0$ for all $a = x,y,z$ because $\theta^y$ never appears, isolating $\theta^y \in V_0$.
2. $[S_{\mathrm{bilin}}^z, \eta^x \pm i\eta^y] = \mp(\eta^x \pm i\eta^y)$, giving weights $m = \mp 1$.
3. $[S_{\mathrm{bilin}}^z, \eta^z \pm i\theta^z] = \mp 2(\eta^z \pm i\theta^z)$, giving weights $m = \mp 2$.
4. $[S_{\mathrm{bilin}}^z, \theta^x] = 0$, giving weight $m = 0$.
5. $[S_{\mathrm{bilin}}^x, \theta^x] = -i\sqrt{3}\,\eta^x \neq 0$ couples $m = 0$ to $m = \pm 1, \pm 2$ inside one irreducible multiplet.
6. Computing $\sum_a (R^a)^2$ on $(\eta^x,\eta^y,\eta^z,\theta^x,\theta^z,\theta^y)$ gives $\operatorname{diag}(6,6,6,6,6,0) \implies \mathbb{R}^6 = V_2 \oplus V_0$.

### 6.3 Complete Dynkin classification of $\mathfrak{su}(2) \hookrightarrow \mathfrak{su}(4) \simeq \mathfrak{so}(6)$

By Dynkin's theorem (1952), embeddings $\mathfrak{su}(2) \hookrightarrow \mathfrak{su}(4)$ correspond bijectively to partitions of $4$:

| Partition | $j_{\mathrm{emb}}$ | $\mathbf{4}\downarrow\mathfrak{su}(2)$ | $\mathbf{6} = \Lambda^2\mathbf{4}$ | $\mathbf{15} = \mathrm{adj}$ | Centralizer $\mathfrak{z}_{\mathfrak{su}(4)}$ |
| --- | --- | --- | --- | --- | --- |
| $(4)$ Principal | $10$ | $V_{3/2}$ | $V_2 \oplus V_0$ | $V_3 \oplus V_2 \oplus V_1$ | $0$ ($\dim 0$) |
| $(3,1)$ | $4$ | $V_1 \oplus V_0$ | $2V_1$ | $V_2 \oplus 3V_1 \oplus V_0$ | $\mathfrak{u}(1)$ ($\dim 1$) |
| $(2,2)$ | $2$ | $2V_{1/2}$ | $V_1 \oplus 3V_0$ | $4V_1 \oplus 3V_0$ | $\mathfrak{su}(2)$ ($\dim 3$) |
| $(2,1,1)$ | $1$ | $V_{1/2} \oplus 2V_0$ | $2V_{1/2} \oplus 2V_0$ | $V_1 \oplus 4V_{1/2} \oplus 4V_0$ | $\mathfrak{u}(2)$ ($\dim 4$) |

Only $(4)$ produces a spin-$3/2$ quartet, making the six-Majorana spin-$3/2$ representation unique up to $\mathrm{O}(6)$ basis choice. Meanwhile, the auxiliary pseudospin-orbital split $\mathbb{C}^4 \simeq \mathbb{C}^2_s \otimes \mathbb{C}^2_\tau$ uses $\mathfrak{su}(2)_s \oplus \mathfrak{su}(2)_\tau \simeq \mathfrak{so}(3)_\eta \oplus \mathfrak{so}(3)_\theta \subset \mathfrak{so}(6)$ (two $(2,2)$ factors), where $J^a = -s^a(\mathbf{1} + 4u_\tau^a)$ collapses back to $S_{\mathrm{bilin}}^a$ on $D_6 = +1$ via $-4s^a\tau^b = +i D_6\eta^a\theta^b$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**).

</details>

## 7. Complete spin-$3/2$ structure: Fock ladders, $\mathfrak{so}(5) \simeq \mathfrak{sp}(2)$, and projection {#spin32-structure}

To diagonalize both the sextic chirality $D_6 = i\eta^x\eta^y\eta^z\theta^x\theta^y\theta^z$ and $S_{\mathrm{bilin}}^z = \frac{i}{2}\eta^x\eta^y + i\eta^z\theta^z$ simultaneously, introduce the Cartan-aligned complex fermions (**[Choice]**) $d_1 = (\eta^x + i\eta^y)/2$, $d_2 = (\theta^x + i\theta^y)/2$, and $d_3 = (\eta^z + i\theta^z)/2$, with occupations $n_k = d_k^\dagger d_k \in \{0,1\}$ and $\mathfrak{so}(6)$ Cartan weights $H_k = n_k - \frac{1}{2}$. On every occupation state $|n_1 n_2 n_3\rangle$ we obtain the closed-form diagonal laws (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**):

$$
D_6 = (-1)^{n_1 + n_2 + n_3} = -8 H_1 H_2 H_3, \qquad S_{\mathrm{bilin}}^z = H_1 + 2H_3 = n_1 + 2n_3 - \frac{3}{2}.
$$

Even-parity states ($D_6 = +1$) form the tetrahedron $\mathbf{4}$ and odd-parity states ($D_6 = -1$) form the dual tetrahedron $\overline{\mathbf{4}}$, intertwined pointwise by the reflection operator $-i\theta^y \in \mathrm{Pin}_+(6)\setminus\mathrm{Spin}(6)$: $|m_S\rangle_- = (-i\theta^y)|m_S\rangle_+$.

Taking the exterior square of $\mathbb{R}^6 = V_2 \oplus V_0$ organizes all 15 multipoles of $\mathfrak{so}(6) \simeq \mathfrak{su}(4)$ by Kramers time reversal $\mathcal{T}$ ($\mathcal{T}^2 = -\mathbf{1}_4$) (**[Theorem]**):

$$
\mathfrak{so}(6) = \Lambda^2(V_2 \oplus V_0) = \underbrace{\Lambda^2(V_2)}_{V_1 \oplus V_3 \;(\dim 10,\;\mathcal{T}=-1)} \oplus \underbrace{(V_2 \otimes V_0)}_{V_2 \;(\dim 5,\;\mathcal{T}=+1)} = \mathfrak{so}(5) \oplus \mathbf{5}.
$$

The 10 $\mathcal{T}$-odd dipoles ($V_1$) and octupoles ($V_3$) close into $\mathfrak{so}(5) \simeq \mathfrak{sp}(2)$ (independent of $\theta^y$), while the 5 $\mathcal{T}$-even quadrupoles $\Gamma^a$ ($i\eta^x\theta^y, i\eta^y\theta^y, i\eta^z\theta^y, -i\theta^x\theta^y, i\theta^z\theta^y$ on $D_6 = +1$) satisfy $\{\Gamma^a, \Gamma^b\} = 2\delta_{ab}\mathbf{1}_8$ and $\Gamma^1\Gamma^2\Gamma^3\Gamma^4\Gamma^5 = +D_6$. This explains why $\mathbf{4}$ and $\overline{\mathbf{4}}$ are isomorphic under $\mathrm{SU}(2)_{\mathrm{prin}} \subset \mathrm{Sp}(2)$ (intertwined by $-i\theta^y$, which commutes with all of $\mathfrak{so}(5)$) yet inequivalent under $\mathrm{SU}(4)$: $-i\theta^y$ reverses all five quadrupoles and flips the cubic Pfaffian Casimir $C_3 = \frac{1}{720}\epsilon_{abcdef}L_{ab}L_{cd}L_{ef} = \frac{1}{8}D_6$ between $+\frac{1}{8}$ and $-\frac{1}{8}$, whereas $\mathbf{S}^2 = \frac{15}{4}\mathbf{1}_8$ and $C_2(\mathfrak{so}(6)) = \frac{15}{4}\mathbf{1}_8$ cannot tell $\mathbf{4}$ apart from $\overline{\mathbf{4}}$.

Consequently, spin-$3/2$ has **zero** continuous quadratic gauge Lie algebra ($\mathfrak{z}_{\mathfrak{so}(6)}(\mathfrak{su}(2)_{\mathrm{prin}}) = 0$): its local gauge group is strictly discrete $\mathbb{Z}_2 = \{\mathbf{1}, D_6\}$, while its full associative commutant in $\mathrm{End}(\mathbb{C}^8)$ is $\mathrm{span}_{\mathbb{C}}\{\mathbf{1}, \theta^y, D_6, iD_6\theta^y\} \simeq M_2(\mathbb{C})$ (Clifford degrees $0, 1, 5, 6$). Crucially (**[MF / Conjecture]**), two operators that coincide on $D_6 = +1$—such as $S_{\mathrm{bilin}}^a$ vs.\ Jin *et al.*'s gauge-factored $S_{\mathrm{Jin}}^a = \frac{i}{2}\eta^a(\theta^{xyz} - \tilde{\theta}^a)$, or $(S^z)^2 - \frac{5}{4} = -\eta^x\eta^y\eta^z\theta^z$ vs.\ $-i\theta^x\theta^y$—differ on $D_6 = -1$ and therefore yield different unprojected Gaussian mean-field energies and flux behaviors whenever $|\langle D_6\rangle| < 1$.

<details class="seminar-appendix-drawer" id="drawer-fock-ladders-spin32" markdown="1">
<summary>Section 7 Reference Table — Complete 8-State Cartan-Aligned Fock Ladder for M = 6</summary>

In the basis $|n_1 n_2 n_3\rangle$ built from $d_1 = (\eta^x + i\eta^y)/2$, $d_2 = (\theta^x + i\theta^y)/2$, and $d_3 = (\eta^z + i\theta^z)/2$, both sectors realize the exact Condon–Shortley spin-$3/2$ matrices under $S_+ = S^x + iS^y$:

| State | Weight $(H_1,H_2,H_3)$ | $D_6$ | Sector | $m_S$ | Condon–Shortley Eigenstate and $S_+$ Action |
| --- | --- | --- | --- | --- | --- |
| $\|101\rangle$ | $(+\frac{1}{2},-\frac{1}{2},+\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $+\frac{3}{2}$ | $\|+\frac{3}{2}\rangle_+ = -\|101\rangle$, $S_+\|101\rangle = 0$ |
| $\|011\rangle$ | $(-\frac{1}{2},+\frac{1}{2},+\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $+\frac{1}{2}$ | $\|+\frac{1}{2}\rangle_+ = i\|011\rangle$, $S_+\|011\rangle = i\sqrt{3}\|101\rangle$ |
| $\|110\rangle$ | $(+\frac{1}{2},+\frac{1}{2},-\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $-\frac{1}{2}$ | $\|-\frac{1}{2}\rangle_+ = i\|110\rangle$, $S_+\|110\rangle = 2\|011\rangle$ |
| $\|000\rangle$ | $(-\frac{1}{2},-\frac{1}{2},-\frac{1}{2})$ | $+1$ | $\mathbf{4}$ | $-\frac{3}{2}$ | $\|-\frac{3}{2}\rangle_+ = \|000\rangle$, $S_+\|000\rangle = i\sqrt{3}\|110\rangle$ |
| $\|111\rangle$ | $(+\frac{1}{2},+\frac{1}{2},+\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $+\frac{3}{2}$ | $\|+\frac{3}{2}\rangle_- = \|111\rangle$, $S_+\|111\rangle = 0$ |
| $\|001\rangle$ | $(-\frac{1}{2},-\frac{1}{2},+\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $+\frac{1}{2}$ | $\|+\frac{1}{2}\rangle_- = -i\|001\rangle$, $S_+\|001\rangle = i\sqrt{3}\|111\rangle$ |
| $\|100\rangle$ | $(+\frac{1}{2},-\frac{1}{2},-\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $-\frac{1}{2}$ | $\|-\frac{1}{2}\rangle_- = i\|100\rangle$, $S_+\|100\rangle = -2\|001\rangle$ |
| $\|010\rangle$ | $(-\frac{1}{2},+\frac{1}{2},-\frac{1}{2})$ | $-1$ | $\overline{\mathbf{4}}$ | $-\frac{3}{2}$ | $\|-\frac{3}{2}\rangle_- = \|010\rangle$, $S_+\|010\rangle = i\sqrt{3}\|100\rangle$ |

</details>

## 8. Cubic ($O_h$) and trigonal ($D_{3d}$) symmetries in honeycomb magnets {#cubic-and-trigonal}

In edge-sharing octahedral Kitaev magnets, the 2D honeycomb layer lies perpendicular to the cubic $[111]$ axis, so local orbitals transform under the 3D cubic group $O_h$ (or trigonal $D_{3d}$ under $[111]$ distortion). The five proper cubic irreps $\Gamma_1 (A_1)$, $\Gamma_2 (A_2)$, $\Gamma_3 (E)$, $\Gamma_4 (T_1)$, and $\Gamma_5 (T_2)$ distinguish axial dipoles ($\Gamma_4$: $C_{4z}(J^z) = +J^z$) from off-diagonal quadrupoles ($\Gamma_5$: $C_{4z}(O_{xy}) = -O_{xy}$). Branching $\mathbb{R}^6 = V_2 \oplus V_0$ under $O_h$ yields (**[Theorem]**):

$$
\mathbb{R}^6 = V_2 \oplus V_0 \;\xrightarrow{\;O_h\;}\; \underbrace{\Gamma_5\,(T_{2g})}_{\vec{\eta}\,=\,(\eta^x,\,\eta^y,\,\eta^z)} \;\oplus\; \underbrace{\Gamma_3\,(E_g)}_{(\theta^x,\,\theta^z)} \;\oplus\; \underbrace{\Gamma_1\,(A_{1g})}_{\theta^y}.
$$

Under $C_{4z} = \exp(-i\frac{\pi}{2}S_{\mathrm{bilin}}^z)$, we have $C_{4z}^\dagger(\eta^x,\eta^y,\eta^z)C_{4z} = (\eta^y, -\eta^x, -\eta^z)$ (certifying $T_{2g}$ parity $-1$ on $\eta^z$), while $C_{4z}^\dagger(\theta^x, \theta^y, \theta^z)C_{4z} = (+\theta^x, +\theta^y, -\theta^z)$. Thus $\eta^z\theta^z$ is $C_{4z}$-invariant for $S^z$, and applying the threefold $[111]$ rotation $C_3$ ($x \to y \to z \to x$) rotates $(\theta^z, \theta^x)$ by $120^\circ$ to generate both triads $u_\theta^z = \theta^z$, $u_\theta^{x,y} = -\frac{1}{2}\theta^z \pm \frac{\sqrt{3}}{2}\theta^x$ (entering $J^a, T^a_{\Gamma_4}$) and $v_\theta^z = \theta^x$, $v_\theta^{x,y} = -\frac{1}{2}\theta^x \mp \frac{\sqrt{3}}{2}\theta^z$ (entering $T^a_{\Gamma_5}$). Lowering $O_h \to D_{3d}$ splits $\Gamma_5 \to A_{1g} \oplus E_g$ along $[111]$ and produces the $[111]$ single-ion anisotropy $(S^c)^2 - \frac{5}{4} \stackrel{D_6=+1}{=} +\frac{i}{\sqrt{3}}(\eta^x + \eta^y + \eta^z)\theta^y$ (**[Projected $D=+1$]**).

## 9. The $\Lambda^2(\mathbb{R}^M)$ master key to honeycomb integrability ($3+9+3=15$) {#integrability-master-key}

A honeycomb bond interaction $\sum_{\langle ij\rangle_a} K_a A_i^a A_j^a$ solves in free Majoranas coupled to static $\mathbb{Z}_2$ fluxes $u_{ij}^a = i\eta_i^a\eta_j^a$ only when each site donates one dedicated gauge Majorana $\eta_i^a$ per bond and $A_i^a = i\eta_i^a M_i^a$ pairs it with a single degree-$1$ matter Majorana $M_i^a$ (**[Theorem]**). For $S=1/2$ ($M=4$, $4-2=2$), $D_4=+1$ turns gauge-gauge pairs $\frac{1}{2}\epsilon_{abc}b^b b^c$ into cross-bilinears $b^a c$, making pure dipolar Kitaev integrable. For $S=3/2$ ($M=6$, $6-2=4$), $\binom{6}{2}=15$ bilinears match all $15$ multipoles with zero redundancy, and $D_6=+1$ maps gauge-gauge pairs $\eta^b\eta^c$ onto *quartic* strings $\eta^a\theta^{xyz}$. Partitioning $\Lambda^2(\mathbb{R}^3_\eta \oplus \mathbb{R}^3_\theta)$ into **Box 1** ($\Lambda^2\mathbb{R}^3_\eta$, 3 gauge-gauge pairs), **Box 2** ($\mathbb{R}^3_\eta \otimes \mathbb{R}^3_\theta$, 9 integrable cross-bilinears), and **Box 3** ($\Lambda^2\mathbb{R}^3_\theta$, 3 flux-preserving on-site fields $O_{3z^2-r^2}, O_{x^2-y^2}, T^{xyz}$) classifies the three flagship spin-$3/2$ models directly:

- **Pure dipolar $S=3/2$ Kitaev model (Jin *et al.* 2022):** Combines Box 1 and Box 2 via $S_{\mathrm{Jin}}^a = \frac{i}{2}\eta^a(\theta^{xyz} - \tilde{\theta}^a)$ (**[Projected $D=+1$]**), preserving exact static $\mathbb{Z}_2$ fluxes $[u_{ij}^a, H] = 0$ alongside quartic/sextic $\theta$ interactions and an emergent flat $\theta^y$ band at $D_z = 0$. Sending $[001]$ anisotropy $D_z \to \infty$ locks $i\theta^x\theta^y = +1$ ($\eta^x\eta^y\eta^z\theta^z = +1$); since $(\eta^a\theta^z)^2 = -\mathbf{1}$, $\eta^b\eta^c = -\eta^a\theta^z$ projects $\mathrm{Cl}_{6,0} \to \mathrm{Cl}_{4,0}$ with $S^x \to -i\eta^x\theta^z$, $S^y \to -i\eta^y\theta^z$, and $S^z \to +\frac{i}{2}\eta^z\theta^z$, adiabatically connecting to Kitaev's $S=1/2$ Dirac spin liquid with rescaled transition $J_z = 8J$.
- **Quadrupolar spin liquid and exact octupolar-Kondo bilayer (de Farias *et al.* 2020):** Coupling only Box-2 quadrupoles $O_{yz}, O_{zx}, O_{xy}$ leaves $\theta^y$ free, and adding a 4-Majorana Kondo coupling to flat conduction Majoranas $(\zeta^1,\zeta^2)$ remains free-Majorana integrable because $H_K = J_K\sum_i \zeta_i^1\zeta_i^2\theta_i^x\theta_i^z = +J_K\sum_i \hat{v}_i(\phi_i)(i\tilde{\zeta}_i^\perp\theta_i^x)$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**), where $\hat{v}_i(\phi_i) = -i(\cos\phi_i\,\zeta_i^1 + \sin\phi_i\,\zeta_i^2)\theta_i^z = \pm 1$ are commuting local $\mathbb{Z}_2$ invariants.
- **Integrable dipole-octupole Kugel–Khomskii line (Natori, Jin, and Knolle 2023):** The combination $2J^a - T^a_{\Gamma_4} = \frac{5}{2}i\eta^a u_\theta^a$ (**[Exact on $\mathcal{H}_{\mathrm{ext}}$]**) cancels Box 1 identically, producing an exactly solvable spin-orbital Kitaev line related to Yao–Lee and Chulliparambil *et al.*

## References {#references}

- M. F. Atiyah, R. Bott, and A. Shapiro, *Clifford modules*, Topology **3** (Suppl. 1), 3–38 (1964), [doi:10.1016/0040-9383(64)90003-5](https://doi.org/10.1016/0040-9383(64)90003-5).
- H. B. Lawson, Jr. and M.-L. Michelsohn, *Spin Geometry* (Princeton University Press, 1989); W. Fulton and J. Harris, *Representation Theory: A First Course* (Springer, 1991); P. Lounesto, *Clifford Algebras and Spinors*, 2nd ed. (Cambridge University Press, 2001).
- E. B. Dynkin, *Semisimple subalgebras of semisimple Lie algebras*, Mat. Sb. **30**, 349–462 (1952).
- I. Affleck, Z. Zou, T. Hsu, and P. W. Anderson, *SU(2) gauge symmetry of the large-U limit of the Hubbard model*, Phys. Rev. B **38**, 745–747 (1988); R. R. Biswas, L. Fu, C. R. Laumann, and S. Sachdev, Phys. Rev. B **83**, 245131 (2011).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006); G. Baskaran, D. Sen, and R. Shankar, Phys. Rev. B **78**, 115116 (2008); G. Jackeli and G. Khaliullin, Phys. Rev. Lett. **102**, 017205 (2009).
- C. Wu, J.-p. Hu, and S.-c. Zhang, *Exact SO(5) symmetry in the spin-3/2 fermionic system*, Phys. Rev. Lett. **91**, 186402 (2003); C. Wu, Mod. Phys. Lett. B **20**, 1707–1738 (2006).
- H. Yao, S.-C. Zhang, and S. A. Kivelson, Phys. Rev. Lett. **102**, 217202 (2009); H. Yao and D.-H. Lee, Phys. Rev. Lett. **107**, 087205 (2011); F. Wang and A. Vishwanath, Phys. Rev. B **80**, 064413 (2009).
- W. M. H. Natori, E. C. Andrade, E. Miranda, and R. G. Pereira, Phys. Rev. Lett. **117**, 017204 (2016); C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, Phys. Rev. B **102**, 075110 (2020), [doi:10.1103/PhysRevB.102.075110](https://doi.org/10.1103/PhysRevB.102.075110).
- S. Chulliparambil, U. F. P. Seifert, M. Vojta, L. Janssen, and H.-H. Tu, Phys. Rev. B **102**, 201111(R) (2020); H.-K. Jin, W. M. H. Natori, F. Pollmann, and J. Knolle, *Unveiling the S = 3/2 Kitaev honeycomb spin liquids*, Nat. Commun. **13**, 3813 (2022), [doi:10.1038/s41467-022-31503-0](https://doi.org/10.1038/s41467-022-31503-0); W. M. H. Natori, H.-K. Jin, and J. Knolle, Phys. Rev. B **108**, 075111 (2023).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes*, Phys. Rev. Research **5**, 023067 (2023), [doi:10.1103/PhysRevResearch.5.023067](https://doi.org/10.1103/PhysRevResearch.5.023067); H. Ma, Phys. Rev. Lett. **130**, 156701 (2023).
