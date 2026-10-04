# Vanilla base preparation assessment

2026-10-04. SPDX-License-Identifier: BSD-2-Clause.

Current requirement: begin the base-source collection around unmodified upstream
packages, explicit embedded/payload/performance choices and user-maintained patch
overlays. Existing contracts now distinguish those controls and provide four ordered
stories under OR-04/07. The dash worksheet is refreshed from current owner records;
its source authentication and full closure remain open. No executable recipe,
parser/solver, archive, patch application, cache or package build was introduced.

## Simplicity assessment of this design refinement

1. **Simpler alternative:** an explicit, fully resolved dash source dossier and two
   concrete configurations, followed by the real Toybox applet case, using pkg-mgr's
   existing phases. Describe an overlay as a derived record against exact base bytes.
2. **Why choose it:** this establishes real source/option needs without implementing
   a general USE/Ports language, inheritance engine or second package-state authority.
   Borrow optional dependency selection and ordered patches; defer general solving,
   automatic overlay composition and remote caching until actual owner-approved cases.
3. **Complexity removed:** none from runtime now. Reuse existing source objects and
   recipes conceptually instead of maintaining whole-package copies for user patches;
   actual deduplication/derivation needs consumer agreement. No speculative deletion.

Responsibility: origins preserves sources and selected inputs; userland chooses base
roles, pkg-mgr owns resolution/execution/cache/update state and sys-init lifecycle.
Control flow is inspect → select exact inputs/options → owner review → later private
build/qualification. State is explicit source, recipe, patch order, effective options,
SDK and derived identity, not a new service/database. Failure handling rejects stale
base, unsupported choices, changed inputs and incompatible cache eligibility; no
implicit replacement, removal or rollback. Cost is version-specific option and patch
maintenance. Required security, license, runtime-data and authority checks remain.
This is an author-scoped design assessment, not independent/consumer acceptance or
proof of implemented feature support.

## Evidence and limits

[Owner identities](owner-inputs.json) bind the source records inspected. Userland's
2026-10-04 native session progress is distinct from utility/base admission. Its dash
lock still reports an unpatched, not-authenticated reference source. pkg-mgr's roadmap
still places general options/overlays and dependency resolution in later work; reuse
its foundations without claiming those desired controls already exist.
An initial broad search referenced absent userland docs/BASE-PACKAGES.md and returned
exit 2; subsequent reads used the actual docs/research/PACKAGES.md and BASE-PROGRAMS.md.
No sibling build scripts were invoked or files changed.

[Validation](validation.json) records actual command outcomes/tool identities and
protected-byte comparison. [Dirty inputs](inputs.json) exclude their own manifest
and generated validation logs/receipt. Ordinary checks include 16 host store tests;
expected injected storage failures are negative cases, not candidate build failures.
No released pin, prior snapshot/evidence or runtime changed. Native package tests
remain NOT RUN. Existing desktop NVIDIA gates are preserved. Next local work is
OR-04-B01's authenticated source/license and exact tool/generator closure dossier.
