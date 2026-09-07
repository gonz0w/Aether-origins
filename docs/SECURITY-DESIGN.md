# Security design

Proposed requirements and threat model, not implemented protection.

## Assets and attackers

Protect exact sources/recipes, signing authority, accepted client history, local
operator intent and retained release availability. Assume mirrors and upstream
servers can be compromised; recipes/build scripts can be malicious; a maintainer
or online publisher credential can be stolen; delivery can be interrupted.
Proxmox/storage administrators remain powerful trust dependencies. Separate VMs
on one hypervisor do not survive a malicious hypervisor as independent trust roots.

## Publication and recovery

Evaluate an established TUF implementation; do not hand-roll crypto or declare TUF
conformance from policy fixtures. Separate offline root authority, scoped package
roles, release approval and online publication. Decide thresholds and key custody
before deployment. Multiple keys on one machine are not independent review.
Cam is the identified maintainer/reviewer; additional independent review/key
custodians are not established. No approval signatures are fabricated.

Bootstrap the trusted root independently of artifact delivery. Preserve accepted
metadata versions under a specified durable client-state contract. Define trusted
time and expiry behavior. Unknown time, stale metadata, unauthorized signatures,
missing verifier and changed bytes fail strict admission. Explicit historical
inspection/rebuild is not fresh update eligibility and must not reset trust state.

Publish immutable objects first, then a consistent signed metadata snapshot using
the selected backend's tested publication rules. Test concurrent publishers,
partial uploads, full storage and reader races. Append advisories/revocations;
do not silently rewrite old release bytes. Define emergency rotation, compromised
release handling and recovery from backup. Retention follows licenses and policy.

## Intake and build

Validate archive paths, links, counts and expansion limits before extraction in
private quarantine. Preserve upstream signatures and expected signer identities.
Review tarball/VCS differences and generated code where practical. An authentic
malicious maintainer remains a risk. Hashes and scans cannot establish harmlessness.
Retain the entire dependency/toolchain closure. Build without network, credentials
or elevated privileges using demonstrably enforced isolation; unsupported required
isolation fails closed. Reproducibility is independently tested, not assumed.

## Overlays

Repository identity binds to a trusted root, not just a hostname. Enabling an
overlay permits namespaced additions only. Replacement requires an explicit package
allowlist, selected release and expected base identity. Conflicting providers fail
without a declared choice. Review transitive dependency and shared-helper changes.
An overlay cannot lower global signer/sandbox rules or implicitly replace compiler,
libc or base tools. Local unsigned development is explicitly distinct from releases.

## Required denial evidence

OR-03–07 cover tampered objects/recipes, path escape, missing dependency, valid but
unauthorized signatures, insufficient thresholds, rollback/freeze/mixed snapshots,
expiry/unknown time, changed inputs after preflight, overlay/transitive overrides,
interruption/retry, missing verifier, key rotation/revocation and restore. Capture
semantic outcomes; timeout or missing infrastructure is not a successful rejection.
Witnessed transparency is later defense against conflicting histories, not a
substitute for admission policy. No production security claim is made at setup.
