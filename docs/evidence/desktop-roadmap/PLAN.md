# Desktop roadmap validation plan

2026-09-07. SPDX-License-Identifier: BSD-2-Clause.

Scope: documentation-only source/feature policy and actionable OR-08 child stories
for the accepted 58-entry native desktop feasibility study. No package code,
archives, compiler invocation, package-manager changes or sibling writes.

Oracle: every existing candidate maps exactly once to a roadmap package story,
with its original upstream and donor reference, disposition and specific option
audit. Shared stories supply source, patch, closure, owner and positive/negative
acceptance criteria. Preparation can proceed now; candidate builds remain blocked
on the GPU and remaining owner/source gates. Options are proposals, never claims
that pkg-mgr implements a USE solver or that upstream exposes a named switch.

Check the pkg-mgr recipe/evidence/state contracts as inert text; record exact read
input hashes and Git context. Existing origins options are resolved name/value
pairs, not an option-definition/solver schema. Retain that distinction.

Run `sh tests/check.sh`, the existing desktop matrix freshness check, a bounded
one-off 58-row/source mapping audit, protected-file comparison and `git diff --check`.
Record dirty input hashes, commands, tool identities, output and failure status.
No new runtime tests are needed for this documentation change. Native witnesses
remain NOT RUN. Author review is not independent or cross-owner acceptance.

Forbidden outcomes: altered release pins or historical evidence, claims of owner
acceptance, new executable recipes/builds, X admitted into the first POC, wholesale
donor imports, competing pkg-mgr formats, a parallel backlog or sibling modification.
