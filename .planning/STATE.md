# Dated state and evidence history

See [GitHub Issues](https://github.com/gonz0w/Aether-origins/issues) for current work and continuation.
[ROADMAP](ROADMAP.md) preserves the OR-09 adoption record. [Project policy](../PROJECT.md) records standing
authority and checks. The dated entries below retain their original observations
and next-action context; they do not override current issues or requalify
their historical source inputs.

## GNU Make disk handoff — 2026-12-15

[B05-06b](ROADMAP.md#b05-06b--make-disk-handoff) records the
[Aether development trial](../docs/evidence/make-disk/RESULTS.md).
Make verified and ran its version probe after a cold boot without the
package disk. The source record remains deferred. The trial did not
execute the Origins recipe or build a C program on the guest.

## GNU Make 4.4.1 — 2026-12-13

[B05-06a](ROADMAP.md#b05-06a--gnu-make-441-source-and-bootstrap)
records the isolated GNU Make host build, guarded Aether cross-link
and opt-in error check. See the [evidence](../docs/evidence/make-bootstrap/RESULTS.md).
No native run, package admission or installer change.

## Source organization update — 2026-10-22

Kernel, userland, sys-init and pkg-mgr now live in `../Aether/`; their respective
component roots are `.`, `userland/`, `sys-init/`, `pkg-mgr/`. See Aether's
`docs/REPOSITORY.md`. All four are Aether-only products. Use current component
contracts and root integration STATE, preserving pins and distinct authority.
Prior dated findings below retain their original source/evidence scope.


2026-09-06: OR-01 setup complete. Source-only project structure, security/storage
plans, userland candidate scope, pkg-mgr compatibility map, homelab preparation,
offline standards releases and approved-draft review snapshot are present.

Validation: sh tests/check.sh passes, including ShellCheck 0.11.0, three pinned
release/reference checks, approval receipt hashes, inventory and local file links.
Broken-link and modified-vendored-file controls are rejected. Python 3.14.7 was
used on the host. Initial link-regex and shell-lint findings were corrected; their
logs remain in docs/evidence/setup. See validation.json and check.txt there.
No runtime security, source authenticity, deployment or independent review claimed.

Setup-era next action (superseded below): no recipes imported, server deployed or
remote configured. OR-02 was next: specify
bounded source metadata and trust/overlay contract, coordinate ownership through
Aether-standards, then implement OR-03 local source-store fixture. Userland remains
base-selection owner. Homelab exposure/guest/backend inputs are pending; they do
not block local fixture work. Website and binary publication are deferred.

2026-09-06: OR-02 local draft prepared: bounded canonical source records and closure,
trust/bootstrap/time/recovery, explicit overlays and shared ownership review packet.
See [review gates](../docs/contracts/OR-02-REVIEW.md). Not submitted or owner-approved;
OR-02 remains unaccepted. SDK/evidence/target/release-map and selection formats need
consumer agreement. No runtime or TUF dependency implemented. Next local action:
OR-03 private object-store contract/fixture; next coordination action: review this
packet with Aether-standards, pkg-mgr and userland. Validation for the documentation
change is recorded in docs/evidence/or-02/validation.json; existing setup evidence
remains separate.

2026-09-06: Cam reviewed the local OR-02 draft and authorized continuation; the
exact reviewed digests and scope are retained in docs/evidence/or-02/maintainer-review.json.
This is maintainer review, not central adoption or matching consumer acceptance.

OR-03 host implementation now provides init, put, verify and get through POSIX sh
and existing Python host tooling. Objects are bounded to 16 MiB, privately copied
and SHA-256/size checked, atomically published without overwrite, and rechecked on
read/retry. Failed scratch is retained; no power-loss/WORM/native claim.
The first validation attempt passed 14 host cases, ShellCheck, offline pins and
syntax compilation. Two additional boundary cases and final documentation updates
are covered by the subsequent retained attempt in docs/evidence/or-03.
See docs/contracts/LOCAL-STORE.md and docs/evidence/or-03/RESULTS.md for current results.
Next: coordinate OR-02 owner/source-format agreement and obtain userland's selected
first base candidate with exact closure for OR-04. No package selection, sibling
implementation, authenticated publication or deployment was performed.

Final OR-03 validation record: docs/evidence/or-03/attempt-04.json (16 host cases,
offline checks and syntax). Attempt 03's test-setup failure and the earlier editing
failure are preserved with their diagnoses in RESULTS; no failure was discarded.

2026-09-06: OR-04 preparation refreshed userland BP-01/source-lock/build and pkg-mgr
fixture contracts read-only. Dash 0.5.13.5 remains an evaluation candidate with
unauthenticated source and incomplete host-tool closure; no base admission inferred.
The first-handoff packet now records exact candidate identity, root/consumer boundary,
missing owner deliverables and an offline byte-preservation walkthrough. Local
round-trip and rejection results are retained in docs/evidence/or-04/attempt-01.json.
OR-04 is pending userland selection/license/closure and matching pkg-mgr acceptance;
central source-profile coordination also remains open. No sibling execution or edits.

2026-09-06: Cam reviewed the first-handoff preparation packet; exact document
digest and review scope are recorded in docs/evidence/or-04/maintainer-review.json.
The owner-selection, license/closure and matching consumer gates above remain pending.

2026-09-06: OR-05 prerequisite source/API evaluation compares Python-TUF 7.0.0
with tough. Python-TUF is proposed for the first host experiment; no dependency
selected/installed and no real-signature test claimed. See TUF-EVALUATION.md and
docs/evidence/or-05/PLAN.md. Inspection identified the wall-clock/trusted-time gap
and the need for exact crypto/transitive pins and isolated offline provisioning.
Next independent local step is dependency closure/authentication review followed by
explicit provisioning and the planned real-signature fixture. OR-04 owner gates remain.

2026-09-06: OR-05 now has a pinned optional Python-TUF host environment and ten
passing real-Ed25519 public-Updater cases. Six wheel hashes match PyPI HTTPS metadata;
independent publisher signature/attestation verification is not claimed. Installation
was explicit/offline into work/tuf-venv; no global/runtime auto-install. Dependency
metadata/licenses, failed attempts, public fixture records and results are retained
in docs/evidence/or-05/RESULTS.md. No test private keys were written to Git/disk.
Next local coverage: delegation/exhaustion and actual process restart, before owner
trusted-time/durable-state integration. OR-04 admission/closure and central owner
gates remain pending; no authenticated source publication or native acceptance.

2026-09-06: OR-05 host suite now passes 15 cases, including signed delegation scope,
case-sensitive denial and actual separate-process restart rollback rejection.
Exhaustion characterization exposes an integration gap: delegation cap returns None,
and root-rotation cap can yield partial-update success. Neither satisfies the planned
named exhaustion rejection. Results and child/public metadata are retained under
docs/evidence/or-05/signatures-03.txt and public-fixtures-extension. No library internals,
production trust adapter, dependency, sibling implementation or standard changed.
Next: resolve strict exhaustion semantics with the consumer contract before claiming
eligibility; trusted-time, interrupted state and backup recovery remain unimplemented.

2026-09-06: OR-05 optional host suite passes 22 tests. A test-only conservative
top-level profile rejects reached root budgets (including exact-boundary/cached
history) and any declared delegations before target download. It uses supported
public APIs and retains verified cache advances on failure. See
 docs/contracts/TUF-TOP-LEVEL-PROFILE.md and signatures-04.txt under OR-05 evidence.
This is a restricted proposal, not general consumer acceptance or fresh eligibility.
Next owner decision is restricted-profile adoption versus richer upstream exhaustion
reporting; trusted-time and interrupted-state/backup recovery remain separate gates.

2026-09-06: optional TUF suite passes 26 host cases. Actual SIGKILL before/after
timestamp replacement preserves the appropriate old/new floor; restart/retry checks
compare exact retained bytes. Stale-backup and invalid-history controls demonstrate
that upstream cache fallback can accept older metadata after history is lost. These
are characterization passes, not origins recovery acceptance. Evidence is retained
in signatures-05.txt/public-fixtures-recovery with child inputs and cache snapshots.
Fresh eligibility remains unavailable pending pkg-mgr-owned durable version/time
recovery authority; the restricted top-level probe does not close that gap.

2026-09-06: optional TUF host suite passes 33 cases. The test-only top-level profile
now requires explicit UTC interval/floor inputs, rejects absent/invalid/regressed
time before effects, checks every authenticated top-level expiry against the upper
bound, and rechecks clock/window consistency before returning. Late denial retains
verified cache bytes without a successful path result. Evidence: signatures-06.txt
and public-fixtures-time. This tests input policy, not clock provenance or durable
anti-rollback authority. Those consumer gates and OR-04 owner admission remain open.

2026-09-06: optional TUF suite passes 38 host tests. Synthetic signed targets now
round-trip through actual origins init/put/verify/get, including identical retry.
Changed bytes between verified download and store admission reject without object
publication. Signed target size >16 MiB or missing canonical SHA-256 rejects before
payload fetch. See signatures-07.txt/public-fixtures-store and OR-05 RESULTS.
This is local byte-path evidence; actual base/closure admission, owner-integrated
consumer policy and durable recovery remain pending. No pkg-mgr code was invoked.

2026-09-06: ADP-07 owner-side rc1 review is recorded in docs/STANDARDS-RC1-REVIEW.md
and its 177 clause/case dispositions. Current release pins/vendor bytes remain
unchanged; the candidate is unpublished and not adopted as a release. No sibling
implementation or post-R1 feature was changed. Independent review, manuals, complete
provenance, source-profile coordination, durable trust recovery and deployment
qualification remain routed to existing OR-02/04/05/06/08. Review validation and exact
inputs are retained under docs/evidence/standards-rc1-review.

2026-09-06: source-store(1) mdoc reference added for the existing host fixture, with
isolated positive/rejection examples and explicit limits/recovery. Manual evidence
is under docs/evidence/source-store-manual. Host lint/render/lookup and author
inspection remain distinct from independent reader and packaged-target acceptance
(OR-08). Runtime, immutable pins and sibling repositories remain unchanged.

2026-09-06: OR-03/05/08 local coverage follow-up maps 57 discovered tests to 30
requirements/gaps in docs/test-coverage.json. The ordinary gate checks mapping drift.
Three bounded extended cases add seeded byte round trips, malformed identities and
repeated cooperating writers; four available Python/shell combinations pass the
16-case store suite. Evidence freshness, schedules (not activated), failure triage
and host limits are documented in docs/TESTING.md. Results and dependency follow-up
are retained under docs/evidence/coverage; no runtime/pin/sibling change occurred.
Remaining milestone gates: central source/consumer agreement, userland source closure,
pkg-mgr durable time/recovery authority, actual pilot operator inputs, unavailable
host/target qualification and independent reviewer/security-contact decisions.

2026-09-07: native desktop POC feasibility prepared at the maintainer's request.
The 58-entry research matrix covers core applications, common terminal tools,
Wayland utilities, dependency candidates and alternatives. Proposed core is
labwc + foot + Firefox; Quickshell follows toolkit readiness. All target witnesses
are NOT RUN and all builds wait for native NVIDIA readiness plus owner/source gates.
No initial X11/Xwayland; content creation and optional screen-sharing/media stacks
are outside the first POC. Exact donor/reference text and retrieval failures are
retained under docs/evidence/desktop-poc. No source archives or executable recipes were imported; dependencies, services,
builds, release pins and sibling implementations remain unchanged. Next is
owner review of the GPU gate and native ABI/input/render/network/browser requirements;
research data itself grants no build or base-admission authority.


2026-09-07: the accepted native desktop pool now has 12 shared preparation/handoff
stories and 58 package stories under OR-08 in ROADMAP. Each package maps to its creator
URL and retained donor reference, a scoped track and specific feature audit; common
acceptance covers upstream authentication, minimal patches, complete sources, native
witnesses and supported option ON/OFF tests. No upstream switch is asserted solely
from the desired feature list. SOURCE-RECORDS remains the same unimplemented draft.

Read-only pkg-mgr inspection confirms reusable Make/shell phases, advisory evidence,
explicit dependency records and preflight foundations. Its current roadmap defers
general options/resolution; resolved origins option pairs do not implement that
feature engine. The source/options proposal routes those gaps to owner agreement.
Validation and exact dirty inputs are recorded in docs/evidence/desktop-roadmap.
All new stories remain planned and all candidate builds remain blocked on NVIDIA
and their owner/source gates. No recipes/archives/builds, sibling edits, immutable
pin/evidence changes or admission occurred. Next actionable local work is D02/D03
upstream-release and patch dossiers for foot/labwc/Firefox and their selected closure,
plus D04's concrete feature-contract handoff; D01 needs graphics/userland decisions.


2026-09-07: continued D02/D03/D04 research for foot/labwc/Firefox is retained in
DESKTOP-CORE-SOURCES.md and docs/evidence/desktop-core-sources. Fixed source revisions
confirm labwc Xwayland disable and Firefox Wayland-only toolkit choices; foot exposes
text/terminfo/accounting controls but auto-detects systemd metadata. FreeBSD Gecko
still declares X dependencies; five sampled patches have research dispositions only.
Source archive authentication, full dependency closure and native security remain open.
Mozilla's listed ~774M source archive exceeds the unchanged 16 MiB store fixture.
No archives were downloaded, patches applied, packages built or releases repinned.
Network DNS failures and one missing donor-license URL are retained, with successful
read-only retries/license resolution; public donor API value lines are explicitly
redacted with original-response hashes. Next local research is D05 dependency-source
expansion and D04's inert feature handoff. Every build remains NVIDIA/owner-gated.


2026-09-07: Coding v0.2.0 simplicity extension SE-01–SE-05 adopted prospectively
for first-party new/changed design, code, tooling and process. Four documents plus
SHA256SUMS copied to docs/vendor/standards-review/drafts/coding-v0.2.0 after verifying
source hashes and canonical commit 049fa158c1b9e799c799a0713a418601d4885c2e.
Manifest: 8c3d8095acc9b6283a5f6970bc4ce6e7e4646a04fb759f8cf2940ed494cbeff8.
AGENTS, CONTRIBUTING's substantial-change questions and DEVELOPMENT now reference
the local snapshot; existing snapshot checking is reused. No released pin, prior
vendor/approval byte, sibling implementation or runtime changed. Initial complexity
triage is in ROADMAP under existing OR work. Evidence: docs/evidence/simplicity-adoption.
Next real D04 design change must record the scoped SE assessment; independent review
and implementation-wide conformance remain unclaimed. No new small-fix ceremony.

2026-10-04: maintainer clarified vanilla upstream Origins plus explicit user-maintained
patch overlays, embedded payload choices and separate performance/cache controls.
Recorded in BASE-PACKAGES, TRUST-OVERLAYS, FIRST-HANDOFF and OR-04-B01/B02/B03,
OR-07-B01. Dash's current owner lock still names the same unpatched 0.5.13.5 reference
and not-authenticated source status. Userland native session work has progressed;
this is separate from base/source admission. Evidence: docs/evidence/base-preparation.
Next: OR-04-B01 upstream authentication/license and source/SDK/generator dossier,
then real option mappings for selected Toybox applets. No runtime, source pin,
sibling, package build, cache service or implicit base replacement changed.


2026-10-04: headless base Q&A selection completed and recorded in BASE-PACKAGES;
PROJECT and existing ROADMAP now route provider/closure, included toolchain, encrypted
persistent/rescue, native network/services and selected update-policy work. Normal
base includes dash/Zsh, selected Toybox, Helix, rg/fd/fzf/bat, curl/SSH/doas and
LLVM/Clang/Rust/build tools. Rescue stays smaller without compilers. Git is an
approved dependency only when required; archive/diagnostic capabilities included,
packet capture optional. Encryption immediate, hardware-assisted unlock later;
Ethernet/Wi-Fi/IPv6 intended as supported, with explicit early-image gaps.
Security updates automatic, ordinary updates approval, no automatic reboot; known-
good offline recovery required. No exact secure DNS provider (Google excluded),
filesystem/encryption/time/logging/scheduler/pager/diagnostic implementation is
selected from the Q&A alone. Evidence: docs/evidence/base-selection. All package
admission, source closure/native integration and independent release gates remain.
Next is source/provider research under OR-04-B01/B04/B05 and image-owner requirements,
not another round of membership approval. No sibling/runtime/pin/package build change.

2026-10-04: vanilla dash source dossier advanced under OR-04-B01/B02. Existing
0.5.13.5 archive identity agrees with Debian descriptor and pinned pkgsrc checksums;
upstream Git configure.ac/COPYING match, without trusted signature verification.
Bounded inert inspection records actual controls and GPL signal-generator/output
terms. Proposed no-libedit does not inherit Gentoo's JOBS coupling; pkgsrc platform
patches are not selected. Existing store round trip preserves exact archive bytes.
Evidence: docs/evidence/dash-dossier. Authentication, full license/maintenance and
native SDK/generator/consumer agreement remain open; no native build/admission,
sibling change, historical evidence mutation or released/source pin change.
Next: independently trusted authentication and closure handoff, then Toybox mappings.

2026-10-04: continued first base source preparation through the next OR-04 gate.
Upstream dash signed SHA512 verifies with the observed kernel-keyring Herbert Xu
fingerprint; checksum mutation rejects, missing-key and Debian observations retained.
Trust bootstrap/authority is not automatically adopted. Toybox0.8.14 archive agrees
with fixed Gentoo hashes;33 command mappings, real controls and Bash/host-generator/
ambient-library closure are recorded. Existing six-app reference remains separate.
Per-file identities/header/marker review preserves license exceptions and unknowns.
Current userland matched SDK-08 and sealed ABI23/24/lab work supersede historical
not-run leads; those bounded adapted profiles are not a general vanilla package SDK.
Evidence: docs/evidence/base-closure. OR-04 package handoff/build/admission is now
blocked on source-authority bootstrap, full license disposition and affected-owner
agreement on real target/SDK/recipe/materialization/review inputs. See FIRST-HANDOFF's
known/missing table. Further inert research can proceed, but no fabricated recipe,
reviewer or SDK digest, sibling edit, runtime/build/pin/admission change was made.

2026-10-19: local v1 package-authoring design and first definitions implemented at
maintainer request. PACKAGE-TREE defines physical layout and reuses source.kv,
Make/shell and existing source-record semantics. packages/base/dash/0.5.13.5 and
packages/base/toybox/0.8.14 contain unexecuted recipes, existing source pins, license
text and explicit config/payload choices. Ordinary gate now syntax/lints phase
text only; no Make metadata inspection or package-code execution. One ShellCheck
empty-assignment warning was corrected with an explicit quoted empty value and
retained as failed evidence. Evidence: docs/evidence/package-tree-v1.
Local authoring design is concrete; no shared source profile, source enrollment,
SDK/consumer acceptance or native readiness is claimed. Extract/test remain explicit
blocked phases; no configure/build/stage, sibling edit or release-pin change.
Next is owner integration of these real draft inputs and the exact SDK/generator/
source/test closure before the first private build; membership Q&A is not reopened.

2026-10-19: first recipe drafts gained 13 synthetic host phase tests. Recording tools
stand in for configure/build commands; private synthetic payload/notices exercise
stage behavior. Controls cover blocked extract/test, phase/arity/work/stage/docs/
parallel input rejection, distinct generator/target env, no inherited cross-prefix,
regular multicall payload and notices, tool exit 37 propagation and retained partial
stage/unrelated state. No upstream source, compiler, native target or sibling code
was executed. Metadata inspection stays syntax-only; the synthetic execution suite
is separately labelled in the ordinary gate. Evidence: docs/evidence/recipe-controls.
Next: bind real source trust/intake and SDK/consumer/native oracles using the concrete
package files; this does not fabricate owner acceptance or lift any build gate.

2026-10-19: dash handoff advanced through bounded real host extraction. The new
research helper reuses stdlib gzip/tarfile and source-store descriptor primitives,
accepts only the fixed source pin and writes a fresh private source tree after
full preflight. Twelve host negative/failure tests and real 79-file byte comparison
are retained. Source authority remains unconfirmed despite refreshed valid upstream
signature/tamper control. Current keyring revision and exact proposed enrollment
scope are documented. The corrected ABI23 SDK's 571 sealed files and eight tools
match; its native application recipe still consumes prebuilt dash/CRT/libc inputs.
Blocked for real package execution/admission on independently confirmed signer
bootstrap and affected-owner source-level SDK/adaptation/generator/consumer inputs.
See DASH-INTAKE and docs/evidence/dash-intake. No package code, compiler, target or
sibling implementation ran; no source/standards pin, native grant or recipe gate
was changed. No host LLVM absence or old SDK not-run record is used as a blocker.
