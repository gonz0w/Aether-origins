# libbsd 0.12.2 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libbsd
python3 -B tools/package_choices.py base/libbsd --profile lean
```

Configure a fresh private out-of-tree static build. Bind LIBMD_PREFIX to
the selected base libmd stage's usr directory, with lib/libmd.a and its
public headers. Keep the target SDK and dependency receipt together. The
owner supplies pinned build shell, Make, CC, AR and RANLIB wrappers,
explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples and
reviewed configure probe answers. Keep the same owner CPPFLAGS for every
phase. Bind the PATH tools, including sed used for header staging, to their
reviewed identities inside the isolated environment.

Append the target libmd include directory to CPPFLAGS for configure and
set LIBS to its exact static archive. Clear ambient MAKEFLAGS and MFLAGS
and disable pkg-config discovery. Require the configured src/Makefile's
LIBS and CPPFLAGS to match and reject extra MD5_LIBS or LIBBSD_LIBS entries.
The build passes the same exact archive to the direct src libbsd.la target.
The upstream target generates its symbol map and, when the linker lacks
version script support, a fallback export list.
The archive leaves libmd as a consumer dependency. The owner must audit
the actual headers, compiler inputs and static runtime closure. Path checks
cannot authenticate a receipt or exclude compiler fallback.

The release chooses exported interfaces using an operating-system table.
For an unrecognized system it leaves selections unknown and configure
fails. Its config.sub also does not recognize Aether. Preserve the actual
target identity and resolve those two gaps through explicit owner ABI work
before a native build. This draft supplies no Linux substitute or forced
Aether feature answers.

Stage build/src/.libs/libbsd.a as usr/lib/libbsd.a. Keep public headers
under usr/include/bsd with the upstream subdirectories. The 18 unconditional
headers are always required. Select err.h, getopt.h, md5.h, nlist.h,
readpassphrase.h, grp.h, pwd.h, stringlist.h, timeconv.h and vis.h only when
the corresponding generated LIBBSD_ABI definition is 1. Require each
relevant definition to be exactly 0 or 1. Pair the header selection with
the library's configuration and review every native ABI choice.

Reproduce the upstream header install hook for bsd/sys/cdefs.h. Validate
LIBBSD_SYS_TIME_BITS as 32 or 64 and LIBBSD_SYS_HAS_TIME64 as 0 or 1 from
include/Makefile, require agreement with config.h, and substitute the two
release markers in the staged header. Preserve the source header unchanged.
The configured build headers stay private. Keep this namespace explicit.
Do not add an overlay include path or replace libc headers implicitly.

Both profiles retain the complete COPYING notice at
usr/share/licenses/libbsd/COPYING. The default also stages README at
usr/share/doc/libbsd/README. Lean omits only that overview. All payload
files use mode 0644. The constructor archive, pkg-config files, shared
libraries, GNU ld scripts, manuals and tests are outside this payload.

Native qualification must cover libc overlap, integer and time types,
process and filesystem behavior, entropy and random interfaces, terminal
handling and consumer symbol selection. Source admission and real consumer
linkage remain open. Keep the separate desktop libmd pin unchanged. Follow
the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream code.
