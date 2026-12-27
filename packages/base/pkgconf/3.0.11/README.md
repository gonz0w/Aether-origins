# pkgconf 3.0.11 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the vanilla [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/pkgconf
python3 -B tools/package_choices.py base/pkgconf --profile lean
```

The draft uses the [target search paths](../../../HEADLESS.md#library-discovery)
under /usr and requests only the pkgconf Make target. It enables static
libpkgconf and disables shared libraries. Verify the actual linked program
and check for libtool wrappers before accepting any build. Other libraries
may still be dynamic. Revisit the configure route on upgrades because
upstream plans to drop Autotools support in 3.1.

Stage usr/bin/pkgconf and retain COPYING and AUTHORS under
usr/share/licenses/pkgconf. ORIGINS_DOCS=yes adds man/pkgconf.1 under
usr/share/man/man1. Lean omits that manual. No pkg-config alias, library,
headers, personality data or extra commands are installed.

Use the [owner bindings](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam)
for the shell, Make, toolchain, triples and flags. Isolate target metadata
from build-host search paths and user configuration. Admission, license
review, safe extraction, target link inspection, dependency resolution
tests and pkg-config compatibility remain open.
