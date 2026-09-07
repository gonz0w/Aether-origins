# OR-05 controlled host signature result

2026-09-06. Python-TUF 7.0.0 is selected only for this optional host experiment.
Six wheel identities and HTTPS origins are in verified-wheels.json; licenses,
including bundled notices, are in wheel-license-review.json. SHA-256 matched PyPI
release metadata and none of the chosen files was yanked. This trusts the HTTPS
package-index channel; no independent release signature/attestation was verified.
No production dependency acceptance follows from this host experiment.

The wheel closure is tuf 7.0.0, securesystemslib 1.5.1, cryptography 50.0.1,
urllib3 2.7.0, cffi 2.1.1 and pycparser 3.0. The crypto backend includes compiled
host components; these wheels do not constitute a source-rebuilt native closure.
Only securesystemslib's crypto use is selected, without cloud/HSM integrations.
Wheel inventories contained no .pth startup hooks, installed scripts or unsafe paths.
Upstream package code is still trusted code; this inspection is not a malware audit.

After explicit download/inspection, installation used a fresh private virtual
environment, no index, no dependency resolution and required hashes. No system
site-packages, runtime fetch or automatic test-time installation. pip check passed.
The current interpreter is Python 3.14.7 on macOS arm64; exact host and executable
identities are in execution.json. Installed toolchain trust is not native Aether trust.

The optional runner uses real ephemeral Ed25519 keys from the established backend
and the public Updater API. It serves fixed dictionary entries through a custom
fetcher with no network fallback/listening server. Ten tests passed: target success,
same-size corruption, unauthorized signature, threshold shortfall, expired timestamp,
mixed snapshot version, rollback across new client instances, authorized and
unauthorized root rotation, and a metadata length limit. Negative assertions name
library exception types; selected cases also check no output or retained cache bytes.
This is not an origins admission API or pkg-mgr consumer implementation.

Public metadata/bootstrap/cache bytes from the passing test run are retained in
public-fixtures. Private test keys never serialize to disk. Fixture scratch roots
are explicitly owned and cleaned by the test harness. The metadata is synthetic and
must not become a deployed trust anchor. Real clock time with one-day expiry offsets
is a test assumption, not a trusted-time source or freeze-resistance proof under an
untrusted clock. A new client object reloading cache is not an actual process-crash
or power-loss/restart witness.

Failure retention: download-01 records the initial sandbox DNS failure; the
approved second attempt is download-02. signatures-01 and signature-input-01.py
retain the first fixture failure (missing required hash_algorithms argument to
MetaFile.from_data). It failed in setup and is not an attack rejection. The corrected
signatures-02 run passes all ten cases. The separate missing-dependency control uses
the unprovisioned host interpreter and must fail with TUF-FIXTURE-UNAVAILABLE.

Remaining planned coverage: delegation path/scope and exhaustion, rotation exhaustion,
unknown-time eligibility integration, actual process restart, interrupted durable
state and backup rollback. End-to-end source closure, operator custody/thresholds,
authentication of dependencies independent of index HTTPS, security advisory audit,
resource baselines, native support and independent review remain open.

## Reproduce offline after explicit provisioning

Use the retained host-specific wheels with the exact hash lock. No public/default
project check installs or fetches dependencies. From the checkout, provision a new
private environment (choose a fresh path if this one already exists):

```sh
python3 -m venv work/tuf-venv
work/tuf-venv/bin/python -m pip install --no-index --no-deps --require-hashes --find-links work/tuf-wheelhouse -r docs/evidence/or-05/requirements-host.txt
work/tuf-venv/bin/python -m pip check
work/tuf-venv/bin/python tests/test_tuf_fixture.py
```

The hash lock is macOS arm64/Python 3.14 wheel-specific, not portable provisioning.
Re-evaluate exact artifacts for another host. The optional ORIGINS_TUF_EVIDENCE
environment variable names a private output directory for public synthetic records;
the normal test run needs no evidence-directory write. No approval flags or trust
bypasses are implemented. Keep owner/publisher selection separate from this runner.

## Delegation and process extension — 15 tests

The subsequent signatures-03.txt run passes all 15 tests. Five new cases establish:
a signed delegated target is reachable within its allowed path; outside-scope and
case-changed paths expose no target; exhausted delegation budget returns no target
and an adequate budget reaches it; the root-rotation cap permits a partial root
update; and a separate client process rejects timestamp rollback after another
process accepted newer metadata. The restart test compares the prior timestamp and
cached target bytes after rejection. Both child inputs, exits and raw streams are
retained with public metadata in public-fixtures-extension. Private keys stay in memory.

The two exhaustion cases are characterization tests, not fulfilled origins denial
requirements. With max_delegations=0 the library returns None; this does not distinguish
an absent target from exhausted traversal. With max_root_rotations=1 and valid roots
v2/v3 available, it can finish at v2 and deliver a target. A larger-budget control
reaches v3. These are observed upstream API semantics, not a reported vulnerability
or evidence that the library violates its specification. Origins must not equate
these outcomes with complete traversal or a named bound rejection.

Before strict consumer integration, agree how to expose exhaustion and policy scope
through supported interfaces. Do not infer completion from target lookup alone, parse
debug logs as authority, monkeypatch private internals, or silently relax the planned
strict rule. A library/API choice or reviewed policy revision may be needed; this
fixture makes neither decision for pkg-mgr. The original exhaustion acceptance item
remains open despite the passing characterization assertions.

The actual restart test uses normal child exits and a shared private disk cache;
it now supersedes the earlier new-object-only observation for ordinary restart.
It does not test abrupt termination during writes, cache corruption, concurrent
writers, hostile cache modification, backup rollback or power-loss durability.
Unknown-time policy, durable state/recovery and consumer owner acceptance remain open.
No new dependency, network access or package/environment installation was required.

## Conservative profile probe — 22 tests

signatures-04.txt passes all 22 cases. Seven added profile tests exercise the
[restricted top-level proposal](../../contracts/TUF-TOP-LEVEL-PROFILE.md) through
supported public APIs. A reached root budget yields a named rejection, including
an exact-boundary chain and repeat against cached history. A declared delegation
is explicitly unsupported. Below-budget top-level targets still succeed. The
profile checks precede target download and preserve verified trust-floor advances.
Public metadata from this run is retained in public-fixtures-profile.

This resolves the ambiguity only inside the restricted host probe. The broader
library characterization still passes and still demonstrates the earlier upstream
semantics. No owner acceptance, general delegation exhaustion, trusted-time policy,
state-recovery implementation or production admission interface was added. No test
failures occurred in this extension; earlier failed attempts remain retained.

## Cache interruption and recovery observations — 26 tests

signatures-05.txt passes all 26 host cases, including four new recovery cases.
An actual child SIGKILL immediately before timestamp os.replace leaves the old
accepted timestamp intact; immediately after it leaves the complete new timestamp.
Restart rejects older metadata after the new floor was published. Before publication,
the old accepted release remains usable. Both interrupted cases can retry the newer
release successfully. Exact child inputs, signal results, streams and public cache
snapshots are retained in public-fixtures-recovery. Interception is confined to the
test child; no dependency or production helper was patched. Tests have 10-second
child deadlines and compare exact bytes, not elapsed-time guesses.

Two other tests deliberately characterize unacceptable origins recovery outcomes.
After v2 acceptance, restoring valid v1 timestamp/snapshot/targets files allows a
new client to accept the old v1 repository. Corrupting cached timestamp and snapshot
also allows fallback to valid older remote metadata in this controlled fixture.
These passing observations demonstrate lost-history gaps; they are not successful
anti-rollback protection, approved recovery procedures or library vulnerability claims.
The root is unchanged and valid in these cases, so root authentication alone cannot
supply the lost timestamp/snapshot floor.

The owning consumer must persist/recover accepted version/time floors with authority
that a stale cache restore cannot erase, and block when that state is missing or
uncertain. The conservative top-level profile does not supply such authority and
must not be promoted to fresh eligibility. No reset-on-error behavior was added to
origins. Upstream fallback remains upstream-owned; exact recovery mechanism and
acceptance require pkg-mgr and affected-owner agreement.

This demonstrates two host process-interruption points, not every I/O boundary,
filesystem exhaustion, root-symlink interruption, storage crash or power-loss ordering.
Test scratch is owned and cleaned; needed public evidence is preserved separately.
No signing keys were serialized. Unknown-time integration and recovery authority
remain pending, alongside independent review and actual source-release closure.

## Explicit time-input extension — 33 tests

signatures-06.txt passes all 33 host cases. Seven new time tests cover missing
interval/floor, malformed/reversed values, retained-floor regression, wall time
outside the interval before fetching, exact/exceeded expiry, and time leaving the
interval after refresh or download. Existing positive restricted-profile tests now
supply explicit synthetic UTC windows. Clock movement is substituted only in the
local test helper; library internals and system clocks are unchanged.

The expiry case shows the distinction from plain signature verification: the profile
rejects an interval reaching expiration while the current-time Updater still accepts
the same authentic target. Early rejection has no fetch/cache effects; late rejection
retains verified data and never returns success. Public fixture metadata is retained
in public-fixtures-time. No private keys, clock service or persistent time authority
is created. Actual time provenance/durable floors and stale-backup recovery remain
consumer integration gates. No failed attempts occurred in this extension.

## Signed target to private store — 38 tests

signatures-07.txt passes all 38 optional host tests. Five new tests join the public
TUF client/profile to the actual origins source-store command path and add signed
target bounds. Positive init/put/verify/get preserves exact synthetic bytes; repeating
put preserves the object's inode. Changing downloaded bytes after retaining the
signed SHA-256/size rejects IDENTITY-MISMATCH and publishes no object.

Signed length above 16 MiB and SHA-512-only identity reject before target fetch.
An exact-16-MiB declared length with deliberately short content reaches the library's
payload length rejection, proving the boundary does not reject at the profile layer.
This is not a new full-size TUF success claim; the ordinary store suite independently
covers a full-size object. Public fixture records include store commands, exits and
raw streams. Every test uses an owned disposable store/cache and no package code.

This closes a local synthetic producer-to-store byte path only. The source store
still has no signer, time or installation authority. Actual source-record/closure
admission, userland selection, pkg-mgr consumer acceptance and durable recovery remain
open. No production intake command, deployment, dependency or sibling edit was added.
No failure occurred in this extension; prior failures and evidence remain intact.
