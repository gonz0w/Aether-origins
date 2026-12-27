# CPython 3.14.11 from the Git tree

SPDX-License-Identifier: BSD-2-Clause

**Exact expanded tar match. Source on hold.** For
[#30](https://github.com/gonz0w/Aether-origins/issues/30) we derived all
122,542,080 tar bytes for the [Meson interpreter](../build-source/RESULTS.md#cpython-for-meson)
from the selected Git contents and packaging rules. The release supplied
the comparison target only. The derivation takes no release file bodies,
path order, modes, timestamps or headers. We used the prior comparison
to identify the expected results. This is a local consistency check.
It contributes **zero authenticated mappings** toward [admission](../../contracts/SOURCE-CONFIDENCE.md).

## Inputs and derivation

The observed host date was 2026-12-21 UTC. It grants no trusted time.
All three gzip objects remain private. The [verifier](../../../tools/verify_cpython.py)
fixes their SHA-256 values and sizes and checks the [catalog record](../../../packages/base/python/3.14.11/source.kv).
These are the original observations. Mirror timestamps and compressed
representations may change even when the Git contents do not. A new
observation needs separate review. Never refresh a failed pin in place.

| Private input and origin | Bytes | SHA-256 |
| --- | ---: | --- |
| [cpython-30/mirror.gz](https://chromium.googlesource.com/external/github.com/python/cpython/+archive/28de0e370c679378fe11ef1de8aecc6df1329e99.tar.gz) | 32,379,451 | `b59a5053f0153f70c0f04b2a720311a667b00f356f3d4ecd37bbeb5426e7a715` |
| [cpython-30/git.gz](https://codeload.github.com/python/cpython/tar.gz/28de0e370c679378fe11ef1de8aecc6df1329e99) | 32,162,657 | `5b3c84ef1a7e36365dfefcd5fb3ef330f5d33817c46cf1059d62940db9267945` |
| [build-source-29/pyarchive](https://www.python.org/ftp/python/3.14.11/Python-3.14.11.tgz) | 31,546,553 | `f5ef0f2eee3292c1f4bc08318f5325fa1fbb050d1f1182ec44f261492281a1c4` |

1. The Chromium mirror has 5,330 regular files, 458 directories and
   four links under `Misc/mypy`. We hashed the link text without
   following it. The full tree is `2e127be9b656f3c0e3181a9b3fd4a46a3153df0b`.
   With the [prior pinned metadata](../build-source/inputs.json), Git
   serialization reproduces commit `28de0e370c679378fe11ef1de8aecc6df1329e99`
   and unsigned tag `6420fbb94085c287032273048a8894732872529b`. The commit
   is unsigned too. Git IDs check consistency only.
2. The tree's DOS checkout rules reproduce the 164 line-ending changes.
   Every resulting path, Git mode, file body and literal link target
   matches the GitHub export after accounting for its enclosing directory
   and archive modes. The two exports share the same source history.
3. We rendered `Misc/NEWS` from 128 version files containing 15,580
   records. The 17 remaining files under `Misc/NEWS.d` are next-release
   README files. The verifier orders versions, formats sections and
   issue prefixes and wraps paragraphs at 76 columns. The result is
   2,375,277 bytes with SHA-256
   `645dc367c70d8fcc3dd69e00d9795a48f1f710d178708f232f34330c6a1ce775`.
   [blurb 2.3.0](https://pypi.org/project/blurb/2.3.0/) was a formatting
   reference only (source archive SHA-256
   `f50ec94ffdec5a1a6d423dd7267e5fcc9a6c149fc61b1a236e07030ed4c5e8cc`).
   We neither ran it nor established which version the publisher used.
4. Following the observed [release rules](https://github.com/python/release-tools/blob/f76cd4e261f8be20a906c4df0004cc2cfa6ae834/release.py),
   omit `.gitattributes`, `.gitignore`, `.github`, `.azure-pipelines`,
   `Misc/NEWS.d` and `Misc/mypy` including all four links. Exactly 184
   non-directory entries and 24 directories drop out. Add the news and
   versioned root. The 5,151 files and 435 directories match in sorted
   traversal order, with commit time 1796732655, numeric zero owners,
   0644 or 0755 permissions, 12 long-path PAX records and all padding.
   The tar SHA-256 is
   `d6f877fc907b1b1c011bca8cdc87bb4811342203adcc6a78ddc0baefd10a1718`.

## Limits on the result

Apple gzip 487.60.2 with `-9n` on the reconstructed tar produced
31,516,835 bytes with SHA-256
`9036d61549843cd593a67280f0f35e0ac20de390374d6999afba49fe2d69acd1`.
The compressed bytes differ. GNU gzip was unavailable. We kept the
original archive and preserved this result separately.

The [signature replay](../build-source/RESULTS.md#offline-replay) still
verifies the exact gzip under an unenrolled snapshot. It authenticates no
source revision. The local derivation explains the prior content deltas.
It cannot establish how the publisher built the archive, authenticate the
Git history or supply a statement from another authority. The two host
interpreters used the same verifier and evidence.

[#29](https://github.com/gonz0w/Aether-origins/issues/29) still requires
two independently authenticated statements binding the exact package,
version, gzip digest and revision. Require a creator and independent
distribution, or two trusted independent distributions with explicit
creator-gap review. Both must have checked the mapping themselves.
Recheck bootstrap, control, validity, revocation, time, support, withdrawal,
licenses, offline closure and dated advisory coverage including bundled
components. No claim of safety, signer enrollment, owner admission or
[#12](https://github.com/gonz0w/Aether-origins/issues/12) execution follows.

## Private replay

Run from the physical checkout with the original private inputs. Keep
the output private and retain failed attempts. Check the exact report
digest before relying on the result. Verify signatures separately using
the linked prior procedure. A missing or changed input stops the replay.

```sh
set -eu
umask 077
out=$(mktemp -d "$PWD/work/cpython-30/recheck.XXXXXXXX")
python3 -B tools/verify_cpython.py "$PWD/work" >"$out/report.json" 2>"$out/log"
shasum -a 256 "$out/report.json"
```

Python 3.14.7 and 3.13.15 produced the same report SHA-256
`ecea71afa07d1f8f8b6e5ef66592332019c7f86dd83582aa971f030206cac7b4`.
The path differences agree with the prior replay. Synthetic tests need
no archives. The earlier c-ares report reproduced with the shared Git
tree helper. Retained failures include sandbox DNS, unavailable formatting
reference paths, initial inspection and path errors, the missing-module
test and a fixture whose writer stripped the mirror's mode bits.
