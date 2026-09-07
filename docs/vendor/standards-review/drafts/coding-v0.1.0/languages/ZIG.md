# Zig profile

## CZ-01 — Allocation and errors

Pass allocators explicitly when allocation is part of an interface; state ownership
and failure behavior. Use defer/errdefer to pair cleanup with acquisition and review
partial setup paths. Handle expected failures through error unions/optionals instead
of unconditional panic or unreachable. Keep error sets useful to callers; do not discard
errors merely to match a simpler success-shaped API.

## CZ-02 — Bounds and low-level operations

Use slices where the length is meaningful, but still validate lifetime, bounds and
authority at trust boundaries. Check arithmetic before sizing/indexing; intentional
wrapping operations require context. Explain raw pointer casts, alignment assumptions,
undefined initialization, MMIO/volatile and FFI representation. An extern/packed
representation still needs an agreed ABI or explicit serialization contract.

Do not depend on runtime safety traps as ordinary malformed-input handling. Disabling
safety checks, including through build mode, MUST be reviewed with the affected
invariants, tests and target-specific evidence. A Debug test alone does not qualify
ReleaseFast or another mode with different safety behavior. Test each shipped mode.

## CZ-03 — Tool identity and presentation

Pin the Zig compiler and matching standard-library/reference version; do not infer
compatibility with a moving master reference. Use zig fmt without a competing house
formatter. Keep comptime/generic machinery justified by concrete requirements and
inspect its generated cost when relevant. The pilot tests a pure range function in
Debug and ReleaseSafe; it does not qualify a native kernel build mode or allocator.
