# PCRE2 10.49 static 8-bit library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/pcre2
python3 -B tools/package_choices.py base/pcre2 --profile lean
```

Build only pcre2-8-static with Unicode support and the shipped character
tables. Disable 16-bit and 32-bit libraries, JIT, pcre2grep and tests.
The POSIX wrapper is outside the selected target. No commands are staged.
Bind the pinned CMake and Ninja tools and an owner-supplied target
CMAKE_TOOLCHAIN_FILE. The owner controls compiler, SDK, flags and probe
answers. CMAKE_BUILD_TYPE=None leaves optimization selection to that
binding. The draft disables optional compression and line-editor probes.

Configure requires a fresh private build directory and a disposable source
copy with src/config.h and src/pcre2.h absent. The draft rejects existing
files and dangling symlinks at both paths before CMake can remove them.
CMake generates build/src/config.h and build/interface/pcre2.h. Retain the
original archive separately. The draft copies no host-generated tables.

Stage usr/lib/libpcre2-8.a and the generated header at usr/include/pcre2.h.
Consumers must define PCRE2_STATIC and PCRE2_CODE_UNIT_WIDTH=8 and verify
the static target ABI and runtime closure. Keep config.h private.
COPYING and the complete LICENCE.md are required under
usr/share/licenses/pcre2 as copying.txt and licence.md in both profiles.
ORIGINS_DOCS=yes also stages the upstream README at
usr/share/doc/pcre2/README. Lean omits only that overview.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Source admission, native ABI and regex behavior,
consumer choices and pkg-mgr integration remain open. Ordinary checks use
synthetic tools and execute no upstream build code.
