# Origins source admission policy

SPDX-License-Identifier: BSD-2-Clause

Local policy for [#15](https://github.com/gonz0w/Aether-origins/issues/15).
Origins owns the recommendation. Cam makes the source decision for one
exact selection. Use existing public evidence and private review records.
Do not contact upstream maintainers. No action depends on a reply.

The [traditional release assessment](../evidence/traditional-sources/RESULTS.md)
evaluates a possible change for separately signed archives and revisions.
It grants no alternative route. The requirements below remain in force.

## What confidence means

Report the highest supported claim and every open gate. Never add points
across categories. Many identical copies cannot establish authorship,
freshness or the safety of an executable script.

1. **Observed** means the preserved original matches its pin. Quarantine
   and retain all failures. A mismatch, retag, contradictory authority,
   withdrawal, revocation, bad signature or conflicting same-version
   archive stops review for investigation. No majority vote.
2. **Corroborated** means at least two distinct custodians recorded matching
   bytes for this release. A shared upstream download can support this
   narrow claim. Group mirrors and reports from one operator together.
   A copied checksum supplies no new observation. Record weaker or absent
   creator evidence explicitly. Never label a legacy or unsigned release
   creator-authenticated on the strength of downstream agreement.
3. **Provenance supported** requires two independently authenticated
   statements, each covering the exact package, version, archive digest
   and source revision. Either use a verified creator plus an independent
   distribution, or two independently trusted distributions that each
   checked that mapping themselves. For the latter route, require explicit
   Origins review of the creator gap and the reason the alternative is
   justified. This route does not enroll a creator. A missing signature
   or unsupported legacy certificate may be documented as a gap. A known
   bad signature, revoked signer or unresolved contradiction blocks both
   routes. Never relax verifier settings.
4. **Ready for owner review** also requires every source gate below.
   Authorization remains on hold. A favorable review is scoped to the
   identified archive and revision. It cannot admit another recipe,
   patch, overlay or profile.

For each statement identify the controller, signing authority and scope,
independent trust bootstrap, actual derivation and retained evidence digest.
Trace shared accounts, key custody, CI, signing infrastructure, feeds and
copied claims. Treat overlapping control or derivation as one group, even
through intermediaries. Uncertain independence earns no provenance credit.
A distribution re-signing an upstream digest or recording a changelog link
has not checked the mapping. Require review of the actual original statement,
verification output and revision comparison. Use independently authenticated
authority, verifier, time, validity and revocation evidence for every relied-on
signer. An issue, keyserver lookup or successful tool exit grants no trust.

## Source gates and later actions

- Preserve exact inputs and compare the whole reference tree including
  modes, links, submodules, missing files and extras. Reproduce generated
  files or document an independent content and provenance review of each
  difference. Similarity to an earlier untrusted release is supporting
  evidence only. Inspect inert data without running upstream code.
- Review control changes, support and update history, license obligations,
  exact build and runtime dependency closure, and dated [advisory coverage](SOURCE-COVERAGE.md)
  including exclusions. Missing feeds, unresolved impact and affected inputs
  hold. Unknown is never an empty result. Recheck withdrawal history.
- Retain the policy revision, reviewer, clock, evidence, reason, expiry
  and selection bindings in the [human review](DECISION-DRAFT.md). Cam
  must explicitly admit one selection. A deferred catalog record remains
  unusable. Suspend on drift, expiry or a new conflict and follow
  [withdrawal](WITHDRAWAL.md). Re-evaluate from preserved inputs.
- After source admission and separate execution approval, require the
  [two isolated builds](BUILD-EVIDENCE.md) before release review. Record
  reproducibility separately. Failure suspends release review and reopens
  affected input decisions. A match cannot repair missing source evidence.
  Publication, TUF roots and client installation retain separate authority.

## Offline review calculation

The [host calculation](../../tools/source_confidence.py) consumes bounded
first-party in-memory review summaries. No external record format or trust
store is introduced. Callers pin the expected subject separately. Use
lowercase 64-hex SHA-256 and a full lowercase 40-hex Git revision, exact
base package and version tokens. Each of 1–32 observations names a
role, controller group, derivation group, authority group, evidence digest,
subject, status, inclusive issue time and exclusive expiry in Unix seconds.
Use one group namespace across roles. The calculation joins overlapping
groups across all rows, including uncredited observations. Record additional
known links in the group assignments. Unknown groups or times use null.
A statement marked
verified represents **all** of the checks above, including issuer scope
and independent revision analysis. Only reviewed groups can be credited.
Identical evidence cannot count twice. Unknown time blocks provenance.
The check cannot validate a reviewer's assertions. Preserve the underlying
evidence and review group assignments separately.

Tests exercise both provenance routes, replay and control overlap, missing
evidence, expired or conflicting claims, weak creator evidence, invalid
inputs and each open gate. All outcomes hold. No admission or build
operation is exposed.

## Offline source reconstruction

Use [reconstruction.py](../../tools/reconstruction.py) for an in-memory
comparison of small, already pinned gzip archives. This is a host library
for first-party review scripts. The [c-ares replay](../evidence/cares-reconstruction/RESULTS.md)
is its first consumer. It cannot publish, install, authenticate signers
or turn local observations into independent statements.

1. Pin the inputs separately from the claims. Call `inspect` with archive
   bytes, expected SHA-256, exact enclosing directory and, for a Git
   export, the expected 40-character revision. The caller owns the
   returned dictionary of paths to immutable entries. The empty path
   represents the root directory. Do not change the entries between steps.
2. Verify the commit and its tree binding separately. Call `compare` with
   the inspected Git export first, the inspected release second and the
   expected Git tree ID. Git object IDs reproduce legacy Git addressing.
   Use SHA-256 for all input pins. A matching comment in a tar header
   proves no commit identity.
3. Keep the JSON-compatible result private. Both inventories retain raw
   octal modes and regular file digests. A null digest means directory.
   The three path lists include directory differences. The same-file
   count requires equal bytes and corresponding executable modes. Git
   archive group-write bits are the only accepted mode adjustment.
   A successful comparison reports differences on hold. Require a
   separate exact expected result before relying on a replay.

The supported profile admits one gzip stream up to 4 MiB, expanding to
at most 16 MiB, with up to 1,024 explicit members and 1 MiB per file.
Require an ASCII root of up to 96 characters, up to 16 path components
including root, up to 64 characters per child component and 240 total.
Only simple V7 or USTAR regular files and directories are supported.
The Git form requires one leading global PAX revision comment. Require
0644 or 0755 files and 0755 directories for releases, and 0664 or 0775
files and 0775 directories for exports. Reject other extensions, links,
special files, collision or ancestry errors, invalid padding, extra streams
and incomplete termination. Unsupported repositories, including submodules,
stay on hold. Never extract to work around a rejection. Preserve the inputs
and error for review. No broader archive parser or source-store change
follows from this host comparison.

### CPython 3.14.11 content verification

The [fixed host replay](../evidence/cpython-reconstruction/RESULTS.md)
derives the release tar from pinned Git contents. Run
`python3 -B tools/verify_cpython.py /absolute/private/work` with the
three original objects under that physical directory. The command
uses no network, package code or filesystem extraction. Keep its JSON
private. Require a successful exit and the recorded output digest.
The only result is a hold. No signature check is implicit.

Only this selection uses these three exact compressed and expanded
identities. Expansion stops at the expected length plus one byte and
rejects extra streams. The two source exports expand to 129,759,744
and 123,863,040 bytes. The reader limits each to 5,800 entries below
the root, 99-character relative names and 4,289,021 bytes per file.
It allows mirror PAX time metadata and the Git revision comment in their
respective inputs. Only four named links with fixed targets are read
as text for Git serialization. No link survives into the generated tar.
The 122,542,080-byte expanded release is a comparison target only.
Do not use this profile for arbitrary archives. The small reader,
source-store budget and extraction policy remain unchanged.
