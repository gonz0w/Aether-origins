# nghttp3 1.19.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/nghttp3
python3 -B tools/package_choices.py base/nghttp3 --profile lean
```

Build only the nghttp3_static target with shared libraries, examples and tests
disabled. Stage usr/lib/libnghttp3.a, the release lib/includes/nghttp3/nghttp3.h
and the generated build/lib/includes/nghttp3/version.h under usr/include/nghttp3.
Keep config.h private. Consumers carry the upstream NGHTTP3_STATICLIB
definition and must bind the target archive and headers explicitly. No
pkg-config metadata or CMake exports are staged.

This library supplies HTTP/3 framing and QPACK for a later curl selection.
A working HTTP/3 client also needs separately reviewed QUIC and TLS
providers. This draft selects neither. Examples, sanitizers and tests are
disabled. This draft adds no thread-library dependency.

COPYING is mandatory at usr/share/licenses/nghttp3/copying.txt. The archive
includes sfparse.c, so retain lib/sfparse/COPYING alongside that notice
as sfparse-copying.txt even in lean builds. The default
ORIGINS_DOCS=yes stages the upstream README.rst at
usr/share/doc/nghttp3/README.rst. Lean omits only that overview.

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
