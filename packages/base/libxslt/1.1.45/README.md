# libxslt 1.1.45 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libxslt
python3 -B tools/package_choices.py base/libxslt --profile lean
```

Configure a fresh private out-of-tree build with static libraries enabled.
Bind LIBXML2_PREFIX to the target libxml2 stage's usr directory containing
lib/libxml2.a and include/libxml2/libxml headers. The draft sets
LIBXML_CFLAGS to that include path with LIBXML_STATIC and LIBXML_LIBS to
the exact archive. It disables XML_CONFIG and PKG_CONFIG lookup, clears
ambient LIBS and checks the generated Makefile's library and include
selection. The owner must validate the dependency receipt, complete header
tree, target SDK and effective compiler and linker inputs.

Use pinned build shell, Make, CC, AR and RANLIB wrappers, explicit CFLAGS,
CPPFLAGS and LDFLAGS, build and host triples and reviewed configure probe
answers. Python bindings, EXSLT crypto and plugin modules are disabled.
Profiler and other ordinary upstream feature detection keep their defaults.
Build only the serialized libxslt libxslt.la target. The draft supplies no
libexslt archive, command, Python binding, pkg-config file or config script.

The existing libxml2 draft has threading disabled. This Autoconf release
has no thread-selection option for libxslt. Its pthread probe is used by
thread tests, while library code calls the libxml2 mutex API.
Keep the selected threading configuration in the verified libxml2 receipt
and review serial consumer behavior before linkage. Shell checks cannot
interpret the conditional C definitions in xmlversion.h. Verify target
locale, sorting, math, allocation and static runtime closure separately.

Stage build/libxslt/.libs/libxslt.a as usr/lib/libxslt.a with the 21 public
source headers listed by the upstream Makefile under usr/include/libxslt.
Pair them with the configured build/libxslt/xsltconfig.h in that directory.
Keep config.h private. Both profiles retain Copyright at
usr/share/licenses/libxslt/copyright.txt. The default also stages README.md
at usr/share/doc/libxslt/README.md. Lean omits only that overview. Every
payload file uses mode 0644.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that gap through owner review before a native
build. Keep consumers limited to trusted local XML and stylesheets until
source admission and application input handling receive their own review.
Source admission, native support and real consumer linkage remain open.
Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream
build code.
