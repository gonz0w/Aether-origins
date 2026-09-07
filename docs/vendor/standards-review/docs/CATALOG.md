# Standards and contract catalog

Maintained standards catalog; domain links are navigation, not live verification. Shared rules live here; exact implementation contracts retain
one domain owner. Links into siblings are local-checkout navigation, not build
inputs. Consumers use explicit pins for the applicable released profiles. Consult current
project STATE and evidence before relying on a mutable domain contract.

| Contract | Canonical location | Status / why it lives there |
| --- | --- | --- |
| Presentation and Hearth | [Experience](../experience/v0.1.0/README.md) | Existing immutable shared baseline |
| Full-screen Hearth TUI | [HT-01–HT-12](../drafts/experience-v0.2.0/TUI.md) | New unreleased extension; reusable visual and interaction rules from installer review |
| Ownership and capability constraints | [Foundations ownership](../foundations/v0.1.0/OWNERSHIP.md) | Shared baseline extracted from four projects |
| Interface/state/recovery rules | [Foundations interfaces](../foundations/v0.1.0/INTERFACES.md) | Shared constraints; exact enums/algorithms remain domain-owned |
| Build/input/evidence discipline | [Foundations evidence](../foundations/v0.1.0/EVIDENCE.md) | Shared baseline; no mandated language or production guarantee |
| Package/service integration | [PS-01–PS-11](../foundations/v0.1.0/proposals/PACKAGE-SERVICE.md) | Consolidated shared candidate; candidate syntax exists in Distribution v0.1.0; durable publication remains open |
| Native object, capability, IPC and memory ABI | [Aether architecture](../../Aether/docs/ARCHITECTURE.md) and its linked M2/M3 contracts | Implementation-coupled, bounded kernel profiles; no production ABI promotion |
| Native lifecycle v1 | [Aether lifecycle](../../Aether/.planning/M4-LIFECYCLE-V1.md), [sys-init acceptance](../../sys-init/docs/decisions/0001-lifecycle-v1-experiment.md) | Accepted bounded fixture with independent client evidence; not general POSIX/init |
| Boot image/module seam | [Aether companion contract](../../Aether/docs/COMPANION-PROJECTS.md), [five-artifact handoff](../../pkg-mgr/docs/BOOT-HANDOFF-V2.md), [legacy handoff](../../pkg-mgr/docs/AETHER-HANDOFF.md) | Five-artifact private-root transport has a consuming-kernel smoke/framebuffer witness; legacy v1 remains separate. General authenticated installation and durable activation remain open |
| Service runtime model | [R-01–R-18](../../sys-init/docs/specs/RUNTIME-V0.md), [decision 0002](../../sys-init/docs/decisions/0002-runtime-model-profile.md) | Accepted for deterministic model only; retries/graph policy remain sys-init-owned |
| Package records, binary format, replacement | [Package state](../../pkg-mgr/docs/PACKAGE-STATE.md), [binary transport](../../pkg-mgr/docs/BINARY-PACKAGE.md), [replacement](../../pkg-mgr/docs/REPLACEMENT-POLICY.md) | Tested private-root formats, parsers and recovery; do not fork here |
| Static C runtime and launch requirements | [C profile](../../Aether-userland/docs/C-RUNTIME-PROFILE.md), [native handoff](../../Aether-userland/docs/NATIVE-C-HANDOFF.md) | Broader consumer proposals; bounded native C/descriptor evidence is linked below, without promoting those fixture ABIs |
| Filesystem/boot layout | [sys-init layout research](../../sys-init/docs/research/BOOT-AND-LAYOUT.md), [Aether storage direction](../../Aether/docs/ARCHITECTURE.md#future-filesystem-service-direction) | Candidate paths and future storage direction; not an agreed distribution layout |
| Base packages and POSIX scope | [Userland backlog](../../Aether-userland/.planning/BACKLOG.md), [package research](../../Aether-userland/docs/research/PACKAGES.md) | Selection/requirements work; no finalized base-set or POSIX conformance claim |

A global catalog does not require moving every implementation spec. Promote an
exact shared interface into a new versioned standard when its affected owners
agree on semantics, compatibility and executable consumer tests. Until then,
link the authoritative document rather than maintain a competing copy.

The [Distribution v0.1.0 profile](../distribution/v0.1.0/README.md) now defines the recommended gaps as proposed contracts and offline cases. Runtime implementation is proceeding in explicitly scoped owner projects; existing domain protocols remain authoritative until a tested replacement is adopted.

Draft native-memory extension: [anonymous memory proposal](NATIVE-C-MEMORY.md),
userland UL-028 under UL-003/006/015. This is an unreleased review draft; existing
Distribution v0.1.0 and kernel-owned ABIs remain unchanged.

## Unreleased standards and current domain routing

The approved [post-R1 identity/session direction](POST-R1-IDENTITY.md) extends
roles, authentication, delegation and recovery planning through IAM-01–07.
Published identity/trust profiles remain unchanged; owner adoption is pending.

The approved [post-R1 storage/recovery direction](POST-R1-STORAGE-RECOVERY.md)
extends generation, migration and backup planning through STO-01–07. It preserves
the published persistence/layout profiles; native adoption remains pending.

The approved [post-R1 application-platform direction](POST-R1-APPLICATIONS.md)
extends SDK, POSIX and stability planning through APP-01–07 owner handoffs. It
does not revise published POSIX/native-C profiles or claim consumer adoption.

The maintainer approved the four draft profiles recorded in the approval receipt on 2026-09-05.
[Approval scope and content identity](APPROVALS.md) supersede earlier proposed/pending
standards-review wording. Runtime evidence and per-project adoption remain distinct.

- [Coding and Design v0.1.0 draft](../drafts/coding-v0.1.0/README.md): ownership,
  bounds, errors, concurrency, language profiles, dependency/resource decisions and
  candidate formatter configurations. Host examples do not certify sibling code.

- [Testing and Quality v0.1.0 draft](../drafts/testing-v0.1.0/README.md): development
  stages, test families, harness/evidence rules and [Aether-dist release gates](../drafts/testing-v0.1.0/AETHER-DIST.md).
  Synthetic policy checks only; target suites, CI and owner adoption remain pending.

- [Documentation v0.1.0 draft](../drafts/documentation-v0.1.0/README.md): writing,
  document organization, manuals, Mermaid, coverage inventory and release gates.
  Fictional pilot only; release theme/reader review and owner adoption remain pending.

- [Distribution v0.2.0 draft](../drafts/distribution-v0.2.0/README.md): console/TTY,
  compatibility/evidence, memory review and acceptance cases; no released pin.
- [Native descriptors](../../Aether-userland/docs/NATIVE-DESCRIPTORS.md),
  [kernel streams](../../Aether/docs/NATIVE-IO.md) and
  [native supervision](../../sys-init/docs/NATIVE-SUPERVISION.md): exact bounded
  domain contracts, not shared ABI allocations.
- [Review/report templates](../templates/README.md) and [licensing](LICENSING.md).

Implementation checkpoints are historical references. This catalog does not claim
that a sibling's mutable current state was checked. The offline runner deliberately
skips sibling/external navigation and never requires adjacent repositories.

Use `python3 tools/check.py` for the repository-wide offline checks, including
pinned manifests, contrast, draft observation cases, record templates and local
Markdown file destinations. Published release contents and existing consumer pins
are unchanged by these draft additions.

Process/descriptor extension: [PD-01–PD-12](../drafts/distribution-v0.2.0/PROCESS-FD.md),
with [pending owner review](../drafts/distribution-v0.2.0/PROCESS-FD-REVIEW.json).
Userland UL-037 consolidates pinned dash/process/fallback evidence and distinguishes
existing kernel launch/channel mechanisms from native POSIX shell requirements.
This is an unreleased proposal; no owner acceptance, ABI allocation or pin update.
