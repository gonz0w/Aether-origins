# libb2 0.98.1 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libb2
python3 -B tools/package_choices.py base/libb2 --profile lean
```

Configure a fresh private out-of-tree build for the reference C path.
The owner supplies pinned shell, Make, SED, target CC, AR and RANLIB wrappers,
explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples and
reviewed configure probe answers. Set CONFIG_SITE=/dev/null and bind
CONFIG_SHELL. Clear ambient LIBS, MAKEFLAGS and MFLAGS.

Disable shared libraries, native CPU tuning, fat binaries and OpenMP.
The shipped configure replaces CFLAGS with -O3 when its compiler flag probe
succeeds. Set ax_cv_check_cflags___O3=no as an explicit build policy to keep
the owner's CFLAGS. Set ax_cv_have_ssse3_ext=no to bind the reference source
selection even if the surrounding environment supplied a SIMD cache answer.
These two answers constrain optimization policy. They make no claim about
actual compiler or CPU support. Verify the generated src/Makefile keeps the
exact CFLAGS with its empty OPENMP_CFLAGS suffix, empty LIBS, the bound SED
and the reference source selection. Keep source bytes unchanged.

Require blake2.h, the reference source pair, blake2sp.c, blake2bp.c,
blake2-impl.h and blake2-kat.h. Configure generates src/config.h.
Build only the serialized src libb2.la target. Keep the configured integer
widths, byte order and memory clearing probes bound to the target SDK.
The owner must bind auxiliary host tools used by configure and Libtool
through the confinement seam below. The shipped libb2_la_CPPFLAGS also
passes a bare ${top_builddir}/src/ operand to the compiler. Verify its
behavior with the selected toolchain before a real build. This draft
preserves that upstream input.

Stage build/src/.libs/libb2.a as usr/lib/libb2.a and the shipped src/blake2.h
as usr/include/blake2.h. Preserve the complete CC0 COPYING text at
usr/share/licenses/libb2/COPYING. All files use mode 0644. This archive has
no optional documentation for the selected payload. Default and lean are
identical and expose no docs flag. Keep tests, shared libraries, Libtool and
pkg-config metadata and private config.h outside the payload.

This recipe provides a developer library without selecting a cryptographic
provider or protocol. The shipped config.sub has no Aether recognition.
Preserve the real target identity and resolve that gap before building.
Source admission, licensing, target triple support,
native runtime closure, known-answer testing, archive symbols, ABI and
consumer linkage remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and payloads.
