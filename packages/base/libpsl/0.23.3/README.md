# libpsl 0.23.3 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libpsl
python3 -B tools/package_choices.py base/libpsl --profile lean
```

Configure a fresh private out-of-tree static build with built-in suffix
lookup and the upstream libidn2 runtime provider. Bind IDN2_PREFIX,
UNISTRING_PREFIX and ICONV_PREFIX to their target stages' usr directories.
Keep all three dependency receipts and the common SDK identity together.
The owner supplies pinned shell, GNU Make, CC, AR and RANLIB wrappers,
explicit CFLAGS, CPPFLAGS and LDFLAGS, actual build and host triples and
reviewed configure probe answers.

The draft sets LIBIDN2_CFLAGS and LIBIDN2_LIBS explicitly and disables
ambient pkg-config discovery with PKG_CONFIG=false. The IDNA link inputs
are libidn2.a, libunistring.a and libiconv.a in that order. Start with empty
LIBS so upstream can detect the external iconv provider. Check the selected
IDNA include path and archives in the generated Makefile, accepting libunistring's retry with
iconv appended. Check WITH_LIBIDN2 and ENABLE_BUILTIN in config.h. Each
Make call receives the exact static runtime_LIBS. NLS and documentation
building stay disabled. Provider path checks cannot authenticate a receipt
or prevent ambient compiler fallback. The owner must inspect actual inputs.

Preserve the release's src/suffixes_dafsa.h and both tests/psl.dafsa and
tests/psl_ascii.dafsa. Before configure, copy them into the fresh build tree.
Upstream checks these three relative paths to decide whether Python is
required. Require byte identity before and after configure and build.
Then invoke the direct src libpsl.la target with GNU Make's
-o suffixes_dafsa.h. This suppresses DAFSA regeneration even if the list
or generator has a newer timestamp. Keep the release source and
list/public_suffix_list.dat unchanged. The owner must deny network access
and unauthorized generator execution independently. The Python generator,
command, manuals and tests are outside this build selection.

Stage build/src/.libs/libpsl.a as usr/lib/libpsl.a and the configured
build/include/libpsl.h as usr/include/libpsl.h. Require the public header
to match the release copy. The shipped configure script fixes the
copyright year at 2026. Review any header mismatch before continuing.

Both profiles retain COPYING, LICENSE and src/LICENSE.chromium under
usr/share/licenses/libpsl. They also retain the complete release
public_suffix_list.dat there, including its Mozilla Public License notice
and source list. The archive has no separate full MPL text. Distribution
remains on hold for owner notice review. The default additionally stages
README.md at usr/share/doc/libpsl/README.md. Lean omits only that overview.
All payload files use mode 0644. The Python script, raw DAFSA files and
pkg-config metadata are outside the payload.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that gap before a native build. Verify the
ABI, IDNA conversion, locale behavior, static runtime closure and consumer
requirements. The shipped suffix data has its own age and update needs.
Source byte agreement does not establish data currency or source admission.
Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools. Native support and real
offline execution remain open.
