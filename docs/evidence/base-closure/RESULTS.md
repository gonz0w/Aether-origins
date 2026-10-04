# Base source closure and handoff boundary

2026-10-04. SPDX-License-Identifier: BSD-2-Clause.

[FIRST-HANDOFF](../../contracts/FIRST-HANDOFF.md) now records upstream dash signature
verification, Toybox source/control/build closure, current owner evidence and the
concrete unresolved inputs preventing a real OR-04 source-package handoff. DOC-27
remains draft. No package build or admission, source/standards pin change, sibling
write or independent review is claimed.

## Actual research and controls

- [archives.json](archives.json) binds the existing dash/Toybox bytes and all member
  metadata. Dash:261540 compressed/1034240 expanded bytes,82 members; Toybox:3618474/
  6973440 bytes,639 members. All relative names/types were inspected without extraction.
  Links were recorded without following; Toybox www/toycans.png exceeds the1MiB read
  bound and was not read/copied. Ten dash and26 Toybox exact text files are retained.
- [signature-upstream.json](signature-upstream.json) records GnuPG verification of
  the upstream clear-signed SHA512/size/filename using observed Herbert Xu primary
  fingerprint `9F9D45FE50AE361530983792C7271D0A49B18BA7`. Original passes with VALIDSIG;
  checksum mutation fails with BADSIG. Missing-key failure is retained separately.
- [signature-observed.json](signature-observed.json) records the Debian descriptor's
  signature against its public key from keyring.debian.org. Public import emitted
  an agent-connection warning but imported the key; gpgv verification passed. No
  ultimately trusted key or trust enrollment was created. Both observations still
  need an independently accepted bootstrap/authority/revocation/update policy.
- [references.json](references.json) binds exact retrievals. The upstream signed
  checksum matches the already observed archive SHA512/size. Gentoo's fixed Manifest
  matches Toybox SHA512/BLAKE2b/size; creator Config.in at the tag commit equals the
  archive file. These are scoped comparisons, not full Git/archive equivalence.
- [toybox-command-map.json](toybox-command-map.json) maps33 ordinary requirement/
  evaluation command names to real declaration/config/source identities. Existing
  owner selection is six applets plus `[`. No larger allowlist was enabled here.
- [license-marker-inventory.json](license-marker-inventory.json) lists675 regular
  files across both archives, with bounded content identities and observed markers;
  oversized content remains explicitly unread. Raw header excerpts and source
  notices make the remaining review concrete. GPL helper/output implications and
  legacy Toybox kconfig terms cannot be reduced to one blanket package label.
- [owner-inputs.json](owner-inputs.json) and [owner-heads.json](owner-heads.json) bind
  read-only owner observations. SDK-08's historical not-run JSON is superseded by
  SDK-08-CLOSURE's matched run; SESSION-SDK-BOUNDARY/lab-image describe later bounded
  native work. Do not manufacture an old SDK blocker or promote this fixed/adapted
  scope into a general vanilla package target. pkg-mgr OC-H1/H2/H3 fixtures exist;
  real authority/target/SDK/recipe/materialization semantics remain unaccepted here.

## Retained failures and omissions

Two archive-inspection attempts failed conservatively: a symbolic-link test alias,
then an oversized PNG member. The revised policy records links without following
and skips oversized content; original scripts/error receipts remain intact. This
was inert inspection, not extraction or a failed package build.

The sampled pkgsrc Toybox paths return404; the immutable key-tree path initially
returns404, followed by successful key retrieval at its resolved commit. Debian's
upstream-signer query returns HTTP200 with a no-matching-key HTML body, not a key.
The upstream public-key URL and separately hosted kernel keyring were then read.
The site-key show-keys command returned0 without colon key/fingerprint output; it
was not treated as usable current-key evidence. Kernel-key output is recorded.
No missing donor/signature conclusion follows from404 or a successful HTTP status.
All requests, including errors, are retained in numbered retrieval receipts.

Native builds, upstream runtime suites, pkg-mgr fixture execution, physical media,
installation, source-trust enrollment and service activation are NOT RUN here.
No sibling implementation was executed. Existing owner evidence is read-only
context, not rerun or accepted by this research task.

## Simplicity assessment

1. **Simpler alternative:** retain vanilla archives, map actual upstream controls
   and extend the existing handoff with exact evidence and required decisions.
2. **Why choose it:** the current requirement is source preparation for the selected
   base. Reuse GnuPG for signature checks, existing owner byte/inspection mechanisms
   and ordinary repository checks. Portage-style explicit configuration is useful;
   its resolver/eclasses, default applet bundle and ambient dependency probes are
   unnecessary authority/closure machinery to import now.
3. **Complexity removed:** none from runtime. No speculative recipe, second metadata
   parser, general option DSL, cache service or donor framework was introduced.
   Proposed smaller closures must be measured later; no performance/size saving
   is inferred from source labels or switch names.

Origins preserves sources and proposed source metadata; pkg-mgr owns execution,
client trust and state; userland owns selection/SDK/native acceptance. Source hashes,
cryptographic signature validity, accepted authority, record inspection, execution
permission and native acceptance remain separate. Failure cannot silently select a
new key/provider/SDK, drop grants/required behavior or mark synthetic evidence real.
Bash/compatible sed and bootstrap text tools are real build dependencies to resolve,
with host/target roles and the approved missing-tool path; no hidden fallback/import.

## Validation and stopping condition

[validation.json](validation.json) binds ordinary checks, tools, logs and protected
historical-byte comparisons; [inputs.json](inputs.json) binds exact dirty inputs.
Reference/archive/text/owner snapshot hashes and retained signature logs were checked.
The ordinary gate includes16 store cases; expected injected I/O diagnostics are not
package failures. No runtime change requires another behavioral suite here.

OR-04's next real package handoff is blocked on accepted trust bootstrap/source
admission and owner-agreed target/SDK/recipe/materialization/review semantics, with
full license disposition. The handoff table specifies exact known/missing inputs;
no placeholder digest can honestly fill them. Native owner development is not
blanket-blocked. Further inert source/provider research can proceed independently,
but cannot close this gate or authorize builds. ROADMAP remains the sole backlog.
