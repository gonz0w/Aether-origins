# nghttp2 1.71.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/nghttp2
python3 -B tools/package_choices.py base/nghttp2 --profile lean
```

Build only the nghttp2_static target with shared libraries, examples and tests
disabled. Stage usr/lib/libnghttp2.a, the release lib/includes/nghttp2/nghttp2.h
and the generated build/lib/includes/nghttp2/nghttp2ver.h under usr/include/nghttp2.
Keep config.h private. Consumers carry the upstream NGHTTP2_STATICLIB
definition and must bind the target archive and headers explicitly. No
pkg-config metadata or CMake exports are staged.

The HTTP/2 library is the selected role for curl. Application, HPACK,
failmalloc, HTTP/3 and documentation targets are disabled. Optional
application-provider discovery is disabled explicitly, including Python,
TLS libraries and external event libraries. No TLS provider is selected.

COPYING is mandatory at usr/share/licenses/nghttp2/copying.txt. Retain the
initial license comment from lib/sfparse.c alongside it as sfparse-copying.txt
even in lean builds. The default
ORIGINS_DOCS=yes stages the upstream README.rst at
usr/share/doc/nghttp2/README.rst. Lean omits only that overview.

Use pinned host CMake and Ninja and an owner-supplied CMAKE_TOOLCHAIN_FILE.
The toolchain binds the target C compiler, archiver, ranlib, flags and probe
answers. CMAKE_BUILD_TYPE=None preserves the owner's flag selection. Use a
fresh build and stage for each profile. The archive output is pinned to
build/out with an empty static suffix. Source and generated header ancestors
must be physical directories.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Source admission, native ABI/header and link checks,
protocol behavior and pkg-mgr integration remain open. Ordinary checks use
synthetic recording tools. They execute no upstream build code.
