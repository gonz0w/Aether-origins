# Standards adoption

## Agent Temper workflow

[PROJECT.md](../PROJECT.md) adopts Agent Temper revision
`588698ff019fbde5bfc01f426c02af66c4987b6d` for repository workflow, with no selected
profiles and the existing ROADMAP as live work authority. The offline bundle's
[source record](../.agent-temper/SOURCE.md), [manifest](../.agent-temper/SHA256SUMS)
and BSD-3-Clause [license](../.agent-temper/LICENSE) preserve its identity and terms.
OR-09 records adoption acceptance. This adds no runtime dependency, changes no
shared Aether standard and supplies no package/native or independent acceptance.
The existing releases, approved drafts and local requirements below remain intact.

## Aether standards

Canonical shared rules: Aether-standards. This project adopts applicable ownership,
inert metadata, evidence and Hearth requirements for new work. Adoption is scoped
documentation/process, not runtime conformance or an amendment to the shared catalog.

Offline immutable releases under docs/vendor are pinned by the existing upstream
manifest identities in docs/standards.lock, experience.lock and distribution.lock:
Foundations v0.1.0, Experience v0.1.0 and Distribution v0.1.0 (proposed profile).
Run `sh tests/check.sh`; release bytes are checked before reference code executes.
Distribution TR principles inform source design; its binary contract is not silently
renamed to a source protocol. Coordinate a source profile in OR-02.

The offline reviewed snapshot at vendor/standards-review contains the approved
2026-09-05 draft receipt and its bound files, plus catalog/licensing/process context.
Its exact inventory is docs/standards-review.json. Content approval is recorded by
the canonical receipt; it is not a new immutable release or project reviewer sign-off.
Documentation uses Markdown, future manuals use mdoc and future diagrams Mermaid.
Coding/testing guidance applies to new work with bounded claims and actual evidence.
The coverage inventory retains draft review states; no full draft conformance claimed.

Shared changes belong in Aether-standards as reviewed revisions, never in a competing
policy here. Local formats/tests remain domain-owned. Initial outstanding adoption:
register origins ownership with affected projects, implement trust/storage consumers,
obtain independent reviews and qualify deployment. No safety exceptions are approved.
The OR-03 host CLI applies Hearth plain status rows, escaped diagnostics, help,
version and exit categories; raw get output remains payload bytes. No renderer
or website is adopted. Preserve upstream output and machine protocols.

## Coordinated rc1 review (ADP-07)

The [owner-side review](STANDARDS-RC1-REVIEW.md) records 177 clause/case dispositions,
compatibility findings, existing host evidence, justified scope exclusions and
remaining OR work. This is an unpublished review candidate, not a new release pin.
All existing immutable releases and review snapshots remain unchanged.


## Simplicity extension — local process adoption, 2026-09-07

Adopt [Coding v0.2.0 SE-01–SE-05](vendor/standards-review/drafts/coding-v0.2.0/SIMPLICITY.md)
prospectively for new/changed first-party design, code, tooling and process, following
[the local handoff](vendor/standards-review/drafts/coding-v0.2.0/HANDOFF.md).
The four documents and [SHA256SUMS](vendor/standards-review/drafts/coding-v0.2.0/SHA256SUMS)
are exact copies from Aether-standards revision
`049fa158c1b9e799c799a0713a418601d4885c2e`.
Manifest SHA-256: `8c3d8095acc9b6283a5f6970bc4ce6e7e4646a04fb759f8cf2940ed494cbeff8`.
Source files were verified against the manifest and that committed source revision.

This is an **unreleased, additive process snapshot**, outside the frozen rc1 kit and
2026-09-05 approval receipt. Released Foundations/Experience/Distribution pins,
previous vendor bytes and the reviewed Coding v0.1.0 baseline remain unchanged.
[standards-review.json](standards-review.json) extends the existing snapshot inventory;
ordinary offline checks hash every added file and manifest without reading siblings.
No new standards checker or review system is introduced.

AGENTS states the principle; [CONTRIBUTING](../CONTRIBUTING.md) integrates the three
questions into substantial-change descriptions. [Adoption evidence](evidence/simplicity-adoption/RESULTS.md)
records scope and initial triage. The next real design change must apply the review;
that future assessment, independent review and implementation conformance are not
completed by this adoption. No exception to SE-01–SE-05 is requested. The canonical
adoption dashboard is not modified; these local paths, manifest and commit are its
future refresh inputs.
