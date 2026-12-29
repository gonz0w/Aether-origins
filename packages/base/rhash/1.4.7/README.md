# RHash 1.4.7 static library

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/rhash
python3 -B tools/package_choices.py base/rhash --profile lean
```

CMake can look for a system librhash. This draft leaves CMake's bundled
copy and provider settings unchanged. It selects no command, language
binding, shared library or trust provider.

Use a fresh private tree with the contents of RHash-1.4.7 under
WRKDIR/source. Bind absolute target CC and AR wrappers for the SDK,
compiler flags and archive index. Patch and configure do no work on
the sources. Direct compilation avoids configure's host feature probes.
Keep the source order and header list from librhash/Makefile. Compile
rhash.c with `RHASH_XVERSION=0x01040700` from the release version and
configure's four-byte version formula. Leave USE_OPENSSL, OPENSSL_RUNTIME
and RHASH_SSE4_SHANI undefined in the wrappers. The upstream list includes
plug_openssl.c and sha_ni.c even when these options are off.

Both profiles stage usr/lib/librhash.a, usr/include/rhash.h,
usr/include/rhash_torrent.h and COPYING as usr/share/licenses/rhash/copying.txt.
Lean omits only usr/share/doc/rhash/README.md. Preserve failed trees and
start again with fresh private paths.

Follow the [development library contract](../../../../docs/contracts/PACKAGE-TREE.md#development-libraries).
Before enabling CMAKE_USE_SYSTEM_LIBRHASH, verify target compilation,
linkage, library version, CMake discovery and upstream test results.
Only synthetic tools exercise this draft. Source admission and native
qualification remain open.
