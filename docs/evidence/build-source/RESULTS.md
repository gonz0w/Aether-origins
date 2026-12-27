# Signed build inputs for the first offline batch

SPDX-License-Identifier: BSD-2-Clause

**Hold admission and execution.** On 2026-12-21 (observed host UTC, no
trusted clock claim), [#29](https://github.com/gonz0w/Aether-origins/issues/29)
screened existing [build roles](../../BASE-PACKAGES.md) after Cam parked
[zlib](../zlib-followup/RESULTS.md). CPython is the strongest maintained
selection within the store limit. LLVM has the strongest signed revision
evidence. Neither meets [source confidence](../../contracts/SOURCE-CONFIDENCE.md).
No catalog, trust, size or execution change follows.

## CPython for Meson

[Meson 1.12.1](https://github.com/mesonbuild/meson/blob/1.12.1/setup.cfg)
requires Python 3.10 or later. [Ninja bootstrap](../../../packages/BUILD-TOOLS.md)
also uses Python. This is a build-machine need, with no requirement for
this exact Python patch level in every image. [PEP 745](https://peps.python.org/pep-0745/)
lists 3.14.11 on December 8 and schedules 3.14 maintenance through 2027
and security fixes through October 2030. Recheck at decision time.

The [selected archive](../../../packages/base/python/3.14.11/source.kv)
matches all 31,546,553 bytes by length and SHA-256
`f5ef0f2eee3292c1f4bc08318f5325fa1fbb050d1f1182ec44f261492281a1c4`.
The Sigstore message signature verified offline under the existing
unenrolled snapshot with [Python’s published identity](https://www.python.org/downloads/metadata/sigstore/)
`hugo@python.org`, issuer `https://github.com/login/oauth`, transparency
log and timestamp authority evidence. **The signature covers the gzip.**
It gives no source revision. The archive contains no literal full Git
commit ID for this release. Homebrew and pyenv record the same digest.
Neither record shows an independent archive-to-revision comparison.
The xz records cannot confirm this gzip.

| Reconstructed Git object | Identifier |
| --- | --- |
| Unsigned v3.14.11 tag | `6420fbb94085c287032273048a8894732872529b` |
| Unsigned commit | `28de0e370c679378fe11ef1de8aecc6df1329e99` |
| Root tree | `2e127be9b656f3c0e3181a9b3fd4a46a3153df0b` |

GitHub and the Chromium Git mirror agree on these references. Both
represent one history. The [content replay](replay.py.txt) recomputes
the Git IDs from the listing and metadata. It compares file bodies
against Git blob IDs, without fetching an independent source export.
Those IDs check Git consistency only. The tar has 435 directories
including the root and 5,151 regular files. All file hashes match the
separately published SPDX inventory. Its signature lookup failed and
its 24 packages still need dependency and license review.

- 4,986 common paths match their blob IDs directly. The other 164
  match after CRLF to LF conversion in memory only. Common modes match.
- 184 Git files are absent, including 145 under `Misc/NEWS.d`, seven
  under `Misc/mypy` (all four symlinks), 26 under `.github`, four under
  `.azure-pipelines`, `.gitignore` and `.gitattributes`. Another 24
  directories are absent. No links ship in this archive.
- Only `Misc/NEWS` is added (2,375,277 bytes, SHA-256
  `645dc367c70d8fcc3dd69e00d9795a48f1f710d178708f232f34330c6a1ce775`).
  The SPDX creator version points to [release tooling](https://github.com/python/release-tools/blob/f76cd4e261f8be20a906c4df0004cc2cfa6ae834/release.py#L708-L770)
  that exports a tag, runs a news merge and removes metadata. That
  revision identifies the tools. It does not identify the CPython
  input or prove how the release was generated. Reproduction or
  independent review of these deltas remains open.

## LLVM shared CMake modules

LLVM includes `../cmake/Modules/LLVMVersion.cmake`. The
[selected 21.1.8 module](../../../packages/base/llvm-cmake/21.1.8/source.kv)
is 8,980 bytes. Offline GitHub CLI verification bound that exact
archive to `2078da43e25a4623cab2d0d60decddf709aaea28` and rejected
the newer commit. Current maintenance of this older selection remains
unestablished.

The [23.1.8 release](https://github.com/llvm/llvm-project/releases/tag/llvmorg-23.1.8)
lists no standalone CMake source asset. We verified the signed SLSA v1
statement for `llvm-project-23.1.8.src.tar.xz`, SHA-256
`3c29e3e3f31b01df916fabbbf3590bb1901e6e88f96daa1891f9722a33916433`.
The signed dependency resolves `refs/tags/llvmorg-23.1.8` to
`8bd1f7f0e77138b8a5a310dd1d74e74510aa32a3`. The caller is
`release-tasks.yml`, the signing workflow is `release-sources.yml`,
and the issuer is `https://token.actions.githubusercontent.com`.
FreeBSD records the same size and digest. The stated 179,149,036 bytes
exceed the [80 MiB store limit](../../man/man1/source-store.1).
We did not download or verify those archive bytes. No evidence transfers
across versions, to an extracted subset or from the GitHub workflow
to an independent authority.

## What would unblock #12

The [49 pinned responses and eight HTTP 404 observations](inputs.json)
include the Meson PyPI provenance lookups and digest-specific GitHub
lookups for Meson, CMake, Ninja and CPython. Absence at an endpoint
leaves coverage unknown. The PSF advisory index and empty GitHub result
cannot clear the interpreter or its bundled inputs. No negative advisory
conclusion or independently trusted mapping was established.

Resume on two authenticated, independently derived statements for one
supported selection's exact version, archive digest and full revision.
Use creator plus independent distribution, or two independent trusted
distributions with explicit creator-gap review. Mere mirrors, another
checksum, or an Origins comparison of upstream records cannot supply
the pair. Independently establish authority, verifier and root bootstrap,
time, validity, revocation, control history and withdrawal status.
Complete the delta, license, dependency and [dated advisory](../../contracts/SOURCE-COVERAGE.md)
reviews before Cam's decision. The [batch](../../contracts/BUILD-EVIDENCE.md#plan-the-first-real-batch)
also needs exact consumer pins, bootstrap and target audit, owner
authorization and two isolated workers. No upstream contact or builds.

## Offline replay

From the checkout root, with the original private receipts, run the
following separately. Stop on any failure or unexpected output.
No package code runs. The normal gate needs no private inputs or Node.
Use only the recorded, separately inspected host tools for this evidence.

```sh
review="$PWD/docs/evidence/build-source"
python3 -B "$review/replay.py.txt" "$PWD/work"
cd work/build-source-29
env -i PATH=/usr/bin:/bin /opt/homebrew/bin/node < "$review/verify.cjs.txt"
```

The path report SHA-256 is
`ef23e425a1a02ec016acb5efa3be70d6b111709c42db664946ca6b34bdd90aa0`
(Python 3.14.7). The [signature replay](verify.cjs.txt) uses Node
26.8.1 with npm's existing `@sigstore/verify` 3.1.1, default thresholds
and the measured [screen](../provenance-screen/RESULTS.md) snapshot.
The output including loaded module paths and hashes has SHA-256
`a50fb51ee309eb56a544aae7cd5b1d7f70293fa417ca773343ac01fe983be00d`.
It rejects wrong signer and issuer for both inputs, changed Python bytes
and changed LLVM payload. The last fails at the transparency log body
check before signature verification. Retain the initial wrong error-code
expectation, refused parent traversal, unavailable records and DNS failure.

For the old module use GitHub CLI 2.98.0 with empty configuration in
the same private directory. First check the [prior root](../provenance-screen/RESULTS.md),
archive pin and the SHA-256 of `clang.jsonl`
(`bb11319a6d31bb9a0123f909b3e06496240c4f580c516e9835f42b3252c3e0cd`). The exact flags for `gh attestation verify` are below. Expect
a source digest error when replacing only the commit with the 23.1.8 ID.

```sh
env -i HOME="$PWD/home" GH_CONFIG_DIR="$PWD/home" PATH=/opt/homebrew/bin:/usr/bin:/bin \
  GH_NO_UPDATE_NOTIFIER=1 GH_NO_EXTENSION_UPDATE_NOTIFIER=1 \
  gh attestation verify ../or04-llvm/cmake-21.1.8.src.tar.xz -R llvm/llvm-project \
  --bundle ../provenance-18/clang.jsonl --custom-trusted-root ../provenance-18/root.jsonl \
  --source-ref refs/tags/llvmorg-21.1.8 --source-digest 2078da43e25a4623cab2d0d60decddf709aaea28 \
  --cert-identity https://github.com/llvm/llvm-project/.github/workflows/release-sources.yml@refs/tags/llvmorg-21.1.8 \
  --cert-oidc-issuer https://token.actions.githubusercontent.com --format json
```
