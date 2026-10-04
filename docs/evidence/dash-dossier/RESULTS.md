# Dash vanilla source dossier

2026-10-04. SPDX-License-Identifier: BSD-2-Clause.

[FIRST-HANDOFF](../../contracts/FIRST-HANDOFF.md) now records exact source identity,
authentication gaps, combined-license questions, real upstream controls, donor
policy conflicts and remaining native SDK/generator/consumer work. OR-04-B01 is
partial; OR-04-B02 has concrete option evidence. DOC-26 remains draft; no independent
review, native qualification or package admission is claimed.

## Findings and boundaries

The existing owner archive is 261,540 bytes and has unchanged SHA-256
`40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`.
Bounded in-memory inspection read 82 tar members (1,034,240 expanded bytes), retaining
17 source/license/build text files. There was no filesystem extraction, configure,
generator, package build, donor hook execution or sibling implementation change.
The archive itself is not copied into Git.

Debian's signed descriptor names the same archive hash/size, but its signature was
NOT VERIFIED. Pinned pkgsrc SHA-512/BLAKE2s agree; two files from the observed upstream
Git release commit equal the corresponding archive files. These prove byte identity
comparisons, not trusted source authentication or full Git/archive equivalence.
A trusted signer/authority decision remains required. Upstream security/update
contact verification, full combined/per-file licenses and native closure stay open.
COPYING explicitly includes GPL-2-or-later signal-generator/output terms; a short
BSD package label would miss them. [THIRD-PARTY](THIRD-PARTY.md) identifies retained
third-party notices and the existing full GPL reference.

The supplied release avoids Autotools/parser regeneration for the proposed unpatched
path. No-libedit does not require JOBS=0: Gentoo's coupling is donor policy. Neither
sampled pkgsrc patch is selected without a matching native defect. Static linking
can overwrite LDFLAGS; documentation and locale choices must reflect real payload/
libc behavior instead of generic invented switches.

[byte-path.json](byte-path.json) records successful existing source-store init, put,
verify and get, followed by exact export/input comparison in a private retained root.
This is host byte preservation only. No build eligibility or client/native trust
claim follows. Archive and owner-input hashes were rechecked during validation.

## Simplicity assessment

1. **Simpler alternative:** extend the existing handoff with inert upstream text,
   exact reference receipts and actual feature mappings; reuse the existing store
   and ordinary repository gate.
2. **Why choose it:** the requirement is the first vanilla source dossier. A general
   feature DSL, recipe framework or build/cache engine is unnecessary before native
   closure and consumer agreement. Upstream release inputs avoid unneeded libedit,
   donor platform patches and regeneration on this proposed path.
3. **Complexity removed:** no runtime path removed now. No second shell source fork,
   extra option resolver or imported donor framework is introduced. Potential build
   closure reductions are proposals; no size/performance savings are measured.

Origins preserves source and explicit licensed patch identity; pkg-mgr owns build,
variant/cache identity and installation; userland owns selection/native acceptance.
The path remains identity research → independently trusted authentication/license/
closure → consumer agreement → native positive and rejection witnesses. Failures
cannot silently repin source, weaken authority or disable intended shell behavior.

## Validation

[validation.json](validation.json) records tools, exact commands, logs and statuses;
[inputs.json](inputs.json) binds the dirty repository inputs. Stored compressed and
content hashes, upstream two-file comparisons, descriptor/checksum agreement and
unchanged archive/owner inputs were checked. Previously committed runtime, tests,
research, evidence, vendor and released-pin bytes were compared with starting HEAD.
Ordinary `sh tests/check.sh` and `git diff --check` logs are retained. Source-store
injected I/O failures are expected negative cases in the ordinary suite.

Retrieval-01 preserves five sandbox DNS failures. Retrieval-02 preserves refused
upstream HTTPS access; retrieval-04 preserves pkgsrc options.mk HTTP 404. Successful
read-only retries and fixed donor revisions are retained separately. None is a
native build failure or evidence of absent upstream signatures. Native/package/
image tests and OpenPGP authentication remain NOT RUN; no runtime changed.

Next: independently authenticate source and resolve license/SDK/generator handoff,
then map selected Toybox applets and missing providers. Released standards/source
pins, sibling repositories and historical evidence remain unchanged.
