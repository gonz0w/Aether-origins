# libarchive 3.8.11 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libarchive
python3 -B tools/package_choices.py base/libarchive --use=+zlib,-docs
```

The draft builds the upstream archive_static target and stages
usr/lib/libarchive.a, usr/include/archive.h and usr/include/archive_entry.h.
It retains COPYING at usr/share/licenses/libarchive/copying.txt.
ORIGINS_DOCS=yes includes the libarchive.3 overview under usr/share/man/man3.
The lean profile omits the manual.

ORIGINS_ZLIB defaults to no. The +zlib choice requests a target zlib
of at least 1.2.1. Upstream can silently skip a missing library. The
recipe checks HAVE_LIBZ in the generated config.h at configure, build and
stage time. A mismatch stops the phase. The switch cannot approve a
provider. See the [zlib hold](https://github.com/gonz0w/Aether-origins/issues/17).

The selection omits the command suite and disables other optional
compression libraries, external XML parsers, ACLs and extended attributes.
Do not assume that every archive format works or that external filter
programs are available. No command path replaces GNU tar.

Follow the [CMake binding rules](../../../../docs/contracts/PACKAGE-TREE.md#static-archive-libraries).
Source admission, per-file license obligations, safe extraction, SDK
and consumer link checks, native archive round trips, malformed input
tests and pkg-mgr integration remain open.
