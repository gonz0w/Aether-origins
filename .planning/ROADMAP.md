# Roadmap

Status labels: setup complete, planned, blocked or accepted with linked evidence.
No runtime milestone is complete at initialization.

| ID | Work | Acceptance |
| --- | --- | --- |
| OR-01 | Project setup | Standard planning/docs, offline pins/checks, base scope, integration and deployment plans; validation recorded in STATE |
| OR-02 | Trust and source contracts | Threat model reviewed; inert bounded records, package identity, closure, overlay rules, trust bootstrap/time/recovery specified; shared ownership proposal reviewed in Aether-standards |
| OR-03 | Local source store | Private filesystem prototype; exact-byte admission, no overwrite, path/type/size limits, corruption/conflict/interruption controls; no WORM claim |
| OR-04 | First base-source handoff | Userland owner-approved candidate and exact input closure; pkg-mgr consumes from private cache with positive/rejection tests; offline tutorial; host/native evidence distinguished |
| OR-05 | Authenticated publication | Evaluated/pinned TUF dependency; real signature, unauthorized signer, rollback, freeze, mix-and-match, rotation and missing-tool tests; durable trust/time contract and restart evidence |
| OR-06 | Homelab pilot | Actual guest/storage versions and endpoints selected; isolated intake and publisher, static read service, least-privilege credentials, restore and interrupted-publication tests on Proxmox |
| OR-07 | Explicit overlay pilot | Base/overlay snapshots pinned, replacement allowlist and expected-base digest; transitive/core override and conflicting-provider rejection; pkg-mgr consumer witness |
| OR-08 | Base expansion and release | Userland admission/license review per package; independently reviewed critical changes, real security contact, incident/revocation and backup recovery drill, release authorization |

Optional later: metadata website generated from inert authenticated records,
additional recipes after explicit scope expansion, witnessed transparency,
additional storage backends. Binary publication needs a separately opened milestone.

OR-02 may proceed before homelab details are known. Deployment requires the actual
operator inputs in docs/HOMELAB.md. Native pkg-mgr acceptance waits for its owners;
local origins work need not wait for kernel readiness.

OR-02: local contract draft and [review packet](../docs/contracts/OR-02-REVIEW.md)
prepared 2026-09-06. Maintainer review of the local draft is recorded; central ownership review and
remaining consumer schemas are pending;
this is not milestone acceptance. Local OR-03 object fixtures may proceed.

OR-03: host fixture implemented with [contract](../docs/contracts/LOCAL-STORE.md)
and [validation plan](../docs/evidence/or-03/PLAN.md). Current host results are in
STATE; no authenticated publication, native or independent review acceptance.

OR-04: [first-handoff preparation](../docs/contracts/FIRST-HANDOFF.md) records the
existing dash evaluation pin and concrete owner/closure gaps. Local source-store
round-trip evidence does not complete first base-source handoff acceptance.

OR-05: [implementation evaluation](../docs/contracts/TUF-EVALUATION.md) and a
real-signature host fixture now uses six pinned wheels and passes 38 cases.
Explicit exhaustion, trusted time, durable recovery and owner-integrated consumer
acceptance remain pending; host characterization is not milestone completion.

OR-08 research extension, 2026-09-07: [native desktop POC feasibility](../docs/research/DESKTOP-POC.md)
records terminal/browser/Wayland candidates and source references without admitting
packages or changing earlier milestones. Candidate builds are NVIDIA-gated by the
maintainer; native display readiness does not imply compositor/render/runtime/network
or browser acceptance. Research remains separate from the current base queue.
