# Provenance and migration scope

The user requested this consolidation and documentation updates in all four
projects. Reviewed current working files, excluding archived plans. Several trees
contain substantial existing work and Aether-userland has no Git repository;
HEAD is insufficient provenance. [sources.json](sources.json) records SHA-256
and byte-identical pre-migration snapshots. The `.txt` snapshots are historical
source evidence, not additional normative standards. Embedded relative paths and
status claims are preserved as captured and interpreted in their original repo.
They are not executable examples or a current-state index.

| Shared material | Origin | Destination / treatment |
| --- | --- | --- |
| Ownership, capability authority and policy separation | All four AGENTS/architecture docs; Aether COMPANION-PROJECTS | O-01–O-05; technical choices and exact ABI stay local |
| Explicit small interfaces, bounds, truthful unsupported results | Aether architecture; userland native handoff; sys-init R-01–R-18; pkg-mgr guidance | I-01–I-06; no state enum or wire-format migration |
| Local intent, package/service effects and recovery limits | pkg-mgr REPLACEMENT-POLICY; sys-init BG-027 | I-07–I-08; private-root algorithm remains local |
| Input pins, offline staging and scoped proof | All AGENTS; userland runtime/launch distinctions; sys-init TEST-STRATEGY | E-01–E-08; no new language or runtime dependency |
| Shared package/service proposal | sys-init PACKAGE-SERVICE-CONTRACT; pkg-mgr SERVICE-HANDOFF | Consolidated PS-01–PS-11 candidate; original research and evidence preserved |
| Runtime v0, native C proposal, native lifecycle and filesystem direction | Domain architecture/contract files | Cataloged, not promoted to a production distribution ABI |

Earlier package/service research says modes and implementations are absent; newer
local docs describe mode-aware records, retained replacement and a sys-init
lifecycle client. Those older observations remain historical in snapshots. The
shared proposal omits stale progress assertions. Consult each project's STATE
and current interface evidence before integration. The known older boot-pair vs
current module-set mismatch is recorded in the repository gap assessment.

New shared wording extracts the common constraints and makes requirement IDs
explicit. It does not elevate sys-init model acceptance, a consumer C proposal,
or a future filesystem direction into demonstrated target support. Future
cross-project edits belong in a new foundations version; exact implementation
contracts continue evolving under their existing owners.
