---
id: "log-2026-11-29-abstract-gov"
title: "Why an Observatory Needs a Constitution: Separation of Powers and Signed Ratification in v4.1.0"
subtitle: "Hartian primary versus secondary rules, zero-sudo four-layer cryptographic defenses, and six-layer persistent agency across project-governance and abstract-governance"
date: "2026-11-29"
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
    alt: "Two-panel parchment diagram illustrating Governance v4.1.0 across abstract-governance and project-governance: top panel depicts the tri-cameral scientific observatory separating Executive primary execution, Judiciary auditing against the active constitution_version, and Legislature sovereign ratification across four defense layers (gate_core allowlist deny, local repo_governance_gate.py, pull_request_target CI red alarm, and Inspectorate S3 audit) binding 30 manifest blobs and UBD-016 with dual OpenSSH signatures; bottom panel depicts the six-layer agency orthogonality chain and five-way non-coercive critical peer triage calculus."
    kind: "labeled-svg"
    caption: "Top: tri-cameral separation of Primary work from Secondary rule amendments (`abstract-governance@fb3e299`) enforced across four zero-`sudo` defense layers in `project-governance` `v4.1.0` (`840d25f`, PR `#33`) over `30` hashed constitutional blobs (`constitution_manifest.json`) and signed `UBD-016` (`a5b24a6`). Bottom: six-layer agency orthogonality (`Identity != Independence`, `Identity != Authorization`) and non-coercive five-way peer triage."
summary: "Merging Governance v4.1.0 across project-governance (PR #33, 840d25f) and abstract-governance (PR #5, 1bc2ddb) separated routine scientific execution from constitutional amendment under four zero-sudo cryptographic defense layers, dual sovereign OpenSSH signatures, and six-layer persistent agency."
---
Once `project-governance` `v4.0.0` replaced boolean pause flags with a monotonic severity lattice, a deeper institutional vulnerability remained visible: what prevents an autonomous worker—or a rushed refactor—from editing the very rules, thresholds, or gate scripts that evaluate its own work? On private GitHub Free repositories, where server-side branch protection returns `HTTP 403`, remote merge locks do not exist. Hosted continuous integration can raise an alarm, but it cannot enforce a wall on its own.

Driving Governance `v4.1.0` to release across `abstract-governance` (PR `#5`, `1bc2ddb`, and PR `#6`, `29cf93d`) and `project-governance` (PR `#33`, `840d25f`, spanning `1e64fdc` through `24ee8ec` over the `4.1.0-rc1` constitutional manifest) exposed how easily constitutional boundaries fail open along review and git seams. Across seven rounds of strictly read-only cross-vendor audit (`8627062`, `9268bcd`), six remediation commits (`5293ab3`, `d8e295e`, `2b0f936`, `bc500a0`, `864c215`, `f5a5d6f`) closed concrete bypasses: a standard `pull_request` workflow executes untrusted branch code rather than the immutable `main` gate via `pull_request_target` (`2b0f936`); allowing Git rename detection can disguise edits to protected constitutional paths unless `--no-renames` is enforced (`2b0f936`); protecting gate code without also protecting `governance/ratification/` would let a branch alter its own ratification docket (`bc500a0`); and omitting `ubd-resolve` checks or required `ratification_ubd` and `constitution_version` fields leaves local and remote gates asymmetric (`864c215`, `f5a5d6f`).

Two companion mental images in `abstract-governance@fb3e299` organize the architectural remedy. The first is a **tri-cameral scientific observatory** built on a Hartian split between **Primary Rules** (bounded execution inside a locked `writable_allowlist`) and **Secondary Rules of Change** (how rules themselves are amended). Routine Executive shifts cannot mutate protected constitutional files (`scripts/gate_core/constitution_paths.py`); the Judiciary audits strictly against the active `constitution_version`—keeping institutional authority strictly separate from scientific judgment anchored in deterministic non-LLM oracles—while the Legislature advances amendments only through structured motions and sovereign ratification. A two-round inner-review cap limits cosmetic churn without ever waiving `S2` or `S3` defects.

The second mental image is **sealed airlock desks**, factoring persistent agency into six orthogonal layers:

$$\begin{aligned}
\text{Institution} &\longrightarrow \text{Office} \longrightarrow \text{Abstract Agent Seat} \\
&\longrightarrow \text{Execution Platform} \longrightarrow \text{Reasoning Substrate} \longrightarrow \text{Ephemeral Session}.
\end{aligned}$$

Two invariants follow immediately: `Identity != Independence` (separate seat labels sharing a session or correlated substrate are not independent referees) and `Identity != Authorization` (persistent seats carry zero ambient write authority). Inter-peer messages carry typed epistemic intent with zero command authority and must terminate in one of five explicit logged dispositions (`accept_and_order`, `defer`, `counter_propose`, `decline_with_reason`, or `request_evidence`).

In `project-governance` `v4.1.0` (`840d25f`), this design runs with zero new host-root ceremonies by reusing existing signing namespaces (`pi-auth-code` and `ubd-resolve`): `constitution_manifest.json` pins `30` protected blobs (`cfbd24f0...`), `governance/ratification/UBD-016.json` binds that manifest digest externally to prevent circular hashing, and `a5b24a6` attaches both sovereign OpenSSH signatures across four defense layers—Layer `1` `gate_core` allowlist denial, Layer `2` local `repo_governance_gate.py`, Layer `3` `pull_request_target` CI verification, and Layer `4` Inspectorate `S3` tamper auditing—backed by `162/162` passing unit tests and zero remaining code defects.

The same structural separation governs our physics tracks: just as formal Lean libraries lock theorem declarations separately from exploratory proof modules and numerical benchmarks freeze acceptance thresholds independently of solver refactors, separating Primary work from Secondary constitutional rules keeps the measuring stick independent of the apparatus.
