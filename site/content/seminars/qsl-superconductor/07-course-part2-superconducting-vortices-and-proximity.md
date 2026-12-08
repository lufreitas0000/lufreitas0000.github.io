---
id: "qsl-sc-course-part2-superconducting-vortices-and-proximity"
topic_code: "KSL-SC-102"
track_id: "qsl-superconductor"
title: "QSL–SC Guided Mini-Course (Part 2): Superconducting Vortices, Unified Topology, and Proximity Geometry"
subtitle: "Bogoliubov–de Gennes double counting, normalized Ginzburg–Landau stiffness, CdGM vortex states, unified Berry/FHS Chern conventions, and stacked vs. lateral coupling"
order: 20
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "QSL–SC Guided Mini-Course"
sequence_index: 2
sequence_total: 5
evidence_status: "expository-synthesis"
revised_at: "2026-12"
prerequisites: "qsl-sc-course-part1-microscopic-route"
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
  - "qsl-sc-course-part1-microscopic-route"
  - "qsl-sc-course-part3-spin-half-bilayer-and-defects"
source_links:
  - label: "Caroli, de Gennes & Matricon, Phys. Lett. 9, 307 (1964)"
    url: "https://doi.org/10.1016/0031-9163(64)90375-0"
  - label: "Fukui, Hatsugai & Suzuki, J. Phys. Soc. Jpn. 74, 1674 (2005)"
    url: "https://arxiv.org/abs/cond-mat/0503172"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig10-flux-flip.svg"
    alt: "Diagram illustrating how a dipolar Kondo spin flip toggles two adjacent honeycomb plaquette fluxes."
    caption: "Relevance: Shows why stacked spin-$1/2$ Kitaev bilayers are dynamically non-integrable. Action: Acting with any dipolar spin component $S_j^z = \\frac{\\mathrm{i}}{2}\\gamma_j^z\\gamma_j^0$ shares the bond Majorana $\\gamma_j^z$, reversing link $\\hat{u}_{\\langle jk\\rangle_z}$ and toggling both adjacent hexagonal fluxes $W_{p_1}$ and $W_{p_2}$ while commuting with the remaining bonds. Notation: $\\gamma_j^{x,y,z}$ are bond Majoranas and $\\gamma_j^0$ is the matter spinon."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Part 2 lays down the superconducting and topological foundations needed before coupling the two sheets: Nambu spinor bridges, normalized Ginzburg–Landau stiffness, CdGM vortex states, unified Berry-connection Chern signs, and why dipolar Kondo coupling breaks static flux conservation."
glossary_terms:
  - "mzm-cdgm"
  - "z2-vison"
---

To build an electronic probe of neutral Ising visons, we must first be completely precise about the superconducting partner. Why does a conventional $s$-wave superconductor quantize vortices cleanly, what lives inside a vortex core even in the absence of a spin liquid, and why does switching on a dipolar Kondo bond immediately disturb the Kitaev gauge sector?

<div class="seminar-callout">
  <strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for Beat 2 MP4 animations (the isolated CdGM vortex control, two-vison quench dynamics, and vortex–vison separation LDOS) and Beat 3 geometry contrasts.
</div>

## 1. Bogoliubov–de Gennes Nambu spinors and normalized Ginzburg–Landau stiffness {#bdg-gl}

In weak-coupling $s$-wave BCS theory, decoupling the pairing attraction $\Delta(\mathbf{r}) = -g\langle \psi_\downarrow(\mathbf{r})\psi_\uparrow(\mathbf{r})\rangle$ yields the continuum Bogoliubov–de Gennes (BdG) Hamiltonian up to a normal-ordering constant:

$$
H_{\mathrm{BCS}} = \sum_{\mathbf{k}} \Psi_{2,\mathbf{k}}^\dagger\bigl(\xi_{\mathbf{k}}\rho^z + \mathrm{Re}(\Delta_0)\rho^x - \mathrm{Im}(\Delta_0)\rho^y\bigr)\Psi_{2,\mathbf{k}} + \mathrm{const},
$$

with two-component Nambu spinor $\Psi_{2,\mathbf{k}} = (\psi_{\mathbf{k}\uparrow}, \psi_{-\mathbf{k}\downarrow}^\dagger)^T$ and quasiparticle dispersion $E_{\mathbf{k}} = \sqrt{\xi_{\mathbf{k}}^2 + |\Delta_0|^2}$. Because stacked QSL–SC interfaces break spin conservation, spin-rotation-covariant bilayers work in a four-component redundant Nambu basis where spin-$1/2$ and quartet conventions differ by a sign on hole operators:

$$
\Psi_j \equiv \bigl(\psi_{j\uparrow}, \psi_{j\downarrow}, \psi_{j\downarrow}^\dagger, -\psi_{j\uparrow}^\dagger\bigr)^T,
\qquad
\Psi_{q,j} \equiv \rho^z \Psi_j = \bigl(\psi_{j\uparrow}, \psi_{j\downarrow}, -\psi_{j\downarrow}^\dagger, \psi_{j\uparrow}^\dagger\bigr)^T.
$$

Any anomalous $\rho^y$ pair bilinear flips sign under $\rho^z\rho^y\rho^z = -\rho^y$, making this single sign bridge essential when comparing spin-$1/2$ and spin-$3/2$ formulas.

Expanding slow spatial variations of the density-normalized Cooper-pair field $\psi_{\mathrm{GL}}(\mathbf{r}) \equiv \sqrt{\gamma_{\mathrm{GL}}}\,\Delta(\mathbf{r})$ (carrying units so $|\psi_{\mathrm{GL}}|^2 = n_s/2$ is area pair density) and vector potential $\mathbf{A}(\mathbf{r})$ separates matter and Maxwell terms in $\mathcal{F}[\psi_{\mathrm{GL}},\mathbf{A}] = \mathcal{F}_{\mathrm{matter}} + \mathcal{F}_{\mathrm{EM}}$:

$$
\frac{1}{2m^*}\bigl|(-\mathrm{i}\hbar\nabla - 2e\mathbf{A})\psi_{\mathrm{GL}}\bigr|^2
= \frac{\hbar^2}{2m^*}\bigl(\nabla|\psi_{\mathrm{GL}}|\bigr)^2
+ \frac{1}{2}\rho_s(\mathbf{r})\left(\nabla\theta(\mathbf{r}) - \frac{2e}{\hbar}\mathbf{A}(\mathbf{r})\right)^2,
$$

where $\rho_s(\mathbf{r}) = \frac{\hbar^2}{m^*}|\psi_{\mathrm{GL}}(\mathbf{r})|^2$ is the phase stiffness and $\mathbf{j}_s = -\delta\mathcal{F}_{\mathrm{matter}}/\delta\mathbf{A} = \frac{2e}{\hbar}\rho_s(\nabla\theta - \frac{2e}{\hbar}\mathbf{A})$ is the gauge-invariant supercurrent. Deep in a superconductor ($\mathbf{j}_s \to \mathbf{0}$), single-valuedness of $\psi_{\mathrm{GL}}$ enforces **fluxoid quantization** $\oint_{\mathcal{C}}(\mathbf{A} + \frac{m^*}{2e^2 n_s}\mathbf{j}_s)\cdot\mathrm{d}\boldsymbol{\ell} = m_v \Phi_0$ ($m_v \in \mathbb{Z}$, $\Phi_0 = h/2e$).

## 2. Bare superconducting vortex cores: CdGM control states and unified Chern convention {#cdgm-berry}

At the center of an elementary vortex $\Delta(r,\theta) = |\Delta(r)|e^{\mathrm{i}m_v\theta}$, the gap amplitude vanishes continuously ($|\Delta(r)| \propto r^{|m_v|}$). Removing the winding phase via the **singular half-phase Nambu gauge transformation** $\tilde{\psi}_\sigma(\mathbf{r}) = e^{-\mathrm{i}m_v\theta/2}\psi_\sigma(\mathbf{r})$ transfers the vorticity into an antiperiodic $\pi$ branch cut $\tilde{\psi}_\sigma(r,\theta+2\pi) = (-1)^{m_v}\tilde{\psi}_\sigma(r,\theta)$ for odd $m_v$. Inside a conventional $s$-wave vortex, solving the radial BdG equations yields the discrete Caroli–de Gennes–Matricon (CdGM) bound-state tower (Caroli, de Gennes, & Matricon 1964):

$$
E_\mu \simeq -m_v\,\mu\,\omega_0,
\qquad
\mu \in \mathbb{Z} + \frac{1}{2},
\qquad
\omega_0 \sim \frac{\Delta_0^2}{E_F},
$$

which leaves a finite minigap $E_c = \frac{1}{2}\omega_0 > 0$ around zero energy. **A bare conventional vortex carries no Majorana zero mode**—providing an unmistakable zero-bias control baseline against any topological composite state.

Before computing Chern numbers across Kitaev and superconducting bands, we also align our continuum Berry connection with the forward discrete Fukui–Hatsugai–Suzuki (FHS) lattice link sum on a right-handed Brillouin zone:

$$
\mathcal{A}_j^{(n)}(\mathbf{k}) = -\mathrm{i}\langle u_n(\mathbf{k})|\partial_{k_j} u_n(\mathbf{k})\rangle,
\qquad
C_{\mathrm{Berry}}^{(n)} = \frac{1}{2\pi}\int_{\mathrm{BZ}} (\partial_{k_x}\mathcal{A}_y^{(n)} - \partial_{k_y}\mathcal{A}_x^{(n)})\,\mathrm{d}^2 k = C_{\mathrm{FHS}}^{(n)} \in \mathbb{Z},
$$

removing all $\pm 1$ convention drift between analytical Dirac masses and lattice numerical diagnostics.

## 3. Proximity architectures and the dipolar flux-flip obstruction {#geometry-obstruction}

How should a chiral Kitaev spin liquid ($\kappa \neq 0$, $c_- = \pm 1/2$) be coupled to an electronic superconductor? Two crystalline geometries dominate:
- **Stacked 2D $AA$-bilayer:** An interfacial exchange acts across every honeycomb unit cell. If an interlayer hybridization condenses globally, the emergent $\mathbb{Z}_2$ gauge symmetry locks to superconducting fermion parity ($\mathbb{Z}_2^{\mathrm{gauge}}\times\mathbb{Z}_2^F \to \mathbb{Z}_2^{\mathrm{diag}}$), confining unpaired $(1,0)$ or $(0,1)$ defects with linear string tension while liberating co-centered $(1,1)$ vortex–vison composites.
- **Side-by-side 1D lateral seam:** Coupling a chiral KSL edge to a chiral SC edge along a single 1D boundary leaves both 2D bulks gapped and deconfined, transforming defect detection into 1D boundary interferometry and Majorana velocity matching.

At the operator level, however, a dipolar spin-$1/2$ Kitaev bilayer immediately violates exact static flux integrability: because $S_j^a = \frac{\mathrm{i}}{2}\gamma_j^a\gamma_j^0$ shares the bond Majorana $\gamma_j^a$ with the single incident $a$-bond operator $\hat{u}_{\langle jk\rangle_a} = \mathrm{i}\gamma_j^a\gamma_k^a$ while leaving the other two incident bond directions untouched, it obeys:

$$
\bigl\{S_j^a,\, \hat{u}_{\langle jk\rangle_a}\bigr\} = 0,
\qquad
\bigl[S_j^a,\, \hat{u}_{\langle jl\rangle_{b\neq a}}\bigr] = 0
\quad\Longrightarrow\quad
\bigl\{S_j^a,\, W_{p_1}\bigr\} = \bigl\{S_j^a,\, W_{p_2}\bigr\} = 0.
$$

Thus any isotropic or XXZ dipolar Kondo term $H_{\mathrm{Kondo}} = +2J_K\sum_j \mathbf{S}_j\cdot\mathbf{s}_j$ anticommutes with adjacent bond operators and flips plaquette pairs dynamically. Part 3 examines how mean-field theory, gauge-line monodromy, and the exact four-energy identity organize this spin-$1/2$ problem—and Part 4 turns to the spin-$3/2$ quartet escape route where exact flux conservation is restored.

## 4. References {#references}

- Tinkham, M. (2004), *Introduction to Superconductivity* (2nd ed.), Dover.
- Caroli, C., de Gennes, P. G., & Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309.
- Fukui, T., Hatsugai, Y., & Suzuki, H. (2005), *Chern numbers in discretized Brillouin zone*, J. Phys. Soc. Jpn. **74**, 1674–1677.
