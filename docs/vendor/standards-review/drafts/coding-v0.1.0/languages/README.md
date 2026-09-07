# Language profiles

The shared rules apply across languages; idiomatic presentation remains language-specific.
Do not impose C conventions on Rust or Zig, or select a new language through this draft.
Each owner declares compiler/interpreter version, language edition, target ABI, build
modes, warning/lint selection and actual host/native support before adoption.

- [C](C.md): selected CERT review mapping and bounded first-party C subset.
- [Rust](RUST.md): safe interfaces, unsafe contracts, panic and allocation policy.
- [Zig](ZIG.md): explicit allocation/errors, safety checks and native boundaries.
- [POSIX shell and make](SHELL-MAKE.md): quoting, phases, status and portability.
- [Python tooling](PYTHON.md): simple host tooling and explicit process/file behavior.

The reference examples choose C17, Rust 2021 and a bounded unsigned 32-bit range
exercise. These are pilot choices, not new ABI allocations or retroactive language
requirements for consumers. Tested tools are recorded in [Validation](../VALIDATION.md).
Future language profiles require owner review rather than inferred permission to
introduce another runtime or build dependency.
