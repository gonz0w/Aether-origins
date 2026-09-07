# Sources and adoption boundaries

Consulted 2026-09-05. External guides are informative references unless the local
profile explicitly states an original Aether requirement. We do not copy restricted
standards text or claim full compliance. Retain third-party terms for later imports.

- [CERT rule index](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/):
  selected identifiers mapped in the C profile; upstream editions/errata require review.
- [MISRA C mapping](https://misra.org.uk/app/uploads/2025/03/MISRA-C-2025-ADD5.pdf):
  critical-system review reference; no MISRA rule set or compliance process adopted.
- [OpenBSD style](https://man.openbsd.org/style.9): Unix presentation inspiration,
  not an assertion that our LLVM-derived configuration implements KNF exactly.
- [Rust Reference](https://doc.rust-lang.org/reference/),
  [Rustonomicon](https://doc.rust-lang.org/nomicon/),
  [rustfmt](https://github.com/rust-lang/rustfmt) and [Clippy](https://doc.rust-lang.org/clippy/):
  language behavior, unsafe reasoning and tools. Pin the consumer's applicable edition/version.
- [Zig reference](https://ziglang.org/documentation/0.16.0/): version matching the
  pilot tool; no requirement to upgrade consumers to this version.
- [ShellCheck](https://github.com/koalaman/shellcheck): sh diagnostics; execution on
  supported shells remains separate evidence.
- [PEP 8](https://peps.python.org/pep-0008/): Python presentation reference.
- [ClangFormat](https://clang.llvm.org/docs/ClangFormat.html): configuration/tool behavior.
- [Foundations](../../foundations/v0.1.0/README.md),
  [Experience commands](../../experience/v0.1.0/COMMANDS.md),
  [testing draft](../testing-v0.1.0/README.md) and
  [documentation draft](../documentation-v0.1.0/README.md): existing shared boundaries.

Historical guidance captured in Foundations already favors explicit capability/ownership
contracts, small Unix tools and justified dependencies. Those snapshots are provenance,
not proof of current implementation language or conformance in any sibling repository.
