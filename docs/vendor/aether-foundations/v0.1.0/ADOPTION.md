# Adoption and verification

Canonical owner: Aether-standards/foundations/v0.1.0. After distribution this
release is immutable. Changes require a new version, affected-owner review,
explicit consumer pin updates and relevant integration evidence. Foundations
versioning does not change Experience or domain protocol versions.

Each consumer vendors this full directory at
`docs/vendor/aether-foundations/v0.1.0` and records `docs/standards.lock`:

```text
format=aether-foundations-pin-v1
version=v0.1.0
source_project=Aether-standards
source_release=foundations/v0.1.0
manifest_sha256=<SHA-256 of SHA256SUMS>
```

The lock selects exact bytes; hashes are integrity pins, not an authenticity
system. No build-time network fetch or automatic consultation of sibling working
trees is allowed. Local `docs/STANDARDS.md` records scope, exceptions and evidence.
A consumer may retain its pinned version until an explicit migration.

`python3 docs/check-standards.py` verifies the pin and complete inventory before
running the pinned release checker. Python is a development tool only. This does
not validate runtime conformance. Continue running the unchanged experience
checker for checksum and theme-contrast validation.

This migration adopts shared documentation in all four repos. It neither asserts
full implementation compliance nor accepts candidate PS semantics as an executable
API. No protocol bytes, exit codes, native test markers or existing consumer pins
are changed. Historical project documents remain evidence and local implementation
contracts remain local. Their shared-rule sections point to this release for
future cross-project changes.
