# Package/service integration proposal

Status: candidate semantics, consolidated 2026-09-05 from sys-init BG-027 and
pkg-mgr SERVICE-HANDOFF. This is the canonical shared proposal for their next
interface review. PS identifiers are preserved. No descriptor syntax, path, CLI,
wire protocol, live installer or production transaction is selected here.

The baseline [ownership](../OWNERSHIP.md) and [state rules](../INTERFACES.md) apply
independently. sys-init remains descriptor/lifecycle owner, pkg-mgr remains
artifact/record/trust owner, operator/distribution policy owns enablement choices,
and Aether enforces runtime grants. Adoption of this proposal is not API acceptance.

## Candidate contract

| ID | Requirement to agree and test |
| --- | --- |
| PS-01 | Bind stable service ID to package ID/revision, descriptor path/digest and schema version. Permit multiple services per package; reject duplicate ownership. Renames/transfers need explicit migration. |
| PS-02 | Bind executable identity, target architecture/runtime ABI, structured arguments/environment, cwd and prerequisites. Hash identity does not establish mode, launchability or grants. |
| PS-03 | Declare service kind, typed dependencies, readiness/stop requirements and bounded restart policy. Parsing/validation executes no package hooks. Exact semantics remain sys-init-owned. |
| PS-04 | Resource/dependency declarations are authority requests resolved through operator policy and native grants, never capabilities serialized as package data. |
| PS-05 | Choose a bounded inert format; reject malformed/duplicate/unknown semantic fields and unsupported versions. Descriptive extensions need explicit namespace rules. Do not extend existing package formats implicitly. |
| PS-06 | Report structural validity, package binding, graph validity, target support and policy eligibility separately. Bind results to exact bytes, graph, target and policy; recheck before publication/activation. |
| PS-07 | Validate vendor definitions together with local overrides and enablement generation. Conflicts block selection and preserve previous valid state. Preserve explicit operator intent during upgrade. |
| PS-08 | Queries distinguish installed, selected and running revisions; owner, enablement source, effective graph, pending actions and results. Unknown observations are not stopped; restart-needed is not failure. |
| PS-09 | Prepare an inspectable operation plan binding old/candidate package and definition generations, graph/policy inputs, live actions and recovery obligations. Install authorization does not include restart authorization. |
| PS-10 | Define authoritative records, writer coordination, publication/durability ordering, reconciliation and deduplication lifetime before implementation. Do not promise an atomic cross-project transaction or exactly-once external effects. |
| PS-11 | Provide shared inert-validation and lifecycle-failure fixtures with separate assertions for package evidence, selected definition, enablement, runtime observation and operation result. Fake instances remain model evidence. |

## Operation and failure cases to preserve

| Operation | Proposed behavior |
| --- | --- |
| Stage/validate | No selection, enablement or runtime effects; malformed candidates leave prior state intact |
| Install/register | Record/publish accepted ownership and definition state; no implicit enable/start/reload/restart |
| Apply defaults | Separate policy action with provenance; explicit operator choices win and upgrades do not reapply presets |
| Enable/disable | Change future automatic activation policy, not current execution; exact dependency/explicit-start/mask behavior still needs agreement |
| Start | Separate authorization; resolve target and grants, then wait for defined readiness; unsupported launch fails honestly |
| Upgrade without live action | Distinguish new selection from old running instance and pending restart; retain its required executable/libraries/helpers or defer/refuse |
| Reload/restart | Require supported completion semantics; restart stops/reclaims then launches fresh. Failed new readiness is not restoration of the old service |
| Rollback | Select only compatible artifacts/configuration, then reconcile runtime separately; irreversible data migrations may require intervention |
| Remove | Preflight reverse dependencies and actual instances; refuse unresolved running/unknown state until an explicit safe stop/retention plan exists |
| Purge/rename/transfer | Separate authorized migration; preserve local data and disable intent by default |

Disable is not yet defined as a universal prohibition on explicit or dependency
activation. Retention includes more than an open executable. An orphan package
report is not permission to remove a service or its data.

## Interruption observations required by PS-10

| Boundary | Required observation |
| --- | --- |
| Before publication | Old state accepted; candidate unselected |
| Package published, service selection incomplete | Pending reconciliation; mismatched/unvalidated activation inhibited |
| New definition selected, action undispatched | New selection and old/no instance separately visible |
| Action dispatched, reply lost | Query/reconcile actual operation and instance; otherwise unknown, never blindly repeat |
| Action fails | Preserve operation failure and actual runtime state; only supported explicit compensation |

## PS-11 fixture checklist and open work

Test multiple services, duplicate ownership, wrong descriptor digest, inert
shell-shaped values, unknown schema/control field, missing dependencies/cycles,
preserved disable intent, conflicting overrides, unsupported ABI, changed candidate
or policy after validation, unsupported executable modes, old running revision,
readiness failure, lost reply, blocked removal and incompatible data rollback.

sys-init BG-035–BG-037 retain schema, publication and enablement work; BG-039 owns
layout, BG-031 durability, BG-032/033 native mechanisms, and BG-050 request/replay
semantics. pkg-mgr's existing byte formats, exit codes and private-root limitations
remain authoritative. General target loading and running-artifact retention must
be agreed with Aether. These are review gates, not a new assignment or completed
backlog. Original research snapshots are listed in [provenance](../PROVENANCE.md).
