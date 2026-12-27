# xxHash 0.8.4 checksum command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The second
example selects x86 dispatch and omits the manual.

```sh
python3 -B tools/package_choices.py base/xxhash
python3 -B tools/package_choices.py base/xxhash --use=+dispatch,-docs
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage cli/xxhsum.1 as usr/share/man/man1/xxhsum.1. |
| dispatch | no | Add XXHSUM_DISPATCH=1 and xxh_x86dispatch.c for supported x86 targets. |

The [archive pin](source.kv) covers xxHash-0.8.4. The draft follows the
upstream Makefile's xxhsum target with xxhash.c and the six CLI C files.
One explicit target CC wrapper invocation avoids the upstream cache
symlink and automatic dispatch selection. Leave dispatch off unless
the target architecture, compiler and CPU feature handling are verified.

Only usr/bin/xxhsum is staged as a command. No aliases, headers or
linkable library are supplied. Always retain LICENSE and cli/COPYING as
license.txt and copying.txt under usr/share/licenses/xxhash. Review the
BSD library, GPL CLI and corresponding source obligations before distribution.
Use xxhsum for non-cryptographic checksums only. Origins source pins and
authentication remain unchanged.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Use a fresh private source tree per selection. The source remains deferred.
Extraction, SDK and wrapper binding, native known-answer and mismatch
tests, dispatch equivalence, notices and pkg-mgr integration remain open.
