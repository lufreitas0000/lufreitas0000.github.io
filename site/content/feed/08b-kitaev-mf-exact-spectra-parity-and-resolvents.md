---
id: "kitaev-mf-exact-spectra-parity-and-resolvents"
title: "Exact Kitaev Spectra, Physical Parity, and Feshbach–Schur Resolvents"
subtitle: "Fixing finite-torus Wilson-loop gauge conventions, matter singular-value bounds, Pfaffian fermion parity projections, and resolvent margins before perturbative expansion"
date: "2026-12-07"
revised_at: "2026-12-07"
order: 78
visible: true
kind: "note"
domain: "qsl"
evidence_status: "verified-note"
external_url: "https://github.com/lufreitas0000/kitaev-mf"
tags:
  - "kitaev-model"
  - "exact-perturbation-theory"
  - "feshbach-schur"
  - "fermion-parity"
  - "wilson-loops"
keywords:
  - "finite-torus Kitaev spectrum"
  - "Feshbach-Schur resolvent"
  - "physical matter parity projection"
  - "noncontractible Wilson loops"
  - "Pauli vs spin normalization"
summary: "Exact spectral, topological-sector, and resolvent foundations for finite-torus Kitaev perturbation theory: canonical A-to-B link fluxes and Wilson loops, singular-value matter bounds, exact fermion parity projection avoiding unprojected Gaussian comparison errors, and rigorous Feshbach-Schur denominator control."
---

<div class="seminar-callout callout-navy">
<p><strong>Conventions and factor-of-4 bridge:</strong> Throughout this note we fix the canonical <code>kitaev-mf</code> Majorana basis $(\gamma_i^0, \gamma_i^1, \gamma_i^2, \gamma_i^3)$ with $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}$, Pauli spins $\sigma_i^\gamma = i \gamma_i^0 \gamma_i^\gamma$, local constraint $\mathcal{D}_i = +\gamma_i^0 \gamma_i^1 \gamma_i^2 \gamma_i^3 = +1$, and ferromagnetic bond convention $H_K = K \sum_{\langle ij\rangle_\gamma} \sigma_i^\gamma \sigma_j^\gamma$ ($K &lt; 0$, or positive magnitude $|K|$ in exact-perturbation-theory formulas matching Kitaev (2006) via the odd-parity isomorphism $(\gamma_i^0, \gamma_i^1, \gamma_i^2, \gamma_i^3) = (-c_i, b_i^x, b_i^y, b_i^z)$). Note that single-particle Bloch matrices $\mathcal{H}(\mathbf{k}) = \frac{i}{4}\mathcal{M}(\mathbf{k})$ yield eigenvalues $\mathcal{E}_n(\mathbf{k}) = \frac{1}{4}\varepsilon_n(\mathbf{k})$, whereas singular values $s_n(T)$ of the $N\times N$ hopping matrix $T$ give canonical Bogoliubov excitation energies $\varepsilon_n$ directly.</p>
</div>

Comparing exact spin-space diagonalization against Majorana perturbation theory on a finite honeycomb torus fails whenever three bookkeeping traps go unchecked: mixing Pauli ($\sigma_i^\alpha$) and spin-$1/2$ ($S_i^\alpha = \sigma_i^\alpha/2$) normalizations, comparing unprojected Gaussian matter vacua whose fermion parity violates the gauge-sector projector $\prod_i \mathcal{D}_i = +1$, or substituting unperturbed flux-gap denominators blindly inside a gapless thermodynamic matter continuum. Fixing all three rules cleanly turns exact perturbation theory into a tight algebraic anchor for `kitaev-mf`.

## Periodic Torus Fluxes and Noncontractible Wilson Loops {#torus-flux-and-wilson-loops}

Consider an $N_1 \times N_2$ periodic honeycomb torus ($N_1, N_2 \ge 2$) with $N = N_1 N_2$ primitive unit cells labeled by $r = (m, n) \in \mathbb{Z}_{N_1}\times\mathbb{Z}_{N_2}$, containing $2N$ sites ($A_r, B_r$), $3N$ bonds, and $N$ hexagonal plaquettes [Exact]. Every bond stores a single static $\mathbb{Z}_2$ link variable $u_r^\alpha \in \{\pm 1\}$ in canonical $A \to B$ orientation ($z_r: A_r \to B_r$, $x_r: A_r \to B_{r+n_1}$, $y_r: A_r \to B_{r+n_2}$); reversing bond traversal never negates $u_r^\alpha$.

Tracing the six edges around plaquette $r$ defines the gauge-invariant link product

$$
W_r = u_r^x\, u_{r+n_1-n_2}^y\, u_{r+n_1-n_2}^z\, u_{r-n_2}^x\, u_{r-n_2}^y\, u_r^z \in \{\pm 1\},
$$

with $W_r = +1$ everywhere in the reference gauge $u_r^\alpha = +1$. Because every link borders exactly two distinct hexagons, the periodic graph enforces the global topological identity $\prod_r W_r = +1$ identically—so vortices ($W_r = -1$) always occur in pairs, and flipping one link toggles its two adjacent plaquettes [Exact]. Note explicitly that Majorana link products $W_r$ relate to spin-space plaquette operators up to a deterministic overall sign fixed by the local gauge constraint $\mathcal{D}_i = +1$ and site ordering; spin ED comparisons must derive that sign rather than assuming identity by notation.

On a torus, local plaquette fluxes alone do not exhaust gauge equivalence classes. Two primitive noncontractible Wilson loops wind across alternating $z$/reverse-$x$ and $z$/reverse-$y$ seams,

$$
\mathcal{W}_1(n) = \prod_{m=0}^{N_1-1} u_{(m,n)}^z u_{(m-1,n)}^x,
\qquad
\mathcal{W}_2(m) = \prod_{n=0}^{N_2-1} u_{(m,n)}^z u_{(m,n-1)}^y.
$$

In any flux-free sector ($W_r = +1$ for all $r$), $(\mathcal{W}_1, \mathcal{W}_2) \in \{\pm 1\}^2$ is independent of transverse coordinate and classifies the four topological holonomy sectors; flipping signs across periodic seam edges generates boundary twists $(\tau_1, \tau_2) \in \{\pm 1\}^2$ without creating local vortices [Exact].

## Matter Singular Values, $6|K|$ Edge, and Physical Parity Projection {#matter-spectrum-and-parity}

For a fixed link sector $u$ in bipartite order $(A_1,\ldots,A_N,B_1,\ldots,B_N)$, the Majorana Hamiltonian matrix reads $A = \begin{pmatrix} 0 & T \\ -T^T & 0 \end{pmatrix}$ with $N \times N$ hopping matrix $T_{r,r'} = 2|K|(u_r^z \delta_{r',r} + u_r^x \delta_{r',r+n_1} + u_r^y \delta_{r',r+n_2})$ [Exact]. Its $N$ singular values $\epsilon_n = s_n(T) \ge 0$ yield every canonical excitation mode without diagonalizing the full $2N \times 2N$ block. In the translation-invariant zero-flux sector ($u_r^\alpha = +1$), Fourier transformation gives $\epsilon(\mathbf{q}) = 2|K||1 + e^{i\theta_1} + e^{i\theta_2}|$, bounded universally by $\epsilon(\mathbf{q}) \le 6|K|$ (attained at $\mathbf{q} = \mathbf{0}$ under periodic boundary conditions, whereas finite tori with compatible $3 \mid N_a$ sample the gapless Dirac points $(\pm 2\pi/3, \mp 2\pi/3)$) [Exact]. Note carefully that $6|K|$ is a **single-quasiparticle** energy ceiling; the full unprojected matter Fock bandwidth is extensive, $W_{\mathrm{Fock}} = \sum_{n=1}^N \epsilon_n$, tending thermodynamically to $W_{\mathrm{Fock}}/N \to -2 e_{\mathrm{vac}} \simeq 3.1492|K|$ per two-site unit cell ($e_{\mathrm{vac}} \simeq -1.5746|K|$ per cell, or $-0.7873|K|$ per spin in Pauli normalization, equal to $-0.3936 J$ in spin-$1/2$ $S=\sigma/2$ units) [Exact].

Crucially, an unprojected Gaussian matter vacuum $|\mathrm{vac}(u)\rangle$ at energy $E_{\mathrm{vac}}(u) = -\frac{1}{2}\sum_{n=1}^N \epsilon_n$ is **not** automatically an eigenstate inside the physical Hilbert space $\prod_i \mathcal{D}_i = +1$. Fixing global fermion parity maps the local constraints onto an exact gauge-dependent parity requirement $p \in \{0, 1\}$ determined by the determinant/Pfaffian sign of the canonical transformation and the boundary holonomy $(\mathcal{W}_1, \mathcal{W}_2)$ [Exact]. Whenever the Gaussian vacuum parity disagrees with the allowed physical sector, the lowest physical energy must excite the softest matter mode $\epsilon_{\min} = \min_n \epsilon_n$, shrinking the physical Fock width to

$$
W_p = \sum_{n=1}^N \epsilon_n - \bigl[p + \mathbf{1}_{N\bmod 2 \neq p}\bigr]\epsilon_{\min}.
$$

Comparing Gaussian vacuum energies across distinct flux or Wilson sectors without checking physical parity can misorder finite-torus levels, even though the parity shift $\mathcal{O}(\epsilon_{\min})$ vanishes per site in the thermodynamic limit [Exact].

## Exact Feshbach–Schur Reduction and Resolvent Control {#feshbach-schur-resolvent}

To derive effective interactions inside the flux-free manifold $P_{\mathrm{ff}}$ ($W_r = +1$ for all $r$, keeping all four global Wilson-loop sectors unless explicitly superselected out), partition the **physical** Hilbert space via $P_{\mathrm{ff}} + Q_{\mathrm{flux}} = \mathbb{1}$, where $Q_{\mathrm{flux}}$ contains strictly nonzero-plaquette-flux states [Exact]. Writing $H = H_K + V$ for Zeeman or non-Kitaev perturbation $V$, the exact energy-dependent Feshbach–Schur operator on $P_{\mathrm{ff}}$ is

$$\begin{aligned}
H_{\mathrm{F}}(E)
&= P_{\mathrm{ff}} H P_{\mathrm{ff}} \\
&\quad + P_{\mathrm{ff}} H Q_{\mathrm{flux}}
\bigl(E - Q_{\mathrm{flux}} H Q_{\mathrm{flux}}\bigr)^{-1}
Q_{\mathrm{flux}} H P_{\mathrm{ff}},
\end{aligned}$$

valid exclusively inside the resolvent set $E \in \rho(Q_{\mathrm{flux}} H Q_{\mathrm{flux}})$ [Exact]. Let $E_0 = \inf\sigma(P_{\mathrm{ff}} H_K P_{\mathrm{ff}})$ and $E_Q^{\min} = \inf\sigma(Q_{\mathrm{flux}} H_K Q_{\mathrm{flux}})$ denote physical thresholds within the *same* finite geometry and parity projection, separated by the unperturbed flux gap $\Delta_{\mathrm{flux}} = E_Q^{\min} - E_0$. Restricting external flux-free states to a window $P_\Lambda = P_{\mathrm{ff}} \mathbf{1}_{[E_0, E_0 + \Lambda]}(H_K)$ with $\Lambda < \Delta_{\mathrm{flux}}$ guarantees an unperturbed resolvent margin $\delta = \Delta_{\mathrm{flux}} - \Lambda > 0$ and bounded unperturbed inverse $\|(E - Q_{\mathrm{flux}} H_K Q_{\mathrm{flux}})^{-1}\| \le \delta^{-1}$ [Exact].

Three analytical caveats follow directly from this exact resolvent structure and block uncontrolled perturbative substitutions:

1. **Gapless continuum blocks global Schrieffer–Wolff:** Because the flux-free matter spectrum above $\Lambda$ sits immediately adjacent to $P_\Lambda$ with no spectral gap in the thermodynamic limit, $P_\Lambda$ never isolates a closed invariant block under $H_K + V$ by itself; standard Schrieffer–Wolff rotations must distinguish flux-sector separation ($P_{\mathrm{ff}}$ vs. $Q_{\mathrm{flux}}$) from intra-sector matter cutoffs [Exact].
2. **Neumann invertibility is non-extensive globally:** Under $V \neq 0$, global operator invertibility is certified naively by $\|Q_{\mathrm{flux}} V Q_{\mathrm{flux}}\| < \delta$, yet an extensive Zeeman perturbation $\sum_i \mathbf{h}\cdot\boldsymbol{\sigma}_i$ has global norm scaling with system size $N$. Controlling large lattices therefore requires local, sector-resolved, or linked-cluster expansions in which single-spin $\sigma_i^\alpha$ insertions create at most local two-plaquette flux pairs [Exact framework].
3. **Energy dependence persists beyond leading order:** Even inside controlled regimes, exact projected states satisfy the nonlinear equation $H_{\mathrm{F}}(E)|\psi\rangle = E|\psi\rangle$; higher-order denominators track the exact physical thresholds of multi-vortex intermediate sectors rather than a single constant bare flux gap [Exact].

<details class="kmf-claim-ledger">
<summary>Claims, status, and independent verification</summary>
<table>
<thead><tr><th scope="col">Statement</th><th scope="col">Status</th><th scope="col">Independent check</th></tr></thead>
<tbody>
<tr><td>Periodic $N_1 \times N_2$ torus graph identities ($2N$ sites, $3N$ links, $N$ plaquettes, $\prod_r W_r = +1$, holonomies $(\mathcal{W}_1,\mathcal{W}_2)$)</td><td>Exact finite-graph theorem</td><td>Direct combinatorial audit on periodic link graphs (checks 1–9 in exact-perturbation notes).</td></tr>
<tr><td>Flux-free matter singular-value bound $\epsilon(\mathbf{q}) \le 6|K|$, $e_{\mathrm{vac}} \simeq -1.5746|K|$ per cell, and Pauli vs. $S=\sigma/2$ factor of 2</td><td>Exact Bloch &amp; quadrature identities</td><td>Triangle inequality on $2|K||1+e^{i\theta_1}+e^{i\theta_2}|$; 2D BZ numerical quadrature and Kitaev (2006) Appendix A.</td></tr>
<tr><td>Physical parity width reduction $W_p = \sum_n\epsilon_n - [p + \mathbf{1}_{N\bmod 2 \neq p}]\epsilon_{\min}$</td><td>Exact finite-torus parity identity</td><td>Combined $\prod_i \mathcal{D}_i = +1$ constraint, Pfaffian sign, and finite-size ED sector projections.</td></tr>
<tr><td>Feshbach–Schur resolvent margin $\|(E - Q_{\mathrm{flux}} H_K Q_{\mathrm{flux}})^{-1}\| \le (\Delta_{\mathrm{flux}} - \Lambda)^{-1}$ and extensive $\|Q_{\mathrm{flux}} V Q_{\mathrm{flux}}\|$ obstruction</td><td>Exact spectral &amp; resolvent bounds</td><td>Hilbert-space projection algebra ($P_{\mathrm{ff}} + Q_{\mathrm{flux}} = \mathbb{1}$) and Neumann-series norm estimates.</td></tr>
</tbody>
</table>
</details>

**Sources and references:** Kitaev (2006), *Ann. Phys.* **321**, 2–111 ([arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438)) · [exact-perturbation notes `01_flux_sectors_and_spectrum.md`](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/rnd/exact-perturbation-theory/notes/01_flux_sectors_and_spectrum.md) · [`03_low_energy_projector_and_feshbach.md`](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/rnd/exact-perturbation-theory/notes/03_low_energy_projector_and_feshbach.md) · [`04_numerical_validation.md`](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/rnd/exact-perturbation-theory/notes/04_numerical_validation.md) · [`05_finite_torus_conventions.md`](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/rnd/exact-perturbation-theory/notes/05_finite_torus_conventions.md) · [M3.4 locked Wave 4 protocol](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/rnd/phase_1/m1_6_t11_wave4_protocol_locked.md).
