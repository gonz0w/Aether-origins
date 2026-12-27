# GNU patch 2.8.1 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The second example
omits the manual and merge support.

```sh
python3 -B tools/package_choices.py base/patch
python3 -B tools/package_choices.py base/patch --use=-docs,-merge
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage patch.man as usr/share/man/man1/patch.1. |
| merge | yes | Configure patch with merge support. -merge disables it. |

The [archive pin](source.kv) identifies the creator release. The patch
phase leaves those bytes unchanged. ORIGINS_MERGE maps to the upstream
--enable-merge=yes or --enable-merge=no switch. ORIGINS_DOCS controls
manual staging. Both accept only yes or no.

The release configure script receives explicit build and host triples,
conservative cross-compilation guesses and disabled dependency tracking.
Serial Make calls build lib followed by src. This avoids the top-level
recursive target and retains the upstream library and command build rules.
The payload is usr/bin/patch, its optional manual and mandatory COPYING
at usr/share/licenses/patch/copying.txt. No install or check target runs.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The
owner binds every wrapper and SDK input, provides a confined PATH and
uses a fresh source tree and private stage for each selection. Configure
probes, generated gnulib files and optional library detection require
owner review. Compiler optimization and optional caching belong to the
bound wrapper.

The source remains deferred. GPL-3.0-or-later and bundled terms, source
obligations, safe extraction, patch application and rejection, merge
behavior, target ABI and pkg-mgr integration remain open. Host fixtures
do not establish a usable Aether command.
