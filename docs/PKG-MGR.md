# Package-manager compatibility plan

Design target, not a working origins adapter. pkg-mgr remains the implementation
owner. The [input receipt](evidence/setup/input-identities.json) identifies reviewed
local contracts; sibling links are navigation, not build dependencies.

| pkg-mgr surface | Origins responsibility and acceptance |
| --- | --- |
| Shell/Make recipes and ordered phases | Supply pinned recipe/source/patch/helper inputs compatible with mk/pkg.mk and mk/phase.sh; no replacement build engine |
| Source verification and distfiles | Deliver exact verified bytes to an explicit private cache; no hidden build-time fetch or executing metadata |
| Host/target, options and dependency evidence | Bind complete build inputs and required features; reject mismatched/unsupported targets, do not relabel host binaries |
| Staging, manifests, permissions and package records | Preserve owner formats and evidence; pkg-mgr generates records after its build/stage validation |
| world, dependencies, reverse dependencies and orphan reports | Repository metadata provides inputs; local selection/state authority stays with pkg-mgr |
| Update preflight and retained private-root replacement | Exact old/new recipe/release identities; stale inputs fail; no repository-triggered mutation or cleanup |
| Import/recovery and existing binary formats | Preserve existing owner interfaces; binary publication is deferred here |
| Configuration preservation, pending transactions and uncertainty | Distribution cannot bypass local guards, claim completion or overwrite local intent |
| Future native install, deletion, generations/rollback/GC | Track as owner-planned capabilities, not implemented origins support; versioned integration and explicit scope required |
| Boot/service handoff | Preserve current owner protocols; source admission does not authorize boot selection, service start or capabilities |
| CLI inspection and future metadata website | Inert bounded records; Hearth for first-party output; preserve machine contracts |

Current references: [architecture](../../Aether/pkg-mgr/docs/ARCHITECTURE.md),
[CLI](../../Aether/pkg-mgr/docs/CLI.md), [state](../../Aether/pkg-mgr/docs/PACKAGE-STATE.md),
[replacement](../../Aether/pkg-mgr/docs/REPLACEMENT-POLICY.md),
[distribution](../../Aether/pkg-mgr/docs/DISTRIBUTION.md).

Before each handoff: identify producer/consumer revisions and required capabilities,
freeze input hashes, define positive/semantic rejection oracles and preserve old
formats. Run origins checks plus affected pkg-mgr fixtures in its owning work.
Unknown required features fail explicitly. Repository manifests must not duplicate
the installed-state database or claim authenticity from descriptive hash metadata.


The desktop [source/options proposal](contracts/DESKTOP-SOURCE-OPTIONS.md) and
[OR-08 stories](../.planning/ROADMAP.md) separate existing recipe/state foundations
from owner-planned generalized feature resolution. The current origins resolved
option pairs are not a USE-style option definition or solver, and current pkg-mgr
advisory evidence must not be described as complete feature-variant binding.
