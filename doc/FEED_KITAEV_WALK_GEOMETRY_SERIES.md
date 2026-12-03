# Spectral Geometry of the Kitaev Spin Liquid: Feed Series (`18..20`, `visible: false`)

This editorial ledger tracks the three-part progressive foundations feed series on the exact spectral geometry, chiral vison scattering, and full-$Q$ two-vison perturbation theory of the isotropic Kitaev honeycomb spin liquid. Every note remains strictly `visible: false` until owner review and explicit promotion; no published (`visible: true`) page links to these entries.

## Editorial and convention contract

- **Conventions (`conventions-v3.0`):** Internal isotropic ferromagnetic Pauli normalization $H_0 = -J\sum_{\langle jk\rangle_\alpha}\sigma_j^\alpha\sigma_k^\alpha$ ($J > 0$, $K_{\mathrm{Pauli}} = -J$, canonical spin-$1/2$ $K_{\mathrm{spin}} = -4J$), paired explicitly with the unified chiral bridge $\kappa_{\mathrm{KWG}} = 2\kappa_{\mathrm{static}} = 2\kappa_{\mathrm{Pauli}} = \frac{1}{4}\kappa_{\mathrm{spin}}$ (single-particle band edge $E_{\mathrm{th}} = 3\sqrt{3}|\kappa_{\mathrm{KWG}}|$, full particle–hole gap $\Delta_K = 6\sqrt{3}|\kappa_{\mathrm{KWG}}| = 12\sqrt{3}|\kappa_{\mathrm{static}}| = \Delta_{\mathrm{can}}^{\mathrm{MF}}$).
- **Privacy & public-repo hygiene:** Companion numerical and analytical source repositories outside public releases remain unlinked; every note is fully self-contained, carries zero mid-sentence hyperlinks in prose, and separates proved algebraic theorems, exact finite-torus oracles, and thermodynamic extrapolations explicitly.
- **Visual identity:** Each post pairs with one bespoke warm-parchment (`#FAF6EE`) vector `.svg` diagram matching `doc/VISUAL_IDENTITY.md`.

## Progressive series catalog (`order: 98..100`)

| Order | File & ID | Bespoke SVG Figure | Scope & Epistemic Boundaries (`visible: false`) |
| :---: | --- | --- | --- |
| `98` | `site/content/feed/18-kwg-foundations-part1-walks-orthocenters-and-elliptic-dos.md` (`kwg-foundations-part1-walks-orthocenters-and-elliptic-dos`) | `site/assets/img/gallery/feed/kwg-pearson-walk-orthocenter-dos.svg` | Exact correspondence between the honeycomb structure factor $f(\mathbf{k}) = 1 + e^{\mathrm{i}k_1} + e^{\mathrm{i}k_2}$, Pearson's (1905) three-step planar walk, and Sylvester's inscribed-triangle orthocenter ($OH = 3\,OG$); inscribed triangle taxonomy; Borwein elliptic & cubic hypergeometric density $p_3(r)$; on-site Green's function, OEIS A002893 closed-walk moments, and $R^{-1}$ vs. $R^{-1/2}$ spatial decay; unified chiral-$\kappa$ bridge |
| `99` | `site/content/feed/19-kwg-foundations-part2-chiral-defects-and-block-toeplitz.md` (`kwg-foundations-part2-chiral-defects-and-block-toeplitz`) | `site/assets/img/gallery/feed/kwg-chiral-defect-block-toeplitz.svg` | Fixed-$\kappa$ quadratic chiral defect theory: direct link-sign assembly, exact gauge-deformation invariance ($\le 6.8\times 10^{-17}$), Lippmann–Schwinger shallow chiral modes and Lahtinen period-3 intervalley oscillations, 1D Citardauq Cauchy-residue clean resolvent ($\le 2.8\times 10^{-17}$ vs. 2D BZ), Unimodular Symbol Theorem ($\det\mathcal{M}^{(\kappa)} \equiv 1$, zero bulk string tension), and exact rank-2 (`4x4`) / rank-3 (`7x7`) block-Toeplitz endpoint factorization matching periodic torus ED to $\le 1.22\times 10^{-15}$ |
| `100` | `site/content/feed/20-kwg-foundations-part3-full-q-two-vison-perturbation.md` (`kwg-foundations-part3-full-q-two-vison-perturbation`) | `site/assets/img/gallery/feed/kwg-two-vison-resolvent-gap-bridge.svg` | Resolves the weak-field cubic gap paradox from sc-MFT Part 7: Pedrocchi–Chesi–Loss finite-torus parity sign $(-1)^{N_1+N_2+N_1 N_2}$, exact Spin-ED vs. Majorana–Bogoliubov lock across $N = 8, 12, 18$ ($\le 8\times 10^{-15}$ at 2nd order, $3.04\times 10^{-11}$ at 3rd order) and finite-torus flux tunneling, bulk $\chi_0^{\mathrm{Pauli}}(\infty) \approx 4.11$, $N = 12$ third-order decomposition (`99.9822%` 1-body vs. `0.0178%` 4+6-qp), static scalar F1 audit, and rank-1 bond-flip T-matrix quasi-resonance ($\omega_* \approx 0.18\,K$) explaining both the $>100\times$ cubic gap ratio vs. sc-MFT and strong Dirac velocity softening |

## Promotion gate

Before flipping any entry from `visible: false` to `visible: true`:

1. Complete owner (`⭐ PI`) scientific and editorial review of equations, figures, and citations.
2. Confirm `make verify` passes 100% (public build, fixture preview build, Python unit/integration/embargo suites, and Node JS tests).
3. Add explicit cross-links from published hub pages only after the corresponding post routes become public.
