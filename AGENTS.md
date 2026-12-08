# Workspace Agent Operating Guidelines (`personal-website`)

This repository implements Lu Freitas's personal research website (`https://lufreitas0000.github.io/`, repo `lufreitas0000/lufreitas0000.github.io`) using a Hexagonal Architecture Python static site engine (`src/web_engine/`) and modular Markdown/YAML content (`site/`).

---

## 1. Authority & Publishing Desk Charter

1. **Single-Writer Publishing Desk (`1` Website Chat Only):** Only the designated **Website Publishing Desk** session (opened directly in `personal-website`) creates branches, edits code/CSS/Markdown, or opens PRs in `personal-website` and its paired private vault `website-embargo-vault`. Research and infrastructure chats (`research/qsl/*`, `research/qmb/*`, `library/*`, `meta/*`) **never edit website files directly**—when a milestone completes, they submit a structured Handoff Issue on `lufreitas0000/lufreitas0000.github.io` following [`doc/PUBLISHING_DESK_PROTOCOL.md`](doc/PUBLISHING_DESK_PROTOCOL.md). Parallelism happens strictly *inside* the Publishing Desk via internal subagents on disjoint paths.
2. **Engine vs. Content Serialization:** Structural engine, CSS, Service Worker, and taxonomy PRs (`src/web_engine/`, `site/styles/`, `site/sw.js`, `site/data/seminars_tracks.yml`) run solo and merge onto `main` before content, course, or art PRs branch or rebase.
3. **GitHub Issues as Single Intake Queue:** Track every website change under one of the 5 canonical labels (`lane:engine-ux`, `lane:taxonomy`, `lane:content`, `lane:art`, `lane:embargo-vault`). Every new Desk session opens by inspecting `gh issue list`, `gh pr list`, and `git worktree list` (see [`doc/DESK_SESSION_PROMPT.md`](doc/DESK_SESSION_PROMPT.md)).
4. **Worktree Hygiene Cap:** Keep at most **1 active interactive feature worktree** alongside the automated `dev-front3` staging worktree (`feat/front3-auto-staging`). Delete every feature worktree and branch immediately upon PR merge.
5. **Content Workspace (`site/`) vs. Hexagonal Engine (`src/web_engine/`):** Day-to-day content updates touch `site/content/**/*.md`, `site/data/*.yml`, `site/assets/`, `site/templates/`, and `site/styles/`. Keep `domain/` and `services/` free of I/O and HTML rendering.
6. **Never Deploy Private Files or Fixtures:** `test/fixtures/`, `build/fixtures_site/`, and `build/_preview_vault/` are strictly for local verification and must never enter public `build/_site/` or GitHub Pages.
7. **Verification Gate:** Every PR must pass `make verify`, `make check-triad-sync`, and (for UI/layout/visual changes) `make qa-visual` before merge.

---

## 2. Core Rules (`.agents/rules/`) & Architecture References

- `00_workspace_hygiene.md`: Single-responsibility modules, clean root, git-ignored `build/`.
- `01_repository_safety.md`: No destructive git commands (`push --force`, `reset --hard`, `clean -fdx`, `branch -D`); atomic writes via `AcidFilesystemStore`; GH007 privacy identity (`lufreitas0000 <220090559+lufreitas0000@users.noreply.github.com>`).
- `02_tdd_protocol.md`: Contract-driven tests (`test/unit/`, `test/integration/`, `test/e2e/`).
- `03_website_editorial_and_privacy.md`: Privacy tokens, author-name continuity (`Lu Freitas` vs. `L. R. D. Freitas`), and anti-fabrication rules.
- [`doc/PUBLISHING_DESK_PROTOCOL.md`](doc/PUBLISHING_DESK_PROTOCOL.md): Handoff Packet schema, 5 Issue lanes, and serialized Merge Train.
- [`doc/NOTES_MASTER_TAXONOMY.md`](doc/NOTES_MASTER_TAXONOMY.md): Long-term `Notes` categorization and reserved internal placeholder Topic Codes.
- [`doc/DESK_SESSION_PROMPT.md`](doc/DESK_SESSION_PROMPT.md): Reusable cold-start kickoff prompt for fresh Website Publishing Desk chats.
