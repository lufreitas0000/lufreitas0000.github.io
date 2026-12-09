---
id: "log-2026-11-15-abstract-gov"
title: "Why Valid Endpoints Are Not Enough: Lawful Transitions and Import-Hardened Launchers in PG-10"
subtitle: "From read-only UoW verification (PR #20) and immutable central runtimes (PR #22) to stripping sys.path before archive hashing in PG-10 0.2.1 (PR #23)"
date: "2026-11-15"
revised_at: "2026-12-08"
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
  - "pg-10"
  - "atomic-uow"
  - "packaging-security"
keywords:
  - "PG-10 atomic unit of work contract"
  - "endpoint validity versus lawful transition"
  - "read-only Git governance toolkit"
  - "pinned zipapp runtime and runtime.lock.json"
  - "sys.path sanitization before archive verification"
  - "project-governance PR #20 PR #22 PR #23"
figures:
  - src: "../../assets/img/daily-log/2026-11-15-abstract-gov-pg10-lawful-transitions-and-launcher.svg"
    alt: "Two-panel parchment diagram illustrating the 2026-11-15 PG-10 delivery in project-governance across PR #20 (b3e5a3e), PR #22 (d04f1b5), and PR #23 (0adb761): top panel contrasts endpoint-only checks against the full PG-10 transition invariant I_P(S_before) AND T_P(S_before, Delta, evidence, authority, S_after) AND I_P(S_after), mapping the three independently reviewed stages from D0-D1 read-only CLI (57 tests, B1-B5 fixed) through central immutable bundles and staged checkpoints (85 tests, C1-C7 fixed) to 0.2.1 launcher hardening (90 sandboxed tests); bottom panel shows the 0.2.1 Python launcher security fix stripping project and PYTHONPATH entries from sys.path before importing hashlib, json, or runpy, preserving LEGACY_LAUNCHER_SHA256 upgrades while documenting the pre-startup interpreter trust boundary."
    kind: "labeled-svg"
    caption: "Top: PG-10 progression across `PR #20` (`b3e5a3e`, `57` tests), `PR #22` (`d04f1b5`, `85` tests), and `PR #23` (`0adb761`, `90` tests), replacing endpoint-only checks with full transition verification $I_P(S_{\\mathrm{before}}) \\wedge T_P \\wedge I_P(S_{\\mathrm{after}})$. Bottom: the `0.2.1` launcher fix sanitizing `sys.path` before non-builtin imports so a sibling `hashlib.py` in a child repository cannot hijack SHA-256 verification."
summary: "Three independently reviewed PRs in project-governance (#20, #22, #23) built the PG-10 Atomic Unit of Work toolkit from a read-only native CLI to a pinned standalone runtime—and caught a subtle Python packaging flaw where a sibling hashlib.py in a child repo could execute before archive verification."
---
If a repository's governance files parse cleanly before a commit and parse cleanly after it, does that prove the update was legitimate? No. Endpoint checks alone are blind to whole-store deletions, silent status laundering, or untracked worktree edits sitting beside a clean `HEAD`. Worse, the moment you package a verifier to run inside untrusted child repositories, the verifier's own bootstrap sequence becomes part of the attack surface.

Three progressive merges in `project-governance` on November 15 (`b3e5a3e`, `d04f1b5`, and `0adb761`, closing `PR #20`, `PR #22`, and `PR #23`) translated `PG-10` (*Atomic Units of Work and Repository-First Governance*) from prose into a standalone, adversarially probed runtime without touching a single child research repository.

The mathematical core codified in `core/10_atomic_unit_of_work.md` treats a Unit of Work as a typed transition rather than a static snapshot:

$$\begin{aligned}
\mathrm{Lawful}(\Delta) \;\Longleftrightarrow\; I_P(S_{\mathrm{before}}) \;\wedge\; T_P\!\bigl(S_{\mathrm{before}},\, \Delta,\, \text{evidence},\, \text{authority},\, S_{\mathrm{after}}\bigr) \;\wedge\; I_P(S_{\mathrm{after}}).
\end{aligned}$$

Crucially, `HEAD` alone never identifies index or worktree bytes, unresolved research and failed tests remain valid recorded outcomes, and a local checkpoint never impersonates scientific acceptance or remote integration.

Each delivery faced an isolated read-only adversarial review inside a network-disabled namespace sandbox (`LLM_SANDBOX=required`) with credential directories hidden:

1. **Read-only native contract (`PR #20`, `b3e5a3e`):** Implemented `PG-10` `D0–D1` and probed disposable repositories armed with hostile `fsmonitor`, filter, diff, and SSH helpers plus missing partial-clone blobs. Independent testing confirmed zero byte or mode mutations, fixed five defects (`B1–B5`: YAML import edge case, contradictory receipt, missing identity, unsampled helper read, malformed transition), and passed `57` tests (`doc/reviews/pg10-d1.json`: `accepted_for_scope`).
2. **Central workflow and pinned zipapp runtime (`PR #22`, `d04f1b5`):** Added `native-v2` compatibility, immutable administrative record bundles, staged Git checkpoints, preview-bound publication, and pinned standalone distribution (`governance/pg10.py` plus `governance/runtime.lock.json`). Independent counterexamples (`C1–C7`: whole-store deletion, false persistence, malformed causal resolution, profile drift, missing native fields) and mid-write crash simulations were corrected and retested across `85` tests (`doc/reviews/pg10-central.json`).
3. **Import-order hardening in `0.2.1` (`PR #23`, `0adb761`):** Final pre-pilot review caught a sharp Python trap: before verifying the archive's SHA-256 digest, the `0.2.0` launcher imported `hashlib`, `json`, and `runpy` while Python's default `sys.path` still included the script directory—allowing a malicious or accidental sibling `hashlib.py` inside a child repository to execute *before* tamper detection. Release `0.2.1` patched both `BOOTSTRAP` and `LAUNCHER` (`governance/toolkit/distribution.py`) to import only builtin `sys`, strip relative and non-prefix directories from `sys.path` before any non-builtin import, permit automatic upgrades strictly from verified `0.2.0` bytes (`LEGACY_LAUNCHER_SHA256`), and document honestly that Python scripts cannot retroactively block hostile pre-startup `sitecustomize` hooks (`90` sandboxed tests, `doc/reviews/pg10-packaging-021.json`).

That epistemic honesty—verifying transitions, pinning exact runtime bytes, and stating the remaining trust boundary plainly—is the exact governance counterpart to `bosonize-lean`'s kernel-checked `stub_locks` and `kitaev-mf`'s separation of exploratory solver checkpoints from reviewed datasets.

<details class="kmf-figure-provenance">
<summary>Repository provenance and series navigation</summary>
<p><strong>Origin:</strong> Consolidated across <code>project-governance</code> PRs <code>#20</code> (<code>b3e5a3e</code>), <code>#22</code> (<code>d04f1b5</code>), and <code>#23</code> (<code>0adb761</code>): <code>core/10_atomic_unit_of_work.md</code>, <code>governance/toolkit/distribution.py</code>, and sandboxed review receipts <code>doc/reviews/pg10-{d1,central,packaging-021}.json</code>.</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-14-abstract-gov.html">Why Good Governance Refuses to Rewrite History</a> · Next: <a href="log-2026-11-26-abstract-gov.html">Why Shorter Is Not Clearer</a>.</p>
</details>
