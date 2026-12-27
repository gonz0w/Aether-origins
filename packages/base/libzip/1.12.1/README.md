# libzip 1.12.1 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libzip
python3 -B tools/package_choices.py base/libzip --profile lean
```

The zip target produces usr/lib/libzip.a. Its public headers are
usr/include/zip.h from the release and usr/include/zipconf.h generated
for the target. The recipe checks the ZIP_STATIC definition. Never
substitute a host header. The stage always retains LICENSE under
usr/share/licenses/libzip/license.txt. ORIGINS_DOCS=yes stages the
man/libzip.man overview as usr/share/man/man3/libzip.3. Lean omits it.

Upstream requires zlib 1.1.2 or later. There is no -zlib option. An
approved target provider and its link requirements must be supplied
separately. The [zlib hold](https://github.com/gonz0w/Aether-origins/issues/17)
still applies. The draft disables optional BZip2, LZMA, Zstandard and
external cryptographic providers. It omits command tools, examples and
test targets. No encrypted archive support is promised.

Follow the [CMake binding rules](../../../../docs/contracts/PACKAGE-TREE.md#static-archive-libraries).
Source admission, notice review, safe extraction, target header and link
checks, ZIP round trips, malformed input tests and pkg-mgr integration
remain open.
