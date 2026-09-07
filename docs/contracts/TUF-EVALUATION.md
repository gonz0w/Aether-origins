# TUF implementation evaluation — OR-05

2026-09-06. Source/API review only; no dependency selected, provisioned or executed.
Original analysis: SPDX-License-Identifier: BSD-2-Clause. This advances the required
established-implementation evaluation without claiming authenticated publication.

## Recommendation for the first experiment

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
