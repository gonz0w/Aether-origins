# Dash source trust, intake and SDK handoff

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

Requirement: advance the real dash handoff through source trust, safe host intake
and exact SDK inspection without bypassing authority/owner/native gates. Recheck
upstream signature/key observations with installed GnuPG; prepare a concrete trust
bootstrap decision rather than silently accepting downloaded keys. Preserve pins.

Implement a dash-only research preparation helper using existing Python stdlib gzip/
tarfile and existing descriptor-relative source-store filesystem helpers. Accept
only the existing pinned dash archive, snapshot/hash it before parsing, bound gzip
expansion/member counts/file/path/depth/total sizes, reject links/special/sparse/PAX,
duplicates/case collisions and file ancestors. Validate the entire plan before
creating any output. Write via no-follow exclusive descriptor-relative operations
into a new random child of an existing owned0700 physical parent. Preserve original
file bytes; private owner-only modes retain only the owner executable bit. Never
restore archive owners, times, extended metadata or special bits. No extractall,
external tar, source hook or configure/build execution. Receipt is research-only,
not authentication, execution permission, durable publication or native admission.

Positive oracles: exact synthetic and real archive member bytes/modes; no overwrite;
research-only receipt after complete output. Negative oracles: wrong hash/size/input
kind, malformed or over-budget archives, unsafe names/types/ancestors/duplicates,
unsafe parent and output I/O failures cannot escape, overwrite unrelated state or
publish a completion receipt before all files are written. Output delivery can
fail after publication; nonzero exit never authorizes consumption. Retain owned partial roots on failure. Tests use inert
synthetic tar members; no crypto hash bypass option in the CLI.

Inspect the owner-selected sealed SDK as bounded inert data, verify seal/file
identities and list runtime/application/patch/generator/target differences. Do not
execute a sibling builder/validator, run a compiler or relabel its fixed adapted
application as vanilla dash. Stop execution/admission at missing trusted anchor or
affected-owner SDK/consumer decisions; continue independent intake work meanwhile.

Run affected intake/recipe tests and sh tests/check.sh, plus CLI syntax/help/version/
usage and real research intake. Record exact dirty inputs/tools/commands/logs and
all failures, current owner/source inputs and untouched historical/pin bytes.
