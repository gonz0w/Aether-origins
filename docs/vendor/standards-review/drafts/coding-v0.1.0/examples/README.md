# Offline coding examples

The examples are original, host-side teaching fixtures. They are not native kernel,
service or package implementations. The shared arithmetic exercise models a fictional
unsigned 32-bit field range and allocates no buffer; it establishes bounds only.

| Example | Contract demonstrated |
| --- | --- |
| [C](range.c) | Check remaining capacity before overflow; nine boundary cases |
| [Rust](range.rs) | Safe typed arithmetic with short-circuit validation; same boundaries |
| [Zig](range.zig) | Explicit range validation independent of a safety trap; Debug/ReleaseSafe tests |
| [Python](range.py) | Validate types/ranges before arithmetic, including bool exclusion |
| [Shell](arguments.sh) | Preserve arguments and use a fixed printf format |
| [Make](Makefile) | Literal recipe tab and explicit sh syntax-check phase |
| [Bad patterns](BAD-PATTERNS.md) | Explanations and a bounded deliberately broken control |

From the repository root:

```sh
python3 drafts/coding-v0.1.0/conformance/check.py
python3 drafts/coding-v0.1.0/conformance/check.py --require-tools --sanitizers
```

The first command prints which optional tools ran or were unavailable. The second
requires all example tools and host C sanitizer support. Missing/failed tools do not
count as success in that mode. Compiler outputs and tool caches are kept under
an owned temporary directory; checks do not fetch packages or change sibling code.
The C mutation must compile and then fail the boundary oracle. ShellCheck also receives
an isolated unquoted-argument control and must identify its quoting diagnostic.

These examples do not exercise every coding rule, Rust unsafe/FFI contracts, Zig
allocator cleanup, native build modes, all shell/make implementations or target ABI.
The [validation record](../VALIDATION.md) distinguishes those limits from checks run.
