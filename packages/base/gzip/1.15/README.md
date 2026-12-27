# GNU gzip 1.15 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the command from the repository root. The lean profile omits its manual.

```sh
python3 -B tools/package_choices.py base/gzip
python3 -B tools/package_choices.py base/gzip --profile lean
```

The [archive pin](source.kv) identifies the unpatched creator release.
ORIGINS_DOCS=yes is the default and stages gzip.1. ORIGINS_DOCS=no omits
that file. COPYING is always staged as usr/share/licenses/gzip/copying.txt.
The sole command is usr/bin/gzip. No helper scripts or aliases are installed.

The draft invokes the release configure script with explicit build and host
triples, conservative cross-compilation guesses and disabled IBM Z DFLTCC.
It uses the owner's serial Make wrapper to build lib, generate version.h
and version.c, and build gzip. No check or install target is invoked.
Generated configuration and gnulib inputs still require target review.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The
owner must bind every wrapper and SDK input, provide a confined PATH and
use a fresh source tree for each selection. Ambient configure and target
probes are not independent dependency evidence. The compiler wrapper owns
optimization, optional caching and target link policy.

The source remains deferred. GPL-3.0-or-later and bundled gnulib terms,
corresponding source, extraction, native compression round trips, corrupt
input rejection and pkg-mgr integration remain open. Static configuration
and host fixtures do not establish a usable Aether binary.
