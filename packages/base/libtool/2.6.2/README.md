# GNU Libtool 2.6.2 build scripts

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root. The
lean profile omits the two command manuals.

```sh
python3 -B tools/package_choices.py base/libtool
python3 -B tools/package_choices.py base/libtool --profile lean
```

The draft stages usr/bin/libtool and usr/bin/libtoolize. Upstream's
install-data-local rule also retains seven macros in usr/share/aclocal,
helper scripts in usr/share/libtool/build-aux and the libltdl source
support tree in usr/share/libtool. These are required build inputs and
remain present in lean mode. The draft disables libltdl installation and
calls no runtime library installation target. It omits the separate
libtool-next-version command.

Configure receives explicit build and host triples, conservative cross
compilation guesses and --disable-ltdl-install. It produces libtool.
The serial Make call refreshes that script and generates libtoolize.
Staging uses only install-binSCRIPTS with bin_SCRIPTS=libtool and
install-data-local into a fresh exclusive DESTDIR. The latter runs
upstream's inline helper rule for the installed libtoolize command.
Never reuse a partial stage. Preserve failed work for owner inspection.

COPYING and libltdl/COPYING.LIB are always retained under
usr/share/licenses/libtool as copying.txt and copying.lib.txt.
ORIGINS_DOCS=yes copies doc/libtool.1 and doc/libtoolize.1 into
usr/share/man/man1. ORIGINS_DOCS=no omits those manuals.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Bind BUILD_SHELL, MAKE, GNU M4 and SED wrappers, the compiler, archiver,
ranlib, explicit flags and triples. The owner must bind all transitive
host tools and target SDK inputs, provide a confined PATH and preserve
release timestamps that prevent unnecessary helper regeneration. The
installed shell scripts need target shell and utility bindings. A configured
libtool script carries target compiler and linker policy, which needs
review before native use.

Source admission, bundled license review, safe extraction, native build
and link tests and pkg-mgr integration remain open. Synthetic tools can
check arguments and payload controls without establishing a working native
toolchain.
