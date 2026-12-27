# GNU M4 1.4.21 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the command from the repository root. The second example enables
the upstream changeword extension and omits the manual.

```sh
python3 -B tools/package_choices.py base/m4
python3 -B tools/package_choices.py base/m4 --use=+changeword,-docs
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage doc/m4.1 as usr/share/man/man1/m4.1. |
| changeword | no | Enable the upstream -W option and changeword builtin. |

The [archive pin](source.kv) identifies the unpatched release. The draft
invokes its configure script with explicit build and host triples,
conservative cross-compilation guesses, disabled message translations and
explicit --enable-changeword selection. The owner's serial Make wrapper
builds lib and src separately. Each uses its default target.
The top-level build, check and install targets are skipped.

The stage contains usr/bin/m4, mandatory COPYING as
usr/share/licenses/m4/copying.txt and the selected manual. It omits example
files, translated message catalogs, headers and linkable libraries.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The owner
must bind every wrapper and SDK input, provide a confined PATH and use a
fresh source tree for each selection. Configure probes and optional target
library detection require review against that SDK. Compiler wrappers own
optimization, optional caching and link policy. M4's syscmd shell needs an
explicit native runtime binding before target use.

The source remains deferred. GPL-3.0-or-later and bundled gnulib terms,
corresponding source, safe extraction, native expansion and frozen-state
checks, changeword behavior and pkg-mgr integration remain open. Host
fixtures cannot establish a usable Aether binary.
