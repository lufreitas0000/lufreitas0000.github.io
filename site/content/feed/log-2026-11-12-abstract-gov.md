---
id: "log-2026-11-12-abstract-gov"
title: "Private Visibility Is Not Encryption"
subtitle: "Classifying research and academic records by content into four data tiers so private Git repositories never become secret vaults"
date: "2026-11-12"
revised_at: "2026-12-09"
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
  - "private visibility versus encryption"
  - "content-based data classification"
  - "P0 P1 P2 P3 privacy tiers"
  - "designated private administrative repository"
figures:
  - src: "../../assets/img/daily-log/2026-11-12-abstract-gov-data-classes-p0-p3.svg"
    alt: "Two-panel warm-vellum diagram separating four content-based data classes—P0 public academic information, P1 owner-approved professional records under seven safeguards, P2 confidential originals in encrypted local storage, and P3 authentication secrets never stored in Git."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Content-based data taxonomy separating versionable public and approved professional text from encrypted local originals and dedicated secrets managers."
summary: "Private repository visibility is an access control, not end-to-end encryption or assured history erasure. Replacing binary privacy rules with four content-based tiers keeps academic drafts versioned while isolating confidential originals and credentials outside Git."
---

Ordinary scientific repositories have a simple privacy rule: never commit personal data. Yet researchers inevitably manage versioned professional records—curriculum vitae sources, research statements, and application drafts—where structured diff review is genuinely valuable. Treating personal information as an undifferentiated binary leaves two poor defaults: either a blanket ban that forces canonical career records into unversioned folders, or a blanket exemption for private repositories that quietly invites confidential scans and credentials into Git history.

The conceptual mistake behind both extremes is confusing visibility with cryptographic protection. **Private repository visibility is an access control, not end-to-end encryption or assured erasure from Git history.** Clones and commit graphs retain deleted blobs long after a follow-up removal commit, so treating "private repo" as a synonym for "safe vault" misclassifies the threat model. Conversely, rejecting Git outright for every professional draft discards auditable diffs and source provenance on benign academic text.

Classifying records strictly by **content rather than filename or extension** into four non-overlapping tiers resolves that tension cleanly:

$$\begin{aligned}
\mathrm{P0}\;(\text{Public academic})
&\;\longrightarrow\; \text{ordinary Git under standard licensing,} \\
\mathrm{P1}\;(\text{Approved professional})
&\;\longrightarrow\; \text{designated private repo (7 safeguards),} \\
\mathrm{P2}\;(\text{Confidential originals})
&\;\longrightarrow\; \text{encrypted local store (opaque IDs only),} \\
\mathrm{P3}\;(\text{Authentication secrets})
&\;\longrightarrow\; \text{dedicated secrets manager (never in Git).}
\end{aligned}$$

If a nominally `P1` document embeds even one `P2` or `P3` element—an identity scan, confidential correspondence, third-party recommendation letter, or access token—content governs and the sensitive payload must be stripped before staging. Crucially, private visibility alone never activates the `P1` exception. Seven conditions bind any designated administrative repository: explicit owner authorization of allowed categories, a repository-local data policy that automated tools cannot self-broaden, restricted access with zero leakage into public exports, narrow path allowlists paired with mandatory human review, permanent exclusion of `P2` originals and `P3` secrets, a separate privacy review before any visibility change, and incident-level response to accidental sensitive commits.

This tiered containment mirrors the verification boundaries across [kitaev-mf](kitaev-mf.html), [kitaev-derivation](kitaev-derivation-jl.html), and [bosonize-lean](bosonize-lean.html): clear, content-based boundaries outperform both blanket bans and unguarded trust.

*Previous:* [Scientific Risk Is Not Diff Size](log-2026-11-09-abstract-gov.html) · *Next:* [Why Good Governance Refuses to Rewrite History](log-2026-11-14-abstract-gov.html).
