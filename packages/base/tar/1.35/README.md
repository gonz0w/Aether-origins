# GNU tar 1.35 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The lean profile
omits its manual.

```sh
python3 -B tools/package_choices.py base/tar
python3 -B tools/package_choices.py base/tar --profile lean
```

The [archive pin](source.kv) identifies the creator release. ORIGINS_DOCS
accepts yes or no and defaults to yes. The private stage contains usr/bin/tar,
mandatory COPYING at usr/share/licenses/tar/copying.txt and, when selected,
usr/share/man/man1/tar.1. The manual comes directly from doc/tar.1.
The draft stages no rmt helper, scripts, Info files or translated catalogs.

The release configure script receives explicit build and host triples,
conservative cross-compilation guesses, disabled dependency tracking and
--disable-nls. ACL, POSIX ACL, SELinux and Linux extended-attribute support
are disabled explicitly. Serial Make calls build gnu, lib and src in that
order. This retains upstream's generated library prerequisites and command
build rules. No install or check target runs.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The owner
binds every wrapper, host tool and SDK input, provides a confined PATH and
uses a fresh source tree and private stage for each selection. Configure
probes and detected libraries require review against that SDK. Compiler
optimization, target link policy and optional caching belong to the pinned
compiler wrapper. Resolve any existing tar command ownership explicitly.

The source remains deferred. GPL-3.0-or-later and bundled terms, corresponding
source, safe extraction, native archive creation and round trips, malformed
input rejection and pkg-mgr integration remain open. External compressors,
shell commands and remote archive helpers need explicit runtime bindings
before those features can be used. Host fixtures do not establish a usable
Aether tar command.
