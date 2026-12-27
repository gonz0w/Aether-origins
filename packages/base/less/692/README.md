# Less 692 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched pager from the repository root. The second example
omits the manual and compiles upstream secure mode.

```sh
python3 -B tools/package_choices.py base/less
python3 -B tools/package_choices.py base/less --use=-docs,+secure
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage less.nro as usr/share/man/man1/less.1. |
| secure | no | Compile upstream --with-secure=yes restrictions. |

The [archive pin](source.kv) identifies the creator release. The draft uses
its configure script with explicit build and host triples, requests POSIX
regular expressions and passes the selected secure mode setting. The owner's serial
Make wrapper builds only the less target. The bound SDK must supply the
terminal library and terminal descriptions. Configure's link and terminal
probes require review against that SDK.

The stage contains usr/bin/less, mandatory COPYING and LICENSE as
copying.txt and license.txt under usr/share/licenses/less, and the optional
manual. No lesskey or lessecho command, editor, input preprocessor or shell
is installed. Their optional use and the default editor require explicit
runtime bindings. The secure option restricts upstream features such as
shell commands and editor invocation. Target verification is still required
for those restrictions and Aether's capability boundaries.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. Bind
all wrapper and SDK identities, provide a confined PATH and use a fresh
source and private stage for each selection. Compiler wrappers own
optimization, optional caching and target link policy. The Make wrapper
must bind the shell used by the upstream Makefile.

The source remains deferred. Upstream's Less License and GPL alternative,
bundled notices, safe extraction, native terminal and regex behavior,
secure-mode rejection checks and pkg-mgr integration remain open. Host
fixtures do not establish a usable Aether pager.
