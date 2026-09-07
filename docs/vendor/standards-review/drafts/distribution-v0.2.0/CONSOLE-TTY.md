# Console and TTY boundary proposal

Proposed CT-01–CT-12. Extends Distribution v0.1.0 TX/PX/ID/OB requirements;
[Experience](../../experience/v0.1.0/README.md) and published interfaces are unchanged.
The initial review scope is one local console and one foreground session. Multiple
seats, remote login, graphics acceleration and production authentication are not
implied. Fixed native byte-stream evidence alone does not establish any TTY tier.

## Owners and admission

CT-01. Aether owns device access and native enforcement. A userland console service
owns ordinary device input/output and its buffers; a userland TTY component owns
line discipline and terminal state. Sys-init owns service/session admission,
supervision and recovery policy. Pkg-mgr supplies inert artifacts and configuration.
These responsibilities may share a user-space process if reviewed; they must retain
explicit authority boundaries. Neither a process ID, descriptor, service name nor
package digest grants device or session control. Review exact implementations in
the owning tasks, not here.

CT-02. Admission binds device/stream rights to the actual holder, resource and
instance generation. Input consumption, output production, mode changes, foreground
selection and recovery takeover are distinct permissions. Declare exclusive or
shared ownership and transfer/revocation completion. Denied operations have no
partial effects. Replacement cannot reuse a stale grant, buffered input or mode
snapshot. Do not map a device to every application to make console access work.

## Streams, completion and cancellation

CT-03. A stream profile declares byte/event capacity, maximum transfer, ordering,
backpressure and blocking/nonblocking behavior. No unread accepted data is silently
overwritten. Successful partial transfer reports exactly the accepted prefix;
retry continues after it. Validate accessible ranges and current authority before
consuming bytes. Empty-open nonblocking input differs from drained input with all
producer rights closed. A consumer close refuses future delivery and has a defined
pending-data disposition. Specify endpoint references independently of descriptors;
closing one duplicate does not close a shared endpoint still held elsewhere.

CT-04. Separate acceptance into a transport buffer, device transmission and durable
completion. Terminal output acceptance is not persistence or proof of display.
Disconnect, timeout and cancellation distinguish no-effect, partial-effect and
unknown-effect results, with accepted byte counts when known. Do not blindly replay
output after a lost reply. Closing the console view must not implicitly stop an
unrelated service. A signal or stop request is not evidence of completed cleanup.

CT-05. Stdout, stderr, terminal control and diagnostic events retain distinct
identities until an explicitly authorized redirection/merge. Preserve application
bytes in raw transport. Escape untrusted bytes in human diagnostic fields, not
silently in application streams. Operator logs must not expose credentials, input
secrets or usable capability values. Emergency markers keep their existing bytes.

## Modes and sessions

CT-06. Publish the supported mode set and exact encoding, input translations,
echo behavior, canonical-line bound, special characters and raw read completion
rules. Unknown/unsupported modes reject without changing state; they never report
success as a no-op. Apply mode changes atomically against a named current revision
and authorized owner. Old-generation/revision requests cannot overwrite newer state.
The native owner specifies how this maps to a termios facade; no wire layout or
constant allocation is proposed here.

CT-07. Canonical mode defines when a complete line is delivered, editing/erase
behavior, overflow, echo and end-of-input handling. An EOF control character is
not an unconditional device disconnect; describe buffered-line and empty-line
cases. Raw mode preserves the profile's declared byte behavior. Invalid UTF-8,
combining/wide characters and invalid control sequences need explicit handling;
input identity and displayed width are separate concerns. Do not claim Unicode
editing based on ASCII tests.

CT-08. Foreground/session control requires explicit session authority. Define
background read/write policy, terminal ownership after exit, and disconnect
cleanup before enabling job control. Ctrl-C/Z signal delivery requires actual
process-group and stop/continue semantics. Until those exist, label cancellation
as a limited local operation and reject unsupported job-control requests. A
prompt and a running process do not establish a POSIX session or authenticated login.

CT-09. Bracketed paste, when supported, enters editable input and does not silently
execute embedded lines. Test framing, truncation and control-byte injection.
Fallback behavior must be documented and visible when terminal capabilities are
unknown; never claim safe paste from a byte-stream fixture. Normal help, keyboard
operation, narrow layouts and plain/ASCII/NO_COLOR behavior follow Experience.

## Restoration and failure

CT-10. Capture mode state with terminal identity, owner generation and revision
before temporary changes. Normal exit and handled cancellation restore only a
still-valid snapshot. A stale restore cannot overwrite a successor's settings.
Specify a recovery owner and tested reset path for uncatchable process death;
do not promise that a dying client can always restore itself. Revocation, retained
terminal status, mapping cleanup and reusable buffers need separate evidence.

CT-11. Loss of the ordinary console service leaves a bounded emergency diagnostic
path with known ownership. It must not become a generic application rendering or
authority bypass. Recovery takeover is explicitly authorized, generation-bound
and observable; do not infer administrative access from physical presence. Define
what happens to pending input, echo-disabled secrets and failed mode restoration.
Automatic replay of pre-crash input into a replacement shell is prohibited.

CT-12. Test each claimed tier separately: native bytes; console device transport;
TTY modes; session/job control; authenticated recovery. Required cases include
wrong/stale holder, full queue without data loss, partial write/cancel, EOF versus
empty-open, duplicate close, output separation, rejected mode preserving state,
raw/canonical boundaries, background access, stale restoration, disconnect and
console death during cleanup. Retain an enforcement-disabled or contradictory
control. Real device/emulator and PTY evidence is required for their respective
claims; offline consistency cases alone cannot promote a tier.

## Open owner decisions before acceptance

- Console device and delegated I/O mechanism; device failure/partial-transmit oracle.
- Exact queue/line limits and overflow response; blocking and wakeup behavior.
- Initial mode/encoding subset and facade error mapping.
- Session/process-group authority and allowed recovery takeover.
- Mode revision/restore mechanism and disposition of queued data on disconnect.

Review with [the owner-review template](../../templates/owner-review.json).
Implementation, target tests and consumer adoption occur in separate owner tasks.
