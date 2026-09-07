# Development testing

## TD-01 — Plan tests with behavior

Before implementing behavior, state its requirement, supported profile, success
condition, relevant forbidden outcomes and test layer. Changes MUST identify affected
interfaces and test selection, or explain why no behavioral testing is relevant.
Use the [test-plan outline](templates/test-plan.md). A bug fix SHOULD include a
regression case that fails for the original defect and passes for the correction.
Document an alternative witness when deterministic reproduction is impractical.
Do not add tests that merely duplicate implementation expressions without an
independent expectation. Documentation-only edits require appropriate documentation
checks, not unrelated kernel builds.

## TD-02 — Check stages

| Stage | Required selection and purpose |
| --- | --- |
| Local development | Relevant fast unit/property cases, boundary/rejection cases and targeted regressions; run while iterating |
| Before merge | Relevant builds, compiler diagnostics/static analysis, component regression suites, producer/consumer integration and documentation checks |
| Interface/authority change | Affected-owner review, both sides at matching revisions, allowed/denied/malformed cases, compatibility and native target witnesses for changed native behavior |
| Scheduled extended | Bounded fuzzing, concurrency exploration, stress/soak and performance comparisons on a published project schedule |
| Release candidate | Exact assembled candidate and the full applicable supported-target plan; see the Aether-dist profile |

Owners MUST publish commands and expected scope for each stage, required platforms,
maximum duration, required tools and the responsible maintainer. Make the local
subset small enough for routine use; do not use an arbitrary universal time budget.
Before merge, changed code MUST have the relevant required checks completed. A missing
runner is blocked coverage; it is not a passing stage. A temporary exception follows
[EVIDENCE](EVIDENCE.md) and cannot waive critical invariant failures.

## TD-03 — Risk-driven expansion

Escalate test selection for privilege/authority, untrusted parsing, persistence,
concurrency, ABI, compiler/toolchain, boot, drivers or release packaging changes.
Dependency, configuration and build-flag changes can alter behavior without source
changes and require impact analysis. Use test-selection rules that include consumers;
path filters alone MUST NOT omit an affected shared interface. Recheck selection when
scope changes. The final merge result must retain relevant verification; rerun affected
checks after conflict resolution or another change that can invalidate evidence.

## TD-04 — Continuous extended testing

Each project MUST define its extended schedule, workloads, seeds/corpora, resource
limits, timeout/cleanup behavior, triage owner and maximum accepted evidence age for
release. An initial recommended cadence is daily bounded parser fuzzing and lifecycle
stress, with longer soak/hardware runs weekly or before candidates; this is advisory,
not an assertion that runners exist. Keep fixed regression corpora alongside new
exploration. Save minimized failures and test them before merge after a fix.
Do not hide a crash by discarding its seed or resetting the baseline.

## TD-05 — Metrics and improving the tests

Track escaped defects, flaky failures, untested requirements, test duration and
recovery/resource regressions. Coverage metrics MAY identify gaps; no global line
coverage percentage proves quality. Review branch/error-path coverage for critical
logic and use mutation/negative controls to establish that tests detect representative
faults. Control substitutions remain in isolated tests, never production bypass flags.
Performance thresholds and soak duration MUST be chosen against stated workloads and
reviewed baselines before candidate testing. No invented boot-time, uptime or memory
promise is introduced by this draft.
