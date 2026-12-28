# SQLite 3.55.0 static library

SPDX-License-Identifier: BSD-2-Clause.

Preview the held [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/sqlite
python3 -B tools/package_choices.py base/sqlite --profile lean
```

This draft uses the original sqlite-autoconf-3550000.tar.gz amalgamation.
There is no generation or configure step. The owner binds absolute CC and
AR wrappers for the target SDK, flags and archive index. Compile sqlite3.c
with serialized threading by default and omit runtime extension loading.
The draft builds no shell and runs no Tcl scripts.

Stage usr/lib/libsqlite3.a and the complete sqlite3.h and sqlite3ext.h
under usr/include. Both headers retain their original notices. The
extension header supplies declarations and does not enable a loader.
Lean omits only usr/share/doc/sqlite/README.txt.

Follow the [development library contract](../../../../docs/contracts/PACKAGE-TREE.md#development-libraries).
Before connecting CPython, verify target mutexes, file locking, durable
writes and recovery, the platform VFS and the module's feature probes.
No database or consumer configuration changes here. Source admission and
native qualification remain open. Only synthetic tools exercise the draft.
