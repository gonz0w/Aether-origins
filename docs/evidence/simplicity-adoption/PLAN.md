# Simplicity extension adoption plan

2026-09-07. SPDX-License-Identifier: BSD-2-Clause.

Adopt SE-01–SE-05 prospectively for first-party design/code/tooling/process. Copy
only the four SHA256SUMS-listed documents plus manifest to the existing standards
review snapshot. Verify source and local bytes; bind manifest digest, canonical Git
revision/date/unreleased status in the existing snapshot inventory. Reuse its offline
hash checker. Preserve all prior vendor bytes, approval receipts and released pins.

Update AGENTS, CONTRIBUTING's existing substantial-change review, STANDARDS and
DEVELOPMENT. Record a scoped assessment of this process change and concrete triage
in ROADMAP. Applying the rules to the next actual implementation/design remains
prospective; do not claim that a policy edit establishes implementation conformance.

Run sh tests/check.sh and git diff --check, retain dirty inputs/tool identities/logs,
and compare previously committed runtime/tests/vendor/evidence/pin bytes. No behavior
changes, sibling writes, package builds or broad refactoring. No new review system,
validator framework or mandatory small-fix form. Missing tools fail normally.
