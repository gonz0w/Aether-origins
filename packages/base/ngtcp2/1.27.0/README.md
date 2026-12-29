# ngtcp2 1.27.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/ngtcp2
python3 -B tools/package_choices.py base/ngtcp2 --profile lean
```

Build only the ngtcp2_static target. Shared libraries, examples, tests,
sanitizers, jemalloc and all TLS adapters are disabled. This explicitly
turns off the upstream default OpenSSL backend as well as GnuTLS,
BoringSSL, Picotls and wolfSSL.

Stage the archive at usr/lib/libngtcp2.a. Under usr/include/ngtcp2, pair
the shipped ngtcp2.h with the generated build/lib/includes/ngtcp2/version.h.
The release also ships version.h, but staging uses the private CMake output.
Keep config.h private. Consumers must carry the upstream NGTCP2_STATICLIB
definition and bind the target archive and headers explicitly. No pkg-config
metadata or CMake exports are staged.

The core supplies QUIC transport for a possible curl HTTP/3 selection
alongside nghttp3 framing. A working client still needs a separately reviewed
TLS provider and its ngtcp2 adapter, compatible callbacks and native socket
and timing behavior. These providers and consumer bindings remain open.

COPYING is mandatory at usr/share/licenses/ngtcp2/copying.txt in both
profiles. The default ORIGINS_DOCS=yes also stages the upstream README.rst
at usr/share/doc/ngtcp2/README.rst. Lean omits only that overview.

Use pinned host CMake and Ninja and an owner-supplied CMAKE_TOOLCHAIN_FILE.
The toolchain binds the target C compiler, archiver, ranlib, flags and probe
answers. CMAKE_BUILD_TYPE=None preserves the owner's flag selection. Use a
fresh build and stage for each profile. Pin archive output to build/out with
an empty static suffix. Source and generated-header ancestors must be physical
directories. Ordinary checks use synthetic recording tools and execute no
upstream configure or build code.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Source admission, native ABI/header and link checks,
QUIC behavior and pkg-mgr integration remain open.
