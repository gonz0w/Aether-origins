# Which existing sources merit full review?

18 December 2026 UTC on the review host. No independent clock.
SPDX-License-Identifier: BSD-2-Clause.

> [Issue 22](https://github.com/gonz0w/Aether-origins/issues/22) retired c-ares.
> This historical comparison grants no admission and sets no current priority.

**Original recommendation.** Start with c-ares 1.34.9. Keep all 140 selections on hold.
This [#18](https://github.com/gonz0w/Aether-origins/issues/18) screen
found no pair of independently authenticated statements, each binding
the package, version, exact archive SHA-256 and creator revision. The
[admission policy](../../contracts/SOURCE-CONFIDENCE.md) still applies.
A lead indicates where to spend review effort. It grants no trust, source
approval, base selection, permission to build or assurance about CVEs.

## Order of review

1. **[c-ares 1.34.9](../retired-sources/base/c-ares/1.34.9/source.kv)**
   has the clearest downstream connection to the upstream commit and the
   smallest release delta of the two projects compared file by file.
   Resolve Debian authority and independent derivation first.
2. **[jq 1.8.2](../../../packages/base/jq/1.8.2/source.kv)** is the best
   small example for reproducing a workflow attestation check. Seek an
   independent revision statement and account for vendored Oniguruma.
3. **[LLVM 21.1.8](../../../packages/LLVM.md)** has the broadest
   workflow evidence. Ten components share one pipeline. Try the small
   llvm-cmake input first if a distribution can supply an exact mapping.
   Preserve separate decisions and the full toolchain closure.
4. **[OpenSSL 3.5.10](../../../packages/base/openssl/3.5.10/source.kv)**
   is a secondary lead. The [immutable release](https://github.com/openssl/openssl/releases/tag/openssl-3.5.10)
   bundle names the pinned digest and annotated tag object
   `777d7e2866af4d21e9b1080c696ba5422b953d4f`. Resolve and verify the
   underlying commit. No signature verification or repeat download of
   the 53,337,293-byte archive here. The platform controls this statement.
   [Release attestations](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases)
   alone cannot show who derived the archive from source.

## What was checked

The frozen [inventory](../../DEVELOPMENT.md#offline-source-inventory)
at `e928db853fba9cd1dc469b8adf949d291ecb1596` has 140 top-level
records, 138 distinct archives and one shared archive for Toybox,
toybox-dev and wc. All pins still defer verification. Reconciled sizes
and hashes with earlier receipts, including the original comparison
documents for 116 catalog entries. All 116 contain the expected digest.
102 point to Homebrew. Reuse of a comparison document adds no witness.
No dependency lock, grammar or embedded copy inherits a result.

Each archive appears once below. Rows show the kind of evidence inspected,
without assigning points. Only selected leaders received new archive and
cryptographic checks. The private report keeps full digests, selection
IDs, intake references, shared consumers, leads and limitations.

| Lead inspected | Archives | Boundary |
| --- | ---: | --- |
| Workflow bundle | 11 | jq and ten LLVM components. Conditional local verifier success |
| SLSA envelope | 1 | c-ares payload inspected. Envelope authentication open |
| Immutable release bundle | 1 | OpenSSL tag object, unverified |
| Other hosted asset digest | 17 | SHA-256 and size match. Eleven also list an adjacent .asc or .sig |
| Hosted asset size only | 4 | Digest field null for cronie, libb2, logrotate and Oniguruma |
| Generated tag snapshot | 31 | Commit links from release pages give leads only. No fresh snapshot comparison |
| Direct commit URL | 2 | Rust and Cargo still need authenticated archive mappings |
| Detached signature packet | 46 | 38 SHA-256 or SHA-512, eight SHA-1. Packet parsing alone checks no signature |
| Signed message format | 1 | Python Sigstore message digest matches, no revision established |
| Checksum | 2 | libxml2 and libxslt match creator lists |
| Release note | 1 | SQLite source ID and file checksum have different scope from the archive |
| Prior hold | 2 | [Dash parked](../shell-providers/RESULTS.md), [zlib held](../zlib-review/RESULTS.md) |
| Unresolved | 19 | No usable response at the specific sidecar location checked. Other paths may exist |

SHA-1 packets appeared for bison, ed, file, help2man, lzip, musl, readline
and tar. Do not relax verification or infer a compromised archive.
[Make's expired subkey](../make-bootstrap/RESULTS.md) remains a hold.
Retain timeouts, redirects, missing objects and non-signature responses,
including HTML returned for Go. GNU mirror results replace no failed log.
No bulk advisory scan, upstream correspondence or execution of source occurred.

## Evidence behind the shortlist

For c-ares and jq the creator release assets matched the pinned sizes and
SHA-256, Alpine and Debian archive bytes, Alpine SHA-512, and the recorded
FreeBSD, Nixpkgs, Buildroot and Debian digests. This supports **corroborated
bytes**. These custodians can all use the same release. The matching
archives and the distribution records do not independently authenticate
the creator's derivation.

### c-ares

The [release](https://github.com/c-ares/c-ares/releases/tag/v1.34.9)
in-toto payload links the archive to
`bc91829cce983a35ec01f5dbc05465858a3df469`. The [annotated tag](https://api.github.com/repos/c-ares/c-ares/git/tags/0b88066f79ac9745d6819899f1794df91b73c873)
targets that revision. A suitable SLSA verifier was unavailable. Do not
credit the decoded payload as a verified statement. The [workflow](https://github.com/c-ares/c-ares/blob/bc91829cce983a35ec01f5dbc05465858a3df469/.github/workflows/package.yml)
passes a digest to a generic generator and uses mutable action references.

The [project](https://c-ares.org/download/) and Arch list primary
`DA7D64E4C82C6294CB73A20E22E3D13B5411B7CA`. GnuPG in an isolated
home with SHA-1 rejected returned VALIDSIG for both the archive and
tag payload with signer `75EB6CA0E63E90C4FF2C868FC1D15611B2E4720B`,
using key copies from Arch and Ubuntu. Trust remained undefined. One
signer, two separate signatures. No independent authority established.

The [Debian source record](https://deb.debian.org/debian/pool/main/c/c-ares/c-ares_1.34.9-1.dsc)
names the archive digest and packaging tag. That tag's message identifies
[import e13bce2](https://salsa.debian.org/debian/c-ares/-/commit/e13bce2564de0141ee808c467bfe3d3456130522),
whose second parent is the upstream revision. This is a useful chain of
pointers. It does not show an independently checked mapping. The retrieved
Debian tag2upload key copy `374D8CE4DB96E9CBD4C0972A606D084E4683C079`
produced both VALIDSIG and **EXPKEYSIG** on the source record. Stop there.
Obtain independently authenticated historical and current validity,
revocation and time evidence before relying on the signing chain.
[Buildroot](https://raw.githubusercontent.com/buildroot/buildroot/master/package/c-ares/c-ares.hash)
describes a local checksum after signature checking, without a revision.

### jq and LLVM

The [jq release](https://github.com/jqlang/jq/releases/tag/jq-1.8.2)
and [LLVM release](https://github.com/llvm/llvm-project/releases/tag/llvmorg-21.1.8)
provided bundles whose asset digests matched their release metadata.
[GitHub CLI](https://cli.github.com/manual/gh_attestation_verify) 2.98.0
verified the pinned archive files offline with the exact repository, tag
ref, source digest, workflow certificate identity and GitHub Actions OIDC
issuer against an **unenrolled** [Sigstore root snapshot](https://github.com/sigstore/root-signing/blob/main/targets/trusted_root.json)
with SHA-256 `6494e21ea73fa7ee769f85f57d5a3e6a08725eae1e38c755fc3517c9e6bc0b66`.
For the CLI, Python serialized that JSON object as a single compact line
with a final newline. The resulting root.jsonl supplied to the verifier
has SHA-256 `3c2cc7f357dc064ec527fdcd78da6e9245c21a381e1abaa0f2b62b186bcac1a1`.
The replay checks the exact transformation and both file hashes.
This tests internal consistency under that input. Root, verifier, identity
scope, authenticated time and revocation evidence still require independent
review. A wrong jq source digest failed. Retain the initial filename error
and LLVM identity rejection. LLVM's caller is release-tasks.yml. The
[called signing workflow](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/.github/workflows/release-sources.yml)
is release-sources.yml. The corrected check requires that exact identity.

- jq names `34f7186b86743a083a589741b6cea95293524108` and ci.yml.
  The [Debian record](https://deb.debian.org/debian/pool/main/j/jq/jq_1.8.2-1.dsc)
  binds the original archive digest. The examined import's parent does
  not give that upstream revision.
- LLVM names `2078da43e25a4623cab2d0d60decddf709aaea28` for all ten
  subjects. Arch's llvm21 recipe lists matching llvm, cmake and third-party
  digests. FreeBSD and Alpine records examined use the combined project
  tarball. Neither constitutes a second mapping for these components.

### Inert tree comparison

Compared each original with a GitHub archive addressed by the full
revision. Removed the enclosing folder for comparison and retained
member types, modes, link targets and regular file digests. No extraction.
A generated snapshot can omit Git data. This does not establish complete
Git tree equivalence or reproduce generated files.

| Project | Same regular file bytes at common regular paths | Release-only paths | Snapshot-only paths |
| --- | ---: | ---: | ---: |
| c-ares | 507 | 26 | 60 |
| jq | 142 | 174 | 267 |

Counts include directories in the last two columns. Common regular files
differ in group write mode. c-ares adds configure, headers and build
helpers. jq adds 153 paths under vendor/oniguruma and changes how two
manual paths use regular files, a hard link and a symbolic link. Review
every exception, generator and embedded dependency before admission.

## Offline replay

Run from the physical checkout in a stable workspace. The [fixed replay](replay.py.txt)
requires the retained private work/provenance-18 snapshot, earlier catalog
comparison documents and LLVM archives. It rechecks the evidence hashes,
prior receipts, selected statement fields and recorded verifier output.
It does not refresh evidence, rerun cryptography or grant approval. Keep
the output private. The ordinary project gate needs no private inputs.

```sh
set -eu
umask 077
out=$(mktemp -d "$PWD/work/provenance-18/recheck.XXXXXXXX")
python3 -B docs/evidence/provenance-screen/replay.py.txt >"$out/screen.json"
shasum -a 256 "$out/screen.json"
```

Expected SHA-256 is `4c1163f8b4239d0a0aa3142db97a96b4952cbcd6601ad74be12da4186db84e32`.
On drift preserve both inputs and stop. The private manifest, retrieval
logs, packet observations, verifier transcripts and member differences
remain with the review. No downstream exception transfers between rows.
