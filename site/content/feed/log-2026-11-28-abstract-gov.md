---
id: "log-2026-11-28-abstract-gov"
title: "Why Fail-Closed Is a Lattice, Not a Boolean: Hardening gate_core for v4.0.0"
subtitle: "Monotonic pause severity, ancestor symlink guards, cryptographic PI unpause envelopes, and re-entrant locks"
date: "2026-11-28"
revised_at: "2026-12-06"
event_date: "2026-11-28"
publish_after: "2026-11-28"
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
  - "governance-v4"
  - "security-invariants"
  - "state-machines"
keywords:
  - "fail-closed governance"
  - "monotonic pause lattice"
  - "ancestor symlink guard"
  - "VerificationPort"
  - "re-entrant flock"
  - "project-governance v4.0.0"
figures:
  - src: "../../assets/img/daily-log/2026-11-28-abstract-gov-fail-closed-lattice.svg"
    alt: "Two-panel parchment diagram illustrating the fail-closed architecture of project-governance v4.0.0: a monotonic five-level pause severity lattice (none < quota_hold < planned_milestone < inspectorate_s2_scoped < algedonic_fault) coupled with Union S3 containment and cryptographic OpenSSH envelope verification for privileged unpauses, paired with four seam defenses covering ancestor symlink rejection, thread/process re-entrant LedgerStore locking, claim expiry and Red SHA verification, and recognized release_main provider families"
    kind: "labeled-svg"
    caption: "Top: a monotonic five-level pause severity lattice under top-level containment, requiring an envelope-bound OpenSSH signature to unpause any privileged state. Bottom: four filesystem, concurrency, and review-identity seams closed prior to tagging project-governance v4.0.0."
summary: "A single paused=True boolean fails open whenever a minor hold overwrites a serious fault or concurrent processes race across symlinked paths. Replacing booleans with a monotonic severity lattice, cryptographic unpause envelopes, ancestor symlink checks, and re-entrant locks makes invalid transitions unrepresentable."
---

"Fail-closed" is one of the easiest phrases to write in a system design and one of the hardest properties to preserve under real failure modes. In a single-script prototype, fail-closed sounds like a simple boolean switch: set `paused = True` when trouble appears, stop autonomous workers from claiming new tasks, and wait for a human. Yet while hardening `project-governance`—the shared workflow and safety-gate engine governing my research repositories—toward its `v4.0.0` release, adversarial review exposed how quietly boolean gates fail *open* along the seams between pause states, filesystems, file locks, and model identities.

Three concrete seams emerged:

1. **Flat pause flags allow silent downgrades.** Treating every pause as the same boolean lets a routine quota hold overwrite an active scientific or security fault, lets a stale completion or re-initialization call wipe a paused state, or drops scoped-audit metadata when resuming.
2. **Leaf-only path checks and naive locks leave race gaps.** Checking whether a target file is a symbolic link still allows a symlinked *parent directory* or pre-placed backup file to redirect writes during migration, while standard POSIX `fcntl.flock` locks are not thread-safe re-entrant within a single Python process.
3. **Loose identity checks weaken independent review.** Matching a claim token alone did not reject an expired lease or a mismatched 40-character Git revision from an independent reviewer, and comparing raw vendor strings allowed an unrecognized model label to pose as an independent cross-vendor referee on release branches.

The mental image that resolves these seams is a **monotonic security lattice** backed by canonical boundary checks rather than ad-hoc booleans. Pause reasons are totally ordered by severity:

$$\begin{aligned}
\texttt{none}\;(0) &< \texttt{quota\_hold}\;(1) < \texttt{planned\_milestone}\;(2) \\
&< \texttt{inspectorate\_s2\_scoped}\;(3) < \texttt{algedonic\_fault}\;(4).
\end{aligned}$$

The state machine forbids moving downward on this ladder without explicit human intervention; initialization and task completion refuse to bypass privileged pauses; and any workspace-wide containment lock—active, corrupt, or symlinked—halts all task claims fail-closed. Stepping down from a privileged pause requires an OpenSSH cryptographic signature bound to a canonical envelope `(namespace, scope_id, action, payload_sha256)` over the SHA-256 hash of the paused ledger, verified in a sanitized `PATH=/usr/bin:/bin` environment that strips `PYTHON*` and `LD_*` hooks while rejecting CLI signer overrides and symlinked signature files.

To seal the remaining seams, every filesystem write walks all ancestor directories to reject symlinks before touching configs, ledgers, claims, or backups, and blocks live state migrations whenever unexpired concurrent claims risk split-brain execution. Ledger locking pairs POSIX `flock` with an in-process thread-reentrant counter; task completion enforces lease expiry and exact reviewer-commit parity; and cross-vendor release audits accept only explicitly recognized provider families (`google`, `anthropic`, `openai`, `local`).

This engineering lesson mirrors the mathematical discipline of my physics repositories. Just as [bosonize-lean](bosonize-lean.html) (finite-lattice bosonization in Lean 4) freezes verified theorem declarations against silent drift, `finite-QMB` (my finite-volume quantum many-body Lean 4 library) guards abstract commutative-ring proofs against characteristic-$2$ zero-divisor edge cases, and [kitaev-mf](kitaev-mf.html) (Majorana mean-field theory) keeps exact finite-torus gauge sectors distinct from solver residuals, reliable automation makes invalid transitions unrepresentable by construction.

<details class="kmf-figure-provenance">
<summary>Repository provenance and series navigation</summary>
<p><strong>Origin:</strong> Merged in <code>project-governance</code> PR <code>#32</code> and tagged <code>v4.0.0</code> (<code>42a2eef</code>, spanning sixteen hardening commits <code>66d3cf7</code>–<code>03a6ad6</code> across <code>scripts/gate_core/engine.py</code>, <code>pi_auth.py</code>, <code>migrate.py</code>, <code>cli.py</code>, and <code>lineage.py</code>).</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-26-abstract-gov.html">Why Shorter Is Not Clearer</a> · Next: <a href="log-2026-11-29-abstract-gov.html">Why an Observatory Needs a Constitution</a>.</p>
</details>
