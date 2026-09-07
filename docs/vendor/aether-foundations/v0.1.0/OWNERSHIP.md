# Ownership and authority

## Responsibility boundaries

| Area | Accountable project | Shared coordination |
| --- | --- | --- |
| Kernel objects, grants, task/memory lifetime, IPC and loading mechanisms | Aether | Consumers specify required behavior; kernel owner defines exact native ABI |
| Bootstrap, service definitions, readiness, ordering, supervision and recovery policy | sys-init | Package evidence and kernel mechanisms are inputs, not lifecycle policy |
| Recipes, source/artifact identity, package records, installation and trust policy | pkg-mgr | Userland chooses base membership; sys-init owns activation |
| Base-package evaluation, SDK/libc experiments and end-to-end TTY acceptance | Aether-userland | POSIX adapters and runtime service ownership require explicit agreement |
| Shared contracts, versioned distribution and cross-project catalog | Aether-standards | Affected implementation owners review interface changes |

O-01. Implementations MUST preserve this separation. Shared documentation does not
assign an implementation language or transfer subsystem ownership. Work crossing
an interface MUST name the producer, consumer, required semantics, missing
facilities and acceptance witness. Unassigned POSIX process/FD/VFS/TTY services
remain unassigned until explicitly agreed.

O-02. Package dependencies, service dependencies and capability relationships
MUST remain distinct. Names, paths, hashes, numeric IDs, package metadata and
POSIX identity MUST NOT by themselves confer native authority. POSIX translation
MUST preserve delegated authority, including lookup and inheritance boundaries.

O-03. Required authority and policy restrictions MUST be checked at the enforcing
boundary before effects are exposed. A user-space wrapper or metadata validator
is not an enforcement boundary against a caller that can bypass it. Failure of a
required restriction MUST reject the operation; weaker supported modes MUST be
explicitly labelled and MUST NOT satisfy strict-mode requirements.

O-04. Mutable resource authority MUST have an explicit owner. Delegation MUST NOT
widen rights or scope beyond its source. Each native interface MUST distinguish
handle closure, revocation, termination, mapping cleanup and resource reclamation.
Stale references MUST NOT gain access through reuse. Memory exposed to another
protection domain requires completed mapping/reference cleanup and zeroing.
Device and cross-core work require their own quiescence evidence; a timeout or
request acknowledgment alone does not establish it.

O-05. Keep complex policy in scoped user-space services when practical. A service's
placement or implementation language MUST NOT be represented as proof that it is
outside the trusted computing base. State which property relies on firmware,
bootloader, kernel instances, supervisor, filesystem or display service. User
fault containment is distinct from kernel-instance compromise containment.

These requirements preserve existing constraints, not claims that all future
POSIX, storage, device or distributed operations have implementations.
