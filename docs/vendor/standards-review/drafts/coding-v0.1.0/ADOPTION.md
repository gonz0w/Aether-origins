# Review, checks and owner adoption

## CA-01 — Review alongside implementation

Changes MUST identify purpose, affected contracts, resource/authority implications,
relevant tests and documentation. Review ownership/lifetime, failure/cleanup and
concurrency before cosmetic details. Apply [development test stages](../testing-v0.1.0/DEVELOPMENT.md)
and [documentation requirements](../documentation-v0.1.0/README.md) once adopted.
Generated/AI-assisted code has the same review, provenance and evidence obligations.

Formatting/lint checks SHOULD run locally and before merge within the adopted scope.
Use non-mutating check mode in CI. Provision tools separately, pin reviewed versions,
and report missing required tools as blocked rather than passed. This standards checker
is an optional reference; owners may implement equivalent checks in their own tooling.

## CA-02 — Suppressions and migration

Record rule/tool, exact scope, rationale, owner, risk, tests and review milestone for
each deviation. Scope suppressions to the smallest practical region. Never use a
suppression to conceal a known authority, memory-lifetime or data-integrity defect.
Review baseline findings explicitly; adoption need not mass-reformat old code, but
security-relevant existing defects still need triage. Separate formatter-only changes
from behavior changes and retain generated-source/upstream exclusions.

## CA-03 — Pending owner handoffs

| Owner task | Proposed adoption work |
| --- | --- |
| Aether | Review Zig/native/assembly/FFI rules, build modes, allocator/interrupt/locking boundaries and kernel budgets |
| Aether-userland | Review C/Rust interfaces, libc/POSIX compatibility, compiler profiles and supported upstream exclusions |
| sys-init | Review actual implementation languages, ownership/error/concurrency rules and lifecycle resource budgets |
| pkg-mgr | Review shell/make portability, path/trust/transaction boundaries and dependency/helper decisions |
| Aether-dist (proposed) | Bind adopted profiles/toolchains and dependency/resource evidence into assembled release gates |
| Aether-standards | Maintain original profiles/configs/examples and publish only through reviewed immutable versioning |

Each handoff names the actual source revision, language/toolchain, adopted clauses,
files/exclusions, existing findings, exceptions, test evidence and reviewers. Current
sibling code/CI was not audited here. No sibling task, pin, language migration or
formatter rollout is performed by this draft. A reviewed complete release and explicit
consumer adoption are still needed; existing releases remain unchanged.
