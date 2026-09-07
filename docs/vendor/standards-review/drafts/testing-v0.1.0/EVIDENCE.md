# Harness, evidence and failure policy

## TE-01 — Independent oracles and failure classes

Every test MUST state expected behavior independently of the observed result. A
semantic negative case proves the named rejection and its side effects; generic
nonzero exit, boot failure or timeout is insufficient. Preserve existing native
markers, error identities and exit contracts in raw evidence. Any normalized report
must document its mapping from those observations. Harness health includes discovery
counts, known passing and deliberately failing controls. Missing tools or zero tests
MUST NOT appear green.

Report pass, fail, skipped, not-run, timeout, infra-error and unknown distinctly.
Retain every attempt. An eventual pass MUST NOT erase an earlier failed or incomplete
attempt. Triage whether the cause was product or infrastructure, link the incident,
then make a fresh qualified run. Required flaky cases remain blocking until resolved
or a permitted exception is approved; retries are diagnostic rather than a pass policy.

## TE-02 — Isolation and cleanup

Tests MUST use owned temporary roots or disposable VM/disk images. Record environment,
seeds, tool versions, deadlines, resource limits and cleanup. Use explicit handshakes
or fake clocks instead of sleeps as correctness synchronization. An external watchdog
must detect a hung guest/harness. Failed teardown is a test failure even if assertions
passed. Track owned resources; no broad process-name killing, host shutdown, real
prefix installation or unscoped destructive test actions. Separate provisioning
network access from offline builds/tests. Hardware/destructive tests need an explicitly
owned test environment in their owning task.

## TE-03 — Artifact binding and retention

Evidence MUST bind exact candidate and component artifacts, source/patch revisions,
toolchain/configuration, platform/firmware, plan version, commands, timestamps,
expected/observed results and raw logs. Record digests and retention locations for
passes and failures. A changed candidate, component, relevant configuration or plan
invalidates affected evidence; stale evidence cannot approve the new image.
Reused component evidence needs an explicit impact/identity review and does not
replace assembled-target runs. Define retention through the release support period
and vulnerability investigation needs, with redaction that preserves useful diagnostics.
Hashes establish identity, not reviewer authenticity or truth of test results.

## TE-04 — Exceptions and non-waivable failures

An exception MUST name the exact case, candidate/plan scope, reason, risk, accountable
reviewer, issue, compensating control, evidence and expiry. Expired, blanket or silent
exceptions are invalid. Exception use must be visible in release notes/readiness.
An excluded feature is a plan/claim change, not a passing test. Never waive known
critical authority bypass, unexplained corruption/data loss, uncontained test effects,
failed cleanup, artifact/plan mismatch or unauthenticated release provenance for a
release that relies on those guarantees. Stop and fix or remove the affected feature
and its claim through reviewed scope change. Severity and applicability decisions
require actual owner review; a status field cannot supply that review.

## TE-05 — Freshness and known defects

Each plan MUST define evidence age and triggering changes, scheduled-run requirements,
release blockers and defect severity/triage owners before candidate testing. The release
owner checks open regressions, security findings, dependency advisories and expired
exceptions. Retain unresolved findings and their disposition. Numeric fuzz/soak budgets
are per workload, not universal guarantees. Coverage or absence of crashes cannot
substitute for threat review or recovery evidence.

## TE-06 — Reference record checker limits

The [record format](templates/README.md) is a deliberately small candidate gate summary.
It validates declared identity, plan/case coverage, layer, timestamps, exact expected
observations, attempts and scoped exceptions. It does not execute test commands,
verify signatures, fetch logs, inspect every underlying test, authenticate reviewers,
prove threat coverage or query a defect tracker. An evidence digest is only a pointer
until a release owner verifies the retained bytes and their provenance.
`evidence-complete` is an intermediate result; publication is always a separate decision.
