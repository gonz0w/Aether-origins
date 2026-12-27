# tree 2.3.2 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The lean profile
omits the manual.

```sh
python3 -B tools/package_choices.py base/tree
python3 -B tools/package_choices.py base/tree --profile lean
```

The [archive pin](source.kv) identifies the upstream tag archive. The
local distfile name is tree-2.3.2.tar.gz. The recipe passes the thirteen
C files from the release Makefile to one pinned CC wrapper in object
list order with C11, LARGEFILE_SOURCE and 64-bit file offsets. The owner
binds the target SDK, C library, compiler flags, link policy and optional
cache. The draft skips upstream install rules.

The private payload contains usr/bin/tree and the mandatory LICENSE at
usr/share/licenses/tree/license.txt. ORIGINS_DOCS=yes stages doc/tree.1
under usr/share/man/man1. ORIGINS_DOCS=no omits it. No system configuration
or shared data is installed.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Use fresh private source and stage directories for every selection.
Admission, GPL-2.0-or-later obligations, extraction and pkg-mgr integration
remain open. Check directory access, account lookups, file offsets, locale,
symlink cycles and output formats against the native SDK and target before use.
