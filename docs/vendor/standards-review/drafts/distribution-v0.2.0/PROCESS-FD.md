# Native script process and descriptor proposal

Proposed PD-01–PD-12, userland UL-037, 2026-09-05. Unreleased extension to
[Distribution PX](../../distribution/v0.1.0/POSIX.md), coordinated with
[console/TTY](CONSOLE-TTY.md) and [evidence](EVIDENCE.md). Not owner-reviewed,
accepted, implemented or a new ABI allocation. The pending
[review record](PROCESS-FD-REVIEW.json) names unresolved decisions; it contains
no reviewer sign-off. The [source/evidence snapshot](PROCESS-FD-SOURCES.json)
identifies inspected bytes without making builds depend on sibling trees.

## Problem, existing mechanisms and ownership

Dash 0.5.13.5 now has a pinned Clang/musl Linux-reference build, twelve script
outcomes, nine process/descriptor witness outcomes and twenty injected fallback
comparisons. These are distinct, bounded reference suites, not native shell
execution. Userland owns their exact artifacts and implementation task status.

The inspected kernel-owned launch and channel profiles already provide bounded
executable selection, copied argv/env, retained outcomes and explicit endpoint
transfer. Launch is not exec replacement or fork; supervisor observation/reclaim
is not parent wait/reap. The byte channel has bounded nonblocking transfer and
EOF/EPIPE, but no duplicate endpoints, implicit inheritance, blocking/wakeup or
SIGPIPE. Its consuming close helps clarify one mechanism's lifetime semantics;
it does not define all future POSIX close behavior. Existing native-memory,
I/O and sys-init supervision profiles keep their own contracts and exclusions.
These observations describe the hashed source snapshot, not ongoing acceptance.

PD-01. Propose userland ownership of the POSIX facade's process, descriptor and
namespace semantics and end-to-end tests. Aether owns native authority, execution,
memory, IPC and enforcement. Sys-init owns bootstrap, session/service policy and
supervision; pkg-mgr produces inert identified artifacts and metadata. Concrete
runtime service placement and implementation owners remain a blocking review
choice. Do not prescribe a global POSIX server or import ambient root authority.
No syscall/register/grant values, envelope formats or kernel quotas are assigned
by this draft.

PD-02. Every operation binds to the actual caller, resource and generation.
An integer PID, FD, pathname, UID, package digest or supplied handle value alone
conveys no native authority. Process creation and exec carry an explicit bounded
inheritance policy: child authority cannot exceed what the parent can delegate
under the admitted policy. Separate executable selection, namespace access,
endpoint access and child control. Specify supervisor-stop interaction and reject
stale/foreign identities before effects. Kernel generation limits remain effective;
POSIX-facing identifier reuse must not revive stale native grants.

## First useful workload and bounds

PD-03. Review in two slices. Slice A consumes the existing launch/channel profile
with independently built helpers and explicit endpoint transfer, testing exact
arguments, data, EOF/EPIPE, denial, cleanup and reuse. It is a mechanism-consumer
checkpoint and does not pass the script-shell tier. Slice B runs the pinned dash
candidate from a script, executes an external helper, redirects a file, performs
a finite pipeline and substitution, and reaps every child. It must also exercise
failed exec, denied redirection, early reader exit and inherited-FD rejection.
A builtin-only prompt is insufficient.

For Slice B, propose a declared capacity of at least four simultaneous processes
(shell plus a three-stage pipeline) and descriptor indices 0–15 available per
process, including dash's internal saves at >=10. These are review proposals,
not promises that existing two-slot/eight-FD fixtures meet them. Owners must
specify actual process/FD/open-file/endpoint/queue/memory/argument/path limits and
exhaustion errors before accepting the profile. A bounded implementation can
reject deeper nesting or larger workloads honestly. Preserve current native
memory limits until measured shell working sets justify a reviewed change;
ELF file size or segment totals do not establish parsing/fork peak memory.

Start with an explicit immutable executable namespace and bounded writable
scratch. Review path lookup, cwd, modes and symlink policy, and label any narrowed
path subset as adapted. Do not invent a competing package layout or installer.
Production login, dynamic linking, threads, SMP correctness, unrestricted VFS,
long here-documents and interactive jobs are outside this first review scope;
these exclusions do not remove requirements needed by the admitted script.

## Process state, replacement and lifetime

PD-04. Fork supplies distinct return values/identities and copied application
state, including stack, heap and TLS, while inherited descriptors refer to the
appropriate shared open-file/endpoint state. Child writes to private program
memory cannot mutate the parent's copy. Descriptor flags are per-descriptor;
open-file offsets/status flags are shared as declared below. Reserve bounded
child resources and authority bindings before publication; failure leaves no
child, spent generation or partial inherited table exposed to the caller.
Any resource accounting that intentionally differs requires explicit review.

Dash also uses a distinct vfork assembly path. Before enabling it, either supply
its required suspension/address-space/exec/exit behavior or document and test a
reviewed alternative. A launch-only factory does not supply copied shell parser
state. The reference vfork/_exit case proves neither sharing nor suspension.

PD-05. Exec validates authority and copies bounded argv/env and image/namespace
inputs before its commit point. Successful exec replaces the current image,
retains the process relationship/identity required by the facade, closes CLOEXEC
descriptors and retains only allowed descriptors and grants. No pointer to old
application memory survives as a startup input. Failure returns the declared
error while preserving the caller's runnable image, cwd, descriptors, flags,
offsets, identity and child relationships. It cannot spend a child slot as though
it were launch. Specify cancellation/fault handling before/after commit.
Dash's ENOEXEC fallback through /bin/sh needs a separately tested namespace policy.

PD-06. Parent wait distinguishes live children, exited children and no matching
child. Retain each outcome until the authorized parent consumes it once; a
second reap fails rather than fabricating status. Define normal exit, fault and
signal termination mappings, WNOHANG, interrupted wait, wakeup and SIGCHLD ordering.
Sys-init's repeatable supervisor observation and administrative reclaim remain
distinct operations. Define parent exit, orphan disposition, supervisor death,
stop and descendant/endpoint cleanup; ownership cannot become ambiguous when a
parent or supervisor disappears. Admission/cleanup must be generation-specific.

## Descriptors, paths and pipes

PD-07. Separate descriptor flags (including CLOEXEC), shared open-file state
(offset/access/status flags), endpoint references and namespace authority.
Duplication allocates the declared lowest available index at or above its minimum;
replacement validates the source before consuming the destination, with explicit
old==new behavior. Close of one alias leaves other aliases live. Forked tables
retain shared offsets/status but independent descriptor flags. Failures preserve
existing descriptors and release all newly reserved slots/references.

PD-08. Required CLOEXEC/NONBLOCK creation must set flags before descriptors become
observable to an exec-capable peer. Prefer atomic native operations. A sequential
fallback requires reviewed exclusion/synchronization or explicit refusal; checking
setter errors alone is not atomicity. Unsupported and denied flag requests cannot
return a usable descriptor missing requested flags. For pipe-pair setup, publish
both descriptors only after complete success; failure leaves the caller's output
array and existing table unchanged. Distinguish authority failure, exhaustion,
invalid request and unsupported feature without activating unsafe libc fallbacks.

PD-09. Path-based open and executable lookup operate inside delegated namespace
authority. Validate path/input bounds, modes and access before creation/truncation;
failed redirection cannot truncate another file, publish an unauthorized handle or
consume bytes. A successfully duplicated file shares offset; a separate open has
its own offset. Define regular-file read/write/seek, cwd and directory enumeration
needed by the admitted script. Account lookup, UID views and umask cannot bypass
native permissions. Wider identity policy remains a separate owner decision.

PD-10. Define finite pipe capacity, atomic-write bound, ordering, partial transfer,
blocking/wakeup and nonblocking results. Empty with a live writer differs from
drained with no writer. Closing the last writer permits buffered drain then EOF;
closing the last reader produces EPIPE and the reviewed SIGPIPE behavior. Count
all aliases and inherited endpoints when deciding last-reference transitions.
No unread data is overwritten. Validate accessible buffer ranges before effects;
interruption/denial distinguishes no transfer from an accepted prefix. Closing,
exit and failed child setup release references exactly once. The existing
nonblocking byte channel is evidence for a mechanism, not proof of this clause.

## Libc adaptation gates and acceptance

PD-11. Audit enclosing libc control flow as well as raw operation errors. Musl
fork's mask helpers ignore raw mask failures; returning ENOSYS is insufficient
if fork proceeds without required protection. Its child reset uses set_tid_address
and real TLS/thread identity. Its x86-64 vfork and cancellation assembly require
separate transport review. Dash wait3 and the reference waitpid use different
libc wrappers around wait4; neither result proves threaded cancellation support.
Musl close maps EINTR to success: retaining that mapping requires a consuming
native close, or a checked adaptation with explicit retry/FD-reuse semantics.

The UL-036 candidate checks fallback setters and rolls back new descriptors, but
assumes raw close consumes them and does not prevent concurrent exec races.
It is not adopted or approved by this draft. Declare exact errno/side-effect
contracts for setters and cleanup before native integration. Do not hide an
unsupported required operation behind a successful stub.

PD-12. Acceptance binds exact producer/consumer artifacts, source/patch/tool
hashes, native profile, resource limits, commands and positive/rejection oracles.
Use the following owner-executed cases; missing prerequisites, timeout and boot
failure cannot stand in for the required rejection. Do not sum reference case
counts into a native compatibility claim.

| Case | Required positive and semantic negative evidence | Current reference / remaining gap |
| --- | --- | --- |
| PFD-01 | Independently built launch/channel helpers; copied args, exact bytes, EOF/EPIPE, failed-transfer retention and stale-grant denial | Existing owner contract; fresh userland consumer pending Slice A |
| PFD-02 | Fork private global/TLS/heap state plus shared file offsets/status; reopen control fails sharing oracle | UL-035 reference; native fork/authority and exhaustion pending |
| PFD-03 | Exec retains allowed handles, applies CLOEXEC, preserves caller on failure; leaked-flag control rejected | UL-034/035 reference uses explicit emulator exec; direct native replacement pending |
| PFD-04 | Child status/reap/ECHILD, interrupted wait, parent loss and supervisor-stop cleanup | UL-035 status/reap only; interruption/orphan policy pending |
| PFD-05 | Dup/minimum index/replacement and one-free-slot pipe exhaustion rollback | UL-034/035 bounded reference; native FD service pending |
| PFD-06 | Setter denial preserves caller state and cleans allocations; concurrent exec sees no flag gap | UL-036 injected reference; close-failure/concurrency and native cases pending |
| PFD-07 | Ordered pipe bytes, alias-dependent EOF, early-reader EPIPE, buffer denial and interrupted partial transfer | UL-034/035 reference; blocking, signals and native inheritance pending |
| PFD-08 | Script external helper, file redirection, finite pipeline/substitution and cleanup under declared limits | UL-034 reference; native Slice B pending, not TTY acceptance |

## Review, migration and sources

Affected owners review PD-01–PD-12 and named exclusions before acceptance.
Resolve implementation placement, numeric resource bounds, vfork strategy,
namespace scope, atomic flag policy, signal-mask/close semantics and orphan policy.
Use the pending record for actual reviews; authoring and integrity checks supply
no approval. Implementation tasks remain in owning repositories.

No released bytes, registered manifests, consumer pins or existing kernel
profiles change. A reviewed new release must include migration/exception guidance
and exact integration evidence before explicit adoption by consumer tasks.
Drafts are not live build inputs. Tests remain in the owning userland/kernel
repositories; standards checks require no sibling checkout or runtime execution.

Source navigation (hashed in the snapshot):
[userland dash audit](../../../Aether-userland/docs/research/DASH-0.5.13.5.md),
[musl paths](../../../Aether-userland/docs/research/MUSL-PROCESS-FD.md),
[fallback experiment](../../../Aether-userland/experiments/descriptor-fallback/README.md),
[kernel launch](../../../aether/docs/NATIVE-LAUNCH.md),
[kernel channel](../../../aether/docs/NATIVE-CHANNEL.md),
[sys-init coverage](../../../sys-init/docs/NATIVE-COVERAGE.md).
These are navigation, not accepted API dependencies or automatically verified
current claims. [Contribution process](../../CONTRIBUTING.md) governs promotion.
