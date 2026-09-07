# Shared engineering rules

## CE-01 — Purpose and boundaries

Each component MUST have a clear responsibility, owned state and explicit interfaces.
Implement current requirements or documented design constraints. New abstractions,
options, compatibility layers, daemons and frameworks need a concrete use case and
reviewable cost. Prefer composition when it preserves useful boundaries; do not split
code solely to meet arbitrary function/file length targets. Duplication may be simpler
than an abstraction joining unrelated responsibilities. Avoid speculative extensibility.

## CE-02 — Ownership and lifetime

Interfaces MUST state ownership of allocations, handles, descriptors, mappings and
borrowed buffers; validity duration; transfer points; and cleanup on success, failure
and cancellation. Distinguish requested effects from observed completion. A buffer
range check does not establish pointer validity, lifetime, authorization or stability
against concurrent mutation. Mutable state has one clear owner or a documented
synchronization protocol. Avoid hidden mutable globals and ambient privileged access.

## CE-03 — Bounds and arithmetic

Validate untrusted types, encodings, ranges, counts and resource limits before use.
Check addition/multiplication and narrowing conversions before allocation, indexing,
copying or serializing. Bound queues, recursion, retries and input-driven work; document
full/exhausted behavior. Intentional modular arithmetic requires explicit types and
rationale and MUST NOT accidentally control an unchecked size or authority decision.
Do not treat a debug assertion as validation of attacker-controlled input.

## CE-04 — Errors and cleanup

Handle meaningful error returns, including partial I/O and interrupted operations.
State remaining ownership and partial effects. Preserve error identity across layers;
never silently turn unsupported semantics into success. Cleanup MUST follow actual
acquisitions and not destroy resources that were never owned. Report cleanup failure
without erasing the original failure. Keep failure paths testable and avoid error
handling that itself requires unbounded allocation or an unavailable logging service.
Panic/abort is reserved for a documented invariant or fatal boundary, not routine
malformed input. Assertions may express internal invariants and test expectations.

## CE-05 — Authority and untrusted input

Validate rights, object identity/generation and scope at the enforcing boundary;
metadata, path names and prior checks do not grant authority. Keep unsafe parsing,
privileged operations, FFI, assembly and device access narrow and reviewed. For path
operations, define link/type handling and use available atomic or handle-relative
mechanisms to avoid check/use races. Do not invent target support for such primitives.
Avoid interpreting data as code, command syntax or a format string. Cryptography and
entropy require vetted implementations and explicit trust policy; do not replace them
with custom designs to reduce dependency count. Omit secrets and usable grants from logs.

## CE-06 — Concurrency and execution context

Document lock order, synchronization, atomic ordering, object reclamation and cancellation.
Specify whether calls may block, allocate, re-enter or run in an interrupt/signal context.
Use the language/platform memory model; volatile is not a substitute for synchronization.
Reference counting alone does not prove safe concurrent access or eliminate cycles.
Do not hold a lock across an unbounded callback or blocking action without a reviewed
protocol. Hardware barriers, MMIO and cross-core behavior remain architecture-owned.

## CE-07 — Interfaces and representation

Specify units, sizes, error/partial-result behavior and supported versions. Wire/disk
formats MUST define byte order, lengths, reserved fields and bounds explicitly; do not
serialize native structure padding or rely on compiler enum layout. FFI needs agreed
calling convention, alignment, lifetimes, ownership and panic/unwind behavior. Keep
internal representations private where useful. Unsupported versions must follow the
owning contract's explicit rejection or adaptation policy, not guessed compatibility.

## CE-08 — Readable source and change scope

Use descriptive names and language idioms; centralize constants that represent one
contract without creating unrelated global configuration. Comments explain rationale,
invariants, units and non-obvious constraints. Public interfaces link their reference
contract. Avoid dead code, unexplained cleverness and comment blocks that merely
translate statements into prose. Separate mechanical formatting from behavior changes.
Preserve upstream style and generated-file provenance. Keep changes small enough to
review against their requirements and tests.

## CE-09 — Evidence and exceptions

Security, resource and performance claims need direct evidence for the claimed target.
Optimization MUST preserve correctness and include comparable workload measurements.
Lint/format success is not security proof. Review deliberate unsafe operations, warning
suppressions and deviations with scope, reason, owner and follow-up; do not blanket-disable
checks to make a build pass. Follow the shared [testing draft](../testing-v0.1.0/README.md)
and [documentation draft](../documentation-v0.1.0/README.md) when adopted.
