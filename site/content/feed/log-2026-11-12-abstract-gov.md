---
id: "log-2026-11-12-abstract-gov"
title: "Private Visibility Is Not Encryption: Four Content-Based Data Classes and a Narrow Exception in ADR-001"
subtitle: "Separating P0–P3 records in Rule 01 §4 so academic applications stay versioned without turning private Git repositories into secret vaults"
date: "2026-11-12"
revised_at: "2026-12-07"
event_date: "2026-11-12"
publish_after: "2026-11-12"
embargo_days: 0
embargo_status: "published"
order: 100
visible: true
kind: "daily-log"
domain: "abstract-gov"
thread_id: "abstract-governance"
lang: "en"
evidence_status: "expository-synthesis"
tags:
  - "daily-log"
  - "abstract-gov"
  - "repository-safety"
  - "data-classification"
  - "privacy-hygiene"
keywords:
  - "ADR-001 private professional data"
  - "Rule 01 section 4 data classes"
  - "P0 P1 P2 P3 classification"
  - "private visibility versus encryption"
  - "designated private administrative repository"
  - "project-governance PR #3"
figures:
  - src: "../../assets/img/daily-log/2026-11-12-abstract-gov-data-classes-p0-p3.svg"
    alt: "Two-panel parchment diagram illustrating project-governance PR #3 (8aaab0c, commits a10a042, 0bb17b3, and f705055 on 2026-11-12): top panel displays the four content-based data classes in Rule 01 Section 4—P0 public academic information (ordinary Git), P1 owner-approved professional information (designated private administrative repositories only, under seven safeguards), P2 confidential personal originals (separate encrypted local storage, opaque non-sensitive references only in Git), and P3 authentication secrets (dedicated secrets store, never in Git)—under the principle that private repository visibility is access control rather than end-to-end encryption or assured history erasure. Bottom panel summarizes the three alternatives rejected by ADR-001 alongside the seven safeguards and human-only authority boundary on application decisions and submissions."
    kind: "labeled-svg"
    caption: "Top: content-based `P0–P3` data taxonomy added to `core/01_repository_safety.md` §4 (`a10a042`, merged in PR `#3`, `8aaab0c`), separating versionable `P1` sources from `P2` encrypted originals and `P3` secrets. Bottom: three extremes rejected in `doc/adr/ADR-001-private-professional-data.md` (`0bb17b3`) and the seven safeguards preserving strict human authority."
summary: "Merging PR #3 in project-governance (8aaab0c, commits a10a042, 0bb17b3, and f705055) enacted ADR-001 and Rule 01 §4—replacing binary privacy rules with a four-tier content-based P0–P3 taxonomy that permits owner-approved P1 professional records only inside explicitly designated private repositories under seven hard safeguards."
---
Ordinary scientific repositories have a simple privacy rule: never commit personal data. Yet academic researchers inevitably manage versioned professional records—curriculum vitae sources, research statements, and application drafts—where structured diff review is genuinely valuable. If governance treats personal data as an undifferentiated binary, you get stuck between two bad defaults: either a blanket ban that forces canonical career records into unversioned ad-hoc folders, or a blanket exemption for private repositories that quietly invites confidential scans and credentials into Git history.

Merging PR `#3` in `project-governance` (`8aaab0c`, combining `a10a042`, `0bb17b3`, and `f705055`) exposed the conceptual confusion behind both extremes. As `doc/adr/ADR-001-private-professional-data.md` states bluntly, **private GitHub visibility is an access control, not exclusive end-to-end encryption or assured erasure from Git history**. Replicas and commit graphs retain deleted blobs long after a follow-up removal commit, so treating "private repo" as a synonym for "safe vault" misclassifies the threat model. Conversely, rejecting Git outright for every professional draft throws away auditable diffs, source provenance, and reviewable agent assistance on benign academic text.

Rule 01 §4 (`core/01_repository_safety.md`) resolves this tension by classifying records strictly by **content rather than filename or extension** into four non-overlapping tiers:

$$\begin{aligned}
\mathrm{P0}\;(\text{Public academic}) &\;\longrightarrow\; \text{ordinary Git under standard licensing,} \\
\mathrm{P1}\;(\text{Approved professional}) &\;\longrightarrow\; \text{designated private repo only (7 safeguards),} \\
\mathrm{P2}\;(\text{Confidential originals}) &\;\longrightarrow\; \text{encrypted local store (opaque IDs in Git),} \\
\mathrm{P3}\;(\text{Authentication secrets}) &\;\longrightarrow\; \text{dedicated secrets manager (never in Git).}
\end{aligned}$$

If a nominally `P1` document embeds even one `P2` or `P3` element—an identity scan, confidential correspondence, third-party recommendation letter, or access token—content governs and the sensitive payload must be stripped before staging. Crucially, private visibility alone never activates the `P1` exception. Seven explicit conditions bind any opt-in administrative repository: explicit owner authorization of purpose and allowed categories, a repository-local data policy that autonomous agents cannot self-broaden, restricted app and collaborator access with zero leakage through public Pages or release artifacts, least-privilege agent path allowlists paired with mandatory human review before promoting accepted records, permanent exclusion of `P2` originals and `P3` secrets, a separate privacy review before any visibility change or external export, and incident-level treatment of accidental sensitive commits. Application decisions and submission actions remain exclusively human-authorized, and `ADR-001` explicitly notes that adopting the policy authorizes neither repository creation nor actual record uploads.

This tiered containment pattern mirrors the epistemic firewalls across our entire technical stack: a dedicated private embargo repository separates quarantined `90`-day physics notebooks from the public website build via one-way promotion gates, `finite-QMB` partitions universal Lean `Core` modules from concrete `Lab` witnesses, and `kitaev-derivation` isolates settled symbolic algebra from disputed downstream exports—because clean boundaries always outperform blanket bans or unguarded trust.

<details class="kmf-figure-provenance">
<summary>Repository provenance and series navigation</summary>
<p><strong>Origin:</strong> Enacted in <code>project-governance</code> PR <code>#3</code> (<code>8aaab0c</code>, commits <code>a10a042</code>, <code>0bb17b3</code>, and <code>f705055</code>: <code>core/01_repository_safety.md</code> §4 and <code>doc/adr/ADR-001-private-professional-data.md</code>).</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-09-abstract-gov.html">Risk Is Not File Size</a> · Next: <a href="log-2026-11-14-abstract-gov.html">Why Good Governance Refuses to Rewrite History</a>.</p>
</details>
