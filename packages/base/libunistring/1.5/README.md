# libunistring 1.5 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libunistring
python3 -B tools/package_choices.py base/libunistring --profile lean
```

Configure a fresh private out-of-tree build with static libraries enabled.
Bind ICONV_PREFIX to the target libiconv stage's usr directory containing
include/iconv.h and lib/libiconv.a. The generated lib/Makefile must select
that exact archive in LIBICONV. An empty libc selection, shared library or
other provider blocks the draft. Make receives the same archive directly
as LTLIBICONV. The owner must validate the dependency receipt, confine its
prefix and exclude ambient headers and libraries from tool searches.

Use pinned build shell, Make, CC, AR and RANLIB wrappers, explicit CFLAGS,
CPPFLAGS and LDFLAGS, build and host triples, and the target SDK. Preserve
upstream feature detection and review all cross-compile probe answers.
The serialized lib all target generates the public headers and builds
libunistring.a. Bind sed and other required host tools in the owner
execution environment. Generated outputs must be fresh before building.
The upstream rule for unistring/stdint.h tests /usr/include/stdint.h,
/usr/include/inttypes.h and /usr/include/sys/inttypes.h directly. A compiler
sysroot alone does not isolate those tests. The owner must provide a target
filesystem view for these paths and verify the resulting header before a
native build. This draft does not establish that isolation.

Stage build/lib/.libs/libunistring.a as usr/lib/libunistring.a. Retain the
same build's unitypes.h, unistr.h, uniconv.h, unistdio.h, uniname.h,
unictype.h, uniwidth.h, unigbrk.h, uniwbrk.h, unilbrk.h, unimetadata.h,
uninorm.h and unicase.h under usr/include. Under usr/include/unistring,
retain the generated stdint.h, localcharset.h, iconveh.h, version.h and
woe32dll.h with the source inline.h and cdefs.h. The latter two are
upstream-installed support headers. Other private replacement headers
remain outside the payload.

Both profiles retain COPYING and COPYING.LIB under
usr/share/licenses/libunistring. The default also stages README at
usr/share/doc/libunistring/README. Lean omits only that overview. All
payload files use mode 0644.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that limitation through owner review before
a native build. Verify ABI, iconv behavior, locale and threading support,
libc replacements and the complete static runtime closure before use.
Source admission and consumer linkage remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools.
