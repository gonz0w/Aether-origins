# Rust profile

## CR-01 — Safe interfaces and errors

Prefer safe Rust for ordinary code and safe public wrappers around necessary unsafe
operations. State ownership, borrowing and concurrency guarantees. Use Result/Option
for expected failure/absence. Production unwrap/expect and panic need a documented
invariant or deliberate fatal boundary; test assertions are appropriate. Declare panic
strategy, allocation failure behavior and no_std/allocator requirements per component.
Do not assume memory safety implies authority safety, deadlock freedom or bounded memory.

## CR-02 — Unsafe and FFI

Each unsafe block/function/trait implementation MUST explain its safety obligations
and why callers/implementation uphold them, including validity, initialization,
alignment, aliasing, lifetime and thread access where relevant. An unsafe keyword or
SAFETY comment alone proves nothing. Keep unsafe scope narrow and test the public
boundary. Define representation and unwind behavior at FFI; do not unwind across an
incompatible boundary or assume Rust layout is a wire ABI. Review Send/Sync promises.
Follow the versioned language Reference; the Rustonomicon is a supporting explanation.

## CR-03 — Cost and tools

Review clones, allocations, reference cycles, monomorphization and default dependency
features where resource budgets matter; measure before optimizing. Avoid introducing
async runtimes or trait frameworks without an actual need. Use rustfmt with an explicit
edition and reviewed Clippy selection. Do not enable all restriction/pedantic lints
indiscriminately or silence findings globally. The pilot uses Rust 2021, the
[rustfmt configuration](../configs/rustfmt.toml), default Clippy diagnostics and a
small extra selection in the checker. This does not set a consumer's minimum Rust version.
