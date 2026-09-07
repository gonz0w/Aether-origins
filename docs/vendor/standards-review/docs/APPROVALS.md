# Maintainer approval — 2026-09-05

The project maintainer approved all current drafts in this task with the message:

> I approval all drafts

This is recorded as approval of the current standards content and stated defaults.
The [machine-readable receipt](approvals/2026-09-05-drafts.json) records the authority,
scope and SHA-256 identity of each approved file. The only draft edits made while
recording this decision update approval metadata and confirm the documentation default;
no new technical requirement is introduced by the receipt.

| Approved profile | Accepted scope |
| --- | --- |
| [Documentation v0.1.0](../drafts/documentation-v0.1.0/README.md) | STE-inspired writing, Diátaxis, Markdown/mdoc/Mermaid defaults, templates and documentation gates |
| [Testing and Quality v0.1.0](../drafts/testing-v0.1.0/README.md) | Development stages, test families, evidence/exception policy and Aether-dist release gates |
| [Coding and Design v0.1.0](../drafts/coding-v0.1.0/README.md) | Engineering rules, language profiles, configurations, dependency/resource policy and examples |
| [Distribution v0.2.0](../drafts/distribution-v0.2.0/README.md) | Console/TTY, evidence, process/FD and memory-review extensions, including the referenced anonymous-memory proposal |

This decision supersedes older proposed/pending **standards approval** wording in
these profiles and their dated validation/handoff notes. The recorded approval does
not imply that an independent reader walkthrough, a named implementation-owner
review, a target test or a consumer pin update took place. Those records retain their
actual status. It does not allocate unresolved native ABI details or certify synthetic
fixtures as product evidence. The existing immutable releases are unchanged.

## Release preparation

These are approved draft baselines, not newly published release artifacts. Work here
can now assemble complete new versioned bundles and adoption handoffs without repeating
the same maintainer approval request. Before registering new release pins:

1. Assemble each complete profile with its required baseline content and provenance;
   Distribution v0.2.0 currently contains extensions rather than a full replacement.
2. Resolve or explicitly scope remaining implementation choices; retain actual owner
   review/evidence status and declared exceptions. Do not fill pending records with
   invented signatures or results.
3. Finish applicable packaging, offline navigation, licensing, independent review and
   documentation theme/font/contrast evidence. Maintainer content approval is not a
   waiver of these checks.
4. Validate immutable file inventories, checksums and complete release checks, then
   record the new release identity and per-owner handoff requirements.
5. Each owning repository's task performs its own implementation and explicit adoption.
   No sibling changes, messages, uploads or publication actions are performed here.

The receipt binds the approved bytes, not the truth of external evidence. The offline
runner detects content drift in this approved baseline; do not regenerate its hashes
to conceal a substantive change. Preserve this receipt when preparing a later revision.
