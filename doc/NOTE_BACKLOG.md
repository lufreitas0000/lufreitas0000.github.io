# Feed publication backlog

Publish only complete, reviewed project notes and matured, Red-approved daily research-log entries promoted from `website-embargo-vault`; this repository currently publishes three project notes plus promoted research-log posts. Drafts use `visible: false`; they are retained in the repository, but excluded from public pages, the Feed index, and search results. A visible page is not evidence of peer review.

| Project / Entry | Website note | Publication state |
| --- | --- | --- |
| [kitaev-mf](https://github.com/lufreitas0000/kitaev-mf) | `site/content/feed/06-kitaev-mf.md` | Published, standalone research hub; future notes tracked in `doc/FEED_KITAEV_MF_SERIES.md` |
| [kitaev-derivation](https://github.com/lufreitas0000/kitaev-derivation) | `site/content/feed/07-kitaev-derivation-jl.md` | Published, updated project note; pure-Python SymPy CAS + 66-state Fock oracle (`M2.1`/`M2.2`) + `finite-QMB#52` Lean 4 bridge, superseding archived [KitaevDerivation.jl](https://github.com/lufreitas0000/KitaevDerivation.jl) |
| [bosonize-lean](https://github.com/lufreitas0000/bosonize-lean) | `site/content/feed/08-bosonize-lean.md` | Published, updated project note; standalone V1 finite-regulator Lean 4 core (`44` frozen Core files) + Ch21 Phase B complete awaiting human Phase C |
| Abstract Governance Day-1 Log | `site/content/feed/log-2026-11-05-abstract-gov.md` | Promoted 0-day research log (`Red APPROVE`, `scoop_risk: low`) via `scripts/promote_matured_posts.py` |

For each next note: check claims against the repository's current main branch and governance, distinguish completed results from planned work, verify every link, and run `make verify` before publishing. Keep the visible article title concise; metadata stays searchable but hidden from the note body.
