# Rehearse a withdrawal and reviewed recovery

SPDX-License-Identifier: BSD-2-Clause

[Issue 11](https://github.com/gonz0w/Aether-origins/issues/11) uses
fictional build receipts and the [agreed offline selection](DECISION-DRAFT.md).
Run `python3 -B tests/test_withdrawal.py` from the checkout. The exercise
makes no network requests, runs no recipes and never changes a client,
a release or a package pin. All results retain `decision=hold`.

## Suspend promotion and preserve the record

Cam coordinates triage, private notifications, review and the decision
to resume. Use the [reporting policy](../../SECURITY.md). GitHub private
reporting was enabled on 2026-12-17. The public link and sign-in step
were checked. The maintainer could read a private test draft and an
anonymous request could not. The draft was closed without publication.
GitHub rejected the administrator account on the reporter endpoint.
Before live operation, verify receipt and notification with a harmless
submission from a separate authorized reporter. Keep that test private.
Do not put private reports, consumer lists or unpublished evidence in
public issues.

| Observation | Action for the reviewer |
| --- | --- |
| New or corrected advisory, withdrawal, conflict or missed refresh | Reopen affected reviews. Check dated provider snapshots and exclusions before any new promotion. A withdrawn notice cannot erase another provider's evidence. |
| Changed source, identity, recipe, option, patch, dependency or build evidence | Freeze the old selection and all dependent decisions. Retain both versions and the prior review. |
| Suspect compiler, generator or build host | Record the exact tool identity and possible exposure interval. Include every build using it in that interval and follow all later reuse. |
| Expired review or exclusion, revoked authority or missing trusted time | Suspend the affected scope immediately. Escalate unresolved trust or signing authority to Cam. Do not infer a new trust root. |

Origins records the reason, exact previous decision and selection,
withdrawal generation, time, original evidence digest and retained build
history digest. Append the withdrawal and subsequent decisions. Preserve
the earlier bytes, provenance, original logs and failed attempts separately.
When scope or timing is unknown, hold the wider potentially affected set
pending investigation. Never substitute a guessed interval.

## Trace downstream use

The [examples](../../tests/test_withdrawal.py) supply a fixed in-memory
history keyed by output digest, with up to 64 builds, 32 original inputs
and 32 parent outputs per build. Each receipt names a consumer and records
start and end times. The [rehearsal](../../tests/withdrawal.py) preserves
a copy of the withdrawal and history. Its report separates direct hits,
all affected outputs, unresolved outputs and the combined consumer list.

For the compiler exposure from 70 inclusive to 80 exclusive, builds ending
at 70 or starting at 80 are outside the window. The library and another
consumer overlap. An app later reuses the library and an image reuses the
app. All four require review. For a source withdrawal, cover the full
period in which that digest could have been used. Do not apply a build
window to downstream reuse.

A missing parent, impossible build order, empty inputs or unknown time
leaves that build and downstream users unresolved. A history digest mismatch,
unresolved history or no direct match blocks the recovery example. A matching
digest checks the supplied history only. It cannot establish that every
real build was recorded. Use the [catalog index](SOURCE-COVERAGE.md) to
identify additional potential consumers for private follow-up. Require
actual build evidence to narrow the affected set.

Cam coordinates private notice to the responsible package and tool owners,
userland for base mapping, and pkg-mgr for consumer handling. Record who
acknowledged, which selections are held, and who remains unreachable.
Never equate publication with delivery to disconnected clients.

## Compare a replacement

1. Preserve the withdrawn evidence. Start a distinct replacement review.
   Use independently verified inputs and fresh provider evidence. The
   rehearsal reuses only the fixed 12-object example, with the exact
   library, recipe, SDK, package, choices and local mapping. Reject a
   recalled digest or downstream output anywhere in that graph.
2. Bind the next human decision to the complete withdrawal report and the
   separately reviewed selection. Recheck the dated inputs at review and
   use. All six fictional snapshots must postdate the withdrawal. In the
   example the withdrawal occurs at 95, providers publish at 96, review
   occurs at 100 and new metadata is issued at 101.
3. Require the independently pinned metadata to bind that withdrawal,
   new review and selection. Simulated generation 6 follows withdrawal
   generation 5. A client still at 4 must first reconcile the missing
   history. A client already at 6 cannot replay the same transition.
   Unknown or regressed time, metadata from the future or expiry at 107
   prevents a match. Preserve every previous version and time floor.
4. A match at 102 only demonstrates consistent rehearsal inputs. It
   never restores eligibility. A disconnected device may still have
   affected software installed. On reconnection pkg-mgr must independently
   verify fresh authenticated metadata and retained history under its
   [trust and recovery rules](TRUST-OVERLAYS.md) before considering a
   new selection. No automatic removal, downgrade, reboot or retry follows.

The simulated clock, human identity, digests and metadata do not provide
authenticated signing, persistent rollback protection, a notification
service or proof of a clean rebuild. Those require separate owner decisions
and implementation evidence.
