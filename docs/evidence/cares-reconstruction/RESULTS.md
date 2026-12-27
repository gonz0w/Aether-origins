# Reconstructing c-ares 1.34.9

SPDX-License-Identifier: BSD-2-Clause. Observed 18 December 2026 UTC
on the development host. No authenticated clock.

> [Issue 22](https://github.com/gonz0w/Aether-origins/issues/22) retired c-ares.
> This historical comparison grants no admission and sets no current priority.

**Hold.** The [pinned source](../retired-sources/base/c-ares/1.34.9/source.kv)
and Debian's import have the same file tree. We recreated the exact
uncompressed tar stream from separately obtained files, including nine
generator outputs still borrowed from that import. We did not reproduce
the compressed bytes or independently generate those nine files.
[Issue 20](https://github.com/gonz0w/Aether-origins/issues/20) supplies
a repeatable local comparison under the existing
[source policy](../../contracts/SOURCE-CONFIDENCE.md#offline-source-reconstruction).
It cannot count as either required provenance statement.

## What matched

| Object | Reconstructed identity |
| --- | --- |
| [Creator tag v1.34.9](https://api.github.com/repos/c-ares/c-ares/git/tags/0b88066f79ac9745d6819899f1794df91b73c873) | `0b88066f79ac9745d6819899f1794df91b73c873` |
| [Creator commit](https://github.com/c-ares/c-ares/commit/bc91829cce983a35ec01f5dbc05465858a3df469) | `bc91829cce983a35ec01f5dbc05465858a3df469` |
| Creator tree from both GitHub and Debian exports | `9fe28233120dbb5bd69c8f74513979cd8df52789` |
| [Debian import](https://salsa.debian.org/debian/c-ares/-/commit/e13bce2564de0141ee808c467bfe3d3456130522) | `e13bce2564de0141ee808c467bfe3d3456130522` |
| Debian import tree, pristine-tar tree ID and tree calculated from release | `8f0b31b0aeade4cc68581af21f0feb9a0d20a0da` |
| Reconstructed 5,836,800-byte tar, SHA-256 | `a57f51bc0906907841ad5e97dcecf3f9df047236371af2eb8ab5f2763d4966c3` |

[Git object serialization](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects)
reproduces both commits, including the creator's embedded signature and
the import's two parents and literal message. The second parent is the
creator revision. The exported regular files and directories reconstruct
the root by hashing all blobs, executable modes and nested trees in Git
order. The recursive listing reports 586 paths below the root, no links
or gitlinks and no truncation. The exact object IDs establish consistency.
No Git signature or SLSA identity was authenticated by this calculation.

The original 1,083,895-byte gzip SHA-256 is
`9364b70a12eb59a06830fb488d9357f90100dff0d98b23ea3593a183d43e6f2f`.
The [Debian descriptor](https://deb.debian.org/debian/pool/main/c/c-ares/c-ares_1.34.9-1.dsc)
records that digest. Debian's original archive matches the release.
The packaging tag message points to the import and to the
[pristine-tar branch snapshot](https://salsa.debian.org/debian/c-ares/-/tree/b7de4e83a68a6182e05b88d9e0f5cbbbf9661bf1).
Its archived manifest supplies the order of all 553 entries, including
the enclosing directory. Its digest field and tree pointer match.
This is consistent with repackaging the release. It does not show
independent verification of upstream generation by Debian.

## Where the 532 release files came from

| Files | Evidence used to reconstruct their bytes |
| ---: | --- |
| 507 | Identical regular files in both revision exports. No common path had changed bytes, type or executable status |
| 1 | include/ares_build.h is identical to the revision's include/ares_build.h.dist |
| 13 | Five Automake helpers, two configuration scripts, five Libtool macros and ltmain.sh from pinned Ubuntu package data |
| 2 | Reconstructed aclocal.m4 and aminclude_static.am by literal substitutions on pinned inputs |
| 9 | Copied from Debian's import. Independent generation remains open |

The [release workflow](https://github.com/c-ares/c-ares/blob/bc91829cce983a35ec01f5dbc05465858a3df469/.github/workflows/package.yml)
uses mutable runner and action references. The helper comparison reads
[Automake](https://mirrors.edge.kernel.org/ubuntu/pool/main/a/automake-1.16/automake_1.16.5-1.3ubuntu1_all.deb),
[autotools-dev](https://mirrors.edge.kernel.org/ubuntu/pool/main/a/autotools-dev/autotools-dev_20220109.1_all.deb)
and [Libtool](https://mirrors.edge.kernel.org/ubuntu/pool/main/libt/libtool/libtool_2.4.7-7build1_all.deb)
as data. Their matches do not identify or authenticate the actual runner.
Debian's Libtool 2.4.7-7~deb12u1 ltmain.sh differed. Keep that comparison
separate from Ubuntu's matching 2.4.7-7build1 file. No version substitution.

For aclocal.m4 the replay uses literal templates, a fixed choice of 20
Automake macros, recorded version strings and 24 local include names.
For aminclude_static.am it uses the revision's coverage macro, observed
empty defaults and release timestamp. These are narrowly scoped byte
reconstructions. No generator, project script or package code ran.
The nine outstanding files are configure, src/lib/ares_config.h.in and
Makefile.in in the root, docs, include, src, src/lib, src/tools and test.
They require independent reproduction or full content and provenance review.
The observed labels Autoconf 2.71 and Automake 1.16.5 do not identify the
complete environment.

The release adds those 25 files and the config directory. It omits
54 files and six directories from the creator tree, including CI files,
build tooling, license texts under LICENSES, notices and documentation.
LICENSE.md remains. Keep the omissions for license and source review.
The private report preserves all paths and both modes. The only common
permission difference was the Git exports' group-write bit.

## Boundaries and remaining holds

The replay generates V7 tar headers using the release's observed owner
IDs, timestamps, padding and layout. It compares the resulting bytes
directly with the decompressed original. No original file bodies are
used as reconstruction inputs outside the comparison. The nine imported
files may themselves derive from that original. Recompression with
Apple gzip using -n -9 produced 1,084,206 bytes with SHA-256
`c4c90b03215b6fd884a5716a35374dbb741317ef91d6df6f2e8acaf8ffdd31ed`.
Keep the mismatch. The [pristine-tar](https://manpages.debian.org/unstable/pristine-tar/pristine-tar.1.en.html)
wrapper specifies GNU gzip. GNU gzip, pristine-tar and xdelta3 were not
available here. No tool installation, delta application or alternate pin.

[The earlier screen](../provenance-screen/RESULTS.md) and
[Debian key comparison](https://github.com/gonz0w/Aether-origins/issues/19)
remain applicable. The observed key extension postdates the descriptor
signature. Historical validity, authenticated time, revocation, creator
attestation verification, independent derivation and signer authority
remain unresolved. All other source gates, including advisory, dependency,
licensing and owner decisions, remain open. No release eligibility follows.

## Private replay

The [script](replay.py.txt) checks [18 pinned inputs](inputs.json)
in work/provenance-18 and work/reconstruction-20 plus the source record.
It uses Python 3.14 for standard-library Zstandard and the exact recorded
/usr/bin/bsdtar to read the pinned package data stream. Run on the
preserved host from the stable physical checkout. No network, checkout,
package installation or filesystem extraction is needed.

```sh
set -eu
umask 077
out=$(mktemp -d "$PWD/work/reconstruction-20/recheck.XXXXXXXX")
python3 -B docs/evidence/cares-reconstruction/replay.py.txt >"$out/report.json" 2>"$out/log"
shasum -a 256 "$out/report.json"
```

Expected report SHA-256 is
`09c8763bab673de3490f34f5833669325ab129cd457dae4cb4091a33ec84a288`.
A differing result, missing input or changed verifier stops replay.
Retain failures with the review. Expected failed evidence includes
sandbox DNS, Ubuntu directory access, the missing Debian commit signature
endpoint, a first incorrect newline assumption for the import commit and
the compression mismatch. The ordinary gate covers the
[synthetic tree tests](../../../tests/test_reconstruction.py) separately.
