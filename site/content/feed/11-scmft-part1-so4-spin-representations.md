---
id: "scmft-part1-so4-spin-representations"
title: "Majorana Mean-Field Theory (Part 1): Spin-1/2 Fractionalization, SO(4) Algebra, and Projective Groups"
subtitle: "From Abrikosov complex spinons and the SU(2) matrix F to pure gamma^mu representations, general-M rigidity, and the Spin(4) -> SO(4) -> PSO(4) ladder"
date: "2026-12"
revised_at: "2026-12"
order: 91
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–4)"
prerequisites: "Standard quantum spin-1/2 algebra and canonical fermionic anticommutation relations."
conventions: "Spin-1/2 units S_i = sigma_i/2; upward-indexed Majorana quartet gamma_i = (gamma_i^0, gamma_i^x, gamma_i^y, gamma_i^z)^T with {gamma_i^mu, gamma_j^nu} = 2 delta_{ij} delta^{mu nu} 1; local parity D_i = gamma_i^x gamma_i^y gamma_i^z gamma_i^0 = +1; Cartesian spin indices a, b, c in {x, y, z}; orthonormal SO(4) generators (L^a, R^a)."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "parton-theory"
  - "lie-algebra"
  - "projective-groups"
  - "quantum-spin-liquids"
keywords:
  - "SO(4) fractionalization"
  - "Abrikosov fermions"
  - "Kitaev representation"
  - "Majorana partons"
  - "Hodge duality"
  - "projective orthogonal group"
  - "projective symmetry group"
figures:
  - src: "../../assets/img/gallery/feed/scmft-so4-spin-representations.svg"
    alt: "Four-dimensional local Majorana Fock space split into physical spin and unphysical gauge sectors, alongside the isotropic one-parameter family M^(eta) = L + eta R unifying Kitaev, chiral SO(4), and SO(3) realizations"
    caption: "Unified SO(4) parton geometry in pure gamma^mu notation: the local four-state room splits cleanly under Hodge duality into physical spin (D = +1) and gauge (D = -1), while the same (L^a, R^a) matrices describe spinful electrons without redundancy."
    kind: "labeled-svg"
    max_width: "100%"
  - src: "../../assets/img/gallery/feed/scmft-projective-group-tower.svg"
    alt: "Two-step M=4 covering tower Spin(4) -> SO(4) -> PSO(4) contrasting eta = +1, 0, and -1, paired with the odd-M vs even-M rigidity dichotomy, improper Pin(4) reflections, and Wen's projective symmetry groups"
    caption: "Projective-group covering tower for M = 4 Majoranas alongside the odd-M vs. even-M parity dichotomy governing where the quantum Z_2 sign enters and how lattice Projective Symmetry Groups (PSGs) emerge."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 1 of a self-contained four-part theoretical review of self-consistent Majorana mean-field theory: how embedding a spin-1/2 in four Majoranas yields the universal so(4) = su(2)_L + su(2)_R ideals, why exact Lie homomorphisms differ sharply from projected sections such as Kitaev's eta = -1, how Cartan spinor pullbacks single out M = 3 and M = 4 across all dimensions, and how projective groups connect directly to Wen's PSGs."
---

Why do two physicists studying the same spin-$1/2$ Hamiltonian with Majorana mean-field theory sometimes obtain completely different phase diagrams, even though both start from algebraically exact spin representations? The answer begins with a simple geometric picture.

A single spin-$1/2$ lives in a two-dimensional room $\mathcal{H}_{\mathrm{phys}} \cong \mathbb{C}^2$ that is too small to split a spin flip into independent emergent quasiparticles. Introducing four Hermitian Majorana fermions (equivalently, two complex Abrikosov fermions) doubles that room to a four-dimensional local Fock space $\mathcal{F} \cong \mathbb{C}^4 = \mathcal{F}_+ \oplus \mathcal{F}_-$: one half ($\mathcal{F}_+$, parity $D = +1$) is the true physical spin-$1/2$ doublet, while the other half ($\mathcal{F}_-$, parity $D = -1$) is an unphysical mirror doublet governed by an independent $\mathrm{SU}(2)$ gauge algebra $\mathbf{G}$.

This self-contained four-part series develops the theoretical foundations of self-consistent Majorana mean-field theory (sc-MFT) in a unified spin-$1/2$, pure-$\gamma^\mu$ $\mathrm{SO}(4)$ formalism—separating exact operator algebra, variational Gaussian structure, and algorithmic methodology cleanly, without numerical phase diagrams.

## 1. From Abrikosov spinons and the matrix $\mathsf{F}$ to $\mathrm{SU}(2)$ gauge redundancy {#abrikosov}

Omitting site indices while all relations are strictly local, introduce two canonical complex fermions (*Abrikosov spinons*) $f = (f_\uparrow, f_\downarrow)^T$ satisfying $\{f_\sigma, f_{\sigma'}^\dagger\} = \delta_{\sigma\sigma'}\mathbf{1}$ and $\{f_\sigma, f_{\sigma'}\} = 0$. The four-dimensional local Fock space splits by total fermion occupation $n_\uparrow + n_\downarrow$ into the singly occupied physical spin doublet $\mathcal{F}_+ = \mathrm{span}\{f_\uparrow^\dagger|0\rangle, f_\downarrow^\dagger|0\rangle\}$ and the unphysical even-occupation doublet $\mathcal{F}_- = \mathrm{span}\{|0\rangle, f_\uparrow^\dagger f_\downarrow^\dagger|0\rangle\}$.

Collecting particles and holes into the $2\times 2$ matrix operator (Affleck–Zou–Hsu–Anderson 1988; Hermele 2007; You–Kimchi–Vishwanath 2012)

$$
\mathsf{F} \equiv \begin{pmatrix} f_\uparrow & -f_\downarrow^\dagger \\ f_\downarrow & f_\uparrow^\dagger \end{pmatrix},
$$

makes the two independent $\mathrm{SU}(2)$ actions manifest: left multiplication $\mathsf{F} \mapsto u^\dagger \mathsf{F}$ rotates physical spin, while right multiplication $\mathsf{F} \mapsto \mathsf{F} g$ performs local $\mathrm{SU}(2)$ particle–hole gauge rotations leaving every physical spin operator invariant. Taking traces against Pauli matrices $\sigma^a$ ($a, b, c \in \{x, y, z\}$) defines the physical spin $\mathbf{S}$ and the commuting gauge generator $\mathbf{G}$:

$$
S^a \equiv \frac{1}{4}\operatorname{tr}\bigl(\mathsf{F}^\dagger \sigma^a \mathsf{F}\bigr) = \frac{1}{2}f^\dagger \sigma^a f,
\qquad
G^a \equiv \frac{1}{4}\operatorname{tr}\bigl(\mathsf{F} \sigma^a \mathsf{F}^\dagger\bigr).
$$

Explicitly, $G^x + \mathrm{i} G^y = f_\downarrow f_\uparrow$, $G^x - \mathrm{i} G^y = f_\uparrow^\dagger f_\downarrow^\dagger$, and $G^z = \frac{1}{2}(\mathbf{1} - n_\uparrow - n_\downarrow)$. They obey two mutually commuting $\mathfrak{su}(2)$ algebras, $[S^a, S^b] = \mathrm{i}\epsilon_{abc}S^c$, $[G^a, G^b] = \mathrm{i}\epsilon_{abc}G^c$, and $[S^a, G^b] = 0$. Physical states are selected equivalently by single occupancy, vanishing gauge generators, or the spin-$1/2$ Casimir:

$$
\begin{aligned}
|\Psi\rangle \in \mathcal{F}_+
&\iff (n_\uparrow + n_\downarrow)|\Psi\rangle = |\Psi\rangle \\
&\iff G^a|\Psi\rangle = 0\;(\forall a)
\iff \mathbf{G}^2|\Psi\rangle = 0
\iff \mathbf{S}^2|\Psi\rangle = \frac{3}{4}|\Psi\rangle.
\end{aligned}
$$

## 2. Four real Majoranas, Lie ideals, and the universal $(\mathsf{L}^a, \mathsf{R}^a)$ basis {#universal-lr}

To keep real $\mathrm{SO}(4)$ covariance manifest, split $(f_\uparrow, f_\downarrow)$ into four upward-indexed Hermitian Majorana operators $\gamma = (\gamma^0, \gamma^x, \gamma^y, \gamma^z)^T$ (in Kitaev's original notation, $\gamma^0 \equiv c$ and $\gamma^a \equiv b^a$; keeping $\gamma^\mu$ uniform with $\mu \in \{0,x,y,z\}$ treats all four components symmetrically) via the Coleman–Miranda–Tsvelik bijection:

$$
\begin{aligned}
\gamma^0 &= -(f_\uparrow + f_\uparrow^\dagger), & \gamma^z &= -\mathrm{i}(f_\uparrow - f_\uparrow^\dagger), \\
\gamma^y &= -(f_\downarrow + f_\downarrow^\dagger), & \gamma^x &= -\mathrm{i}(f_\downarrow - f_\downarrow^\dagger),
\end{aligned}
\qquad
\{\gamma^\mu, \gamma^\nu\} = 2\delta^{\mu\nu}\mathbf{1}.
$$

In these variables, $\mathsf{F} = -\frac{1}{2}\bigl(\gamma^0\,\mathbf{1}_2 - \mathrm{i}\sum_a \gamma^a \sigma^a\bigr)$ is literally a quaternion, and Kitaev's local parity operator matches minus the fermion parity identically:

$$
D \equiv \gamma^x \gamma^y \gamma^z \gamma^0 = -(-1)^{n_\uparrow + n_\downarrow},
\qquad
D^2 = \mathbf{1},
\qquad
P_\pm \equiv \frac{\mathbf{1} \pm D}{2}.
$$

Every real skew-symmetric $4\times 4$ matrix $\mathsf{A} \in \mathfrak{so}(4)$ ($\mathsf{A}^T = -\mathsf{A}$) quantizes to a parity-even Hermitian bilinear

$$
\hat{\mathcal{O}}_{\mathsf{A}}(\gamma) \equiv \frac{\mathrm{i}}{4}\gamma^T \mathsf{A}\,\gamma = \frac{\mathrm{i}}{4}\sum_{\mu,\nu} \mathsf{A}_{\mu\nu}\,\gamma^\mu\gamma^\nu \qquad \bigl(\mathsf{A} \in \mathfrak{so}(4)\bigr),
$$

preserving Lie brackets ($[\hat{\mathcal{O}}_{\mathsf{A}}, \hat{\mathcal{O}}_{\mathsf{B}}] = \mathrm{i}\hat{\mathcal{O}}_{[\mathsf{A},\mathsf{B}]}$ for all $\mathsf{A}, \mathsf{B} \in \mathfrak{so}(4)$) and obeying an exact **Hodge–parity duality** under $(\star\mathsf{A})_{\mu\nu} \equiv \frac{1}{2}\epsilon_{\mu\nu\rho\sigma}\mathsf{A}_{\rho\sigma}$ ($\epsilon_{0xyz}=+1$):

$$
D\,\hat{\mathcal{O}}_{\mathsf{A}}(\gamma) = +\hat{\mathcal{O}}_{\star\mathsf{A}}(\gamma) \qquad \bigl(\mathsf{A} \in \mathfrak{so}(4)\bigr).
$$

**Why Lie-algebra ideals explain commuting spin and gauge halves:** A subspace $\mathfrak{i} \subset \mathfrak{g}$ is a Lie-algebra *ideal* if $[\mathfrak{g}, \mathfrak{i}] \subseteq \mathfrak{i}$. Whenever a Lie algebra decomposes as a direct sum of two complementary ideals $\mathfrak{g} = \mathfrak{i}_+ \oplus \mathfrak{i}_-$, their cross-commutator lies in both simultaneously, $[\mathfrak{i}_+, \mathfrak{i}_-] \subseteq \mathfrak{i}_+ \cap \mathfrak{i}_- = \{0\}$, forcing them to commute automatically. Because $\star^2 = +\mathrm{id}$ and $\star[\mathsf{A}, \mathsf{B}] = [\mathsf{A}, \star\mathsf{B}]$, $\mathfrak{so}(4)$ splits orthogonally under the Frobenius inner product $\langle\mathsf{A},\mathsf{B}\rangle_F \equiv \operatorname{Tr}(\mathsf{A}^T\mathsf{B}) = -\operatorname{Tr}(\mathsf{A}\mathsf{B})$ into two $3$-dimensional ideals—the **self-dual** ideal $\mathfrak{su}(2)_L$ ($\star\mathsf{L}^a = +\mathsf{L}^a$) and the **anti-self-dual** ideal $\mathfrak{su}(2)_R$ ($\star\mathsf{R}^a = -\mathsf{R}^a$):

$$
\begin{aligned}
(\mathsf{L}^a)_{0,a} &= -\frac{1}{2}, & (\mathsf{L}^a)_{a,0} &= +\frac{1}{2}, & (\mathsf{L}^a)_{b,c} &= -\frac{1}{2}\epsilon_{abc}, \\
(\mathsf{R}^a)_{0,a} &= +\frac{1}{2}, & (\mathsf{R}^a)_{a,0} &= -\frac{1}{2}, & (\mathsf{R}^a)_{b,c} &= -\frac{1}{2}\epsilon_{abc}.
\end{aligned}
$$

These six matrices form an orthonormal basis of $\mathfrak{so}(4)$ satisfying $[\mathsf{L}^a,\mathsf{L}^b] = \epsilon_{abc}\mathsf{L}^c$, $[\mathsf{R}^a,\mathsf{R}^b] = \epsilon_{abc}\mathsf{R}^c$, $[\mathsf{L}^a,\mathsf{R}^b] = 0$, and $(2\mathsf{L}^a)^2 = (2\mathsf{R}^a)^2 = -\mathbf{1}_4$. Quantizing them and multiplying through by $2$ displays the Pauli-scaled spin and gauge operators cleanly:

$$
\begin{aligned}
2S^a &= 2\hat{\mathcal{O}}_{\mathsf{L}^a}(\gamma) = \frac{\mathrm{i}}{2}\gamma^T \mathsf{L}^a \gamma = \frac{\mathrm{i}}{2}\Bigl(\gamma^a\gamma^0 - \frac{1}{2}\epsilon_{abc}\gamma^b\gamma^c\Bigr) = P_+\bigl(\mathrm{i}\gamma^a\gamma^0\bigr)P_+, \\
2G^a &= 2\hat{\mathcal{O}}_{\mathsf{R}^a}(\gamma) = \frac{\mathrm{i}}{2}\gamma^T \mathsf{R}^a \gamma = -\frac{\mathrm{i}}{2}\Bigl(\gamma^a\gamma^0 + \frac{1}{2}\epsilon_{abc}\gamma^b\gamma^c\Bigr) = -P_-\bigl(\mathrm{i}\gamma^a\gamma^0\bigr)P_-,
\end{aligned}
$$

with exact Casimir identities $(S^a)^2 = \frac{1}{4}P_+$, $(G^a)^2 = \frac{1}{4}P_-$, $\mathbf{S}^2 = \frac{3}{4}P_+$, and $\mathbf{G}^2 = \frac{3}{4}P_-$.

## 3. Projected realizations in $\mathbb{R}^4$, general-$M$ rigidity, and projective groups {#classification}

Fixing $V = \mathbb{R}^4$ and the physical parity projector $P_+ = (\mathbf{1} + D)/2$, **every projected quadratic realization** $\hat{S}^a = \frac{\mathrm{i}}{4}\gamma^T \mathsf{M}^a \gamma$ obeying $P_+ \hat{S}^a P_+ = S^a$ is parameterized uniquely by a real $3\times 3$ gauge-admixture matrix $C = (C^{ab}) \in \mathbb{R}^{3\times 3}$:

$$
\mathsf{M}^a = \mathsf{L}^a + \sum_{b\in\{x,y,z\}} C^{ab}\,\mathsf{R}^b
\qquad\Longleftrightarrow\qquad
\hat{S}^a = S^a + \sum_{b\in\{x,y,z\}} C^{ab}\,G^b.
$$

Restricting to the isotropic one-parameter family $C^{ab} = \eta\,\delta_{ab}$ ($\mathsf{M}^{(\eta)a} = \mathsf{L}^a + \eta\,\mathsf{R}^a$, $\hat{\mathbf{S}}^{(\eta)} = \mathbf{S} + \eta\,\mathbf{G}$) yields the exact unprojected commutator and Casimir laws:

$$
\bigl[\hat{S}^{(\eta)a}, \hat{S}^{(\eta)b}\bigr] = \mathrm{i}\epsilon_{abc}\Bigl(\hat{S}^{(\eta)c} + \eta(\eta - 1)G^c\Bigr),
\qquad
\bigl(\hat{\mathbf{S}}^{(\eta)}\bigr)^2 = \frac{3}{8}(1+\eta^2)\mathbf{1} + \frac{3}{8}(1-\eta^2)D.
$$

This single parameter unifies the three standard choices in the literature:

1. **Chiral $\mathrm{SO}(4)$ / projected spin ($\eta = 0$, $\mathsf{M}^{(0)a} = \mathsf{L}^a$):** $2\hat{S}^{(0)a} = 2S^a = P_+(\mathrm{i}\gamma^a\gamma^0)P_+$. Strictly zero coupling to the unphysical $D = -1$ mirror sector; ideal for spin–electron Kondo vertices (Part 3).
2. **Kitaev single-pair realization ($\eta = -1$, $\mathsf{N}^a \equiv \mathsf{L}^a - \mathsf{R}^a$):** $2\hat{S}^{(-1)a} = \mathrm{i}\gamma^a\gamma^0$. Closes $\mathfrak{su}(2)$ only modulo $+2\mathbf{G}$, yet collapses a Kitaev bond $-K\sigma_i^a\sigma_j^a$ to a single quartic product $+K(\mathrm{i}\gamma_i^a\gamma_j^a)(\mathrm{i}\gamma_i^0\gamma_j^0)$, making the pure Kitaev spin liquid an exact Gaussian saddle point.
3. **$\mathrm{SO}(3)$ three-Majorana representation ($\eta = +1$, $\mathsf{L}^a + \mathsf{R}^a$):** $2\hat{S}^{(+1)a} = -\frac{\mathrm{i}}{2}\epsilon_{abc}\gamma^b\gamma^c$ (Fu–Knolle–Perkins 2018). Closes $\mathfrak{su}(2)$ globally on $\mathcal{F}$ while decoupling $\gamma^0$ completely as a local constant of motion.

### Exact Lie homomorphisms vs. projected sections, general-$M$ rigidity, and the projective-group ladder {#projective-ladder}

It is essential not to conflate the $9$-parameter family of *projected* realizations in $\mathbb{R}^4$ with *exact* Lie algebra homomorphisms $\mathfrak{su}(2) \to \mathfrak{so}(M)$. Three representation-theoretic theorems sharpen the picture completely:

- **Exact homomorphisms inside $\mathbb{R}^4$:** Requiring $[\mathsf{M}^a, \mathsf{M}^b] = \epsilon_{abc}\mathsf{M}^c$ globally on $\mathcal{F}$ forces the cofactor condition $\operatorname{cof}(C) = C$, whose **only** real solutions are $C = 0$ ($\eta = 0$) and $C \in \mathrm{SO}(3)$ (gauge-conjugate to $\eta = +1$). Every other $C \in \mathbb{R}^{3\times 3}$ is merely a *projected linear section* of $\pi_L: \mathfrak{so}(4) \twoheadrightarrow \mathfrak{su}(2)_L$. Kitaev's $C = -\mathbf{1}_3$ ($\eta = -1$) has $\det C = -1$: it acts on $\mathcal{F}_-$ as an **anti-homomorphism** $-\mathbf{G}$ (reversing the Lie bracket on $D=-1$ while keeping the global Casimir $(\hat{\mathbf{S}}^{(-1)})^2 = \frac{3}{4}\mathbf{1}$ intact).
- **General-$\mathbb{R}^M$ spin-$1/2$ rigidity (Dynkin 1952; Schaden & Reuther 2023):** Across arbitrary finite dimensions $M$, orthogonal embeddings $\phi: \mathfrak{su}(2) \to \mathfrak{so}(M)$ split into real irreps $W_j^{\mathbb{R}}$ (integer spin, $\dim = 2j+1$, Frobenius–Schur $+1$; quaternionic half-integer spin, $\dim = 4j+2$, FS $-1$, carrying an automatic $\mathfrak{su}(2)$ commutant). Pulling back to the $2^{\lfloor M/2\rfloor}$-dimensional Clifford spinor space $\mathcal{S}_M$ gives the exact additive highest-spin formula
$$
J_{\max}(\mathcal{S}_M) = \sum_{\text{int } j_\ell}\frac{j_\ell(j_\ell + 1)}{4} + \sum_{\text{half-int } j_\ell}\frac{(j_\ell + \tfrac{1}{2})^2}{2}.
$$
Demanding zero higher-spin contamination ($J_{\max} = \frac{1}{2}$) leaves **uniquely two families** up to $\mathrm{O}(M)$ equivalence: **Family I** ($V = W_1^{\mathbb{R}} \oplus \mathbb{R}^p = \mathbb{R}^{3+p}$, minimal $M=3$ with $\mathcal{S}_3 \cong V_{1/2}$, and $M=4$ at $\eta=+1$) and **Family II** ($V = W_{1/2}^{\mathbb{R}} \oplus \mathbb{R}^p = \mathbb{R}^{4+p}$, minimal $M=4$ at $\eta=0$ with $\mathcal{S}_4 \cong V_{1/2}\oplus 2V_0$). Requiring *both* global $\mathfrak{su}(2)$ brackets and global Casimir $\frac{3}{4}\mathbf{1}$ singles out Family I uniquely; for higher spins, zero-unphysical-sector irreps exist solely at $j=1$ ($S=1/2$, $\mathbb{R}^3$) and $j=2$ ($S=3/2$, $\mathbb{R}^5$).
- **The projective-group ladder $\mathrm{Spin}(4) \twoheadrightarrow \mathrm{SO}(4) \twoheadrightarrow \mathrm{PSO}(4)$ (Bargmann 1954; Wen 2002):** Physical spin rotations form the projective group $\mathrm{SO}(3) \cong \mathrm{PSU}(2)$, with $H^2(\mathrm{SO}(3),\mathrm{U}(1)) \cong \mathbb{Z}_2$. Lifting $\eta = +1$ and $\eta = 0$ upward along $\mathrm{Spin}(4) = \mathrm{SU}(2)_L\times\mathrm{SU}(2)_R \xrightarrow{2:1} \mathrm{SO}(4) \xrightarrow{2:1} \mathrm{PSO}(4) \cong \mathrm{PSU}(2)_L\times\mathrm{PSU}(2)_R$ reveals why odd and even $M$ behave differently:
  - For **odd $M$** (like $M=3$), $-\mathbf{1}_M \notin \mathrm{SO}(M)$, so $\mathrm{PSO}(M) = \mathrm{SO}(M)$ has trivial center. The Majoranas must carry integer spin ($\gamma \mapsto +\gamma$ at $2\pi$, just like $\eta = +1$ on $\mathrm{SO}(4)$), and the $\mathbb{Z}_2$ sign enters only at the $\mathrm{Spin}(M)$ lift via a nontrivial second Stiefel–Whitney class $w_2 \neq 0$.
  - For **even $M$** (like $M=4$), $-\mathbf{1}_M \in \mathrm{SO}(M)$ gives $\mathrm{PSO}(4)$ a $\mathbb{Z}_2$ center, allowing the projective sign to act **directly on the Majoranas** at $\eta = 0$ ($e^{2\pi\mathsf{L}^z} = -\mathbf{1}_4$), while inside $\mathrm{Spin}(4)$ we obtain $e^{-2\pi\mathrm{i}S^z} = -D = (-1)^{n_\uparrow+n_\downarrow}$ and $e^{-2\pi\mathrm{i}G^z} = +D$. Meanwhile, improper reflections in $\mathrm{O}(4)\setminus\mathrm{SO}(4)$ (such as $P_0 = \operatorname{diag}(-1,1,1,1)$, which swaps $P_0\mathsf{L}^a P_0 = +\mathsf{R}^a$) lift to $\mathrm{Pin}(4)$, Kitaev's $\eta = -1$ integrates to $\mathrm{SU}(2)^{\mathrm{op}}$ on $\mathcal{F}_-$, and promoting the local projective $\mathbb{Z}_2 / \mathrm{SU}(2)_R$ phase across lattice sites generates Wen's **Projective Symmetry Groups (PSGs)**.

## 4. Many-site locality and convention bridge {#bridge}

On an $N$-site lattice $\Lambda$, every spin operator $\hat{S}_i^a$ is parity-even (quadratic in local Majoranas), so $[\hat{S}_i^a, \hat{S}_j^b] = 0$ holds automatically for all $i \neq j$ without Jordan–Wigner string operators. On the global physical subspace selected by the Gutzwiller projector $P_G = \prod_i \frac{\mathbf{1} + D_i}{2}$, every projected realization $\mathsf{M}_i^a$ is algebraically exact.

The table below bridges our unified spin-$1/2$ pure-$\gamma^\mu$ notation with standard Kitaev $(c, b^a)$ / Pauli-normalized literature conventions and the zero-redundancy spinful electron Majorana quartet $d_j^\mu$ used in Part 3:

| Quantity | Unified Spin-$1/2$ $\gamma^\mu$ Formalism (This Series) | Standard Literature Equivalents |
| --- | --- | --- |
| Spin quartet & parity | $\gamma_i = (\gamma_i^0, \gamma_i^x, \gamma_i^y, \gamma_i^z)^T$, $D_i = \gamma_i^x\gamma_i^y\gamma_i^z\gamma_i^0 = +1$ | Kitaev (2006): $\gamma_i^0 \equiv c_i$, $\gamma_i^a \equiv b_i^a$, $D_i = b_i^x b_i^y b_i^z c_i$ |
| $\mathfrak{so}(4)$ generators | $\mathsf{L}^a$ (self-dual), $\mathsf{R}^a$ (anti-self-dual), $\langle\mathsf{L}^a,\mathsf{L}^b\rangle_F = \delta_{ab}$ | Orthonormal $4\times 4$ skew basis; $\mathsf{N}^a \equiv \mathsf{L}^a - \mathsf{R}^a$ (Kitaev pair) |
| Spin vs. Pauli operators | $2S_i^a = \frac{\mathrm{i}}{2}\gamma_i^T\mathsf{L}^a\gamma_i = P_+^{(i)}(\mathrm{i}\gamma_i^a\gamma_i^0)P_+^{(i)}$ | Pauli ($\boldsymbol{\sigma}_i = 2\mathbf{S}_i$): $\tilde{\sigma}_i^a = \mathrm{i} b_i^a c_i = 2\hat{S}_i^{(-1)a}$; 3-Majorana: $-\frac{\mathrm{i}}{2}\epsilon_{abc}b_i^b b_i^c$ |
| Gauge generator | $2G_i^a = \frac{\mathrm{i}}{2}\gamma_i^T\mathsf{R}^a\gamma_i$, $[G_i^a, G_i^b] = +\mathrm{i}\epsilon_{abc}G_i^c$ | Abrikosov isospin $\mathbf{G}_i$; Pauli-scaled gauge vector $\boldsymbol{\tau}_i = \pm 2\mathbf{G}_i$ |
| Covariance blocks | $\Omega_{pq} = \mathrm{i}\langle\gamma^p\gamma^q - \delta_{pq}\mathbf{1}\rangle$; $\mathsf{V}_i = \Omega_{ii}$, $\mathsf{U}_{ij} = \Omega_{ij}$ | Kitaev link variables $u_{ij}^a = \mathsf{U}_{ij}^{aa}$, matter bond $\mathsf{U}_{ij}^{00}$ |
| Coupling normalization | Spin-$1/2$: $\mathbf{J}_{ij}, \mathbf{h}_i$ | Pauli ($\boldsymbol{\sigma}_i = 2\mathbf{S}_i$): $\mathbf{J}_{ij} = 4\mathbf{J}_{ij}^{\mathrm{Pauli}}$, $\mathbf{h}_i = 2\mathbf{h}_i^{\mathrm{Pauli}}$ |
| Electron quartet | $d_j = (d_j^0, d_j^x, d_j^y, d_j^z)^T$ (zero redundancy) | Same $(\mathsf{L}^a, \mathsf{R}^a)$ yield electron spin $\mathbf{s}_j$ and Anderson isospin $\mathbf{I}_j$ |

Because the physical and mirror halves commute, every projected spin realization agrees identically inside $\mathcal{F}_+$, differing only by its unphysical $\mathbf{G}$ admixture—which ceases to be harmless the moment we restrict many-body states to Gaussian wavefunctions in Part 2.

---

**Series navigation:** **Part 1 (this post)** · [Part 2: Hubbard–Stratonovich vs. the Variational Grassmannian](./scmft-part2-hs-and-grassmannian.html) · [Part 3: Local Gauge Constraints, KKT Geometry, and Analytical Models](./scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers and Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
