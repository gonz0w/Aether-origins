# smartmontools 7.5 drive database

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/smartmontools
python3 -B tools/package_choices.py base/smartmontools --profile lean
```

Select only the shipped drivedb.h file as a possible input to storage diagnostics.
Configure and build validate that file, COPYING and AUTHORS. They invoke no
build tool and create no build directory. The owner binds the original archive,
extracted source, private stage and the basic shell, copy, chmod and directory
tools used by these phases. Preserve the upstream file and its embedded notices.

Stage drivedb.h under usr/share/smartmontools with mode 0644, following the
release's default database location beneath the configured share directory.
Keep complete COPYING and AUTHORS files under usr/share/licenses/smartmontools
with mode 0644 in both profiles. The default also copies README to
usr/share/doc/smartmontools/README. Lean omits only that overview. All selected
files use mode 0644.

The local smartmontools recipe name currently represents this database payload.
It includes no smartctl, smartd, updater, service configuration, state directory
or device interface. A later command recipe must reconcile that name and its
payload explicitly. The upstream README describes the broader toolset. This
selection starts no diagnostic command, network update or background service.

Treat drivedb.h as behavioral input. Its model and firmware matching expressions,
warnings, attribute presets and device quirks affect how a matching consumer
interprets drive information. Bind the consumer version, database search order
and accepted record format before activation. Verify parsing limits, matching,
precedence, safe handling of unsupported devices and diagnostics on Aether.
Hardware access, device rights, storage command policy, source admission,
licensing and native compatibility remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
