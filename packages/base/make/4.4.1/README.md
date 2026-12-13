# GNU Make 4.4.1

SPDX-License-Identifier: BSD-2-Clause (this draft).

This [source pin](source.kv) and the two .in files propose a vanilla
development package. Follow the [package contract](../../../../docs/contracts/PACKAGE-TREE.md).
The package manager still uses GNU Make on the build machine. The target
can start without an installed Make because the release contains build.sh.

## Inputs and choices

Use an isolated in-tree build. Bind BUILD_SHELL, BUILD_TRIPLE, HOST_TRIPLE,
CC, AR, RANLIB, CFLAGS, CPPFLAGS and LDFLAGS through the owner adapter.
Require a clean environment with pinned utilities including sed, tr, grep,
mkdir and mv. Audit configure probes and the generated build.cfg before
bootstrap. Upstream sources that file, evaluates the prefix and splits tool
and flag values into shell words. Use simple absolute wrapper names and
reviewed flags. Keep SDK paths and complex arguments inside those wrappers.
The recorder only tests transfer to the shell. It cannot establish that
upstream handles arbitrary paths or flag strings.

The draft disables translations, Guile, dynamic loading and dependency
tracking for Make's own build. Use a single bootstrap job. Keep OUTDIR
unset and use an empty site configuration. Inspect libgnu.a and verify the
resulting make executable against the target ABI before staging. The
private payload requires a fresh usr directory under ROOT/stage/make.

| File under /usr | Selection |
| --- | --- |
| bin/make | Required executable |
| share/licenses/make/copying.txt | Required upstream COPYING |
| share/man/man1/make.1 | ORIGINS_DOCS=yes by default, omit with no |

No plugin header, Info tree or locales are selected. Confirm GPL-3.0-or-later,
bundled terms, corresponding source and all required notices before distribution.
Review each new release against the [source evidence](../../../../docs/evidence/build-tools/observations.json),
including build.cfg.in, build.sh, configure options and payload paths.
Authenticate the release and bind extraction before executing upstream.
Both extraction and target testing stop explicitly today.

## Native acceptance

Run the [two-file C example](../../../BUILD-TOOLS.md#first-c-build) offline.
Check target shell lookup, quoting, child failures, timestamp resolution and
a no-op rebuild. Confirm that disabling documentation leaves the executable
and notices intact. Require owner review of runtime, SDK, installation and
test evidence. Synthetic stage checks grant no installation authority.
