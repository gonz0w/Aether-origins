# GNU diffutils 3.12 commands

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command set from the repository root. The lean
profile omits the four manuals.

```sh
python3 -B tools/package_choices.py base/diffutils
python3 -B tools/package_choices.py base/diffutils --profile lean
```

The [archive pin](source.kv) identifies the creator release. ORIGINS_DOCS
accepts yes or no and defaults to yes. All selections stage cmp, diff,
diff3 and sdiff under usr/bin. Their man/*.1 files are staged under
usr/share/man/man1 when manuals are enabled. COPYING is always retained
as usr/share/licenses/diffutils/copying.txt.

The release configure script receives explicit build and host triples,
conservative cross-compilation guesses, disabled dependency tracking
and --disable-nls. Translated message catalogs are outside this draft.
Serial Make calls build lib followed by src. The src rules generate
paths.h, version.h and version.c before building the four commands.
No install or check target runs.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The
owner binds every wrapper and SDK input, provides a confined PATH and
uses a fresh source tree and private stage for each selection. Configure
probes, generated gnulib files and optional library detection require
owner review. The compiler wrapper owns optimization, optional caching
and target link policy. The consumer must account for all four commands
and their runtime relationships when checking ownership and conflicts.

The source remains deferred. GPL-3.0-or-later and bundled terms, source
obligations, extraction, native comparison and exit-status tests, diff3
and sdiff invocation of diff, and pkg-mgr integration remain open. Host
fixtures do not establish a usable Aether command set.
