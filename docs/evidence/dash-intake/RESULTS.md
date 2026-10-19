# Dash trust, bounded extraction and SDK integration boundary

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

[DASH-INTAKE](../../contracts/DASH-INTAKE.md) is the current exact handoff. The
research helper [prepare_dash.py](../../../tools/prepare_dash.py) now performs a
bounded real extraction of the existing source pin, without running package code.
Twelve host policy/failure tests are included in the ordinary gate. This advances
safe host preparation, not native recipe acceptance or a general extraction service.

## Source trust

[source-trust.json](source-trust.json) records fresh upstream checksum/signature
and current keyring-certificate observations. Primary fingerprint remains
`9F9D45FE50AE361530983792C7271D0A49B18BA7`; keyring revision is now
`424de2ca199099bc72184ffee93bac717b20369f`. GnuPG verifies the exact pinned archive's
signed SHA512/size/filename; a changed checksum produces BADSIG/nonzero status.
Observed certificate/signature statuses do not report expiry/revocation, but cannot
prove availability/completeness of current revocation information or supply an
independently trusted initial anchor. No user keyring/ownertrust was changed.

The contract supplies the concrete fingerprint/package/version scope and bootstrap/
rotation/revocation requirements for review. Enrollment remains unconfirmed; source.kv
stays defer. Existing Distribution/TUF authority and freshness gates are unchanged.
This is not an automatic decision to trust a mirror or future releases.

## Real preparation and host tests

[real-intake.json](real-intake.json) retains the exact CLI command and private root.
All 79 regular files compare byte-for-byte with the original archive; 82 tar members
including 3 directories were validated. The source hash/size remain unchanged. Private
output strips group/other rights and retains only the owner executable bit. The
research receipt explicitly says not-enrolled/unbound; no source was executed.

The helper reuses existing descriptor primitives and stdlib gzip/tarfile. Its policy
bounds input/expansion/files/member count/names/depth, rejects path/type/ancestor/
duplicate/case/sparse/PAX issues before output, and uses fresh private directories
and exclusive no-follow file writes. It does not restore archive users or metadata.
No extractall, external tar, compiler or recipe invocation is used.

[tests](../../../tests/test_dash_intake.py) independently check bytes/modes/receipts,
CLI outcomes, unsafe paths/types/permission bits, duplicate/case/file-ancestor cases,
exact/over budgets, malformed formats, wrong source hashes before output, link input/
parents, occupied destination and output write/publication faults. Synthetic ENOSPC
retains partial content and unrelated sentinel; rename failure retains only a pending
receipt. Successful real intake is retained for review. These tests do not establish
hostile-writer isolation, power-loss durability, generic archive support, Python/OS
matrix coverage or native enforcement. Nonzero completion/delivery is never eligibility.

## SDK inspection and actual blocker

[sdk-inspection.json](sdk-inspection.json) binds the owner-selected corrected session
bundle: archive SHA256 910cdd8b4b99bce6589f2bebc6e57c06edd09c5b363be7dbd82f5da7ab49c34e,
manifest seal 7d8689e797181750b28b900e1d4b86541da876cdfe8fdc59984dc770ceb485a4.
All 571 manifest files and exact namespace match. All eight tools match their recorded
executable hashes; none was executed. Archive/data reads were bounded and no SDK
file was extracted, installed or imported as code. Selected original README/recipe/
source/interface/support text is retained gzip-compressed with original notices.

The sealed profile is AENMX008/ABI23. It includes prebuilt dash, CRT and libc objects,
then rebuilds the bounded runtime/application/memory/fork/wait/rebind/helper/link steps.
This confirms a real available bounded SDK, not a missing compiler. Existing native
musl source rebuild work is also acknowledged in native-sdk-source-lead.json.
What is missing is its owner-selected source/patch/host/generator/target binding to
this vanilla source package and exact new ELF/grant/consumer acceptance. Prebuilt
application objects cannot stand in for compiling the selected dash source recipe;
ABI24 work cannot silently replace the selected ABI23 seal. No owner acceptance,
review, native result or full source-record digest has been fabricated.

Further package execution/admission is therefore **blocked** on independent signer
enrollment confirmation and the affected-owner source SDK/adaptation/generator/
consumer inputs in the contract's known/needed table. Safe host extraction is no
longer the missing local primitive. The recipe's extract/test gates remain closed
until consumer integration is actually agreed and witnessed.

## Simplicity and validation

1. **Simpler alternative:** a fixed-source research preparation helper using the
   existing Python stdlib parser and source-store path/descriptor primitives.
2. **Why choose it:** bare tar extraction lacks the explicit current bounds, private
   output and failure evidence. A generic archive service/build engine is unnecessary;
   a fixed hash before parsing and strict regular-file policy satisfy this source.
   Established GnuPG handles signatures; no custom crypto or SDK parser/runner is added.
3. **Complexity removed:** no runtime path removed. Reusing descriptor helpers avoids
   a second filesystem framework; strict rejection defers links/extended metadata and
   arbitrary package formats instead of creating speculative compatibility options.

Origins owns source preparation/evidence; pkg-mgr owns consumption, recipe execution,
state and installation; userland owns SDK/runtime and native provider acceptance.
Partial output remains in its owned root; no real-prefix cleanup or implicit recovery.
The receipt is observation, never authority. No package or sibling code ran.

[validation.json](validation.json) records affected/ordinary checks, tools, exact
commands/log hashes and preserved protected bytes; [inputs.json](inputs.json) binds
dirty inputs. Initial passing test attempt is retained with source/log identities.
No independent review, deployment, source trust enrollment, published pin change,
package build or native integration is claimed. Original upstream/SDK excerpts keep
their notices; source archives and public-key scratch homes remain outside Git.
