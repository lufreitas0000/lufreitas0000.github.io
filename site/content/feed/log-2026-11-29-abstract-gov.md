---
id: "log-2026-11-29-abstract-gov"
title: "Why an Observatory Needs a Constitution: Separation of Powers and Signed Ratification in v4.1.0"
subtitle: "Hartian primary versus secondary rules, zero-sudo four-layer cryptographic defenses, and six-layer persistent agency"
date: "2026-11-29"
revised_at: "2026-12-06"
event_date: "2026-11-29"
publish_after: "2026-11-29"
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
  - "governance-v4-1"
  - "separation-of-powers"
  - "cryptographic-ratification"
keywords:
  - "constitutional separation of powers"
  - "Hartian primary and secondary rules"
  - "zero-sudo ratification"
  - "six-layer agency orthogonality"
  - "critical peer triage"
  - "project-governance v4.1.0"
figures:
  - src: "../../assets/img/daily-log/2026-11-29-abstract-gov-constitutional-v4-1.svg"
    alt: "Two-panel parchment diagram illustrating Governance v4.1.0 across abstract-governance and project-governance: top panel depicts the tri-cameral scientific observatory separating Executive primary execution, Judiciary auditing against the active constitution_version, and Legislature sovereign ratification across four defense layers binding 30 manifest blobs with dual OpenSSH signatures; bottom panel depicts the six-layer agency orthogonality chain and five-way non-coercive critical peer triage calculus."
    kind: "labeled-svg"
    caption: "Top: tri-cameral separation of routine scientific work from constitutional rule amendments, enforced across four zero-sudo defense layers over 30 hashed constitutional files and dual sovereign OpenSSH signatures. Bottom: six-layer agency orthogonality (Identity != Independence, Identity != Authorization) and non-coercive five-way peer triage."
summary: "If an automated worker can rewrite the test thresholds or safety scripts judging its own code, no local gate is trustworthy. Separating routine scientific work from cryptographically ratified rule amendments keeps the measuring stick independent of the apparatus—even without enterprise server locks."
---

Once [Governance v4.0.0](log-2026-11-28-abstract-gov.html) replaced flat pause flags with a monotonic severity lattice, a deeper institutional vulnerability remained: *what prevents an autonomous worker—or a rushed refactor—from editing the very rules, thresholds, or verification scripts that judge its own output?* On private GitHub Free repositories, server-side branch protection is unavailable (`HTTP 403`), so remote merge locks cannot enforce that boundary on their own.

Designing and auditing Governance `v4.1.0` across my operational rule engine (`project-governance`) and its companion public methodology repository (`abstract-governance`) exposed concrete bypasses along review and Git seams. Seven rounds of strictly read-only cross-vendor audit caught four real flaws before release: running a standard `pull_request` CI workflow executes untrusted branch code rather than the immutable `main` gate (fixed by using `pull_request_target`); allowing Git rename detection can disguise edits to protected constitutional files unless `--no-renames` is enforced; protecting gate code without also protecting the ratification records directory would let a branch forge its own approval docket; and omitting required constitution-version fields leaves local and remote checks asymmetric.

Two mental images organize the architectural remedy. The first is a **tri-cameral scientific observatory**, borrowing legal philosopher H. L. A. Hart's split between **Primary Rules** (day-to-day scientific execution inside an explicit writable file allowlist) and **Secondary Rules of Change** (the stricter procedure required to amend the rules themselves). Routine execution workers have zero write authority over constitutional rule and gate files; independent reviewers audit strictly against the active ratified constitution—keeping institutional authority distinct from scientific judgment anchored in deterministic non-LLM oracles; and rule amendments advance only through explicit motions and human cryptographic ratification. A two-round inner-review cap limits cosmetic churn without ever waiving serious defects.

The second mental image is **sealed airlock desks**, factoring persistent AI agency into six orthogonal layers:

$$\begin{aligned}
\text{Institution} &\longrightarrow \text{Office} \longrightarrow \text{Abstract Agent Seat} \\
&\longrightarrow \text{Execution Platform} \longrightarrow \text{Reasoning Substrate} \longrightarrow \text{Ephemeral Session}.
\end{aligned}$$

Two invariants follow immediately: **`Identity != Independence`** (two differently named agent seats sharing a session or correlated model substrate are not independent referees) and **`Identity != Authorization`** (holding a persistent role label grants zero ambient write permission). Messages between peers carry typed scientific intent with zero command authority and resolve into one of five explicit logged dispositions (`accept_and_order`, `defer`, `counter_propose`, `decline_with_reason`, or `request_evidence`).

In `project-governance` `v4.1.0`, this entire architecture runs without root (`sudo`) privileges by reusing existing OpenSSH signing namespaces: a manifest hashes all `30` protected constitutional files, an external ratification record binds that digest to avoid circular hashing, and dual human OpenSSH signatures guard four stacked defense layers—allowlist denial inside `gate_core`, a local pre-commit/repo gate, an immutable `pull_request_target` CI check, and independent tamper auditing—verified by `162/162` passing unit tests.

The same structural separation governs my physics repositories: just as [bosonize-lean](bosonize-lean.html) locks verified Lean 4 theorem statements separately from exploratory proof drafts and [kitaev-mf](kitaev-mf.html) freezes numerical acceptance thresholds independently of solver refactors, separating routine work from rule amendments keeps the measuring stick independent of the apparatus.

<details class="kmf-figure-provenance">
<summary>Repository provenance and series navigation</summary>
<p><strong>Origin:</strong> Merged across <code>project-governance</code> PR <code>#33</code> / <code>v4.1.0</code> (<code>840d25f</code>, manifest <code>cfbd24f0...</code>, signed <code>UBD-016</code> in <code>a5b24a6</code>, six audit-remediation commits <code>5293ab3</code>–<code>f5a5d6f</code>) and <code>abstract-governance</code> PR <code>#5</code> (<code>1bc2ddb</code>), PR <code>#6</code> (<code>29cf93d</code>), and <code>fb3e299</code>.</p>
<p><strong>Series navigation:</strong> Previous: <a href="log-2026-11-28-abstract-gov.html">Why Fail-Closed Is a Lattice, Not a Boolean</a> · Back to start: <a href="log-2026-11-05-abstract-gov.html">Why Research Repositories Need Epistemology</a>.</p>
</details>
