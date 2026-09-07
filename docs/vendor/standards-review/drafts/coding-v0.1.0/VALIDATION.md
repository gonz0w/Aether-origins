# Draft validation — 2026-09-05

Scope: this draft's original host-side teaching examples and configurations. No sibling
source, native image, ABI, language migration, release acceptance or consumer pin was
changed or tested. No new tool packages were installed for this work.

## Tool observations

| Tool | Observed host version |
| --- | --- |
| C compiler | Apple clang 21.0.0, clang-2100.3.20.102, arm64 macOS host |
| C formatter | Apple clang-format 21.0.0, clang-2100.3.20.102, selected through xcrun |
| Rust | rustc 1.98.0, commit 88d9e12ae; Rust 2021 pilot edition |
| Rust formatter/linter | rustfmt 1.9.0-stable; Clippy 0.1.98 |
| Zig | 0.16.0 |
| Shell analysis | ShellCheck 0.11.0, sh profile |
| Python | 3.14.7 |
| Make | GNU Make 3.81 on macOS; no BSD make claim |

These observations are not consumer toolchain pins. Owners must review the exact
supported versions, targets and configurations before adoption or publication.

## Demonstrated checks

- Python: nine boundary vectors and 21 invalid type/range cases. Both the example
  and checker fit the profile's 79-column source target.
- C: nine boundary vectors with the declared warning set; host AddressSanitizer and
  UndefinedBehaviorSanitizer execution; a compiled wraparound mutation rejected by
  the range oracle. Compiler failure cannot satisfy that negative control.
- Rust: nine vectors in a test, rustfmt check and selected Clippy checks on an offline,
  dependency-free temporary crate. No unsafe/FFI behavior is exercised by this fixture.
- Zig: format check and nine vectors in both Debug and ReleaseSafe. No native allocator,
  interrupt or ReleaseFast qualification is implied.
- Shell: syntax, eight argument-preservation cases and empty argv; literal wildcard,
  command-looking and newline data; no canary side effect. ShellCheck accepts the good
  script and detects SC2068 in the isolated unquoted-argument control.
- Make: explicit shell syntax phase on the host implementation, with recipe tabs intact.
- Candidate C/Rust formatter and ShellCheck configurations are accepted by the tools.
- Missing-tool controls: the normal mode reports NOT RUN; --require-tools and
  --sanitizers fail when their required tools are absent. No fallback download occurs.

All tool outputs and caches are temporary and owned by this check. The standards root
runner includes the pilot and still checks existing release manifests, Hearth contrast
and local file links. The complete repository run passed those checks, including
all three existing release inventories and 217 local Markdown file destinations.
Optional documentation Mermaid rendering is a separate checker;
its absence on the normal PATH does not establish diagram rendering coverage here.

## Pending review

Owner review of the proposed rules, selected CERT mapping, formatter choices and
suppression/migration policy remains pending. Real compiler/target matrices, unsafe
contracts, dependency/resource budgets, static-analysis coverage and source adoption
belong to their owning tasks. Python has no mandated formatter beyond editor/profile
conventions in this pilot. No global C/Rust/Zig language choice is changed.

Publishing requires the shared immutable-release process and explicit consumer adoption.
Formatting, host tests and a small corpus cannot establish full secure-code conformance.
