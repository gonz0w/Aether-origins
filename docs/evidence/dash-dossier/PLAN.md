# Dash source dossier plan

2026-10-04. SPDX-License-Identifier: BSD-2-Clause.

Advance OR-04-B01/B02 with inert inspection of the existing owner-pinned dash
0.5.13.5 archive. Check exact bytes before reading; bound compressed/expanded sizes,
member count, regular-file reads and per-file lengths. Do not extract to a package
build tree, execute configure/scripts/generators, fetch a replacement archive or
run sibling implementation. Preserve original archive and source/version pins.

Read upstream release/license/build references and distribution source metadata as
text; retain successful response hashes and failures. Distinguish archive identity,
Git tag identity, mirror integrity and independently trusted authentication. Never
claim authentication from an unsigned checksum or hosting-site verification label.
Record actual configure feature switches, payload installation, generator/SDK roles,
license obligations, zero-patch baseline and remaining native/consumer decisions in
the existing FIRST-HANDOFF dossier and ROADMAP/STATE. No general option schema.

Reuse sh tests/check.sh and git diff --check; retain exact dirty input identities,
tools/logs and unchanged historical protected bytes. A bounded private source-store
round trip may reuse the existing fixture for the known archive only; it is byte
preservation, not source authentication or build eligibility. No target/package
build, install, activation, new dependency or released-pin change.
