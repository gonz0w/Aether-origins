# hwdata 0.414 PCI and USB names

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/hwdata
python3 -B tools/package_choices.py base/hwdata --profile lean
```

Select the shipped pci.ids and usb.ids files for possible offline hardware
identification. Configure and build validate those files and the selected
notices. They invoke no build tool and generate no build directory. The owner
binds the original archive, extracted tree, private staging root and the basic
shell, copy, chmod and directory tools used by these phases. Use the local
archive filename hwdata-0.414.tar.gz for the pinned upstream v0.414 archive.

Stage both files unchanged under usr/share/hwdata with mode 0644. Keep COPYING
and LICENSE under usr/share/licenses/hwdata with mode 0644 in both profiles.
Preserve every embedded notice in the database files. The root LICENSE names
dual licensing while pci.ids includes its own licensing statement. Review the
selected file terms and distribution obligations before use. The default also
copies README to usr/share/doc/hwdata/README. Lean omits only that overview.
All selected files use mode 0644.

The release Makefile installs additional databases and can install module
configuration. This selection includes neither those files nor the generated
pkg-config file. No upstream configure, Make, downloader or updater runs.
Staging database names creates no kernel module policy or hardware capability.

A consumer such as pciutils or usbutils must explicitly select the database
path and verify its parser against these exact bytes. Check input size limits,
text encoding, identifier matching and malformed record handling before native
use. Device enumeration, access rights, data freshness, source admission,
licensing and native integration remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
