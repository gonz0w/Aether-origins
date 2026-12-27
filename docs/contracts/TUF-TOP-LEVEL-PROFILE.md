# Conservative top-level TUF profile — host proposal

2026-09-06. Test-only prototype; no production eligibility or pkg-mgr acceptance.
Original work: SPDX-License-Identifier: BSD-2-Clause. The implementation is in
`tests/tuf_bounded_profile.py`, exercised by the optional signature suite.

## Selected offline reference

[Issue #56](https://github.com/gonz0w/Aether-origins/issues/56) selects
`download_reference` with pinned Python-TUF 7.0.0 for one host operation.
The older `download_top_level` entry remains a characterization tool.
Use the [optional test command](../DEVELOPMENT.md) with the pinned wheels.
No production runtime, native verifier, custodian or release key is selected.

Start with an independently supplied consistent test root, empty private
metadata and target directories and the exact offline fixture source.
Use top-level roles only, versioned snapshot and targets names and a
SHA-256-prefixed fixture target. If the current root disables consistency,
the resulting plain metadata request is refused before dispatch. The
reference does not support arbitrary target names or delegated publishers.

| Resource per operation | Inclusive ceiling |
| --- | --- |
| Local bootstrap, outside transfer accounting | 1 MiB |
| Root probes including a missing next root | 4 requests at 1 MiB each |
| Timestamp | 16 KiB |
| Snapshot and top-level targets | 1 MiB each |
| All metadata including probes | 7 requests and 6 MiB reserved |
| Selected payload | 1 request and 1 GiB |
| Automatic retries | None |

The fetcher charges the maximum requested length before calling the
in-memory source. A signed length above the role ceiling fails before
transfer even when the library would use it instead of its fallback.
Missing root probes, short replies and errors do not refund reservations.
The same URL cannot be requested twice. Four successful rotations exhaust
the existing conservative root rule. Three rotations plus a final missing
probe can succeed. After four full root reservations and timestamp, the
remaining snapshot and targets allowance is 2,080,768 bytes. With a 1 MiB
snapshot the largest remaining targets request is 1,032,192 bytes. The
[624,633-byte example](../STORAGE.md#signed-inventory-sizing) fits this
calculation. It does not establish the size of a future signed release.

For this synthetic operation allow 4 GiB of free disposable space on one
private volume as specified in the test plan. Budget at least two payload
copies for temporary download and verified output or output and store
attempt. Allow the bootstrap, retained metadata and temporary copies,
filesystem overhead, evidence and any previous failures separately.
Never pool free space across filesystems. This is a host provisioning
assumption. There is no disk quota enforcement or memory bound here.
Keep metadata and output on refusal for diagnosis until fixture cleanup.
Never accept a failed output or use a fresh directory to retry a real
transaction. Restart with durable charges and trust floors, independent
recording and [recovery](ROLLBACK-RECOVERY.md) remains a consumer gate.

The limits cover requests passed to the fixture and accepted content.
An in-memory source can return an excessive chunk before the library
rejects it. No wire, framing, decompression, elapsed-time, parser allocation
or malicious transport bound follows. No package installation follows.

## Earlier characterization boundary

Use public Python-TUF Updater/Metadata APIs against the existing stable, private,
owner-controlled test cache. No modification of dependencies or private library
state. The independently supplied bootstrap and fixed fetcher are test inputs;
this helper is not a general untrusted transport or installation entry point.
It returns a verified target path, not a release/installation authorization.

Configure a positive root budget from 1 through 32, max_delegations=0, and 1 MiB
root/targets configuration values. The local 1 MiB read limit can reject
[after targets metadata is cached](../STORAGE.md#signed-inventory-sizing).
Do not rely on it to bound aggregate transfers or disk use.
Invalid budget rejects before cache/fetch
effects. After successful upstream refresh, read the verified persisted root and
top-level targets with bounded reads through the public Metadata API. The owned
cache must remain stable between refresh, observations and download. No hostile
cache writer, filesystem race or production durability guarantee is supplied.

Reject with PROFILE-ROOT-BUDGET-REACHED if the resulting root version minus the
original supplied bootstrap version reaches or exceeds the budget. This is
conservative: even a chain that ends exactly at the budget rejects. A fresh fetch
of one more root is not required. Retained history counts on retry, and any newer
verified roots remain stored on rejection; never lower the trust floor to retry.

Reject any explicit top-level delegations field, including an empty declaration,
with PROFILE-DELEGATIONS-UNSUPPORTED before target lookup/download. Supported
repositories have top-level targets only. This avoids ambiguous delegation-limit
outcomes without rewriting traversal or parsing logs. It does not claim support
for delegated publisher roles or OR-07 overlay policy. Existing general delegation
signature tests remain useful upstream characterization and are not disabled.

Only after both checks may lookup and target download proceed. Absent top-level
targets produce PROFILE-TARGET-ABSENT. Upstream signature/hash/expiry failures
propagate distinctly; they are not recoded as profile-budget errors. Local bounded
metadata reads produce PROFILE-METADATA-LIMIT on overflow. Root/delegation rejection occurs before target download, though verified metadata
updates can already exist. The later time check can reject after a target has been
cached; it does not return the path successfully or delete that retained file.

## Evidence and tradeoffs

Seven added tests cover valid top-level targets, rotation below budget, exact and
exceeded budgets, cached-history retry, signed and empty delegations, missing targets
and invalid configuration. The full 22-test host suite passes. Exact-budget rejection
and preserved cache version are explicit assertions. See the
[retained results](../evidence/or-05/RESULTS.md) and signatures-04.txt there.

A finite budget relative to the original bootstrap intentionally limits long-lived
use. It is not reset automatically on successful lookup or process restart. Increasing
the local budget, changing bootstrap/checkpoints or enabling delegations requires a
separately reviewed consumer policy and preserved repository identity/history. This
prototype chooses none of those recovery mechanisms and must not silently re-enroll.

This is a candidate resolution for a restricted profile, not a revision of the general
OR-02 contract. Before consumer adoption, affected owners must agree whether this
restriction is useful or require an upstream API exposing complete/exhausted traversal.
The latter can be evaluated without shipping a private fork of cryptographic code.

Trusted-time provenance/uncertainty, metadata cache resource costs before upstream
validation, interrupted writes/backup recovery, full source/SDK closure, target-byte
budgets, signer custody, provider selection and independent review remain separate
gates. A passing signature profile does not make a source release freshly eligible.

## Recovery boundary observed later

The 26-case host extension now tests SIGKILL at timestamp replacement and stale or
invalid cache history. See [results](../evidence/or-05/RESULTS.md). A retained new
floor survives the tested process interruption, but restored/corrupted history can
permit an older repository through the underlying library. This profile does not
prevent that outcome. Fresh eligibility must remain unavailable until the consumer
supplies a recovery authority that is independent of rollback-prone cache contents.

## Explicit time-input extension

The host probe now requires caller-supplied `time_window=(lower, upper)` and
`previous_time_floor`, all UTC-aware datetime values. These are synthetic trusted
inputs in tests, not an authenticated wire record or operational clock source.
Absent inputs reject with PROFILE-TIME-UNKNOWN; malformed/reversed intervals reject
with PROFILE-TIME-INVALID; lower below the retained floor rejects with
PROFILE-TIME-REGRESSION. These checks occur before constructing Updater or fetching.
No absent floor is silently initialized from a wall clock or mirror.

Require observed UTC wall time within the interval before refresh, before target
download and before returning the verified path. Outside the window rejects with
PROFILE-TIME-OUTSIDE-WINDOW. After upstream authentication, require the upper bound
to be strictly earlier than each top-level role's expiry; equality rejects with
PROFILE-TIME-EXPIRY. A timestamp valid at the instant of inspection may therefore
fail when its validity does not cover the complete supplied uncertainty interval.
The upstream clock and signature implementations remain unchanged.

Late rejection preserves verified cache advances and any downloaded target, without
returning a successful result. No operation extends the supplied interval or persists
a new trusted floor. This is input-policy coverage only: the consumer must establish
clock provenance, acquisition age, durable monotonic state and anti-rollback recovery.
The 33-case host suite covers these checks; it does not close those authority gaps.

## Store-compatible target boundary

[Issue 45](https://github.com/gonz0w/Aether-origins/issues/45) raises the
signed target limit from 16 MiB to **1 GiB inclusive**. Before requesting
the payload, require an integer length from 0 through 1,073,741,824 bytes
and a canonical 64-character lowercase SHA-256 identity. The limit applies
to one original archive. Keep the root and targets metadata caps at 1 MiB.
Extraction, aggregate transfer budgets and native client acceptance remain
separate.
PROFILE-TARGET-LIMIT and PROFILE-TARGET-SHA256-REQUIRED are distinct preconditions.
Other TUF-supported hashes do not silently select a different origins object layout.

The optional suite now connects the profile's verified download to the real origins
store commands using SHA-256/length from the verified cached top-level record.
Exact-byte store/get and identical-put retry succeed; modification between download
and store put is rejected by the store's own identity check. This is a synthetic
host integration witness, not an authenticated source release or pkg-mgr adapter.

The pinned Updater streams into a temporary file with the signed length
as its transfer bound. It verifies length and hashes before copying to
the private target path. Allow space for both files during download and
for the target plus a store attempt during handoff. Keep failed attempts
and existing cache entries in the disk budget. Never consume a path on
failure, including a late time rejection. A retry must preserve the
existing rollback and time floors.

The optional [host suite](../../tests/test_tuf_fixture.py) supplies
16,384 chunks of 65,536 zero bytes for one signed target. Its fixed
SHA-256 is `49bc20df15e412a64472421e13fe86ff1c5165e18b2afccf160d4dc19fe68a14`.
The fixture retains signed metadata and regenerates the synthetic stream
instead of serializing a second payload. Require successful store put and
verify against that identity. A signed length one byte larger must cause
no payload request. A short stream at the ceiling, an excess transfer
and a same-length substitution must all fail verification.

The caller retains the signed reference across handoff; it must not calculate a new
expected digest from changed payload bytes. The stable owner-controlled cache and
explicit test-time assumptions remain in force. Store success still means byte
identity only and does not preserve or create independent signer/time authority.
