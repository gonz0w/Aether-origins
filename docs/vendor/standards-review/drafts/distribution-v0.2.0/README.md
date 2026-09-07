# Distribution v0.2.0 — unreleased review draft

Status: maintainer-approved on 2026-09-05; unreleased. The maintainer approved
all current drafts in this task. See the [approval record](../../docs/APPROVALS.md)
for the exact content inventory and scope. Implementation evidence, independent
verification, release assembly and consumer adoption remain separate obligations.
Original work is BSD-2-Clause under the [licensing policy](../../docs/LICENSING.md).
This directory extends the [immutable v0.1.0 profile](../../distribution/v0.1.0/README.md);
it is not yet a complete replacement release and has no consumer pin.

| Draft | Review purpose |
| --- | --- |
| [Console and TTY](CONSOLE-TTY.md) | Ownership, stream lifetime, modes, cancellation and recovery |
| [Compatibility and evidence](EVIDENCE.md) | Separate behavior, verification, evidence and adoption claims |
| [Process and descriptors](PROCESS-FD.md) | Script workload, authority, fork/exec/wait, FD/pipe atomicity and pending owner review |
| [Memory review](MEMORY-REVIEW.md) | Route the existing anonymous-memory proposal into reviewable cases |
| [Acceptance cases](examples/cases.json) | Offline observations for contract consistency, not a runtime emulator |

Run `python3 tools/check.py` from the repository root. Python is optional development
tooling, not a prescribed implementation language or target dependency. The draft
checker validates synthetic records and rejects contradictory observations. It
cannot prove that a kernel, terminal or reviewer actually did the described work.

Before release: affected owners review named clauses and exclusions, owner tasks
supply real positive/negative evidence, unresolved profile choices are resolved or
explicitly excluded, and migration notes describe exact old/new pins. Assemble a
complete new release with source/licensing metadata and hashes only afterward.
Consumer tasks decide and perform adoption; this standards task changes no siblings.
No new syscall numbers, device addresses, binary envelopes or native quotas are
allocated here. Those remain domain-owned.
