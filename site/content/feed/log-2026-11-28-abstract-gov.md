---
id: "log-2026-11-28-abstract-gov"
title: "Fail-Closed Workflows as a Severity Lattice"
subtitle: "Why simple pause booleans fail open under concurrent automation—and how ordered states and path guards prevent silent regressions"
date: "2026-11-28"
revised_at: "2026-12-08"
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
  - "security-invariants"
  - "state-machines"
keywords:
  - "fail-closed design"
  - "severity lattice"
  - "concurrency safety"
  - "path validation"
figures:
  - src: "../../assets/img/daily-log/2026-11-28-abstract-gov-fail-closed-lattice.svg"
    alt: "Diagram illustrating an ordered five-level pause severity lattice alongside filesystem path, locking, and reviewer-identity safeguards."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Ordered pause severity prevents routine operational holds from silently overriding serious scientific or security stops."
summary: "A single paused boolean fails open whenever a minor operational hold overwrites a serious fault or concurrent tasks race across shared state. Ordering pause states on a monotonic lattice makes unsafe downgrades unrepresentable."
---

"Fail-closed" is easy to state in a design note and surprisingly subtle to preserve in practice. When automated tasks coordinate through a single boolean pause switch, three real-world seams routinely let systems fail *open*:

- **Silent state downgrades:** If a routine quota pause uses the same flag as a broken physical invariant, clearing the routine pause can accidentally erase the serious stop.
- **Symlink and concurrency races:** Checking only a filename misses symlinked parent directories, and naive file locks are not thread-safe across nested calls.
- **Unverified review provenance:** Checking that a review occurred means little unless the review receipt binds tightly to the exact code revision under inspection.

Modeling workflow stops as a **monotonic severity lattice** closes those gaps cleanly:

$$\begin{aligned}
\texttt{none}\;(0) &< \texttt{quota\_hold}\;(1) < \texttt{planned\_milestone}\;(2) \\
&< \texttt{scoped\_audit}\;(3) < \texttt{invariant\_fault}\;(4).
\end{aligned}$$

Transitions can move upward automatically when trouble is detected, but moving downward out of a high-severity halt requires explicit signed human authorization bound to the exact state digest. Pairing monotonic states with ancestor path checks, thread-reentrant locking, and commit-pinned review receipts applies the same engineering principle seen in [bosonize-lean](bosonize-lean.html) and [kitaev-mf](kitaev-mf.html): make invalid states unrepresentable by construction.

*Previous:* [Why Shorter Status Logs Are Not Clearer](log-2026-11-26-abstract-gov.html) · *Next:* [Keeping the Measuring Stick Independent of the Code](log-2026-11-29-abstract-gov.html).
