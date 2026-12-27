# Verify the offline developer archives

SPDX-License-Identifier: BSD-2-Clause.

On 2026-12-22 UTC the private store held all 54 originals selected for
[issue 34](https://github.com/gonz0w/Aether-origins/issues/34). Their
270,166,384 bytes matched the existing source records at Origins revision
`501aa4c75f6361328d43b5629550cabfd7306a01`. No version or recipe changed.

| Group in the [fixed selection](replay.py.txt) | Archives | Bytes |
| --- | ---: | ---: |
| Make, Ninja, pkgconf, musl, generators and arithmetic libraries | 18 | 54,893,145 |
| CMake, Meson, Python, network and archive dependencies | 19 | 140,341,313 |
| Build utilities, terminal, text and supporting libraries | 17 | 74,931,926 |

Nine originals were already available locally. Of the other 45, 40 matched
on the first transfer. The GNU host timed out for gzip, tar, libiconv,
gettext and patch. Fresh transfers from the kernel.org GNU mirror matched
the original byte counts and SHA-256 values. The incomplete transfers
remained outside the store. Every original passed private `put` and `verify`.

## Repeat without network access

From the physical repository root on the intake host, run the following
command with Python 3.10 or later. Git contains the source identities.
The private store is required separately.

```sh
python3 -B docs/evidence/developer-originals/replay.py.txt "$PWD/work/developer-originals-34/store"
```

Expected output with exit status 0 follows.

```text
54 original archives verified, 270166384 bytes. Admission deferred.
```

The replay checks the [catalog snapshot](../../DEVELOPMENT.md#offline-source-inventory)
and a fixed digest of the ordered names, versions, sizes and SHA-256 values.
It streams each object through the [store verifier](../../contracts/LOCAL-STORE.md).
An empty store failed at the first missing digest without a success line.
On failure, preserve the store and compare the record and original bytes
with the pinned revision before retrying. Never replace a digest to fit
a download. The ordinary repository checks require no private archives.

This set overlaps earlier observations. It adds no package records and
does not represent an installation order or a complete SDK. The
[compiler sources and Python inputs](../../../packages/inputs/README.md)
and the [LLVM components](../../../packages/LLVM.md) have separate evidence.
Authentication, licensing, advisory coverage, extraction, bootstrap compilers
and Aether builds remain outside this preservation check.
