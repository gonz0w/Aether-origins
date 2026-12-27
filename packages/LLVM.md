# LLVM 21.1.8 source inputs

SPDX-License-Identifier: BSD-2-Clause.

The [earlier host link](BUILD-TOOLS.md#earlier-host-link) used host Clang, LLD,
llvm-ar, llvm-ranlib, llvm-nm and llvm-readelf from the 21.1.8 series.
Use the [matching upstream release](https://github.com/llvm/llvm-project/releases/tag/llvmorg-21.1.8)
for this comparison. Version alignment alone cannot reproduce those host
binaries or establish that this release should ship.

## Measured archives

These ten unchanged archives total 114,917,444 bytes. Each link opens
a source record. The local names distinguish shared LLVM build inputs
from the CMake program and other independent packages. No patches or
executable recipes accompany these records.

| Source | Archive bytes | Use |
| --- | ---: | --- |
| [llvm](base/llvm/21.1.8/source.kv) | 77,744,808 | Core libraries, llvm-ar, llvm-ranlib and inspection tools |
| [clang](base/clang/21.1.8/source.kv) | 27,016,228 | C and C++ front ends and resource headers |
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

## Storage and extraction

The [local store](../docs/contracts/LOCAL-STORE.md) and [package records](../docs/contracts/PACKAGE-TREE.md)
allow 1,073,741,824 bytes (1 GiB) per original archive. The split release
fits without repacking. The [release manifest](https://api.github.com/repos/llvm/llvm-project/releases/tags/llvmorg-21.1.8)
lists the combined llvm-project archive at 158,958,576 bytes. Its metadata
remains in the historical receipt. The combined 21.1.8 remains unselected.
The [full 23.1.8 archive](README.md#full-toolchain-sources) is a separate candidate.
The [restricted TUF fixture](../docs/contracts/TUF-TOP-LEVEL-PROFILE.md)
allows up to 1 GiB per signed target. Both large source archives fit
that size limit. Local storage does not enable authenticated distribution.

The [xz indexes](../docs/evidence/llvm-core/inspection.json) report
1,180,579,840 bytes for the LLVM tar stream and 380,241,920 for Clang.
The [offline inspection](../docs/evidence/llvm-review/RESULTS.md)
measured both sizes and inventoried all ten archives without writing
source trees. The [research intake](../tools/research_intake.py) handles
fixed gzip profiles for dash, GNU Make and Toybox. It cannot admit these
xz files. Review bounded extraction separately, starting with compiler-rt.
Preserve each project's notices, including the separate benchmark and
GoogleTest terms. Review the shared modules against the parent project's
[license](https://github.com/llvm/llvm-project/blob/llvmorg-21.1.8/LICENSE.TXT).

## Vanilla compiler-rt builtins

For B05-05, try the standalone `compiler-rt/lib/builtins` CMake entry
before considering a patch. It targets a static runtime without selecting
the whole sanitizer and profiling suite. This is a proposal from the
[pinned source](base/compiler-rt/21.1.8/source.kv) and
[inspected file hashes](../docs/evidence/llvm-review/inspection.json).
No configuration or build has run. These are upstream CMake settings.
There is no Origins flag resolver for them.

The standalone entry (lib/builtins/CMakeLists.txt lines 5–40) needs CMake
3.20+, C, C++ and assembly tools and the sibling cmake tree. Preserve the
LLVM layout. Supply the matching LLVM CMake package via `LLVM_CMAKE_DIR`
and check where it resolves. CompilerRTUtils.cmake lines 300–320 warn
about missing sources or package configuration. The builtins file also
adds the sibling third-party/siphash include path. Check whether the
selected sources use it before dropping that input. Record the exact
toolchain, sysroot and generated commands and reject host fallback.

| Upstream choice | First x86-64 comparison |
| --- | --- |
| `COMPILER_RT_DEFAULT_TARGET_ONLY` | Set ON with an explicit SDK-approved `CMAKE_C_COMPILER_TARGET`. Do not also set `COMPILER_RT_DEFAULT_TARGET_TRIPLE` (CompilerRTUtils.cmake lines 366–374). Check C++ and assembly target agreement. |
| `COMPILER_RT_BUILTINS_ENABLE_PIC`, `COMPILER_RT_BUILTINS_HIDE_SYMBOLS` | Retain both ON defaults. Check relocation and symbol visibility in the linked witness. |
| `COMPILER_RT_EXCLUDE_ATOMIC_BUILTIN`, `COMPILER_RT_BUILD_STANDALONE_LIBATOMIC` | Retain ON and OFF respectively. Identify any unresolved atomic helpers and require an explicit provider before accepting a workload. |
| `COMPILER_RT_BUILD_CRT` | Set OFF for the builtins-only comparison. The conditional upstream choice covers crtbegin.o and crtend.o. Retain the [SDK startup objects](../docs/evidence/make-disk/RESULTS.md#guarded-sdk) and audit any additional driver requirements. |
| `COMPILER_RT_BAREMETAL_BUILD` | Do not enable to bypass a failed platform check. It changes source selection, including emutls.c, enable_execute_stack.c and eprintf.c. |

Inspect the actual x86-64 C and assembly list and the static archive
(lib/builtins/CMakeLists.txt lines 323–353 and 957–966). A small C link
may need no builtins. Alongside the [C witness](BUILD-TOOLS.md#first-c-build),
use signed 128-bit division with runtime operands on a target supporting
that width. Check the object for an unresolved `__divti3` first. If absent,
the probe is inconclusive. With no implicit runtime, require a missing
helper failure when the archive is omitted. With it present, trace
`__divti3` and its `__udivmodti4` dependency to the selected archive and
check that `-101 / 7` yields `-14`. Reject any host runtime.
Keep a failed probe as evidence before proposing a
[patch exception](../docs/contracts/PACKAGE-TREE.md#vanilla-patches-and-overlays).

## Compiler archive verification

The [compiler check](../docs/evidence/llvm-core/observations.json) matched
both archives and detached signatures against the previously recorded
release metadata. Both signatures verified against the same observed
fingerprint as the smaller inputs. Flipping the last byte broke each
signature and checksum. The pkg-mgr verifier rejected shortened copies.
Both originals passed put, identical retry, verify and full readback.
No release signer was enrolled. Both records retain deferred trust.

Repeat from the checkout with these two original archive and .sig pairs
in private work/or04-llvm-core, the original work/or04-llvm/release-keys.asc
and the matching pkg-mgr verifier. Budget 512 MiB for an isolated run
including the originals, working copies and retained store. A repeat
creates another private store. Preserve failure output before retrying.

```sh
python3 -B docs/evidence/llvm-core/observe.py.txt /absolute/path/to/Aether
```

## Earlier eight component checks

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
needs neither downloads nor a sibling checkout. It checks all ten records
and the size boundary against the retained evidence.
