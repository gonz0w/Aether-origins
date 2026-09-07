# Test and release record templates

Use the [test plan outline](test-plan.md) during development and the
[release review outline](release-review.md) for the complete release set.
The [JSON plan starter](plan.json) is pending and deliberately contains placeholders;
replace its toy cases, seven-day illustrative age and example layers with the real
inventory before review. It cannot establish product readiness.

The reference evaluator accepts UTF-8 JSON records up to 4 MiB each. Duplicate keys,
unknown fields and nonstandard JSON constants are rejected. SHA-256 values are 64
lowercase hexadecimal characters. Strings described as required cannot be blank.
Dates are calendar dates in YYYY-MM-DD; comparison uses UTC dates. The raw plan file
bytes, including whitespace, determine its digest. No canonical JSON algorithm is
assumed. Plan edits require a new digest and matching results/review.

## Plan: aether-test-plan-v1

Exact top-level fields: schema, purpose (synthetic or candidate), owner, target,
profile, review, max_age_days (nonnegative integer), gates.
Review has status (pending, accepted, changes-requested), reviewer and evidence_sha256.
The latter two can be null before acceptance; acceptance requires nonempty identity
and a digest. A checker cannot authenticate these values.

All ten RG gate IDs occur exactly once. Each gate has id and a nonempty cases array.
Case fields: id (globally unique), requirement, family, accepted_layers (nonempty,
unique array), expected (independent exact observation string), critical (boolean).
Family codes are unit-property, contract-integration, system-workflow, static-build,
memory, fuzz, security, fault-recovery, concurrency, stress-soak, compatibility,
performance, hardware, usability-accessibility and documentation-package.
Layers are model, host, target-vm, target-hardware and manual. They are categorical;
a physical run does not silently replace a case requiring a specific VM profile.

Every case in RG-01, RG-03, RG-05 and RG-06 is critical. RG-03 through RG-06 each
require at least one case whose accepted layers contain only target-vm and/or
target-hardware. Other critical cases are designated during real owner review.
The plan must cover all relevant cases, not merely satisfy this minimum structure.

## Report: aether-release-gate-report-v1

Exact fields: schema, purpose, candidate_sha256, plan_sha256, target, profile, results,
exceptions. Purpose, target and profile must match the plan. Candidate identity must
match the independently verified image digest supplied to the evaluator; do not take
that expected digest from the report being checked. The caller also supplies a trusted
current evaluation date; the explicit date option exists for repeatable historical
checks and must not be backdated to bypass expiry.

Each result has case_id and attempts. Case IDs are unique and must exist in the plan.
Each attempt has status, layer, candidate_sha256, evidence_sha256, observed, date and
cleanup. Status: pass, fail, skipped, not-run, timeout, infra-error or unknown.
Cleanup: pass, fail or unknown. observed and evidence_sha256 may be null to represent
missing evidence, but such a record cannot pass a required case. Missing evidence
cannot be waived. Keep attempts
in date order. The report must retain all attempts from the qualified run; fresh runs
after triage link their prior failures in the retained evidence.

A passing attempt requires the exact expected observation, an accepted execution layer,
matching candidate, retained evidence digest, successful cleanup and age within the
plan budget. Raw marker/exit interpretation belongs in the test harness and must be
reviewed; this summary must not simply copy the expected string into the observation.
Missing cases, zero attempts, future/stale dates and integrity/cleanup/oracle mismatches
block. Any earlier nonpass attempt blocks even if a later attempt passes.

## Exceptions

An exception has exactly case_id, reason, risk, reviewer, issue, compensating_control,
evidence_sha256 and expires. It is scoped by its containing candidate/plan report.
All text fields and the evidence digest are required. Expiry is inclusive through
that UTC date. Case IDs are unique and must reference actual plan cases.

Only explicitly recorded nonpass attempts on noncritical cases may use exceptions.
Missing cases/zero attempts, missing evidence, stale/future dates, wrong identities or
layers, cleanup failure/unknown and a claimed pass with the wrong oracle cannot be
waived. An exception for a clean passing case is rejected as unnecessary; a critical
case exception always blocks. An explicit skipped/not-run attempt still needs an
execution/skip receipt and established cleanup state to be considered for an exception.
Actual reviewer legitimacy, issue disposition and risk acceptance remain human gates.

## Evaluator result

The [reference evaluator](../conformance/evaluate.py) derives blocked,
evidence-complete or evidence-complete-with-exceptions. Its output lists blockers,
used exceptions and identity. publication_authorized is always false.
Exit 0 means an evidence-complete state, 1 means blocked, and 64 means malformed
input or invocation. These are this development tool's own contracts and do not
change any product command's exits. It reads records and executes no embedded commands.
One target/profile report does not establish complete release-set coverage.
