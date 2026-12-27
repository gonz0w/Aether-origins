# bzip2 1.0.8 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The second
example includes the recovery utility and omits the manual.

```sh
python3 -B tools/package_choices.py base/bzip2
python3 -B tools/package_choices.py base/bzip2 --use=+recover,-docs
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage bzip2.1 as usr/share/man/man1/bzip2.1. It also documents bzip2recover. |
| recover | no | Build and stage the separate bzip2recover command. |

The [archive pin](source.kv) covers bzip2-1.0.8. The draft compiles the
seven library C files and bzip2.c through one explicit target CC wrapper.
It sets _FILE_OFFSET_BITS=64, as the upstream Makefile does. Recovery
adds a second invocation for bzip2recover.c. These calls produce regular
files and avoid the upstream default target, which also runs tests.
No source patch is selected.

The package stages usr/bin/bzip2 and, with recover enabled,
usr/bin/bzip2recover. Always retain LICENSE as license.txt under
usr/share/licenses/bzip2. Review the upstream license and the README's
warning, disclaimer and patents sections before distribution. Helpers,
aliases, headers and a linkable libbz2 are outside this command draft.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
The owner supplies a fresh private source tree, pinned CC wrapper, SDK,
C library, flags, tool paths and optional compiler cache policy. The source
remains deferred. Safe extraction, native compression and decompression,
corrupt input and recovery tests, notice review and pkg-mgr integration
remain open. A failed recovery build may leave the first output for
inspection. Start the next attempt in a fresh tree.
