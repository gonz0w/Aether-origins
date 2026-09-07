# Release review outline

Status: pending. Release owner/approver: to be supplied. Publication: not authorized.

## Candidate and complete release set

Bind candidate image(s), source/component/dependency inventory, manifest/signature
verification and every advertised target/profile plan digest. List required reports
and verify that none are omitted. A single passing target does not complete this set.

## Gates and evidence

Record RG-01 through RG-10, component and assembled-image evidence, actual independent
build/reader reviews and integrity of retained logs. Confirm toolchain and evidence
freshness. Check that synthetic examples have not been accepted as product evidence.

## Defects and exceptions

List regressions, security findings, known limitations and each proposed exception:
exact case, reason, risk, compensating control, owner, issue, evidence, expiry and
candidate/plan identity. Verify that critical invariant or integrity failures were
not waived. Narrowing scope must update product claims and the reviewed plan.

## Documentation and distribution

Verify offline content, recovery, licensing/attribution, security contact, supported
scope and matching release notes. Define artifact retention and support responsibility.

## Decision

Record the actual authorized decision and scope only after review. Evidence completeness
alone does not authorize tagging, signing, uploading or publication.
