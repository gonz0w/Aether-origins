# MPFR 4.2.2 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/mpfr
python3 -B tools/package_choices.py base/mpfr --profile lean
```

Configure in a fresh private out-of-tree build directory with static
libraries enabled. Bind GMP_PREFIX to the owner's target dependency tree
containing include/gmp.h and lib/libgmp.a from the same GMP configuration.
The draft passes this prefix through --with-gmp and checks physical files
and directories before configure and build. The owner must confine that
prefix and exclude host libraries and shared substitutes from dependency
searches. Keep the exact dependency receipt with the MPFR output.

Use pinned build shell, Make, CC, AR and RANLIB wrappers, explicit flags,
build and host triples, the target SDK and reviewed configure probe
answers. The serialized src all target generates get_patches.c and uses
the configured mparam.h before building libmpfr.a. Bind the upstream
patch-list generator and its shell, sed and other host tool inputs in
the owner environment. No target execution is authorized by this draft.

Preserve upstream feature defaults, including automatic TLS detection.
Record the resulting thread safety, floating point and tuning settings.
Threaded consumers require a verified target TLS implementation and a
compatible GMP allocation and runtime configuration before integration.
Neither a configure result nor this preview establishes that support.

Stage build/src/.libs/libmpfr.a as usr/lib/libmpfr.a and the source
src/mpfr.h and src/mpf2mpfr.h as usr/include/mpfr.h and
usr/include/mpf2mpfr.h. Both profiles retain COPYING and COPYING.LESSER
under usr/share/licenses/mpfr. The default also stages README at
usr/share/doc/mpfr/README. Lean omits only that overview. All staged
files use mode 0644.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that compatibility gap through owner review
before a native build. Target ABI, GMP closure, libc and math behavior,
source admission and consumer linkage remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools.
