# GNU MPC 1.4.1 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libmpc
python3 -B tools/package_choices.py base/libmpc --profile lean
```

Configure in a fresh private out-of-tree build directory with static
libraries enabled. Bind GMP_PREFIX and MPFR_PREFIX to the owner's target
dependency trees. Each must contain the matching public header and static
archive in include and lib. The draft passes --with-gmp and --with-mpfr
and checks those physical files and directories before configure and
build. The owner must confine both prefixes, exclude host and shared
library substitutes, and retain the complete GMP and MPFR receipts.

Use pinned build shell, Make, CC, AR and RANLIB wrappers, explicit flags,
build and host triples, the target SDK and reviewed configure probe
answers. Configure produces src/mpc.h and src/mpc-impl.h in the build
tree. The archive also contains source copies that quoted includes may
select. The draft requires byte-identical source and generated copies
before continuing. A mismatch blocks the build and stage for owner
review. The serialized src libmpc.la target builds the static library.
Keep the generated public header and archive together. Consumer checks
must include the chosen MPFR TLS and GMP runtime configuration.

Stage build/src/.libs/libmpc.a as usr/lib/libmpc.a and the generated
build/src/mpc.h as usr/include/mpc.h. Both profiles retain the archive's
COPYING.LESSER under usr/share/licenses/libmpc. The default also stages
README at usr/share/doc/libmpc/README. Lean omits only that overview.
All staged files use mode 0644.

The archive supplies LGPLv3 COPYING.LESSER without the accompanying GPLv3
text that it incorporates. Distribution remains on hold until the owner
resolves that notice gap. This draft preserves the supplied upstream
notice and does not invent missing license material.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that compatibility gap through owner review
before a native build. ABI, dependency closure, source admission,
distribution notices and consumer linkage remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools.
