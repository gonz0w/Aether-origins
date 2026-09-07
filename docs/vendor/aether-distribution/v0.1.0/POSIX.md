# POSIX compatibility and base scope

PX-01. Use POSIX.1-2024 as the documented source-compatibility reference. This is
an edition choice for requirements, not a certification claim or a promise of
Linux binary compatibility. Record each required interface/option as unsupported,
proposed, host-tested, target-tested or deliberately adapted, with source revision,
semantic differences and test evidence. Adapted behavior is not silently labelled
conforming. Never return success for an unsupported required operation.

PX-02. Initial tiers are C startup, script shell, interactive TTY, packaged base.
A tier passes only its enumerated consumer cases. Script tier covers exec and
failed exec, exit/wait/reap, inherited descriptors and close-on-exec, dup/shared
offsets, pipes/EOF/EPIPE, redirection and command substitution. Interactive tier
adds sessions/process groups, controlling terminal, canonical/raw/echo modes,
foreground selection, Ctrl-C/Z, stop/continue and terminal restoration.

PX-03. Userland owns the compatibility inventory and end-to-end tests. Propose
userland ownership of POSIX facade semantics; Aether owns native enforcement;
sys-init owns session/bootstrap supervision. Concrete process/FD/VFS/TTY service
implementation assignment requires affected-owner agreement before coding.
POSIX UID/path/process names never override native capability checks.

PX-04. Start with the existing musl probe, then a small system/recovery shell and
interactive Zsh. Providers/versions for utilities and terminal libraries remain
package evaluation decisions. A base manifest MUST list package/version/digest,
target profile, dependency closure, licenses, recovery role and executable tests.
Candidate names, host builds and static libraries do not establish base membership.

Acceptance: pipeline with early reader exit, failed exec without leaked children,
redirection permission failure, inherited-FD leak check, foreground/background
jobs and session disconnect cleanup. Publish a per-interface matrix; skipped or
absent native cases stay unsupported/proposed. Threads, networking and full POSIX
option groups need separately scoped acceptance. See [sources](SOURCES.md).
