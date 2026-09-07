# Changing shared standards

Start with README, the relevant pinned releases and docs/CATALOG.md. Keep changes
small enough to exercise with a concrete consumer. No runtime library, prescribed
implementation language or build-time network fetch is required by this repo.

1. Identify the problem, producer, consumers, implementation owners, existing
   contracts and compatibility constraints. Link the owning project's work IDs.
2. Draft the smallest behavior contract with bounds, authority, errors and
   failure examples. Mark proposed, accepted-for-experiment and implemented
   evidence separately. Keep unsettled choices out of baseline requirements.
3. Obtain affected-owner review before accepting changed interfaces. Record
   review scope and references; authoring a document is not review evidence.
4. Prepare a new version. Never edit pinned release bytes. Record source hashes,
   migration/exception guidance and the exact artifacts needed for acceptance.
5. Generate SHA256SUMS over every regular release file except SHA256SUMS, using
   sorted relative POSIX paths, SHA-256 hex, two spaces and LF. Reject symlinks.
   Existing pinned releases retain their original manifest ordering as well as bytes.
   Verify the complete inventory, offline examples and local links. For theme
   work also verify contrast and inspect the changed presentation.
6. Hand the reviewed release to each consumer's owning task for explicit adoption.
   That task updates its vendored release, lock and adoption notes, verifying the
   pin before executing its checker and preserving other pins. Do not make sibling
   changes from the standards task.
   Behavior changes require the affected implementation checks and integration
   witnesses. A documentation-only pin does not claim those tests ran.

Cross-project acceptance records should name release, affected owners, reviewed
requirements, evidence, exclusions and unresolved issues. Do not invent reviewer
sign-off. The initial Foundations consolidation was requested by the user;
its candidate package/service API still needs semantic review and fixtures.

The [gap assessment](docs/ASSESSMENT.md) is a design queue, not another task board.
Project backlogs and STATE files remain authoritative for implementation progress.
Original contributions use BSD-2-Clause under [the licensing policy](docs/LICENSING.md).
Contributors retain copyright. Third-party distribution review and an actual
security-reporting contact remain pre-publication requirements.

Unreleased work currently lives in [Distribution v0.2.0 draft](drafts/distribution-v0.2.0/README.md).
Use [review and compatibility templates](templates/README.md). Run
`python3 tools/check.py` before proposing distribution. Draft checks verify only
stated offline examples and record structure; they do not constitute owner review,
release acceptance or runtime evidence. Register a new release and its manifest
pin in tools/releases.json only through the reviewed versioning process. Existing
entries are stable release identities, not values to regenerate after a failure.

The [Documentation v0.1.0 draft](drafts/documentation-v0.1.0/README.md) proposes
a shared authoring and release-coverage process. Its [pilot](drafts/documentation-v0.1.0/examples/README.md)
is available for review; adopting its rules and documenting real interfaces remain
owning-task work. The normal checker reports missing optional renderers; use the
draft checker with `--render-required` to require both manual and diagram rendering.

The [Testing and Quality v0.1.0 draft](drafts/testing-v0.1.0/README.md) proposes
change-based development checks and [Aether-dist release gates](drafts/testing-v0.1.0/AETHER-DIST.md).
Its local checker evaluates synthetic records, including rejection of missing, stale,
wrong-layer and improperly waived evidence. Actual tests, CI and release decisions
belong to the [owning tasks](drafts/testing-v0.1.0/HANDOFF.md).

The [Coding and Design v0.1.0 draft](drafts/coding-v0.1.0/README.md) proposes
shared engineering rules and language-specific profiles. Review its
[adoption scope](drafts/coding-v0.1.0/ADOPTION.md) before applying configurations.
The normal checker runs available host examples and reports missing tools; the draft
checker with `--require-tools --sanitizers` requires the complete pilot tool set and
host C instrumentation. Neither check audits sibling code or accepts the draft.

## Approved draft baseline

The [2026-09-05 approval](docs/APPROVALS.md) accepts all four current draft profiles.
Do not request the same standards approval again. Preserve the approved file inventory;
substantive follow-up changes require an identifiable new revision and scoped review.
The approval does not invent independent reviewer records, native witnesses, completed
publication gates or consumer adoption. Prepare new complete release bundles with
source/approval provenance, compatible links, licenses, checksums and handoff notes;
existing published bytes and pins remain stable.
