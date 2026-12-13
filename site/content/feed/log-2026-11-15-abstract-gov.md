---
id: "log-2026-11-15-abstract-gov"
title: "Lawful State Transitions in Research Repositories"
subtitle: "Why valid before-and-after snapshots are not enough—and how import-order hardening protects standalone verification launchers"
date: "2026-11-15"
revised_at: "2026-12-09"
event_date: "2026-11-15"
publish_after: "2026-11-15"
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
  - "atomic-uow"
  - "packaging-security"
keywords:
  - "atomic unit of work contract"
  - "endpoint validity versus lawful transition"
  - "read-only Git verification"
  - "sys.path sanitization before archive hashing"
figures:
  - src: "../../assets/img/daily-log/2026-11-15-abstract-gov-pg10-lawful-transitions-and-launcher.svg"
    alt: "Two-panel warm-vellum diagram contrasting endpoint-only checks against full transition verification I_P(S_before) AND T_P(S_before, Delta, evidence, authority, S_after) AND I_P(S_after), alongside Python sys.path sanitization before archive SHA-256 verification."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Top: replacing endpoint-only checks with full transition verification $I_P(S_{\\mathrm{before}}) \\wedge T_P \\wedge I_P(S_{\\mathrm{after}})$. Bottom: sanitizing `sys.path` before non-builtin imports so a sibling module in a target repository cannot hijack SHA-256 archive verification."
summary: "Parseable before-and-after repository snapshots do not prove that an update was lawful. Modeling each Unit of Work as a verified transition—and hardening the Python launcher's import path before archive hashing—closes silent status-laundering and bootstrap flaws."
---

If a repository's metadata files parse cleanly before a commit and parse cleanly after it, does that prove the update was legitimate? No. Endpoint checks alone are blind to whole-store deletions, silent status laundering, or untracked worktree edits sitting beside a clean `HEAD`. Worse, the moment you package a verifier to run inside untrusted child repositories, the verifier's own bootstrap sequence becomes part of the attack surface.

Treating a Unit of Work as a **typed transition** rather than a static snapshot closes the conceptual gap:

$$\begin{aligned}
\mathrm{Lawful}(\Delta)
&\;\Longleftrightarrow\;
I_P(S_{\mathrm{before}})
\;\wedge\; I_P(S_{\mathrm{after}}) \\
&\qquad \;\wedge\;
T_P\!\bigl(S_{\mathrm{before}},\, \Delta,\, \text{evidence},\, \text{authority},\, S_{\mathrm{after}}\bigr).
\end{aligned}$$

Crucially, `HEAD` alone never identifies index or worktree bytes, unresolved research and failed tests remain valid recorded outcomes, and a local checkpoint never impersonates scientific acceptance or remote integration.

Adversarially testing a standalone verification runtime inside network-disabled namespace sandboxes surfaced three concrete engineering safeguards:

1. **Truly read-only observation:** Probing disposable repositories armed with hostile Git hooks, filters, and missing partial-clone blobs verifies that read-only inspection causes zero byte or mode mutations and never executes repository-supplied helpers.
2. **Atomic transition records and pinned runtimes:** Pairing immutable observation bundles with hash-pinned standalone archives (`runtime.lock.json`) and crash-recovery checks catches whole-store deletions, profile drift, and partial writes before anything commits.
3. **Import-order hardening before archive hashing:** Pre-release review caught a subtle Python packaging trap: before verifying an archive's SHA-256 digest, a naive launcher imports `hashlib`, `json`, and `runpy` while Python's default `sys.path` still includes the working directory—allowing a sibling `hashlib.py` inside a target repository to execute *before* tamper detection. Importing only builtin `sys` first, stripping relative and non-prefix directories from `sys.path` prior to any non-builtin import, and stating plainly that user-space scripts cannot retroactively block pre-startup interpreter hooks keeps the trust boundary explicit.

That discipline—verifying transitions, pinning exact runtime bytes, and naming the remaining trust boundary honestly—is the workflow counterpart to kernel-checked theorem locks in [bosonize-lean](bosonize-lean.html) and reviewed benchmark provenance in [kitaev-mf](kitaev-mf.html).

*Previous:* [Why Good Governance Refuses to Rewrite History](log-2026-11-14-abstract-gov.html) · *Next:* [Why a Commit Log Is Not a Scientific History](log-2026-11-18-abstract-gov.html).
