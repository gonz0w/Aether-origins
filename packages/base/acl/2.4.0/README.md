# acl 2.4.0 file administration tools

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/acl
python3 -B tools/package_choices.py base/acl --profile lean
```

Configure a fresh private out-of-tree static build using the shipped
configure script. The owner supplies pinned shell, Make, CC, AR, RANLIB
and GNU-compatible SED wrappers, explicit CFLAGS, CPPFLAGS and LDFLAGS,
distinct build and host triples and reviewed configure probe answers.
Bind ATTR_PREFIX to the selected target attr stage's usr directory.
Use a simple absolute path containing only letters, digits, underscore,
dot, slash and hyphen because it becomes a compiler include argument.
Configure requires include/attr/error_context.h. This release uses that
header without linking libattr. Verify its provider receipt and the target
SDK before use. Keep the same owner CPPFLAGS and SED identity for every
phase.

Append the attr include directory to CPPFLAGS for configure. Clear ambient
LIBS, MAKEFLAGS and MFLAGS, bind CONFIG_SHELL to the shell wrapper and set
CONFIG_SITE to /dev/null. Disable NLS and check empty LIBS and LTLIBINTL in
the generated Makefile. Check the exact CPPFLAGS including upstream's
ordinary -DNDEBUG addition. Prefix and Makefile checks cannot authenticate
headers or exclude compiler fallback. Review actual compiler and linker
inputs independently.

Require HAVE_ATTR_ERROR_CONTEXT_H, USE_OPENAT2 and UNSAFE_RESTORE_WARNINGS
to be 1 in include/config.h. Upstream automatically disables restore
warnings when the openat2 prerequisites are missing. The draft stops at
that configuration. It supplies no forced probe answer or warning-disable
switch. The generated header checks establish configuration choices only.
The owner must verify the actual openat2 contract and safe path resolution
before allowing target execution or restoration operations.

Build the serialized libacl.la, getfacl and setfacl targets. Pass the owner
LDFLAGS with Libtool's -all-static option to avoid staging build-tree
wrapper scripts that depend on private libraries. The targets also build
libmisc.la. Retain that descriptor and its private archive for inspection.
Check final ELF format, static runtime closure and target ABI separately.

Stage getfacl and setfacl under usr/bin with mode 0755, and libacl.a under
usr/lib with mode 0644. Transform the source include/acl.h to
usr/include/sys/acl.h and include/libacl.h to usr/include/acl/libacl.h using
the upstream install rule's EXPORT-to-extern substitution. The owner must
bind GNU-compatible sed semantics for that transformation. Preserve source
headers and keep include/config.h and private helper headers out of the
payload. Check ownership conflicts with native libc headers before
installation.

Both profiles retain doc/COPYING and doc/COPYING.LGPL under
usr/share/licenses/acl with mode 0644. The default also stages the two
shipped command manuals under usr/share/man/man1. Lean omits those manuals.
The chacl command, examples, tests, pkg-config metadata, shared libraries
and other documentation are outside this selection. Preserve the GPL and
LGPL obligations and review static consumer distribution requirements.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that gap before a native build. Qualify the
ACL and extended-attribute storage representation, permissions, symlink and
path handling, ownership, identity lookup, filesystem errors and atomic
restore expectations against the target contracts. These tools can alter
access to files. Native execution, source admission, installation and
filesystem feature selection remain separate owner decisions. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic tools and execute no upstream code.
