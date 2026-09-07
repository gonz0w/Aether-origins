# Standards adoption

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
