# GNU gawk 5.4.2 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The second example
omits the manual and compiled lint diagnostics.

```sh
python3 -B tools/package_choices.py base/gawk
python3 -B tools/package_choices.py base/gawk --use=-docs,-lint
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage doc/gawk.1 as usr/share/man/man1/gawk.1. |
| lint | yes | Compile upstream lint checking. -lint sets NO_LINT. |

The [archive pin](source.kv) identifies the creator release. The draft uses
its configure script with explicit build and host triples. It disables
message catalogs, dynamic extensions, MPFR, persistent memory allocation
and Readline. These fixed choices avoid the optional providers in this
command draft. Lint maps to --enable-lint=yes or no. Gawk does not expose
the conservative cross-guesses switch used by some other GNU packages.

The owner's serial Make wrapper builds support, then the gawk target.
The stage contains usr/bin/gawk, mandatory COPYING and
missing_d/COPYING.LIB as copying.txt and copying.lib.txt under
usr/share/licenses/gawk, and the selected manual. It omits awk aliases,
helper scripts, extension modules, example programs and translated catalogs.
Selecting this recipe does not replace the base awk provider.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. Bind
all wrapper and SDK identities, provide a confined PATH and use a fresh
source and private stage for each selection. The compiler wrapper owns
optimization, optional caching and target link policy. Configure probes
and any remaining detected libraries still require target SDK review.
Gawk's shell commands, subprocesses, networking and debugger inputs need
explicit native capability and runtime bindings before use.

The source remains deferred. GPL-3.0-or-later and bundled terms,
corresponding source, safe extraction, native AWK and lint semantics,
malformed-program rejection and pkg-mgr integration remain open. Host
fixtures do not establish a usable Aether command.
