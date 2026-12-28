# attr 2.6.0 file attribute tools and static library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/attr
python3 -B tools/package_choices.py base/attr --profile lean
```

Configure a fresh private out-of-tree build with static libraries enabled,
shared libraries and translations disabled, and sysconfdir set to /etc.
The owner supplies pinned build shell, Make, SED, target CC, AR and RANLIB
wrappers, explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host
triples and reviewed configure probe answers. Set CONFIG_SITE to /dev/null
and bind CONFIG_SHELL to the build wrapper. Clear ambient LIBS, MAKEFLAGS
and MFLAGS. Require empty LIBS and LTLIBINTL, the exact SED selection and
sysconfdir in the configured Makefile.

The upstream configure script detects Linux openat2 headers and syscall
numbers before enabling its path resolution support. Without that support
it also disables unsafe-restore warnings. Require USE_OPENAT2 and
UNSAFE_RESTORE_WARNINGS in include/config.h to remain enabled. The draft
does not force these probe answers. A missing native capability stops the
build selection. Verify physical path lookup and no-dereference behavior,
warning delivery and failure paths before any restore operation. Build-time
definitions alone do not establish those runtime guarantees.

Build only the serialized libattr.la, getfattr and setfattr targets, adding
-all-static to the owner linker flags. Keep the private libmisc descriptor
and archive with the build outputs for inspection. Stage the resulting
commands at usr/bin/getfattr and usr/bin/setfattr with mode 0755, and
.libs/libattr.a at usr/lib/libattr.a with mode 0644. The owner must verify
that the command outputs are native executables with the intended static
closure, symbol selection and target SDK. The legacy attr command is outside
this selection.

Install attributes.h, error_context.h and libattr.h under usr/include/attr.
The upstream header install hook replaces EXPORT with extern. In these
three release headers every EXPORT identifier starts a declaration. Apply
the equivalent leading-token replacement with the pinned SED and reject
any remaining EXPORT identifier. Preserve source headers unchanged. Keep
config.h and the helper headers private. Review header and libc ownership
before linking consumers.

Both profiles retain doc/COPYING and doc/COPYING.LGPL under
usr/share/licenses/attr. Keep xattr.conf at
usr/share/examples/attr/xattr.conf as an inactive example in both profiles.
The library's configured path is /etc/xattr.conf. It has fallback behavior
when that file is absent. Its Linux attribute namespaces and copying rules
need owner review before activation. Staging does not create an /etc file.
The default additionally installs the shipped getfattr.1 and setfattr.1
manuals under usr/share/man/man1. Lean omits only those manuals. All headers,
notices, examples and manuals use mode 0644. Preserve the GPL and LGPL terms
and review static-consumer distribution obligations.

The shipped config.sub does not recognize Aether. Source also uses Linux
xattr, syscall and /proc interfaces, including compatibility implementations
for newer calls. Preserve the actual target identity and resolve these
requirements against the Aether contracts before a native build. Verify
attribute namespaces, filesystem support, error handling, privilege checks,
path traversal and metadata preservation with the owner. Source admission,
native support and real consumer qualification remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream code.
