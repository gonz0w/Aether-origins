# libmd 1.3.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libmd
python3 -B tools/package_choices.py base/libmd --profile lean
```

Configure a fresh private out-of-tree build with static libraries enabled.
The owner supplies pinned shell, Make, SED, target CC, AR and RANLIB wrappers,
explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples and
reviewed configure probe answers. Set CONFIG_SITE=/dev/null and keep
CONFIG_SHELL bound to the build wrapper. Clear ambient LIBS, MAKEFLAGS and
MFLAGS. Check the exact SED selection and empty LIBS in src/Makefile.
The library has no separately selected external library dependency.

Build only the serialized src all target. Upstream lists digest helper C
files as BUILT_SOURCES and ships all eleven helpers in the release. Require
those files, helper.c and libmd.map. Out-of-tree Make can use the shipped
helpers through VPATH or regenerate them when timestamps require it. Pin
SED in both configure and Make for helper and symbol-list preparation.
This preparation uses upstream text transformations. The owner must retain
and inspect any regenerated files and effective tool inputs before use.
No regeneration or upstream build code runs in the ordinary recipe checks.

Stage build/src/.libs/libmd.a as usr/lib/libmd.a. Copy the eleven source
headers listed by include/Makefile.am to usr/include. These include sha3.h
and the compatibility headers ripemd.h, sha.h, sha256.h and sha512.h.
Keep config.h and helper build inputs private. Check archive symbols, ABI,
header compatibility and complete target runtime closure before consumer
linkage. Preserve the consumer's digest and input handling requirements.

Both profiles retain the complete COPYING file under usr/share/licenses/libmd.
It records the release's license and copyright variants. The default also
stages README at usr/share/doc/libmd/README. Lean omits only that overview.
Every payload file uses mode 0644. Shared libraries, commands, tests,
manuals and pkg-config metadata are outside the payload.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that gap before a native build. Verify integer
widths, byte order, file interfaces and explicit memory clearing against the
target SDK. Source admission, native support and real consumer linkage remain
open. This base selection does not replace the separately pinned desktop
libmd. Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools.
