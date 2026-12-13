# LLVM 21.1.8 source inputs

SPDX-License-Identifier: BSD-2-Clause.

The [first C build](BUILD-TOOLS.md#first-c-build) used host Clang, LLD,
llvm-ar, llvm-ranlib, llvm-nm and llvm-readelf from the 21.1.8 series.
Use the [matching upstream release](https://github.com/llvm/llvm-project/releases/tag/llvmorg-21.1.8)
for this comparison. Version alignment alone cannot reproduce those host
binaries or establish that this release should ship.

## Measured archives

These eight unchanged archives total 10,156,408 bytes. Each link opens
a source record. The local names distinguish shared LLVM build inputs
from the CMake program and other independent packages. No patches or
executable recipes accompany these records.

| Source | Archive bytes | Use |
| --- | ---: | --- |
| [llvm-cmake](base/llvm-cmake/21.1.8/source.kv) | 8,980 | Shared LLVM build modules including version and policy settings |
| [lld](base/lld/21.1.8/source.kv) | 1,772,380 | Linker sources for B05-04 |
| [compiler-rt](base/compiler-rt/21.1.8/source.kv) | 2,642,260 | Target compiler builtins for B05-05, with other runtime selections still open |
| [llvm-runtimes](base/llvm-runtimes/21.1.8/source.kv) | 8,512 | CMake entry point for the runtime builds |
| [libunwind](base/libunwind/21.1.8/source.kv) | 121,872 | Unwind support for B05-09 |
| [libcxxabi](base/libcxxabi/21.1.8/source.kv) | 584,788 | C++ ABI support for B05-09 |
| [libcxx](base/libcxx/21.1.8/source.kv) | 4,561,840 | C++ standard library and headers for B05-09 |
| [llvm-third-party](base/llvm-third-party/21.1.8/source.kv) | 455,776 | Optional upstream test and benchmark sources, outside the initial payload |

Keep the upstream project layout when designing a private build. The
[LLVM build definition](https://github.com/llvm/llvm-project/blob/llvmorg-21.1.8/llvm/CMakeLists.txt)
requires CMake 3.20 or later and includes modules in a sibling cmake
directory. Supply host CMake and a host C++ compiler before attempting
the cross-build. Test the core tools, Clang resource headers and LLD with
B05-01 before including C++ runtimes in the installed toolchain. Keep the
[existing musl source](base/musl/1.2.6/source.kv) and the Aether SDK
requirements separate. A complete source layout and bootstrap are still
unproven.

## Missing compiler sources

The [release metadata](https://api.github.com/repos/llvm/llvm-project/releases/tags/llvmorg-21.1.8)
lists the following assets and detached signatures. Only their published
metadata was recorded. These files exceed the [local store limit](../docs/contracts/LOCAL-STORE.md)
of 16,777,216 bytes per object.

| Upstream asset | Reported bytes | Role |
| --- | ---: | --- |
| llvm-21.1.8.src.tar.xz | 77,744,808 | Core libraries and tools including llvm-ar and llvm-ranlib |
| clang-21.1.8.src.tar.xz | 27,016,228 | Front end and resource headers |
| llvm-project-21.1.8.src.tar.xz | 158,958,576 | Alternative combined tree containing both projects |

Prefer the separate upstream archives. The largest required object would
be 77,744,808 bytes. An 80 MiB ceiling would fit both individually and
keep the combined tree out. This is a proposal for owner review. Keep
the current limit until the store, [package contract](../docs/contracts/PACKAGE-TREE.md),
consumer and storage budgets have been reviewed together. The 1 GiB
[source record proposal](../docs/contracts/SOURCE-RECORDS.md) grants no
additional capacity. Preserve original signatures and bytes without
splitting or repacking. Test boundary sizes, interruption, corrupt input,
temporary space and readback before accepting larger files.

Archive admission and safe extraction need separate decisions. The
[research intake](../tools/research_intake.py) only handles fixed dash
and Toybox profiles. It limits expansion to 16 MiB and 1,024 members.
The [archive inspection](../docs/evidence/llvm/inspection.json) found that
libcxx alone has 14,081 members and a 68,915,200-byte tar
stream. LLD has 4,130 members. Do not send these xz files through that
intake. Review expanded sizes, paths, member types and licenses first.
Preserve each project's notices, including the separate benchmark and
GoogleTest terms. Review the shared modules against the parent project's
[license](https://github.com/llvm/llvm-project/blob/llvmorg-21.1.8/LICENSE.TXT).

## What was verified

On 2026-12-13 the [observation](../docs/evidence/llvm/observations.json)
matched sizes and SHA-256 values for eight archives and eight .sig files.
GnuPG checked the detached signatures in an isolated directory against
[LLVM's published keys](https://releases.llvm.org/release-keys.asc).
All eight matched the key labeled Douglas Yung, fingerprint
`FFB3368980F3E6BB5737145A316C56D064CACBA5`. All eight single-byte
changes failed signature verification. LLVM's [release manager announcement](https://discourse.llvm.org/t/release-managers-for-the-upcoming-21-1-3-and-21-1-4/88316)
gives context for the signer. Independent key approval, revocation review
and authorization for this release remain open. No key was enrolled.
Each record retains deferred trust.

The [pkg-mgr verifier](https://github.com/gonz0w/Aether/blob/18ffb671f44d9c2e036c1f535d21ae4ca1af10cb/pkg-mgr/mk/verify-metadata.sh)
accepted all eight originals and rejected eight changed and eight truncated
copies. The [Origins fixture](../docs/evidence/llvm/store.json) stored,
verified and returned the exact originals. Neither result grants permission
to extract, build, publish or install these sources.

To repeat the private observations, use the original release.json and
release-keys.asc snapshots and the eight named archive/signature pairs in
work/or04-llvm. The metadata endpoints can change. Stop on a different
snapshot and review it separately. Use a checkout matching the recorded
verifier, Python 3, Git, GnuPG with gpgv and the existing host tools.

```sh
python3 -B docs/evidence/llvm/observe.py.txt /absolute/path/to/Aether
python3 -B docs/evidence/llvm/store.py.txt
```

The second command creates a new private store. The ordinary offline suite
needs neither downloads nor a sibling checkout. It checks the eight records
and the size boundary against the retained evidence.
