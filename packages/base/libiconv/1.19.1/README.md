# GNU libiconv 1.19.1 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libiconv
python3 -B tools/package_choices.py base/libiconv --profile lean
```

Configure a fresh private out-of-tree build with static libraries enabled.
Bind the build shell, Make, target CC, AR and RANLIB wrappers, explicit
CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples, the target
SDK and reviewed configure probe answers. Preserve the effective flags
and the nested libcharset configure receipt with the output.

Build the upstream lib/localcharset.h target first. Its recipe builds
libcharset and invokes install-lib with both destination directories set
to the private build/lib directory. Check the resulting physical
localcharset.h, libcharset.h and libcharset.a before building the lib
subdirectory's libiconv.la target. The libiconv archive compiles its own
localcharset.c and needs that configured localcharset.h. These two serial
Make calls avoid the top-level all target, which also builds programs,
manuals and tests. The private libcharset helper files stay in the build
tree.

Stage build/lib/.libs/libiconv.a as usr/lib/libiconv.a. Use
build/include/iconv.h.inst as usr/include/iconv.h, matching upstream's
install rule. The separate include/iconv.h is the build header and must
stay private. Keep the installed header and archive tied to the same
configuration.

Both profiles retain COPYING, COPYING.LIB and libcharset/COPYING.LIB
under usr/share/licenses/libiconv. The last uses the distinct filename
libcharset-COPYING.LIB. The default also stages README at
usr/share/doc/libiconv/README. Lean omits only that overview. All payload
files use mode 0644. The iconv command, charset library and other headers
are outside this payload.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that compatibility gap through owner review
before a native build. Verify target locale discovery, libc character
conversion and error behavior, ABI, static runtime closure and the actual
consumer configuration. Source admission and native support remain open.
Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream
build code.
