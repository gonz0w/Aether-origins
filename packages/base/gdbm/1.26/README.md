# GDBM 1.26 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/gdbm
python3 -B tools/package_choices.py base/gdbm --profile lean
```

Configure a fresh private out-of-tree build for a static library. The owner
supplies pinned shell, Make, SED, target CC, AR and RANLIB wrappers, explicit
CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples and reviewed
configure probe answers. Set CONFIG_SITE=/dev/null and bind CONFIG_SHELL.
Clear ambient LIBS, MAKEFLAGS and MFLAGS. Check the exact SED and empty LIBS,
LTLIBINTL and LTRT in src/Makefile. A configuration that selects an external
gettext or realtime library needs separate dependency review.

Disable shared libraries, NLS, readline, the compatibility library, reflink
crash tolerance and memory-mapped I/O. The selected ordinary file I/O path
still needs target qualification. Require the shipped src/gdbm.h.in,
gdbmdefs.h and systems.h inputs. Configure generates autoconf.h and the
public src/gdbm.h. Keep its substitutions bound to the target ABI. Build only
the serialized src libgdbm.la target. No command, parser regeneration, test
or documentation target is requested. The owner must bind auxiliary host
tools used by configure and Libtool through the confinement seam below.

Stage build/src/.libs/libgdbm.a as usr/lib/libgdbm.a and the generated
build/src/gdbm.h as usr/include/gdbm.h. Preserve COPYING under
usr/share/licenses/gdbm in both profiles. The default also stages README
under usr/share/doc/gdbm. Lean omits only that overview. Every staged file
uses mode 0644. Keep autoconf.h, Libtool metadata, shared libraries,
compatibility headers, tools and manuals outside this payload.

The selected library makes a recipe available for a possible man-db backend.
It does not select a system database, activate indexing or establish file
format portability. Verify locking, large files, integer widths, TLS,
permissions, interruption, recovery and persistence on Aether before use.
The shipped config.sub has no Aether recognition. Preserve the actual
target identity and resolve that gap before building. Keep target triple
support, source admission, licensing, native runtime
closure and real consumer linkage open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic recording tools and payloads.
