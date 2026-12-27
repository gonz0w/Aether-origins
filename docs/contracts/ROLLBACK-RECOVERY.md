# Rollback protection and offline recovery

Mechanism proposed in [#52](https://github.com/gonz0w/Aether-origins/issues/52)
under [#13](https://github.com/gonz0w/Aether-origins/issues/13).
Cam selected the first Origins policy in [#55](https://github.com/gonz0w/Aether-origins/issues/55).
SPDX-License-Identifier: BSD-2-Clause. No keys, device access, dependency
or consumer implementation approved.

**Recovery restores a verifiable history. It never installs a package.**
A valid old backup can still erase knowledge of a withdrawal. In the
[host experiment](TUF-EVALUATION.md), restoring the cache let refresh
accept timestamp and snapshot version 1 after version 2. Preserve the
minimum accepted versions and their exact identities outside that backup.

## First Origins profile

Require independently protected TPM 2.0, trusted boot and authenticated
time with bounded uncertainty for every new trust decision and signed
repair. Apply the interval checks in step 4 below to the relevant evidence.
Check again before acting after any delay, including a media exchange.
Do not restart a verifier's fixed update time to rescue expired metadata.
Without these prerequisites inspect only. Leave installed software running.
An exact read-only comparison creates no new trust or permission.

Every advance requires independent recording, even when disconnected.
The two-of-three recovery quorum below applies to signed checkpoints.
Ordinary recording gives no checkpoint authority. These are acceptance
requirements for Origins. The following mechanisms still need agreement
with pkg-mgr and Aether.

## Boundaries and assumptions

- Origins supplies immutable source references, release metadata and
  [withdrawal history](WITHDRAWAL.md). Mirrors and recovery media are
  untrusted transports. A publisher cannot reset a device.
- pkg-mgr owns the trusted writer, local selection, resource accounting,
  verification and recovery. Aether would have to provide isolated TPM
  access, trusted startup, writer fencing and durable storage. A compromised
  writer, replaceable boot policy or untrusted path to a simulated TPM
  defeats these assumptions. No such native service is assumed.
- The operator independently enrolls a device, a repository and a recovery
  authority. Protect the enrollment record outside the restorable disk.
  Bind the initial root digest and local label, device identity, enrollment
  epoch, TPM identity and index public policy, recovery root and policy
  revision. Retain evidence of previous epochs and retired devices.
  Missing enrollment never invokes first-use initialization.
- Treat each overlay as a separate repository. No checkpoint changes a
  [provider or replacement decision](TRUST-OVERLAYS.md). A restore of the
  OS or installed packages cannot rewind trust history. Keep the last
  running system intact and report any discrepancy separately.

## What the TPM protects

Propose one TPM 2.0 non-orderly NV extend index for the device writer.
Use the standard TPM extend operation to bind the digest of each exact
successor record to the previous index value. A counter by itself cannot
distinguish two records prepared for the same generation. A disk checksum
alone rolls back with the disk. An extend index keeps a small commitment,
so recovery also needs the matching record bytes.

Use a vetted TPM stack. Require authenticated device and session identity,
fresh reads, exclusive policy-authorized extension and separate control of
clear, deletion, redefinition and platform provisioning. Verify the expected
index type, algorithm, attributes, public identity and initialized state.
A reused handle or public template cannot establish continuity after reset.
Reject a hybrid index whose contents depend on orderly shutdown. A vTPM
restored with the VM provides no independent protection against that restore.
Without a qualified anchor, allow only authorized inspection.

Keep an immutable generation record in private storage. Bind its predecessor
and prior TPM value, generation, enrollment, operation and policy to the
following state. Use one complete map across enrolled repositories so that
advancing one cannot silently drop another.

| State | Required contents |
| --- | --- |
| Trust floors | For each repository, validated root chain, role names, versions and exact metadata digests, including delegated or retired roles where applicable. Retain equal-version identities and reject substitutions. |
| Selection | Distinguish partial verification from complete snapshot, release map and closure. Include withdrawal sequence and digest, overlay decisions and all holds. Preserve newer floors even when selection fails. |
| Recovery | Recovery trust history, highest accepted checkpoint sequence and digest, incident disposition, trusted time evidence and greatest accepted lower bound. |
| Accounting | Outstanding reservations, spent allowances, operation identity, retained attempts and references to required evidence. Restart cannot buy a fresh allowance. |

Bind exact bytes and lengths of referenced records. Keep the resulting TPM
value outside the input it commits. Verify the expected result from the
prior value and record using the standard operation. A copied result field
is never evidence. Reject ambiguous encodings, duplicates, missing entries,
unsupported versions, overflow and unbounded input. Wire format, algorithms
and limits require joint review before implementation.

## Commit and restart

Follow the [pkg-mgr contract](https://github.com/gonz0w/Aether/blob/c170f5666077d6b64a483f5091e652bbb605b8b7/pkg-mgr/docs/ORIGINS-CONSUMER.md#commit-and-resume).

1. Fence other writers and outstanding device operations. Read the enrolled
   TPM and reconcile pending work before granting any new request. Require
   the previous committed record and its references to match. Reserve space
   on every filesystem for both generations, temporary data and evidence.
2. Prepare and durably flush the exact next record, its dependencies and
   intent naming both old and proposed commitments. Recheck the predecessor
   and writer authority. Obtain the independent reservation below and
   recheck all prerequisites before extending. Extend once, then confirm
   with a fresh TPM read.
   Treat a timeout as unknown. Never blindly repeat an extend.
3. Publish and durably confirm the matching disk reference and containing
   storage. Reconcile the TPM again and confirm independent
   completion before clearing intent. Keep both records through reconciliation.
   A rename or an acknowledged write alone cannot establish durability.
4. Use this boundary **before** relying on each required advance. Commit a
   maximum reservation before transfer. To limit NV wear, a bounded batch
   may be charged in full up front with no refund after interruption. Do
   not batch away a required role or time floor. A failed payload, expiry
   or late refusal cannot undo a committed advance. Updater cache writes
   must remain staged. If the verifier cannot expose the necessary commit
   boundaries, stop integration.

| Independent observation after fencing | Permitted action |
| --- | --- |
| Exact prior TPM and disk record, no pending work | Resume verification from that record. |
| Prior TPM, matching prior disk and intact prepared intent | After proving no command remains outstanding, revalidate the exact transition, independent reservation and permissions before completing it. Never consume staged results as accepted. |
| Proposed TPM, matching prepared record and predecessor | Verify the entire transition and references. Finish only the disk publication or its confirmation. Do not extend twice. |
| Disk ahead, missing record, ambiguous completion, any other mismatch | Preserve both candidates and stop. Require independently authenticated recovery. |

For a full disk after extension, retain the advanced floor even if publication
cannot finish. Rate limiting, unavailable NV, exhausted capacity, unsafe
time or inability to prove ordering blocks progress. Measure write frequency,
wear, queue limits, flush behavior and bounded retry costs on the chosen
platform before setting operating budgets.

## Independently signed recovery checkpoint

Use a separately bootstrapped TUF repository and an established verifier
for recovery. Its top-level targets role binds the exact length and digest
of a device-specific checkpoint as a consistent snapshot target. Verify
the complete recovery metadata chain and target. A normal release signature
cannot sign for recovery. Keep recovery keys separate from package, mirror
and online timestamp keys. Protect sensitive device records on private
media. No device registry in the public catalog.

Require two of three independent offline custodians separate from
publication for the recovery targets role. Require
separate offline root custody and normal TUF root rotation under both
old and new thresholds. Count distinct authorized signers. A single operator
with multiple keys does not meet the independence goal. No independent quorum has been established. Suspend recovery on suspected compromise, lost threshold
or an unverifiable rotation. Preserve the incident for a separately
authorized trust review.

The signed target describes the last proven generation, never a successor
containing its own digest. A later recovery commit records consumption.
The signed target binds the purpose, incident and single-use challenge,
device and enrollment epoch, repository set, policy, previous checkpoint,
sequence, exact generation and state digest, TPM binding, all floors above,
evidence and backup references, issue time, expiry and permitted action.
For a replacement, also bind the new device and epoch and explicitly retire
the old binding. Check every field against independently retained evidence.
Reject missing links, mixed bundles, lower floors, conflicting equal versions,
wrong scope, unrecognized policy and consumed challenges. Equal sequence
and identical bytes can confirm a completed action, never authorize another.

A signature establishes authority over a statement. It cannot prove the
statement is the latest. The custodians must verify the enrolled lineage,
authenticated state evidence and withdrawal history against an independent,
rollback-protected issuance record. Serialize issuance and consumption per
device, retain pending decisions and forbid conflicting successors. Never
countersign a disk export solely because it came from the affected machine.
Persist recovery metadata floors independently of the disk too. These
requirements apply to the recovery authority itself and cannot be satisfied
by recursively trusting its own restored cache.

## Recording an advance without a network

1. Carry the authenticated intent and exact successor with recoverable
   references to the independently protected recorder. Bind the device,
   epoch, prior confirmed state, operation and proposed commitment. The
   recorder checks the predecessor and durably reserves that one successor
   before returning authenticated evidence of the reservation. A USB copy
   or periodic disk backup alone does not count.
2. Return the evidence to the fenced writer. Missing confirmation means
   wait before extending. Reject a different successor even at the same
   generation. Never release a reservation on timeout. Recheck current
   policy, time and live state. If anything changed, preserve the pending
   record for reconciliation. Do not advance another floor in parallel.
3. After extension and durable publication, carry authenticated readback to
   the recorder. It must confirm exactly that pending transition and return
   authenticated confirmation. Until both sides agree, preserve intent,
   block fresh use and forbid another advance. On lost acknowledgment,
   query the same operation and reconcile identical evidence only. Never
   repeat a confirmed extension or issue a replacement checkpoint to retry.
4. If hardware is lost with an unresolved reservation, neither the last
   confirmed backup nor the proposal proves which state took effect.
   Stop until independent evidence resolves the outcome. Even a quorum
   cannot guess. Without a recorder defer the advance. Inspection remains
   possible and existing holds remain in force.

Apply this sequence to reservations, role and time floors, and checkpoint
consumption as well as successful selections. The recorder must preserve
its own protected history independently of the device. Media transport
does not establish its identity, freshness or independence.

## Offline operator procedure

1. Stop package changes. Preserve the original disk, intent, diagnostics
   and authenticated TPM observations. Boot a separately trusted rescue
   environment. Inspect read-only copies within bounded private storage.
   Record the incident without exposing keys or device identities publicly.
2. **Intact TPM and exact backup.** Reconstruct the committed record and
   verify its TPM binding, predecessor, references and enrollment. Restore
   only matching missing bytes into staging. An intact confirmed generation
   needs no reset or new recovery signature. If the record cannot be matched,
   require a current signed checkpoint and evidence linking it to the live
   commitment. A checkpoint cannot overwrite a conflicting TPM.
3. **Lost, cleared or replaced TPM.** Fence the old writer and obtain explicit
   operator approval. Carry a fresh challenge and authenticated replacement
   identity to the independent custodians. Return the signed bundle on
   removable media. A disconnected signing station must itself have proven
   current issuance, trust and withdrawal records. Without independent
   evidence covering every last advance, including reconciliation of
   outstanding reservations, stop. An older signed checkpoint is insufficient.
   Preserve unresolved incidents even if recovery cannot proceed.
4. For any signed repair, verify the bundle in isolation against independently enrolled roots,
   current recovery history and the live incident. Require trusted time
   provenance, age and uncertainty. The lower bound must meet every retained
   time floor and issue time. The upper bound must be strictly before every
   required expiry. A TPM clock, a timestamp on the media or a manually
   advanced wall clock alone cannot supply trusted UTC. With missing time
   or expired evidence, preserve the incident and inspect only.
5. Reserve any signed transition with the custodians before writing. Use
   the commit procedure above for a repair on the original device. For a
   replacement, bind the full prior history to the new epoch and anchor
   under a separate enrollment ceremony. Verify readback and reconcile the consumption
   record by return media. A lost acknowledgment keeps the incident pending
   until both sides confirm the same result. No automatic reenrollment or
   second issuance. Never clear evidence to make recovery succeed.
6. Reopen and independently verify the committed history. Report recovered,
   pending or blocked with reason and evidence references. Recovery grants
   no fresh eligibility. Recheck trusted time, complete source metadata,
   current withdrawals, local policy, closure and object bytes before any
   later use. Respect [withdrawal holds](WITHDRAWAL.md) through reconnection.
   If freshness cannot be established offline, wait. Never auto-install,
   remove, activate or reboot.

## Evidence required before implementation acceptance

Run `python3 -B tests/test_recovery_policy.py -v` for the
[synthetic examples](../../tests/test_recovery_policy.py). They assume a
fenced writer with an intact intent from generation 7 to 8, or a replacement
checkpoint naming generation 8. An interval from 10 through 19 meets the
floor of 10 and expiry of 20. A conflicting generation 8 or pending incident
blocks repair. The examples identify the next step only. They assume
verified inputs and exercise no cryptography, storage or device.

Exercise synthetic cases first, then separately approved disposable device
trials. Preserve exact inputs, decisions, observed commitments, resource
charges, pending state and restart readback. Every refusal must leave
installed state untouched and prevent fresh use.

- Confirm an exact restore, an authorized forward rotation, one interrupted
  publication completed once and an authorized replacement with external
  evidence through the final generation.
- Interrupt each prepare, flush, extend, publish and acknowledgment boundary.
  Test process death and power loss separately. Require the restart outcomes
  above, including competing writers, late I/O, full disk and NV throttling.
- Reject a same-generation swap, missing repository, stale VM snapshot,
  cleared index, wrong device, old or reused checkpoint, incomplete quorum,
  revoked authority, expired role and missing final offline advance.
- Test time at the retained lower bound, at expiry, regressed and unknown.
  A withdrawn object, missing closure or changed policy still blocks use
  after otherwise successful recovery.

Owners must agree the platform and boot assumptions, independent records,
time source, custody, recovery media, encodings and limits. This proposal
does not select an implementation or amend the shared standards.

References include the [TCG TPM 2.0 architecture, sections 36 and 37](https://trustedcomputinggroup.org/wp-content/uploads/TPM-2.0-1.83-Part-1-Architecture.pdf)
and the [TUF specification](https://theupdateframework.github.io/specification/latest/).
