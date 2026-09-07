# Aether-dist release-gate profile

Proposed owner: the distribution assembly/release task. This does not assert that
Aether-dist currently implements these gates. No sibling work is performed here.

## RG-01 — Candidate identity

Bind the exact assembled image and all components, source/patch revisions, build
configuration, dependency/SBOM inventory, licenses and provenance. Verify bytes before
consuming evidence or artifacts. Authenticity, reproducibility and compatibility
remain separate properties. Unknown or mismatched identity blocks the candidate.

## RG-02 — Build integrity

Reproduce the clean build procedure with pinned setup and offline build after setup.
Use an independent clean-checkout witness. If identical outputs are claimed, compare
independent artifact digests and explain every difference; a second successful compile
is insufficient. Check compiler/linker flags, generated files and dependency closure.

## RG-03 — Boot and recovery

Boot the assembled candidate to the exact declared useful-state witness; test missing
or corrupt required inputs, usable emergency diagnostics and shutdown/recovery.
Use an independent watchdog and distinguish semantic rejection from boot failure.
Preserve existing smoke markers. Evidence requires Aether VM execution or the exact
advertised physical target; host/model results cannot substitute.

## RG-04 — Core workflows

Exercise the release's promised shell, file, process, service and package workflows,
including their errors and interactions, on the candidate. Test cold starts and
repeated operation where state matters. Inherited component reports are supporting
evidence; this gate requires assembled-target execution.

## RG-05 — Installation, updates and data protection

For shipped operations, test clean installation, every supported source-version
upgrade path, interrupted updates, full storage, failed migration and recovery.
Verify local configuration and user-data preservation and coherent boot/package
state. Do not call recovery rollback unless that guarantee was actually tested.
A boot-only research image may exclude installation/update features through reviewed
scope, but must test its applicable image replacement/recovery and user-data boundary.
Physical power-loss durability claims require appropriate separate evidence.

## RG-06 — Security and trust

Review threat boundaries and applicable findings. Exercise allowed and denied authority,
isolation, malformed input and trust-policy negatives with real enforcement/verifiers.
Verify defaults, secret handling and dependency vulnerability disposition. A security
scanner's empty report is not sufficient. Require a real monitored reporting channel
and actual triage owner before public distribution. Native enforcement needs target
evidence. Known critical invariant violations cannot be waived for the claimed scope.

## RG-07 — Reliability and resources

Run the declared fault, concurrency, repeated lifecycle, stress and soak workloads.
Record duration, seeds, iteration counts, failures, leaks/resource drift, timeouts and
cleanup. Set workload budgets and evidence freshness before testing. Keep hardware,
VM and host results separate. A short smoke run cannot stand in for scheduled soak.

## RG-08 — Compatibility and supported targets

Publish the exact feature/POSIX/application and hardware matrix. Execute each promised
target/profile and supported version transition, including intentionally unsupported
operation behavior. Advertised physical devices require physical evidence; emulation
alone supports only the named emulated profile. An experimental label does not imply
POSIX certification or broad hardware support.

## RG-09 — Performance and experience

Use the [performance contract](../../distribution/v0.1.0/PERFORMANCE.md) for reviewed
workloads, repetition, distributions and thresholds. Check response under load and
resource exhaustion without sacrificing correctness/security. Verify terminal modes,
keyboard/paste/encoding, diagnostic usability and accessibility for the shipped UI.
Do not infer real target performance from synthetic models or host timings.

## RG-10 — Documentation and publication readiness

Verify matching offline manuals/docs, packaged lookup, executable examples, known issues,
recovery instructions, licensing/attribution, release notes and support scope. Follow
[Documentation release gates](../documentation-v0.1.0/WORKFLOW.md) when adopted.
Collect actual component-owner reviews and the independent build/reader witnesses.
Publication needs an explicit authorized decision after the candidate checks; a
passing readiness report does not upload, sign, tag or publish anything.

## Gate operation

Maintain an approved test plan for each target/profile, with all ten gates represented.
Expand each gate into its applicable cases; the tiny synthetic plan is not a product
suite. Record exceptions per case, not by dropping an entire gate. Required core gates
RG-03, RG-04, RG-05 and RG-06 must include target execution; all RG-01, RG-03, RG-05
and RG-06 cases in the reference summary are critical and non-waivable. Other critical
invariants must also be marked critical by the reviewed plan.

The distribution owner MUST evaluate every promised target/profile, not a selected
passing report. Each report is bound to an exact image and plan. A release-set index
binds those reports, component evidence, defects, reviewed exceptions and approvals.
The small reference evaluator checks one target/profile at a time; it does not prove
the release-set index complete. A human release review must confirm that completeness.

A clean report is `evidence-complete`; a valid noncritical exception yields
`evidence-complete-with-exceptions`. Missing/failed required evidence yields `blocked`.
Malformed records are rejected. Neither complete state means approved for publication.
If relevant bytes change, produce a new candidate identity and refresh affected tests
and the release-set index. Never silently substitute a rebuilt image after testing.
