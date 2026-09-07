# OR-05 first real-signature experiment plan

Recorded before implementation, 2026-09-06. Original work:
SPDX-License-Identifier: BSD-2-Clause. No cases below have run.

Use an explicitly provisioned, pinned established TUF implementation in a fresh
private host environment. Generate disposable test keys with its established crypto
backend, keep private key material outside Git, and label all roles/targets synthetic.
The in-memory/private-file fetcher has fixed known data and bounded reads; it cannot
fetch arbitrary URLs. No listening service or actual source release is needed.

The oracle is eligibility for exact synthetic target bytes under an independently
provided test root and declared clock assumption. Compare returned bytes and retained
state across operations; errors must identify the rejected predicate. Require a real
positive signature case first: tool absence, import failure and generic nonzero exit
are infrastructure failures, never passing attack rejections.

| Case | Required independent observation |
| --- | --- |
| Valid metadata/target | Known complete target bytes returned after signature/length/hash checks |
| Changed target, same length | Hash rejection; no target admitted |
| Valid but unauthorized key | Signature authorization rejection, even with a mathematically valid signature |
| Threshold shortfall | One signature cannot satisfy a two-key test root/role policy |
| Rollback | Older timestamp/snapshot after newer acceptance cannot regain eligibility |
| Freeze/expiry | Expired metadata cannot expose a fresh target under the declared test clock |
| Mixed release | Snapshot/targets version or digest inconsistency rejects |
| Root rotation | Sequential old-and-new-authorized root succeeds; unapproved replacement rejects |
| Delegation scope | Valid delegated signature outside its authorized path rejects; include case-sensitive paths |
| Missing verifier/backend | Explicit unavailable outcome; zero targets exposed |
| Length/delegation/rotation exhaustion | Named bound failure, not truncation or successful partial result |
| Process restart | New client instance reuses retained floors and rejects older metadata |
| Unknown time | Origins eligibility precondition blocks, independently of a valid library signature result |
| Interrupted state/backup rollback | No durable-history claim until pkg-mgr supplies the enforcing contract and witness |

Retain exact dependencies, fixture/plan bytes, commands, environment, public metadata,
results and all failure logs. Keep signing secrets out of evidence. Test-only fault
injection must not become a runtime bypass flag. No simulated signatures count.

This initial experiment qualifies only the controlled host library path. End-to-end
source closure, base/overlay policy, trusted-time recovery, concurrent/durable client
state and production key custody remain owner-integrated OR-05 acceptance work.

## Delegation and process extension plan — 2026-09-06

Record before implementing extension. Positive oracle: a genuinely signed delegated
role may serve its declared path; case-different and outside-scope paths must return
no target and no output. Confirm budget controls with a positive budget that reaches
the target, plus an exhausted budget that does not visit/download it.

Source inspection found two API differences from the original desired exhaustion
oracle: delegation traversal returns None at its limit, and root rotation stops at
its configured count without necessarily raising. Test these as library behavior
observations, not as completed origins strict-exhaustion requirements. No private
library patch or new production eligibility adapter is authorized by this fixture.
The explicit named exhaustion requirement remains pending owner integration.

Actual restart oracle: one child process verifies/downloads at timestamp v2 and exits;
a separate child with the same disk cache and original enrolled bootstrap rejects
v1 by BadVersionNumberError, leaving timestamp bytes and the prior target unchanged.
Use a 10-second deadline, explicit child exit/stdout checks, no sleeps or services.
This tests ordinary process restart only, not crashes, concurrent writes or durability.
Retain public repository/cache inputs and child observations without private keys.

## Bounded top-level profile plan — before implementation

2026-09-06. Add a test-only consumer-profile probe using public Updater and Metadata
APIs, not private internals or a production eligibility command. Keep general
signed-delegation coverage in the existing suite. This probe supports top-level
targets only; any declared delegations, including empty declarations, produce
PROFILE-DELEGATIONS-UNSUPPORTED before target lookup/download.

Root budget oracle: after successful refresh, compare verified cached root version
with independently supplied bootstrap version. Reject if the difference reaches the
configured positive budget, even when the remote chain ended exactly there. A count
below the budget can proceed; no lookahead or assumption of exhaustion completion.
Cached root history counts too. Preserve every upstream trust-floor advance when
rejecting; a failed probe cannot restore an older cache. Ordinary absence remains
TARGET-ABSENT, never a budget-exhaustion success. No payload may be downloaded on
profile rejection. Use only an owned stable private cache as in the existing fixture.

Selected cases: valid top-level target; below-budget rotation; exact budget with
no further root; over-budget remote chain; cached-budget repeat; valid delegated
repository rejected despite a valid signature; absent top-level target. Compare
no target effects and retained root version on denial. Root budget 1..32 only;
reject invalid configuration before any Updater/cache/fetch effect. Trusted-time,
power-loss durability, installed-state authority and owner acceptance stay open.

## Cache interruption and stale-backup plan — before implementation

2026-09-06. Characterize the existing library in owned test caches. Test-only child
intercepts os.replace at timestamp publication and SIGKILLs itself immediately
before or after the real rename. No production fault flag or library edit. Compare
exact prior/published timestamp bytes, child signal result and empty target output.
A subsequent child must reject rollback after the new timestamp was published;
before publication, the old accepted floor must remain valid and retry must succeed.
Retain child inputs/outputs and interrupted public scratch/cache bytes for diagnosis.

Separately restore previously valid v1 timestamp/snapshot/targets bytes after v2
acceptance; observe whether fresh clients accept a v1 mirror. This is a characterization
of lost history, not a desired acceptance oracle: success exposes the missing external
anti-rollback recovery authority. Also test invalid timestamp/snapshot cache fallback.
Any accepted older metadata in these controls must stay an explicit production gap.
No real backup, user cache, private keys, sibling state or service is touched.

## Explicit time-input probe — before implementation

2026-09-06. Extend only the restricted host profile. Caller supplies an immutable
UTC datetime (lower, upper) interval and retained UTC floor; absence is TIME-UNKNOWN.
Reject invalid/reversed/non-UTC values and lower < floor before cache/network effects.
Require host wall time inside the caller interval before refresh, before download
and before returning the verified path. This is a consistency check, not clock
provenance or a trusted time service. No caller input is persisted as authoritative.

After upstream authentication, check every top-level role's expires value strictly
after upper. Equality rejects. Thus a currently unexpired timestamp can fail because
its validity does not cover the supplied uncertainty interval. Do not patch library
clock internals. Preserve upstream verified state on rejection. A late time failure
can leave a verified target cached but must not return its path as successful.

Selected tests: existing positive profile under an explicit window; absent time/floor;
reversed/naive values; retained-floor regression; clock outside window before fetch;
interval reaching exact expiry and exceeding expiry despite library success; clock
escaping after refresh (no target fetch) and after target download (no successful
return, cache retained). Use test-only clock substitution and fixed datetime offsets,
not sleeps. Source/time authority and durable floor remain pkg-mgr gates.

## Signed-target to source-store plan — before implementation

2026-09-06. Exercise origins-owned boundaries only, using synthetic signed bytes.
Add a 16,777,216-byte target limit and required canonical SHA-256 to the restricted
profile before target download. Over-limit signed targets and SHA-512-only targets
must reject by distinct profile reasons without fetching payload. At the exact size
limit, a deliberately short payload must reach upstream length rejection rather
than the profile-size rejection (the store's existing full-size positive still runs).

Positive handoff: authenticate/download under explicit test time, take SHA-256/size
from verified cached top-level metadata, then invoke the actual private store init/put/
verify/get commands. Compare exact returned/stored bytes and repeated-put inode.
Negative: mutate the downloaded file after retaining its signed identity; actual
store put must reject IDENTITY-MISMATCH without publishing an object. Both sides
retain their own semantics; the store is not made a trust/eligibility engine.
No real package selection, extraction, code execution or pkg-mgr acceptance follows.
