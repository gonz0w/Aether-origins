# zlib 1.4 and the first offline batch

SPDX-License-Identifier: BSD-2-Clause

**Hold both source admission and execution.** On 2026-12-21 (host UTC,
untrusted for authorization), we reviewed [#17](https://github.com/gonz0w/Aether-origins/issues/17)
for the unmodified [bin-writer input](../bin-writer/RESULTS.md) used in
the Aether development trial. The [batch requirements](../../contracts/BUILD-EVIDENCE.md)
for [#12](https://github.com/gonz0w/Aether-origins/issues/12) still lack
an admitted source. The local catalog index returned 134 deferred selections
and 132 archive digests. Only `base/zlib/1.4` names this gzip digest.

## What we reproduced

The original [review](../zlib-review/RESULTS.md) replayed byte for byte.
We also reconstructed the uncompressed release from Git file contents.
The [fixed replay](replay.py.txt) verifies the commit object and rebuilds
the Git tree from its pinned export. It generates the GNU tar headers
and padding in memory. It borrows member order and timestamps from the
pinned release and uses its observed owner fields. No file bodies come
from the release during reconstruction.

| Subject | Identity |
| --- | --- |
| Original gzip, 1,507,140 bytes | `02dd159783677a749c04adbdd02b55b8a2bcc7e054f51b76b549199a916ad584` |
| Tag object | `dd9d5c2d62b52e8acb0e678de5768087eedce914` |
| Commit | `99623ef7097352da7993ba614161fd6a311e046e` |
| Git tree | `778b4470793b6c13300545c8b8ef1ab7ce5986a0` |
| Rebuilt tar, 3,840,000 bytes | `2d4ada0995d1df98cb430f384c9aa928b1ff45cf3a0903fb09fe6b9efc7b7bd6` |

All 263 regular files and 39 directories, including the root, matched.
Only `configure` was executable among the files. The [exact delta](../zlib-review/report.json)
omits seven CI workflows, their two directories and `.gitignore`. The
two extra test directories contain no files. Neither change introduces
code. Git export group-write bits are removed. No release-only generated
file was needed. Release preparation and the origin of the metadata
remain unauthenticated.

The general [reconstruction reader](../../contracts/SOURCE-CONFIDENCE.md#offline-source-reconstruction)
rejects the old GNU format header. We preserved that refusal. The fixed
comparison uses the standard library only for the individually pinned,
size-bounded tar layout and never extracts members. Apple gzip 487.60.2
with `-9n` produced 1,564,047 bytes with different compressed data.
The tar equality does not independently reproduce the gzip.

## Authority and support

- The [Fuchsia Git mirror](https://fuchsia.googlesource.com/third_party/github.com/madler/zlib/%2B/refs/tags/v1.4)
  agrees on the tag, commit and tree. It mirrors the same history.
  It supplies no statement that its operator checked the gzip against
  that revision. The [release record](https://api.github.com/repos/madler/zlib/releases/tags/v1.4)
  changed only in download counts. Its target is a branch and the
  release is mutable. The digest-specific GitHub attestation lookup
  returned HTTP 404. This gives no evidence either way about other stores.
- The [27 retained public records](inputs.json) include Alpine, Homebrew
  and Nixpkgs entries consistent with the gzip. Buildroot and Gentoo
  identify the xz. None of these records independently authenticates
  the mapping. The three copies of the same key still give undefined
  trust under the observed defaults. All nine strict checks rejected
  SHA-1 across the two archives and tag. The tagger address matches the
  commit and mirror, which does not resolve the key identity discrepancy.
- We found **zero of two** qualifying statements under the
  [existing policy](../../contracts/SOURCE-CONFIDENCE.md). Require two
  independent authenticated derivations covering the exact package,
  version, gzip digest and revision. Resolve attribution, signer scope,
  revocation, trusted time and control independence. If relying on two
  distributions, review the creator gap explicitly. An unresolved
  contradiction blocks both routes. Do not add another mirror as a vote.
- The pinned [contribution notice](https://github.com/madler/zlib/blob/99623ef7097352da7993ba614161fd6a311e046e/contrib/README.contrib)
  disclaims support for all of `contrib/`. This includes puff and
  bin-writer. No downstream maintenance owner, update horizon or
  withdrawal watch was established. Do not extend this support finding
  to the core library.

## Advisory scope

The [CVE records](inputs.json) cover 13 published notices. The replay
checks their identities and publication states and reports update dates. These scope observations grant no exclusions. The [Alpine data](https://secdb.alpinelinux.org/edge/main.json)
and Debian dispositions describe their own packages.

| CVE | Scope and remaining decision |
| --- | --- |
| 2026-85091 | The gzip write range ends at 1.3.2. Keep the older launcher archive separate from 1.4. The writer calls fwrite and has no gzwrite reference. |
| 2026-4738 | The CNA names GDAL's bundled infback9. Do not apply GDAL's version range to zlib. The [1.4 notes](https://www.zlib.net/) separately describe an infback9 fix. |
| 2026-22184, 2026-27171 | The first names untgz through 1.3.1.2. The second names CRC functions before 1.3.2. Neither range includes 1.4. |
| 2023-45853, 2014-9485 | MiniZip archive creation and extraction. The first description ends at zlib 1.3. [Debian's Bookworm disposition](https://security-tracker.debian.org/tracker/CVE-2023-45853) depends on omitted code. The [separate MiniZip package](https://security-tracker.debian.org/tracker/source-package/minizip) has its own versions. Keep bundled source review open. |
| 2023-6992 | The CNA names the Cloudflare fork. A shared name cannot transfer that revision range. |
| 2022-37434, 2018-25032 | Older inflate and deflate code through 1.2.12 and before 1.2.12 respectively. |
| 2016-9840 through 2016-9843 | Records describe 1.2.8 tree, inflate and CRC code. These files are absent from the writer recipe. |

None of these notices identifies the selected translation unit. This
limited review cannot clear the archive or toolchain. The empty repository
advisory response supplies no coverage. Current authenticated feeds, OSV
mapping, malicious-package coverage, withdrawal history, non-CVE fixes,
dependency impact and dated exclusions still need review. Reopen both
development handoffs for impact analysis on relevant changes. Check
actual inputs separately for [puff](../puff/RESULTS.md) and bin-writer.

## Batch boundary

The [Origins pin](../../../packages/base/zlib/1.4/source.kv) is **1.4**.
The [Aether launcher input](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/pkg-mgr/recipes/zlib/source.kv)
is **1.3.2**. We rechecked both inputs at Aether `450a49d3`. The selected
748-byte C file and accompanying notices match across releases. This
does not qualify either archive. The [guest run](../bin-writer/RESULTS.md#guest-build-and-cold-boot)
used 1.3.2 for transfer. It cannot count as either 1.4 worker.

| Input | Observed in development | Missing for a real run |
| --- | --- | --- |
| Source | One unchanged `contrib/puff/bin-writer.c`, no zlib library, patch, configure step or generator in the [recipe](../../../packages/base/zlib/1.4/bin-writer/Makefile.cc) | Admit the selected archive and confirm a consumer that uses exactly that digest. |
| Notices | The C file has no individual notice. Retain LICENSE, README.contrib, puff README and puff.h. Preserve the [Aether recipe license](../../../packages/base/zlib/1.4/puff/LICENSE.aether). | Confirm terms for this contribution and all distributed members, including MiniZip and dotzlib. Preserve origin and notices and mark modifications. |
| Build | GNU Make 4.4.1 ran `/bin/cc src/bin-writer.c -o bin-writer` using TinyCC 0.9.27-62c30a4a. | Audit tool sources, bootstrap, headers, target, SDK, helpers, shell, environment, options and limits. The development Make receipt includes a host configure shell. |
| Runtime | The C file includes stdio.h and stdlib.h. The compiler receipt lists getchar, strtol, fwrite and the stdout provider. | Verify actual link inputs, runtime provider, runner, output format and metadata. Export availability alone cannot prove use. |
| Result | Local install and cold boot passed on one development disk. | Pin a reviewed selection and expected output paths. Record two fresh workers, externally observed isolation, the actual SBOM, independent output digests and differences. A pool hash cannot replace a package digest. |

The replay binds the two development fit receipts, checks their common
SDK and tool identifiers and reports the source, recipe and executable
digests. It emits no admission or worker receipt. The [human decision](../../contracts/DECISION-DRAFT.md)
and execution authorization remain separate. Revisit provenance when new evidence can resolve a named gap. Preserve the source hold meanwhile.

## Offline replay

Use the physical Origins root with the retained private records under
`work/base-review-16`, `work/zlib-17-followup` and
`work/bin-writer-28-fresh`. First replay the [original checks](../zlib-review/RESULTS.md#offline-replay)
including the signature controls. Then run with Python 3.14 as tested.

```sh
set -eu
umask 077
out=$(mktemp -d "$PWD/work/zlib-17-followup/check.XXXXXXXX")
python3 -B docs/evidence/zlib-followup/replay.py.txt "$PWD/work" > "$out/report.json"
shasum -a 256 "$out/report.json"
```

Expected SHA-256 is
`44818a64c52a753e2b27c21c7d5d4d4e69cdff5b4137bb08a823341a8a1867d9`.
Stop on any missing input, unexpected result or mismatched digest.
Retain failures including the initial sandbox DNS refusal, unavailable
attestation, unsupported header and compression difference.
