---
id: "qsl-sc-course-part2-superconducting-vortices-and-proximity"
topic_code: "KSL-SC-102"
track_id: "qsl-superconductor"
title: "Superconducting Vortices & Flux-Flip Obstruction"
subtitle: "Nambu spinor bridges, normalized Ginzburg–Landau stiffness, Caroli–de Gennes–Matricon core states, unified Berry/FHS Chern signs, and dipolar flux non-conservation"
order: 20
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "Spin Liquid–Superconductor Mini-Course"
sequence_index: 2
sequence_total: 4
evidence_status: "expository-synthesis"
revised_at: "2026-12-09"
prerequisites: "qsl-sc-problem-statement-and-geometries"
conventions: "Natural units $\\hbar = k_B = 1$ (restoring $\\hbar, 2e, \\mu_0$ in electromagnetic GL equations). Canonical Nambu spinor $\\Psi_j = (\\psi_{j\\uparrow}, \\psi_{j\\downarrow}, \\psi_{j\\downarrow}^\\dagger, -\\psi_{j\\uparrow}^\\dagger)^T$ versus $\\Psi_{q,j} = \\rho^z\\Psi_j$, and unified Berry connection $\\mathcal{A}_j^{(n)} = -\\mathrm{i}\\langle u_n|\\partial_{k_j} u_n\\rangle$ matching forward lattice FHS link sums."
tags:
  - "superconductivity"
  - "abrikosov-vortices"
  - "berry-curvature"
  - "heterostructures"
  - "seminar-course"
keywords:
  - "Bogoliubov-de Gennes"
  - "Caroli-de Gennes-Matricon"
  - "fluxoid quantization"
  - "Nambu spinor bridge"
  - "dipolar flux-flip obstruction"
related_modules:
  - "qsl-sc-problem-statement-and-geometries"
  - "qsl-sc-review-aasen2020-and-defects"
  - "qsl-sc-bilayer-with-vortices"
source_links:
  - label: "Caroli, de Gennes & Matricon, Phys. Lett. 9, 307 (1964)"
    url: "https://doi.org/10.1016/0031-9163(64)90375-0"
  - label: "Read & Green, Phys. Rev. B 61, 10267 (2000)"
    url: "https://arxiv.org/abs/cond-mat/9906453"
  - label: "Fukui, Hatsugai & Suzuki, J. Phys. Soc. Jpn. 74, 1674 (2005)"
    url: "https://arxiv.org/abs/cond-mat/0503172"
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Fu & Kane, Phys. Rev. Lett. 100, 096407 (2008)"
    url: "https://arxiv.org/abs/0707.1692"
figures:
  - src: "../../assets/img/seminars/cover-kslsc-heterostructure-vortices.svg"
    alt: "Minimalist warm-vellum triptych showing a honeycomb spin-liquid and superconductor bilayer, a superconducting vortex phase spiral over a honeycomb plaquette with a crimson core state, and a chiral edge line-defect bridge."
    caption: "Superconducting vortices and interfacial proximity: at left, vertical dashed plum links couple the upper soft-plum superconducting layer to the lower Kitaev honeycomb sheet; at center, concentric plum phase-winding arrows encircle a crimson core bound state aligned directly above a honeycomb plaquette, framing the bare vortex-core baseline and flux-flip coupling; at right, cobalt and plum chiral boundary currents meet across a dashed line-defect junction."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig10-flux-flip.svg"
    alt: "Diagram illustrating how a dipolar Kondo spin flip toggles two adjacent honeycomb plaquette fluxes."
    caption: "Origin of dynamical non-integrability in stacked spin-$1/2$ Kitaev bilayers: any dipolar spin operator $S_j^z = \\frac{\\mathrm{i}}{2}\\gamma_j^z\\gamma_j^0$ shares the bond Majorana $\\gamma_j^z$, reversing link $\\hat{u}_{\\langle jk\\rangle_z}$ and toggling both adjacent hexagonal plaquette fluxes $W_{p_1}$ and $W_{p_2}$ while commuting with the remaining bonds."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Establishes the bare superconducting vortex control baseline—Nambu spinor sign bridges, Ginzburg–Landau stiffness, Caroli–de Gennes–Matricon minigap, and unified Berry/FHS Chern signs—and proves why dipolar Kondo exchange flips Kitaev fluxes dynamically."
glossary_terms:
  - "mzm-cdgm"
  - "z2-vison"
  - "majorana-clifford"
  - "chern-topology-sixteenfold-way"
  - "kitaev-honeycomb-model"
---

Even a conventional $s$-wave superconductor hosts subgap electronic bound states inside an Abrikosov vortex core—so before claiming that a zero-bias tunneling peak signals a neutral Kitaev vison, we must establish the bare vortex spectrum as a sharp negative control and fix all Nambu and topological sign conventions. At the same time, switching on an interfacial Kondo bond between electrons and a spin-$1/2$ Kitaev layer immediately breaks static plaquette-flux conservation by anticommuting with two of the three incident gauge links.

<div class="seminar-callout callout-navy">
<p><strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for real-space MP4 vortex control animations, two-vison quench dynamics, and vortex–vison separation LDOS profiles.</p>
</div>

## 1. Bogoliubov–de Gennes Nambu spinors and normalized Ginzburg–Landau stiffness {#bdg-gl}

In weak-coupling $s$-wave BCS theory, decoupling the pairing attraction $\Delta(\mathbf{r}) = -g\langle \psi_\downarrow(\mathbf{r})\psi_\uparrow(\mathbf{r})\rangle$ yields the continuum Bogoliubov–de Gennes (BdG) Hamiltonian up to a normal-ordering constant:

$$
\begin{aligned}
H_{\mathrm{BCS}} = \sum_{\mathbf{k}} \Psi_{2,\mathbf{k}}^\dagger\bigl(
  &\xi_{\mathbf{k}}\rho^z + \mathrm{Re}(\Delta_0)\rho^x \\
  &- \mathrm{Im}(\Delta_0)\rho^y\bigr)\Psi_{2,\mathbf{k}} + \mathrm{const},
\end{aligned}
$$

with two-component Nambu spinor $\Psi_{2,\mathbf{k}} = (\psi_{\mathbf{k}\uparrow}, \psi_{-\mathbf{k}\downarrow}^\dagger)^T$ and quasiparticle dispersion $E_{\mathbf{k}} = \sqrt{\xi_{\mathbf{k}}^2 + |\Delta_0|^2}$. Because stacked QSL–SC interfaces break spin conservation, spin-rotation-covariant bilayers work in a four-component redundant Nambu basis where spin-$1/2$ and quartet conventions differ by a sign on hole operators:

$$
\begin{aligned}
\Psi_j &\equiv \bigl(\psi_{j\uparrow},\, \psi_{j\downarrow},\,
  \psi_{j\downarrow}^\dagger,\, -\psi_{j\uparrow}^\dagger\bigr)^T, \\
\Psi_{q,j} &\equiv \rho^z \Psi_j
  = \bigl(\psi_{j\uparrow},\, \psi_{j\downarrow},\,
  -\psi_{j\downarrow}^\dagger,\, \psi_{j\uparrow}^\dagger\bigr)^T.
\end{aligned}
$$

Any anomalous $\rho^y$ pair bilinear flips sign under $\rho^z\rho^y\rho^z = -\rho^y$, providing an essential sign bridge when comparing spin-$1/2$ and spin-$3/2$ bilayer formulas.

Expanding slow spatial variations of the density-normalized Cooper-pair field $\psi_{\mathrm{GL}}(\mathbf{r}) \equiv \sqrt{\gamma_{\mathrm{GL}}}\,\Delta(\mathbf{r})$ (normalized so $|\psi_{\mathrm{GL}}|^2 = n_s/2$ is area pair density) and vector potential $\mathbf{A}(\mathbf{r})$ separates matter and Maxwell terms in $\mathcal{F}[\psi_{\mathrm{GL}},\mathbf{A}] = \mathcal{F}_{\mathrm{matter}} + \mathcal{F}_{\mathrm{EM}}$:

$$
\begin{aligned}
\frac{1}{2m^*}\bigl|(-\mathrm{i}\hbar\nabla - 2e\mathbf{A})\psi_{\mathrm{GL}}\bigr|^2
&= \frac{\hbar^2}{2m^*}\bigl(\nabla|\psi_{\mathrm{GL}}|\bigr)^2 \\
&\quad + \frac{1}{2}\rho_s(\mathbf{r})
  \left(\nabla\theta(\mathbf{r}) - \frac{2e}{\hbar}\mathbf{A}(\mathbf{r})\right)^2,
\end{aligned}
$$

where $\rho_s(\mathbf{r}) = \frac{\hbar^2}{m^*}|\psi_{\mathrm{GL}}(\mathbf{r})|^2$ is the phase stiffness and $\mathbf{j}_s = -\delta\mathcal{F}_{\mathrm{matter}}/\delta\mathbf{A} = \frac{2e}{\hbar}\rho_s(\nabla\theta - \frac{2e}{\hbar}\mathbf{A})$ is the gauge-invariant supercurrent. Deep in a superconductor ($\mathbf{j}_s \to \mathbf{0}$), single-valuedness of $\psi_{\mathrm{GL}}$ enforces **fluxoid quantization** $\oint_{\mathcal{C}}(\mathbf{A} + \frac{m^*}{2e^2 n_s}\mathbf{j}_s)\cdot\mathrm{d}\boldsymbol{\ell} = m_v \Phi_0$ ($m_v \in \mathbb{Z}$, $\Phi_0 = h/2e$).

## 2. Bare superconducting vortex cores: CdGM control states and unified Chern convention {#cdgm-berry}

At the center of an elementary vortex $\Delta(r,\theta) = |\Delta(r)|e^{\mathrm{i}m_v\theta}$, the gap amplitude vanishes continuously ($|\Delta(r)| \propto r^{|m_v|}$). Removing the winding phase via the **singular half-phase Nambu gauge transformation** $\tilde{\psi}_\sigma(\mathbf{r}) = e^{-\mathrm{i}m_v\theta/2}\psi_\sigma(\mathbf{r})$ transfers vorticity into an antiperiodic $\pi$ branch cut $\tilde{\psi}_\sigma(r,\theta+2\pi) = (-1)^{m_v}\tilde{\psi}_\sigma(r,\theta)$ for odd $m_v$. In the quasiclassical clean limit ($k_F\xi_{\mathrm{SC}} \gg 1$, $|E_\mu| \ll \Delta_0$), solving the radial BdG equations around an $s$-wave core yields the discrete Caroli–de Gennes–Matricon (CdGM) bound-state tower probed locally in KSL-SC-102-F01 (Caroli, de Gennes, & Matricon 1964):

$$
E_\mu \simeq -m_v\,\mu\,\omega_0,
\qquad
\mu \in \mathbb{Z} + \frac{1}{2},
\qquad
\omega_0 \sim \frac{\Delta_0^2}{E_F},
$$

which leaves a finite minigap $E_c = \frac{1}{2}\omega_0 > 0$ around zero energy. Because half-integer angular momentum $\mu$ excludes zero, **a bare conventional $s$-wave vortex carries no Majorana zero mode**—providing an unmistakable zero-bias negative control against any hybridized vortex–vison composite. In phenomenological EFT terms (`KSL-SC-101`, `KSL-SC-204`), this makes an $s$-wave BCS host ($\nu_{\mathrm{SC}} = 0$) strictly sharper than a spinless chiral $p+\mathrm{i}p$ superconductor ($\nu_{\mathrm{SC}} = \pm 1$; Read and Green 2000; Fu and Kane 2008): coupling one vison zero mode $\gamma_v$ to the lowest $s$-wave CdGM doublet creates an odd $1 + 2 = 3$-mode core that preserves one permanent MZM ($\det(\mathrm{i}A_{3\times 3}) = 0$) while leaving the stacked edge charge $c_-^{\mathrm{stack}} = \frac{1}{2}(\nu_{\mathrm{KSL}} + \nu_{\mathrm{SC}}) = \pm\frac{1}{2}$ intact, whereas chiral $p+\mathrm{i}p$ pairs $1 + 1 = 2$ modes into a generically split doublet and either gaps ($c_- = 0$) or doubles ($c_- = \pm 1$) the chiral edge.

<details class="tufte-sidenote" id="sn-kslsc102-cdgm" markdown="1">
<summary>Wiki · Majorana zero modes &amp; CdGM vortex cores</summary>

Contrasting half-integer $s$-wave CdGM core towers ($E_c = \frac{1}{2}\omega_0 > 0$) with topological odd-parity Majorana zero modes explains why an isolated $s$-wave vortex supplies a clean zero-bias negative control. <span class="glossary-wiki-planned" data-glossary-term="mzm-cdgm" data-wiki-slug="majorana-zero-modes-and-cdgm-vortex-cores">Concept Wiki note planned</span>

</details>

Before computing Chern numbers across Kitaev and superconducting bands, we align our continuum Berry connection with the forward discrete Fukui–Hatsugai–Suzuki (FHS) lattice link sum on a right-handed Brillouin zone (Fukui, Hatsugai, & Suzuki 2005):

$$
\begin{aligned}
\mathcal{A}_j^{(n)}(\mathbf{k}) &= -\mathrm{i}\langle u_n(\mathbf{k})|\partial_{k_j} u_n(\mathbf{k})\rangle, \\
C_{\mathrm{Berry}}^{(n)} &= \frac{1}{2\pi}\int_{\mathrm{BZ}}
  \bigl(\partial_{k_x}\mathcal{A}_y^{(n)} - \partial_{k_y}\mathcal{A}_x^{(n)}\bigr)\,\mathrm{d}^2 k
  = C_{\mathrm{FHS}}^{(n)} \in \mathbb{Z},
\end{aligned}
$$

eliminating $\pm 1$ convention drift between continuum Dirac masses (where reversing the cyclic three-spin bond order flips $c_- = \pm\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$) and lattice numerical diagnostics.

<details class="tufte-sidenote" id="sn-kslsc102-chern" markdown="1">
<summary>Wiki · Majorana Chern topology &amp; 16-fold way</summary>

In Kitaev's 16-fold way, the bulk Majorana Chern number $\nu \in \mathbb{Z}$ fixes chiral central charge $c_- = \nu/2$ and determines whether $\mathbb{Z}_2$ vortices bind unpaired Majorana zero modes (odd $\nu$) or remain Abelian (even $\nu$). <span class="glossary-wiki-planned" data-glossary-term="chern-topology-sixteenfold-way" data-wiki-slug="chern-topology-sixteenfold-way">Concept Wiki note planned</span>

</details>

## 3. Exact dipolar flux-flip obstruction in stacked spin-$1/2$ bilayers {#flux-flip-obstruction}

While lateral 1D edge stitching (`KSL-SC-104`) leaves both 2D bulks gapped and deconfined, a stacked 2D $AA$-bilayer introduces an area-wide dipolar Kondo term $H_{\mathrm{Kondo}} = +2J_K\sum_j \mathbf{S}_j\cdot\mathbf{s}_j$ that breaks exact static flux integrability on every site (KSL-SC-102-F02). Because each spin-$1/2$ Majorana representation $S_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$ shares the bond Majorana $\gamma_j^a$ with the single incident $a$-bond link operator $\hat{u}_{\langle jk\rangle_a} = \mathrm{i}\gamma_j^a\gamma_k^a$ while commuting with the remaining two incident bonds, it obeys:

$$
\begin{aligned}
\bigl\{S_j^a,\, \hat{u}_{\langle jk\rangle_a}\bigr\} &= 0, \qquad
\bigl[S_j^a,\, \hat{u}_{\langle jl\rangle_{b\neq a}}\bigr] = 0 \\
&\Longrightarrow\quad
\bigl\{S_j^a,\, W_{p_1}\bigr\} = \bigl\{S_j^a,\, W_{p_2}\bigr\} = 0.
\end{aligned}
$$

Thus every spin-flip event in $H_{\mathrm{Kondo}}$ anticommutes with the two hexagonal plaquettes sharing the $\langle jk\rangle_a$ bond and toggles plaquette fluxes dynamically at finite $J_K$. Navigating this dynamical flux sector requires either the continuum edge theory (`KSL-SC-103`–`104`) and physical Gutzwiller projection (`KSL-SC-201`–`202`), or moving to the spin-$3/2$ quartet escape route (`KSL-SC-203`) where octupolar Kondo operators act purely in the matter sector and preserve $[H_K, \hat{u}_{\langle jl\rangle_\gamma}] \equiv 0$ (noting the opposite $A \to B$ link-sign convention: spin-$1/2$ $\hat{u}_{\langle jk\rangle_a} = +\mathrm{i}\gamma_j^a\gamma_k^a$ vs. spin-$3/2$ $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$).

## 4. References {#references}

- Tinkham, M. (2004), *Introduction to Superconductivity* (2nd ed.), Dover.
- [Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309](https://doi.org/10.1016/0031-9163(64)90375-0).
- [Read, N., and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297](https://arxiv.org/abs/cond-mat/9906453).
- [Fukui, T., Hatsugai, Y., and Suzuki, H. (2005), *Chern numbers in discretized Brillouin zone*, J. Phys. Soc. Jpn. **74**, 1674–1677](https://arxiv.org/abs/cond-mat/0503172).
- [Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111](https://arxiv.org/abs/cond-mat/0506438).
- [Fu, L., and Kane, C. L. (2008), *Superconducting proximity effect and Majorana fermions at the surface of a topological insulator*, Phys. Rev. Lett. **100**, 096407](https://arxiv.org/abs/0707.1692).
