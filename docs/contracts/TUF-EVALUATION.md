# TUF implementation evaluation — OR-05

Original analysis: SPDX-License-Identifier: BSD-2-Clause. This advances the required
established-implementation evaluation without claiming authenticated publication.

## Verifier selection for [#13](https://github.com/gonz0w/Aether-origins/issues/13)

[Issue #56](https://github.com/gonz0w/Aether-origins/issues/56) selects
Python-TUF 7.0.0 as the [offline reference](TUF-TOP-LEVEL-PROFILE.md#selected-offline-reference)
for top-level metadata. Use this entry for the selected limits. The
following #51 observations describe the earlier characterization entry.
Defer production selection. The signed fixture exercises verification with
the existing six wheels. A native client would also need an accepted Python
runtime and compiled crypto closure or a separately evaluated implementation.
Shipping Python solely for this check has no demonstrated benefit on Aether.
Keep the library responsible for signatures and TUF role processing. Leave
source admission with Origins and client enforcement with pkg-mgr.

The #56 controls exercise signed snapshot and targets length overrides,
an exact cumulative reservation and one byte over, root probes and
rotation limits, invalid paths, duplicate requests, changed consistency,
reused staging and the full 1 GiB store handoff. The fetcher reuses
[Updater](https://github.com/theupdateframework/python-tuf/blob/v7.0.0/tuf/ngclient/updater.py)
for role processing and the existing fixture for bounded content reads.
The independent reservation check precedes either download method.
Keep production blocked on authenticated enrollment, per-volume capacity,
durable restart accounting, verified time, dependency approval and consumer
agreement. The [consumer rehearsal](https://github.com/gonz0w/Aether/pull/463)
uses synthetic facts and has no connection to this verifier.

### Earlier #51 observations

| Boundary | Evidence on the pinned host | Still required before fresh eligibility |
| --- | --- | --- |
| Bootstrap and rotation | A supplied test root, old and new root signatures, threshold and unauthorized-key controls. The profile rejects even exact rotation-budget exhaustion. | Independently enroll roots, assign offline custody, thresholds and revocation. Preserve advances on refusal. |
| Signed selection | Versioned snapshot and targets metadata plus a hash-prefixed payload work together. Mixed versions fail. Explicit delegations are refused by the profile. | Agree a release map and role scopes. Require consistent snapshots by policy. The fixture also accepts a root with this feature disabled. Test publication ordering and complete closure. |
| Resource accounting | The 1 GiB target streams through verification and storage. The [sizing trial](../STORAGE.md#signed-inventory-sizing) fits the present synthetic inventory. | Enforce independent role and cumulative bounds before transfer. Reserve temporary and retained bytes on each filesystem and charge retries, probes and interrupted work. |
| Time and restart | Expiry, time-window refusal and intact-cache rollback checks pass. A stale restore or invalid local history can lose the floor. | Supply trusted time and an independently recoverable checkpoint for role versions, identities and time. Reconcile pending writes before fresh use. |

The [7.0.0 Updater](https://github.com/theupdateframework/python-tuf/blob/v7.0.0/tuf/ngclient/updater.py)
uses a nonzero signed length in preference to its configured fallback
when downloading snapshot or targets metadata. The fixture configures
1 MiB for root and targets and inherits [defaults](https://github.com/theupdateframework/python-tuf/blob/v7.0.0/tuf/ngclient/config.py)
of 16,384 bytes for timestamp and 2,000,000 for snapshot. The profile's
1 MiB local reads happen after refresh. A late refusal cannot reclaim
transfer or cache space. Never count that read limit as a network cap.

The [consumer model](https://github.com/gonz0w/Aether/blob/c170f5666077d6b64a483f5091e652bbb605b8b7/pkg-mgr/docs/ORIGINS-CONSUMER.md)
tests accounting and restart decisions with synthetic observations.
It has no live connection to Updater. Next, demonstrate that the consumer
can reject an over-limit signed role before fetching it and retain an
independent floor across a stale restore. Do not grant fresh eligibility
from a successful download or a standalone model pass.

### Reproduction and maintenance

[Issue #51](https://github.com/gonz0w/Aether-origins/issues/51) extends the
[optional host suite](../../tests/test_tuf_fixture.py) by two cases.
Only versioned snapshot and targets names and the SHA-256-prefixed
payload are served for the positive case. In the negative case only the
plain payload is available. Require a 404 on the prefixed request, no plain
retry and an empty target directory. This tests the reader side of
[consistent snapshots](https://theupdateframework.github.io/specification/latest/)
using ephemeral keys, without a publisher or package execution.

Run the [optional command](../DEVELOPMENT.md) with the
[pinned host closure](../evidence/or-05/RESULTS.md). All six wheels
(5,306,041 bytes) matched the recorded SHA-256 values. Installed copies
matched their archived members excluding directories and RECORD.
That comparison does not authenticate the publisher or exclude extra files.
Python 3.14.7 on macOS arm64 passed 42 cases, including the expected
history gaps. The first timing wrapper failed reading host counters after
the suite passed. A separate measured run passed in 2.97 seconds wall time
with 46,333,952 bytes maximum RSS reported by time -l for the wrapped
command. This single run supplies no native or aggregate memory budget.

Keep 7.0.0 as a reproducibility pin only. Upstream
[7.0.1](https://github.com/theupdateframework/python-tuf/releases/tag/v7.0.1)
corrects diamond delegation handling, connection exceptions and the
[urllib3 requirement](https://github.com/theupdateframework/python-tuf/blob/v7.0.1/pyproject.toml).
The top-level memory fixture exercises neither network recovery nor that
delegation graph. Before any adoption, reassess a maintained release,
authenticate the complete closure, review advisories and licenses and
repeat the controls offline. No pin, trust policy or native dependency
changes here. Earlier observations below retain their original scope.

## Recommendation for the first experiment

2026-09-06. Source/API review only; no dependency selected, provisioned or executed.

Evaluate Python-TUF 7.0.0 first in an isolated host environment. Origins already uses
Python for its host fixture, so this is the smallest integration-language change.
This is an engineering inference, not a measured dependency-size or security result.
Keep native client choice with pkg-mgr; no Python requirement is assigned to Aether.

| Candidate | Evidence reviewed | Fit and remaining cost |
| --- | --- | --- |
| Python-TUF 7.0.0 | Tagged package manifest, Updater documentation, configuration and trusted metadata implementation | Existing host language; still needs crypto backend, exact transitive pins, offline provisioning and real signature tests |
| tough | Upstream Rust client and tuftool repository tooling; develop manifest reports 0.24.0 | Plausible Rust alternative; introduces Cargo/Rust and async/crypto closure to this host experiment; no release artifact/version accepted here |

Python-TUF's tagged manifest declares Python >=3.10, Apache-2.0 OR MIT licensing,
securesystemslib~=1.0 and urllib3>=1.21.1,<3. Source builds use hatchling 1.29.0.
These constraints are not an exact resolved dependency lock. [Tagged manifest](https://raw.githubusercontent.com/theupdateframework/python-tuf/v7.0.0/pyproject.toml).

Tough's inspected development manifest includes aws-lc-rs, tokio, serde and other
crates, with HTTP-related feature choices. Its MIT OR Apache-2.0 license is stated
upstream. This moving branch is comparison evidence, not an immutable pin or a
complete transitive inventory. [Manifest](https://raw.githubusercontent.com/awslabs/tough/develop/tough/Cargo.toml),
[project overview](https://github.com/awslabs/tough).

## API and policy boundary

Use the public Updater workflow and established signature implementations. Supply
bootstrap root bytes from the separately enrolled trust anchor; do not choose
`bootstrap=None` merely to make an empty/new cache work. Updater supports a custom
fetcher, which can serve a bounded private repository fixture without a network
service. It can refresh automatically on first target lookup, so the adapter must
make that operation explicit in its own workflow and tests. [Updater API](https://theupdateframework.readthedocs.io/en/latest/api/tuf.ngclient.updater.html).

The reviewed internal metadata implementation captures current UTC wall time and
permits intermediate expired metadata for updating trust history. That is not
origins' trusted-time interval or durable lower-bound contract. Do not patch private
library internals in production to simulate support. Preserve upstream root-update
semantics and separately reject fresh eligibility when trusted time cannot be
established. The first host experiment can state its controlled test-clock assumption;
production time/state integration needs pkg-mgr agreement and direct evidence.
[Tagged implementation](https://raw.githubusercontent.com/theupdateframework/python-tuf/v7.0.0/tuf/ngclient/_internal/trusted_metadata_set.py).

Explicitly set metadata/rotation/delegation budgets and test exhaustion. The tagged
configuration exposes those limits and selects traditional TUF metadata by default.
Use that supported envelope; do not adopt the experimental alternative for this
fixture. A download-byte cap does not alone bound parsed allocations or total work.
[Configuration](https://raw.githubusercontent.com/theupdateframework/python-tuf/v7.0.0/tuf/ngclient/config.py).

TUF target authentication will not supply package license approval, source closure,
base/overlay selection, sandbox enforcement or installation authority. Keep origins
record serialization separate from TUF's signed metadata. The private object store
remains an integrity component; no rename/link operation proves trust-state durability.

## Security and maintenance input

Upstream's 7.0.0 release addresses GHSA-qp9x-wp8f-qgjj: case-dependent delegation
path matching on Windows affected versions through 6.0.0. Include a delegation-scope
regression case even though this host fixture is macOS. Reviewing one advisory is
not a comprehensive vulnerability audit or an assertion of no other advisories.
[Advisory](https://github.com/theupdateframework/python-tuf/security/advisories/GHSA-qp9x-wp8f-qgjj),
[releases](https://github.com/theupdateframework/python-tuf/releases).

## Dependency-selection gate

Before installation, resolve exact source/wheel versions, origins and SHA-256 for
TUF, securesystemslib, urllib3, the selected crypto backend and their full transitive
closure. Record licenses/notices and any build/code-generation inputs. Review upstream
artifact authentication separately from downloaded hashes. No artifact digest is
invented here. The current host reports all four inspected distributions (tuf,
securesystemslib, cryptography, urllib3) absent; crypto backend selection is still open.

Use a fresh private virtual environment and separately provision a pinned wheelhouse.
Installation/build scripts are executable dependency code and need review before use.
Offline runs must use that closure with no auto-install or hidden fetch. Preserve
original licenses; do not add these dependencies to the ordinary scaffold gate until
provisioning is explicit and missing tools reliably fail. No system-site mutation.

Measure dependency/archive size, startup time and peak memory with the fixture workload
before selecting performance budgets. A maintainer owns advisory review and pin updates;
review the full changed closure and rerun positive/negative cases on each upgrade.
To remove the experiment, stop invoking its optional runner and retire the owned
virtual environment through an explicit cleanup decision; retain evidence and pins.
Do not remove accepted client history as dependency cleanup.

Decision remains proposed pending exact closure/authentication/license assessment and
execution of the [experiment plan](../evidence/or-05/PLAN.md). No real release keys,
threshold policy, publication, native acceptance or independent review is established.

## Subsequent host experiment

The proposed dependency has now been resolved and provisioned only for the optional
host experiment. See [results, exact pins and reproduction](../evidence/or-05/RESULTS.md).
Ten public-Updater real-signature cases pass; this supersedes the earlier uninstalled
host observation for the private environment only. Ordinary host dependencies remain
unchanged. Production selection and the unresolved time/state gates above remain open.

## Observed exhaustion integration gap

The 15-case extension now exercises real delegation and separate-process restart.
See [retained observations](../evidence/or-05/RESULTS.md). Delegation-budget exhaustion
returns no target without a distinct error; root-rotation exhaustion can continue
with a partial update. These supported-library observations do not fulfill origins'
proposed named exhaustion rejection. Keep strict eligibility unimplemented until
supported API integration or an affected-owner-reviewed contract decision resolves
this distinction. No dependency internals or published standard was modified.

A subsequent [restricted profile probe](TUF-TOP-LEVEL-PROFILE.md) now supplies a
conservative public-API approach: reject reached root budgets and all delegated
repositories before downloading a target. Its host tests pass; general consumer
adoption and long-lived trust-history policy still require owner agreement.
