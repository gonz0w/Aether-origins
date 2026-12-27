# GNU findutils 4.11.0 commands

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command set from the repository root. The lean
profile omits both manuals.

```sh
python3 -B tools/package_choices.py base/findutils
python3 -B tools/package_choices.py base/findutils --profile lean
```

The [archive pin](source.kv) identifies the creator release. ORIGINS_DOCS
accepts yes or no and defaults to yes. All selections stage find and xargs
under usr/bin. Their find/find.1 and xargs/xargs.1 manuals are staged under
usr/share/man/man1 when selected. COPYING is always retained as
usr/share/licenses/findutils/copying.txt. The payload excludes locate,
updatedb, databases and scheduled jobs. The consumer must reserve both
commands and resolve any existing ownership explicitly.

The release configure script receives explicit build and host triples,
conservative cross-compilation guesses, disabled dependency tracking,
--disable-nls and --without-selinux. Serial Make calls build gl/lib, lib,
find and xargs in that order. These retain the upstream library and command
build rules. No top-level build, install or check target runs.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The owner
binds every wrapper, host tool and SDK input, provides a confined PATH and
uses a fresh source tree and private stage for each selection. Configure
probes, generated gnulib files and optional library detection require SDK
review. Compiler wrappers own optimization, optional caching and link
policy. Commands launched by find and xargs need explicit native runtime
and authority bindings.

The source remains deferred. GPL-3.0-or-later and bundled terms, source
obligations, extraction, native filesystem traversal and process execution,
filename boundaries, error propagation and pkg-mgr integration remain open.
Host fixtures do not establish a usable Aether command set.
