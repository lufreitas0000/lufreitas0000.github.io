# Website Publishing Desk Protocol (`personal-website` + `website-embargo-vault`)

**Updated:** 2026-12-08  
**Scope:** Single-writer workflow preventing split-brain branch collisions between research chats, infrastructure chats, and website development.

---

## 1. Architecture: Single Website Publishing Desk

Only **one active chat**—the **Website Publishing Desk**, opened directly in `/home/lu/Projects/admin/personal-website`—mutates `personal-website` and its paired private vault `website-embargo-vault`.

```mermaid
flowchart LR
    PHYS["Physics & Infra Chats\n(QSL, QMB, Drive, Lean)\nRead-Only on personal-website"]
    INBOX["GitHub Issues Intake Queue\n5 Canonical lane:* Labels"]
    DESK["ONE Website Publishing Desk Chat\n(personal-website + website-embargo-vault)"]
    SUB["Internal Parallel Subagents\n(disjoint paths, Desk-coordinated)"]
    TRAIN["Serialized Merge Train\n1. Engine/UX/Taxonomy -> main\n2. Content/Art/Vault -> main"]

    PHYS -->|"Structured Handoff Issue"| INBOX
    INBOX --> DESK
    DESK --> SUB --> DESK --> TRAIN
```

### Core Operating Rules
1. **Physics & Infra Chats Never Edit Website Files:** When a research milestone closes (`v1.0.0`, `M3.3`, etc.), the physics chat stays in its own repository and files **one Handoff Issue** on `lufreitas0000/lufreitas0000.github.io` using the template below.
2. **Engine/UX PRs Never Run Concurrently With Content PRs:** Structural refactors (`src/web_engine/`, `site/styles/`, `site/sw.js`, `site/data/seminars_tracks.yml`) merge onto `main` first; content/art/vault PRs branch from post-engine `main`.
3. **GitHub Issues Replace Cross-Chat Memory:** Never leave review findings trapped in another conversation's transcript. Every defect, art brief, or new note enters the Issue queue immediately under one of the 5 `lane:*` labels.
4. **Hard Worktree Hygiene (`<= 1` Active Interactive Worktree):** Preserve the automated `dev-front3` staging worktree (`feat/front3-auto-staging`) and keep at most **one** interactive feature worktree open at a time. Remove every feature worktree and branch immediately on PR merge.
5. **Local-Only Previews:** Preview servers bind strictly to `127.0.0.1` (`make preview PORT=8010`, `make preview-vault PORT=8011`) and never expose `build/_preview_vault/` or `build/fixtures_site/` publicly.

---

## 2. Canonical Issue Lane Labels

| Label | Scope & Typical Files |
| :--- | :--- |
| `lane:engine-ux` | Static site engine (`src/web_engine/`), Warm Parchment CSS (`site/styles/`), Service Worker (`site/sw.js`), interactive hover cards (`#41`), PWA shell (`#29`, `#30`). |
| `lane:taxonomy` | Track structure (`site/data/seminars_tracks.yml`), Topic Codes, and reserved internal placeholder catalog (`doc/NOTES_MASTER_TAXONOMY.md`). |
| `lane:content` | `Notes` sequences, didactic expansions (`#51`), Feed announcements/dispatches, and atomic Concept Wiki posts (`#43`–`#45`). |
| `lane:art` | Minimalist text-free Warm Parchment cover SVGs (`#49`) and visual figure refreshes. |
| `lane:embargo-vault` | `website-embargo-vault` split-embargo firewall, staging promotions, embargo policy (`EMBARGO_POLICY.md`). |

---

## 3. Physics-to-Website Handoff Packet Template

When any non-website chat has research content ready for publication or vault staging, open a GitHub Issue (`gh issue create --repo lufreitas0000/lufreitas0000.github.io --label lane:content ...`) with this exact block:

```markdown
## Website Handoff Packet
- **Source repository & pinned commit SHA:** `<repo> @ <40-char-sha>`
- **Target lane & Topic Code slot:** `lane:content` (or `lane:embargo-vault`) / `<CODE>` (per `doc/NOTES_MASTER_TAXONOMY.md`)
- **Embargo classification:** `public` | `split-embargo` | `hold_for_owner`
- **Primary artifacts & verified figures/tables:** `<paths or frozen .dat / SVG assets>`
- **Verified citations (arXiv / primary DOI):** `<exact checked identifiers>`
- **Epistemic boundaries:** Clearly separate proved theorems, exact finite-cluster oracles, controlled approximations/mean-field, and open conjectures.
- **Privacy & embargo check:** Confirm zero private repository codenames, Drive URLs, or pre-publication secrets in public-facing text.
```

---

## 4. Serialized Merge Train & Verification Checklist

Before requesting `⭐ PI` merge sign-off on any PR:
1. `PYTHON=/home/lu/Projects/admin/personal-website/.venv/bin/python make verify` (`unittest`, Node JS tests, `check_media_provenance.py`).
2. `PYTHON=/home/lu/Projects/admin/personal-website/.venv/bin/python make check-triad-sync`.
3. `PYTHON=/home/lu/Projects/admin/personal-website/.venv/bin/python make qa-visual` (5-viewport headless Chrome CDP layout & PWA E2E check + screenshot inspection on UI/art changes).
4. For split-embargo PRs: run `make preview-vault` and verify `test/unit/test_daily_log_and_embargo.py` confirms zero private tokens or vault modules leak into `build/_site/`.
5. Upon `⭐ PI` merge authorization: merge via `gh pr merge <N> --merge --delete-branch`, remove the temporary worktree, fast-forward local `main`, and verify the GitHub Pages Actions workflow completes with `success`.
