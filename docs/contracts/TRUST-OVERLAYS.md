# Trust, selection and overlays — OR-02 draft 1

Local proposal, 2026-09-06; no cryptographic verifier or durable client state exists.
Original specification: SPDX-License-Identifier: BSD-2-Clause. Read with the
[threat model](../SECURITY-DESIGN.md) and [source format](SOURCE-RECORDS.md).
This source policy does not amend the pinned binary profile or pkg-mgr interfaces.

## Independent eligibility predicates

Fresh source eligibility requires exact-byte integrity, authenticated scoped signer
permission, freshness, complete closure, supported host/target/SDK features and
current local selection authority. Every predicate must pass for the same release,
records and policy revision. A failure yields ineligible with a specific reason.
Inspection, verified hashes, authentic upstream signatures and local fixture success
do not authorize builds, installation, service activation or base membership.

Repository identity is the locally enrolled initial trusted-root digest plus an
operator-assigned local label. URLs are replaceable transport locations. Authorized
root rotation preserves the enrolled identity through the verifier's validated root
chain. A mirror cannot supply a replacement enrollment or reset history.

Enroll through an independently authenticated root channel and separately authorize
local policy. Store root history, accepted role versions, accepted release identity,
policy revision and trusted-time evidence per repository. pkg-mgr owns this durable
state and synchronization; origins supplies publication data. No reset-on-error or
rollback to an older backup is an ordinary update recovery procedure.

## Publication and durable admission

Use an established TUF implementation for signatures, role delegation, version and
expiry checks, root rotation and consistent metadata binding. Before dependency
selection, OR-05 must evaluate its maintained release, license, transitive closure,
offline/bootstrap cost, update/removal path and real negative fixtures. No custom
signature envelope or cryptography is specified here. TUF wire bytes and canonical
signature processing remain implementation-owned; the source record's serialization
must not replace them. No TUF library is selected or evaluated by this draft.

A future release map binds each package ID to one source record reference, exact
base selection evidence, source-profile version and required features. TUF targets
must bind the exact map and objects under scoped publisher policy. The release-map
wire format and target-role layout must be agreed before OR-04/05 consumption.
Publisher upload authority cannot change root policy. Root keys remain offline;
package/delegated signing and release approval have separate scopes. Actual keys,
thresholds, custodians, expiry windows and revocation procedures require operator
and affected-owner review before authenticated publication.

Objects publish first without overwrite; metadata becomes visible only when the
backend's tested publication procedure can supply a consistent release. Partial
publication, mixed snapshots, concurrent publishers and full storage must never
promote a release. Readers reject missing or mismatched closure; they do not repair
it by selecting a different release. Recheck the same objects at use time.

Client admission order: validate from the current accepted state; resolve and verify
the complete selected closure in private storage; revalidate state/policy generation;
durably advance accepted trust metadata; only then expose fresh eligibility. Use a
single owner/writer or reject concurrency. If verification advances metadata before
all payloads arrive, preserve the newer trust floor even when payload admission fails.
Never lower a persisted role version to retry. Exact commit/flush/restart semantics
require pkg-mgr implementation evidence; atomic rename alone is not power-loss proof.
An uncertain write blocks new eligibility until recovery establishes durable state.

## Time, offline use and recovery

Trusted time is a pkg-mgr policy input with source, uncertainty and persisted lower
bound. A wall clock alone is not automatically trusted. Require the entire trusted
time interval to be within metadata validity; unknown time, expired metadata or time
below the retained lower bound rejects fresh online and offline eligibility.
Checking historical bytes is a distinct, explicitly authorized research/rebuild
mode reporting no fresh eligibility, with no writes to accepted trust state.
Cached authenticated unexpired metadata can support offline use only with known
time and all other predicates satisfied. Network loss never relaxes these rules.

Normal recovery re-verifies retained state, objects and current policy; incomplete
objects remain quarantined. Backup restore requires authenticated state provenance
and proof that retained version/time floors were not rolled back. If that cannot be
established, block ordinary update and require an owner-defined recovery procedure
with an independently authenticated current checkpoint. Do not fabricate a checkpoint
from mirror contents. Root loss/compromise and expiry recovery need explicit scoped
operator authorization and preserved incident evidence before OR-05 acceptance.
Revocations are appended advisories/policy, not silent rewrites of retained releases.

The [first Origins recovery profile](ROLLBACK-RECOVERY.md) requires trusted
boot, independently protected TPM 2.0 and authenticated bounded time for
new trust decisions and signed repairs. Otherwise inspect only. Even a
cached selection must defer any required advance until independently
recorded. Signed checkpoints require two of three independent recovery
custodians separate from publication.

## Explicit overlays

A newly enabled repository permits namespaced additions only; same-name packages
from different namespaces still conflict if they provide a selected capability.
Provider names/roles require userland's selected map, not executable discovery.
Pin the base release, every overlay release and local policy before resolution.
No metadata priority number, URL ordering or transitive dependency may select a winner.

Replacing a base member requires an operator-approved entry binding base package ID,
expected base record digest, replacement package ID, replacement record digest and
both repository identities/releases. No wildcard replacement. Stale expected-base
digests reject. Compiler, libc, base tools and shared helpers have no implicit exception.
Every changed base dependency/helper/SDK input must be covered by an explicit reviewed
replacement decision and updated dependent records; a top-level allowlist cannot
silently authorize the transitive change. Reject multiple providers without an explicit
owner-selected choice, even if package IDs differ. Overlays cannot lower global
signer thresholds, sandbox requirements or freshness policy.

The selection/allowlist wire format and provider map remain owner-reviewed handoff
decisions. Until those exist, the implementation must reject overlay replacement;
OR-03 has no overlay feature. Acceptance requires OR-07's matching pkg-mgr witness.

## User patch overlays — maintainer direction, 2026-10-04

A patch overlay should describe a derived package against one exact Origins base
record, while the original source object and base recipe remain unchanged. Proposed
inputs are the base release/record digest, ordered patch hashes and provenance,
any explicit option/recipe changes, and the resulting complete dependency/SDK closure.
A patch set may use the base recipe where unchanged; avoid copying it merely to add
patches. The resolved derived record must nevertheless bind every effective input.
The [local authoring preview](../../packages/CHOICES.md) checks one
explicit patch series against a draft input digest. That digest covers
neither a published base release nor a full source record. No inheritance
DSL, resolver or shared wire format is adopted. Replacement stays blocked.

Keep the overlay maintainer/repository identity separate from Origins. Display the
base source and modifications; do not label the derived output unmodified upstream.
Selection must explicitly authorize replacing the exact base member as required
above, even if the user informally calls the overlay “just patches.” A new base
version/digest makes the old derivation ineligible until rebase and review; no blind
patch fuzz, automatic priority override or silent transitive toolchain replacement.
Multiple overlays touching a package need one explicit ordered composition decision
and resulting identity; no unspecified merge order. Preserve all upstream licenses.

Future witnesses: unchanged base bytes after derivation; successful explicit exact
replacement; rejection of stale base, wrong/missing/reordered patches, conflicting
providers, missing replacement allowance and incompatible cached output. Turning
an overlay off is a new planned selection/rebuild/update, not a promise of automatic
rollback or undoing external effects. Existing trust/authority limits still apply.
