# Zstandard 1.6.0 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The second
example requests pthread workers and omits the manual.

```sh
python3 -B tools/package_choices.py base/zstd
python3 -B tools/package_choices.py base/zstd --profile lean --use=+threads
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage programs/zstd.1 as usr/share/man/man1/zstd.1. |
| threads | no | Add ZSTD_MULTITHREAD and -pthread for worker threads. |

The [archive pin](source.kv) covers zstd-1.6.0. The draft compiles the
41 C inputs selected from the upstream common, compress, decompress,
dictBuilder and programs directories through one explicit target CC
wrapper. It retains the bundled namespaced xxHash, compression,
decompression, dictionary builder and benchmark code. It fixes
ZSTD_LEGACY_SUPPORT=0, disables assembler and backtrace support, and
keeps DEBUGLEVEL=0. External gzip, XZ and LZ4 support stays disabled.
There are no host library or thread probes. A threaded target needs
verified pthread support. No source patch is selected.

Only usr/bin/zstd is staged as a command. Always retain LICENSE and
COPYING as license.txt and copying.txt under usr/share/licenses/zstd.
Review all bundled terms before distribution. This draft supplies no
aliases, scripts, headers or linkable library.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
The owner supplies a fresh private source tree, pinned CC wrapper, SDK,
C library, flags, tool paths and optional compiler cache policy. The source
remains deferred. Safe extraction, native round trips in both thread modes,
corrupt input and dictionary tests, notice review and pkg-mgr integration
remain open.
