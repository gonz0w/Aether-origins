# LLVM 21.1.8 archive review

SPDX-License-Identifier: BSD-2-Clause.

On 2026-12-15, the [offline replay](observe.py.txt) checked the ten
[split originals](../../../packages/LLVM.md) against the earlier
[component](../llvm/observations.json) and [compiler](../llvm-core/observations.json)
receipts. All source records, archives and detached signatures matched
their SHA-256 values. All ten signatures verified against the saved key
with fingerprint `FFB3368980F3E6BB5737145A316C56D064CACBA5`.
The size and digest check rejected a shortened copy and a one-byte
change per archive before decompression. All ten carried the same PAX
comment, `2078da43e25a4623cab2d0d60decddf709aaea28`. Key authorization,
revocation review and source authenticity remain open.

## What would need to change for extraction

The [inventory](inspection.json) covers 135,243 members in 1,699,471,360
decompressed tar bytes. These are stream sizes. Disk space for a source
tree and build outputs must be budgeted separately. No tree was written.

| Component | Tar bytes | Members | Files over 1 MiB | Long paths | Symlinks |
| --- | ---: | ---: | ---: | ---: | ---: |
| LLVM | 1,180,579,840 | 76,213 | 83 | 96 | 3 |
| Clang | 380,241,920 | 35,395 | 12 | 39 | 14 |
| compiler-rt | 43,571,200 | 4,860 | 5 | 0 | 0 |
| libcxx | 68,915,200 | 14,081 | 1 | 7 | 0 |
| libcxxabi | 6,563,840 | 181 | 1 | 0 | 0 |
| libunwind | 880,640 | 80 | 0 | 0 | 0 |
| LLD | 15,831,040 | 4,130 | 0 | 0 | 0 |
| cmake | 40,960 | 17 | 0 | 0 | 0 |
| runtimes | 40,960 | 15 | 0 | 0 | 0 |
| third-party | 2,805,760 | 271 | 0 | 0 | 0 |

Long paths exceed the [gzip intake](../../../tools/research_intake.py)
limits of 240 characters, 16 components or 64 characters per component.
That intake also caps expansion at 16 MiB and members at 1,024. Its
Toybox exceptions do not apply here. No duplicate or case-folded names,
hardlinks, special modes or other member types were observed. LLVM's
three links are under utils/mlgo-utils. Clang's fourteen are under test,
including relative targets with parent components. No links were followed
or approved. The inventory alone cannot establish safe extraction.

Start a separate extraction review with compiler-rt. Its five large
files are all under test/builtins/Unit. The largest, udivmodti4_test.c,
is 16,125,794 bytes. The entire lib/builtins directory has 434 files
totaling 932,797 bytes across architectures. That directory alone omits
shared build inputs. Preserve the archive and test data. Review exact
per-file exceptions, PAX metadata, xz memory and output bounds, path
checks and a private destination before writing any source files. Keep
links denied for this component and existing profiles unchanged.

## Notices

The inventory hashes files named for licenses, notices, copyright and
copying. Review individual file headers too. The compiler-rt LICENSE.TXT
includes the LLVM exceptions, a third-party section at lines 224–234 and
legacy terms at lines 237 onward. LLVM also carries separate Support,
BLAKE3, regex, YAMLParser and lit notices. Check benchmark, GoogleTest,
GoogleMock and any used third-party headers separately. Neither cmake nor
runtimes yielded a matching notice filename. Resolve those against the
parent release before use. This is an index for license review.

## Repeat offline

From the checkout root, use the original private inputs listed in the
[LLVM guide](../../../packages/LLVM.md#compiler-archive-verification)
and its eight-component section. Use Python 3.10 or later with assertions,
GnuPG and gpgv. The script works only with these snapshots. It uses a
temporary local keyring, a 120-second alarm per scan, the previously
recorded tar sizes and a ceiling of 200,000 members per archive. It
reads selected files in memory and never runs package code.

```sh
umask 077
mkdir -p work/or04-llvm-review
python3 -B docs/evidence/llvm-review/observe.py.txt > work/or04-llvm-review/replay.json &&
    cmp docs/evidence/llvm-review/inspection.json work/or04-llvm-review/replay.json
```
