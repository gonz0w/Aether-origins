# OR-04 preparation plan

2026-09-06. Scope: read-only owner-contract review and local byte preservation of
the existing userland dash candidate archive. This is not base admission or a
pkg-mgr consumer witness. No recipe execution, archive extraction, network or
sibling implementation/test execution. Original work: SPDX-License-Identifier: BSD-2-Clause.

Oracle before execution: the complete local dash archive matches userland's pinned
SHA-256 and its observed size; origins put/get round-trip yields identical bytes.
A same-size changed private copy must reject IDENTITY-MISMATCH before publication;
a wrong expected size must reject the same category. Existing admitted object bytes
must remain identical after both failures. Preserve logs and owned private roots.

Run the normal origins check and actual round-trip commands with 300-second bounds.
Retain the exact local inputs, read-only sibling contract hashes, Python/shell/tool
identities, raw output and failures. No public archive copying or package import.
The current fixture's 16 MiB limit must accommodate the observed archive first.

Required OR-04 completion remains userland selection/license approval, complete
source/recipe/helper/SDK/host dependency closure and agreed consumer formats plus
matching pkg-mgr execution/rejection evidence. No synthetic receipt supplies approval.
