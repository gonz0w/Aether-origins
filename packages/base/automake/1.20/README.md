# GNU Automake 1.20 tools and support data

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/automake
python3 -B tools/package_choices.py base/automake --profile lean
```

The draft stages automake and aclocal under usr/bin, including the upstream
versioned entries automake-1.20 and aclocal-1.20. The required Automake Perl
modules, Makefile fragments, executable auxiliary scripts, COPYING and
other support files remain under usr/share/automake-1.20. Required aclocal
macros remain under usr/share/aclocal-1.20 and usr/share/aclocal. Lean keeps
all of this runtime data. The recipe checks representative installed
modules, fragments, notices and helper permissions.

ORIGINS_DOCS defaults to yes and copies the prebuilt split automake.info
manual and automake-history.info into usr/share/info. The archive has no
prebuilt man pages. The draft omits manual generation and Info index
updates. COPYING and lib/COPYING always remain under
usr/share/licenses/automake as copying.txt and lib-copying.txt.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Bind absolute BUILD_SHELL, MAKE, PERL, AUTOCONF and AUTOM4TE wrappers and
explicit build and host triples. Configure records interpreter and tool
paths. The owner must bind those paths for the target and retain host
build dependency identities separately. Bind required auxiliary tools in
the confined PATH. Select native Perl and Autoconf packages before use.

Serial Make calls build the two scripts and generated Config.pm. Scoped
upstream install rules retain the full required data classes and their
permission hooks in a fresh private DESTDIR. Installation refuses an
existing stage and retains partial work on failure. It omits example
archives and generated man pages.

Source admission, GPL and bundled terms, extraction, native project
generation, interpreter and Autoconf compatibility, executable helper
behavior and pkg-mgr integration remain open. Host fixtures cannot
establish usable target tools.
