# OR-02 ownership and source-profile review packet

2026-09-06: prepared locally, not submitted or approved. Original work:
SPDX-License-Identifier: BSD-2-Clause. Acceptance remains in the project
[roadmap](../../.planning/ROADMAP.md); this packet is a review aid, not another backlog.

## Proposed shared decision

Request Aether-standards coordinate a source-distribution profile and register
Aether-origins as collection/source-retention/publisher implementation owner.
Foundations v0.1.0 currently assigns recipes, source/artifact identity and trust
policy to pkg-mgr. This proposal splits collection publication from consumption;
it does not transfer pkg-mgr's execution, local trust/state or installation authority.
Only a reviewed central revision and explicit consumer adoption can amend that split.
Do not modify immutable vendor files or present this packet as central acceptance.

| Participant | Requested decision and acceptance witness |
| --- | --- |
| Aether-standards | Review ownership split, source-profile routing and compatibility with Foundations O-01, I-01/02/06 and E-01/05; record actual central review/revision |
| pkg-mgr | Agree source adapter, SDK/profile and release-map formats, strict structured eligibility, durable trust/time state, private-cache boundaries and positive/rejection consumer evidence |
| Aether-userland | Supply owner-approved base candidate, exact command/provider selection, host/target needs and base-selection evidence format |
| sys-init | Confirm source collection gives no activation authority; any later lifecycle handoff stays under its existing contract |
| Aether | No native mechanism/ABI change proposed; exact native support remains owner-witnessed and separate from host fixtures |
| Maintainer and independent reviewer | Review threat assumptions, source/license admission and recovery policy; later choose real signing/time/deployment policy, without treating author checks as independent review |

Review [source records](SOURCE-RECORDS.md), [trust and overlays](TRUST-OVERLAYS.md),
the existing [threat model](../SECURITY-DESIGN.md) and [planned oracles](../evidence/or-02/PLAN.md).
Resolve whether the initial record/resource bounds fit the first owner-selected
closure. Finalize SDK/evidence/target/release-map and selection schemas with consumers;
opaque references deliberately cannot satisfy strict admission yet. Review recipe
control, upstream compromise, stolen publisher credentials, hostile mirrors,
rollback/time uncertainty, path races and powerful hypervisor/storage administrators.

Record reviewer identity, date, exact reviewed file digests, findings, disposition
and matching owner revisions. No reviewer, owner acceptance or release authorization
is supplied by this packet. No message to another project has been sent.

## Work that remains local

OR-02 is a draft, not accepted. Local schema refinement and OR-03's private object
fixture can continue while owner review is pending. OR-03 should first specify and
test byte admission/read, file/path/type limits, no overwrite, identical retry,
conflicting writers, corruption and interrupted writes. It must neither extract
archives nor claim authenticated releases, WORM storage, native support or client
acceptance. Cross-project adapters wait for matching owner contracts in OR-04.

Current pkg-mgr references were read only: docs/ARCHITECTURE.md and
 docs/DISTRIBUTION.md in the sibling checkout. Their exact dirty bytes are included
in the local validation input receipt. The remaining integration surfaces use the
existing setup references in [compatibility plan](../PKG-MGR.md); these older
references must be refreshed before an actual consumer implementation.
