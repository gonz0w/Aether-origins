# GMP 6.3.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/gmp
python3 -B tools/package_choices.py base/gmp --profile lean
```

Configure a fresh private out-of-tree build with static C support, ABI=64,
assembly and fat CPU selection disabled. Use explicit CFLAGS, CPPFLAGS and
LDFLAGS. Even an explicitly empty CFLAGS prevents upstream default compiler
tuning. Bind the build shell, Make, target CC, AR and RANLIB wrappers, and
host CC_FOR_BUILD and CPP_FOR_BUILD wrappers. The host wrappers include their
own reviewed flags and runtime dependencies.

Build the upstream all target with SUBDIRS limited to mpn, mpz, mpq, mpf,
printf, scanf and rand. This first generates the required limb tables,
then recurses through the C library directories and links libgmp.la.
Host generators run during a future authorized build. They need the selected
target limb configuration even when their executables run on the build host.
The draft uses one Make job. Tests, documentation and tuning tools are
excluded from recursive selection, and no C++ library is configured.

Stage build/.libs/libgmp.a as usr/lib/libgmp.a with the same configuration's
generated gmp.h at usr/include/gmp.h. Both profiles retain COPYING,
COPYINGv2, COPYINGv3 and COPYING.LESSERv3 in usr/share/licenses/gmp with
their original filenames. The default also retains README at
usr/share/doc/gmp/README. Lean omits only that overview. Every payload
file uses mode 0644. Shared libraries and Libtool or pkg-config metadata
are outside this payload.

The shipped config.sub does not recognize Aether. Preserve the actual target
identity and resolve that compatibility gap through owner review before a
native build. The fixed 64-bit ABI requires validation against the SDK's
long, pointer and limb representations, calling convention, compiler,
allocation, I/O and runtime closure. Keep the generated header, archive,
generator identities, flags and dependency receipts together. MPFR and GNU
MPC integration need separate checks against the same target configuration.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Source admission, generator execution and native
ABI validation remain open. Ordinary checks use synthetic recording tools.
