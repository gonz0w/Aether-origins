# XZ 5.8.5 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the command from the repository root. The second example requests
POSIX threads and a smaller liblzma while omitting the manual.

```sh
python3 -B tools/package_choices.py base/xz
python3 -B tools/package_choices.py base/xz --profile lean --use=+threads,+small
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage src/xz/xz.1 as usr/share/man/man1/xz.1. |
| threads | no | Select configure --enable-threads=posix instead of no. |
| small | no | Select configure --enable-small=yes instead of no. |

The [archive pin](source.kv) identifies the unpatched creator release.
The draft configures a static liblzma, disables NLS, helper scripts,
extra commands, compatibility links and supplementary documentation,
and invokes the serial all target. It never invokes check or install.
The resulting command is usr/bin/xz. Headers, a linkable library and
aliases are not staged. Static liblzma does not imply static libc.

Always retain COPYING and its four COPYING.* files under
usr/share/licenses/xz as copying.txt, copying.0bsd.txt, copying.gplv2.txt,
copying.gplv3.txt and copying.lgplv2.1.txt. The library and command use
0BSD except conditional bundled code. Review GNU getopt and all bundled
terms and corresponding source obligations before distribution.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The
owner binds compiler, SDK, PATH and generator inputs and uses a fresh
source tree per selection. Review generated feature and sandbox choices.
The compiler wrapper owns optimization, optional caching and target link
policy. Explicit threads require verified POSIX thread support.

The source remains deferred. Extraction, native round trips, small and
threaded mode equivalence, corrupt input rejection, target sandbox behavior,
notices and pkg-mgr integration remain open.
