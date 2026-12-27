# GNU Autoconf 2.73 tools and macro data

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/autoconf
python3 -B tools/package_choices.py base/autoconf --profile lean
```

The draft stages autoconf, autoheader, autom4te, autoreconf, autoscan,
autoupdate and ifnames under usr/bin. Their Autom4te Perl modules, M4
macros, generated frozen files, autom4te.cfg, version data and executable
build helpers remain under usr/share/autoconf in every profile. The
upstream script and data install rules preserve that layout. The recipe
validates representative installed support files and helper permissions.

ORIGINS_DOCS defaults to yes and copies the seven prebuilt section 1
manuals. Lean omits those manuals. COPYING, COPYINGv3 and COPYING.EXCEPTION
always remain under usr/share/licenses/autoconf. No Emacs files or Info
index is installed.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Bind absolute BUILD_SHELL, MAKE, PERL and M4 wrappers plus explicit build
and host triples. Configure records interpreter and M4 paths in generated
scripts. The owner must make those paths valid for the target runtime and
record host build dependencies separately. A host-only wrapper cannot be
accepted as a native runtime binding. Bind all auxiliary tools and their
identities in the confined PATH.

Serial Make calls build the selected scripts and frozen macro data, then
install only the required script and data classes into a fresh private
DESTDIR. Installation refuses an existing stage and retains partial work
on failure. Frozen files require a compatible GNU M4 and the selected
Perl during a real build. Other tools called by autoreconf need their own
package and runtime bindings.

Source admission, GPL and exception obligations, extraction, native script
execution and configure generation, target interpreter compatibility and
pkg-mgr integration remain open. Synthetic fixtures cannot establish
usable target tools.
