# Coding and Design v0.1.0 — unreleased review draft

Status: maintainer-approved on 2026-09-05; unreleased. The maintainer approved
all current drafts in this task. See the [approval record](../../docs/APPROVALS.md)
for the exact content inventory and scope. Implementation evidence, independent
verification, release assembly and consumer adoption remain separate obligations.
Original work is BSD-2-Clause under the [licensing policy](../../docs/LICENSING.md).

| Document | Purpose |
| --- | --- |
| [Engineering rules](ENGINEERING.md) | Design, ownership, bounds, errors, concurrency and interfaces |
| [Dependencies and resources](DEPENDENCIES.md) | Justify complexity and measure cost |
| [Language profiles](languages/README.md) | C, Rust, Zig, POSIX shell/make and Python |
| [Formatting and tools](configs/README.md) | Small inspectable configurations, scope and tool identity |
| [Review and adoption](ADOPTION.md) | Change review, suppressions and owner handoffs |
| [Templates](templates/README.md) | Interface, dependency and exception review outlines |
| [Examples](examples/README.md) | Runnable boundary/quoting examples and bad-pattern explanations |
| [Validation](VALIDATION.md) | Actual host checks and remaining review |
| [Sources](SOURCES.md) | External references and existing shared contracts |

MUST identifies a requirement of this approved profile. SHOULD permits a documented scoped exception;
MAY is optional. These rules are original Aether requirements informed by established
references, not a claim of full CERT, MISRA, OpenBSD or other external conformance.
The C profile identifies a selected CERT review mapping; linked upstream changes do
not silently change Aether rules. Other languages use their own idioms and contracts.

Apply after explicit owner adoption to new/revised first-party source in the declared
scope. Preserve third-party style/notices, generated sources, immutable releases and
consumer pins. Do not reformat entire repositories as part of a behavior change.
Domain ABI, protocol, capability, smoke-marker and exit contracts remain authoritative.
This draft does not select replacement languages or require a shared runtime library.

From the repository root:

```sh
python3 tools/check.py
python3 drafts/coding-v0.1.0/conformance/check.py --require-tools --sanitizers
```

The normal checker runs available host tools and reports missing ones as NOT RUN.
The second command requires all listed example tools and host C address/undefined
behavior instrumentation. Checks never provision packages or access sibling checkouts.
Host examples and formatting cannot establish native runtime safety, complete static
analysis coverage or owner review. See the precise [validation scope](VALIDATION.md).
