---
id: "log-2026-11-28-abstract-gov"
title: "Why Fail-Closed Is a Lattice, Not a Boolean: Hardening gate_core for v4.0.0"
subtitle: "Monotonic pause severity, ancestor symlink guards, cryptographic PI unpause envelopes, and re-entrant locks in PR #32"
date: "2026-11-28"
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
    alt: "Two-panel parchment diagram illustrating the fail-closed architecture of project-governance v4.0.0 (PR #32): a monotonic five-level pause severity lattice (none < quota_hold < planned_milestone < inspectorate_s2_scoped < algedonic_fault) coupled with Union S3 containment and cryptographic OpenSSH envelope verification for privileged unpauses, paired with four seam defenses covering ancestor symlink rejection, thread/process re-entrant LedgerStore locking, claim expiry and Red SHA verification, and recognized release_main provider families"
    kind: "labeled-svg"
    caption: "Top: `gate_core/engine.py` and `pi_auth.py` enforce a monotonic pause severity lattice (`8f311c2`, `89fc64d`, `a3912a9`, `2b89806`) under Union `S3` containment (`03a6ad6`), requiring an envelope-bound OpenSSH signature to unpause any privileged state (`66d3cf7`). Bottom: four filesystem, concurrency, and identity seams closed prior to tagging `project-governance` `v4.0.0` (`42a2eef`)."
summary: "Merging PR #32 and tagging project-governance v4.0.0 crystallized a core design lesson from sixteen security and state-machine commits: fail-closed multi-agent governance cannot rely on a single paused boolean, but requires a monotonic severity lattice, cryptographic unpause envelopes, ancestor symlink guards, and re-entrant locking."
---
"Fail-closed" is one of the easiest phrases to write in an architecture specification and one of the hardest properties to preserve under real failure modes. In a single-script prototype, fail-closed sounds like a boolean: flip `paused = True` when trouble appears, refuse claims, and wait for a human. Yet as `project-governance` drove toward its `v4.0.0` release—merged in pull request `#32` (`42a2eef`) after sixteen hardening commits from `66d3cf7` through `03a6ad6`—adversarial review revealed how quietly boolean gates fail open along seams between pause states, filesystems, locks, and model identities.

The first seam lived inside the `paused` flag itself. Treating every pause as interchangeable allows a low-severity `quota_hold` to overwrite an active fault (`8f311c2`), lets a stale `complete()` or `init_ledger()` mutate or wipe a paused district (`a3912a9`, `2b89806`), or drops canonical `inspectorate_s2_scoped` binding during unpause (`f65c529`). The second seam lived in the filesystem and process boundary: checking `path.is_symlink()` only at the leaf still permits a symlinked parent directory or pre-placed `.legacy.bak.json` backup to redirect migration writes (`f6e87e0`, `03a6ad6`), while plain `fcntl.flock` is not thread-safe re-entrant within one process (`04085cd`). The third seam lived in verification semantics: token equality alone did not reject an expired claim or a mismatched 40-hex Red `candidate_sha`, and comparing arbitrary vendor strings allowed an unrecognized model name to satisfy `release_main` cross-family independence (`03a6ad6`).

The mental image that resolves all three seams is a **monotonic security lattice** backed by canonical boundary checks rather than ad-hoc booleans. In `scripts/gate_core/engine.py`, `PAUSE_KINDS` is totally ordered by `_PAUSE_SEVERITY_RANK`:

$$\begin{aligned}
\texttt{none}\;(0) &< \texttt{quota\_hold}\;(1) < \texttt{planned\_milestone}\;(2) \\
&< \texttt{inspectorate\_s2\_scoped}\;(3) < \texttt{algedonic\_fault}\;(4).
\end{aligned}$$

`_assert_no_pause_downgrade` forbids moving downward without an explicit human unpause, `init_ledger` and `complete` refuse to bypass active privileged pauses, and `_active_union_containment` blocks `peek`, `claim`, and `complete` whenever a Union-level `S3` `containment_lock.json` is active, corrupt, or symlinked. To step down from any privileged pause, `scripts/gate_core/pi_auth.py` (`VerificationPort`) requires an OpenSSH signature bound to the canonical envelope `(namespace, scope_id, action, payload_sha256)` over the SHA-256 hash of the paused ledger, verified under a sanitized `PATH=/usr/bin:/bin` environment that strips `PYTHON*` and `LD_*` hooks while rejecting `--allowed-signers` CLI overrides and symlinked signature files.

Alongside the lattice, `migrate.py` and `cli.py` walk every ancestor via `assert_no_symlink_ancestors` before touching configs, ledgers, claims, or `.legacy.bak.json` backups, and reject live migration whenever simultaneous unexpired claims threaten split-brain execution (`7e8a457`). `LedgerStore.locked()` pairs `fcntl.flock` with a `threading.Condition` re-entrancy counter keyed by resolved lock path, `complete()` enforces claim TTL and Red SHA parity, and `lineage.py` restricts `release_main` independence strictly to `KNOWN_PROVIDER_FAMILIES` (`google`, `anthropic`, `openai`, `local`).

This governance lesson mirrors the mathematical discipline of our physics tracks. Just as `bosonize-lean` freezes theorem declarations against silent drift, `finite-QMB` guards `[CommRing R]` proofs against characteristic-`2` zero-divisor edge cases, and `kitaev-mf` keeps exact finite-torus gauge sectors distinct from solver residuals, reliable automation makes invalid transitions unrepresentable by construction.
