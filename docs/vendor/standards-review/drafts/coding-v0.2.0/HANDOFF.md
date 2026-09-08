# Owner adoption handoff

This extension can be adopted now as an explicit, hash-pinned process snapshot.
It is not in the frozen rc1 kit or the 2026-09-05 four-profile approval receipt.
Do not replace a released pin with this draft or silently rewrite rc1.

In the owning repository's task:

1. Read the extension and verify its SHA256SUMS. Copy the four documents and
   manifest into the repository's established review-snapshot location. Record
   the manifest digest, source revision, date and unreleased status. No build
   should read the mutable sibling checkout.
2. Add the core principle to AGENTS.md or the project's equivalent guidance and
   link the local snapshot from its standards/development adoption record.
3. Add the three questions to the existing substantial-change review process.
   Retain ordinary small-fix workflows; do not introduce another review system.
4. Apply the rules to the next real design change. Record a scoped assessment of
   its responsibility, control flow, state, failure handling and complexity cost.
5. Triage existing complexity by delivery impact and risk. Put concrete findings
   in the existing backlog. No mass rewrite, unrequested feature removal or
   post-R1 implementation is part of process adoption.
6. Run existing documentation/process checks and affected behavior tests if code
   changed. Commit the scoped adoption; report actual gaps and evidence. Do not
   claim the entire implementation is simple or conformant from a policy update.

| Owner | First review focus |
| --- | --- |
| Aether | Kernel primitive/IPC/state complexity and the bootable-shell path; justify each service boundary and retained experimental mechanism. |
| Aether-userland | Small usable base, libc/application interfaces and duplicated compatibility paths. |
| sys-init | Essential boot/supervision/shutdown; keep shelved lifecycle machinery outside the active v1 design. |
| pkg-mgr | Clear package transactions, shell/helper boundaries, configuration and trust; avoid a general framework for a narrow operation. |
| Aether-dist | Direct composition/release orchestration, one authoritative record per concern and minimal operator steps. |
| Aether-installer | Clear install/recovery workflows and separation of presentation, planning and authorized effects. |
| Aether-origins | Source/trust responsibilities, inert metadata and justified dependency/daemon costs. |
| Aethersys.org | Static delivery, readable build tools and minimal contributor/publishing steps. |
| Aether-standards | Short requirements and reviews, reusable checks, one canonical source and proportionate evidence machinery. |

The shared adoption dashboard is a dated observation. Return local adoption paths,
manifest identity, commit, applied scope, checks and remaining work for its next
refresh; this handoff alone does not update any consumer's recorded status.
