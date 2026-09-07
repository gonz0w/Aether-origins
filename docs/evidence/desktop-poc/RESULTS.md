# Desktop POC research evidence

2026-09-07. Original analysis: SPDX-License-Identifier: BSD-2-Clause.

Scope: native Aether only; research/source-reference preparation, not builds.
58 candidate/alternative/dependency rows, 16 owner gates, zero selected releases,
zero admitted packages and zero native execution claims. The NVIDIA build gate is
mandatory for every row. Xwayland exists only in the deferred category. The matrix
is not a dependency solver, complete source closure or executable package catalog.

Retrieval 01 retained the sandbox DNS failures. The approved text-only retrieval 02
captured 53 of 56 public references; git-delta, MesaLib and libseat paths returned
404. Retrieval 03 resolved the donor names delta, mesa and seatd, captured the actual
wlroots0.20 implementation recipe (wlroots is a metapackage), extra dependency
references and FreeBSD/pkgsrc comparisons. All 12 succeeded. Retrieval 04 captured
nine selected upstream build/architecture/license references. The exact bytes and
UTC times are bound in receipts/references.json; they are original unexecuted text.
No source archive was fetched and no source checksum from a donor was adopted.

Notable findings: default donor X dependencies, labwc's automatic subproject fetch,
Firefox's X-based PGO path, Chromium's repackaged source origin, foot's FreeBSD event
compatibility dependency, and Qt private-module coupling require explicit adaptation
review. Donor versions differ (including the foot references); no moving branch or
captured metadata commit is a selected coherent release. Individual file hashes
identify what was actually read. Current repository/owner context is bound separately.

Local validation checks unique rows, reference hashes, native-gate IDs, no ready or
admission states, null selected versions/archive pins and the deferred Xwayland rule;
it checks that the rendered matrix is current and runs the normal project gate.
This verifies the research artifact, not upstream buildability or NVIDIA readiness.
Exact inputs, commands, tool identities, raw logs and failures are retained with
validation. No TUF/manual/extended suite change requires those unrelated checks.

Unresolved work remains explicit: driver-ready owner evidence; ABI/PTY/IPC/input/
render/network/runtime/browser containment decisions; selected sources/features,
full transitive closure/licenses and native positive/negative package witnesses.
No independent review, renderer/browser deployment, product build, service activation,
source admission or standard release update occurred.

The upstream Firefox HTML has original trailing whitespace. It is retained losslessly
as gzip with both compressed and decoded SHA-256 identities, rather than editing
upstream bytes to satisfy local whitespace checks. Other reference text stays verbatim.
