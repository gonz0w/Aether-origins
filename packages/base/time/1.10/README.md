# GNU time 1.10

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/time
python3 -B tools/package_choices.py base/time --profile lean
```

Stage usr/bin/time and COPYING and AUTHORS under usr/share/licenses/time.
ORIGINS_DOCS=yes includes usr/share/info/time.info.
Lean omits only that manual.

Build all to prepare the gnulib headers and version library first.
Suppress Info regeneration and stage the shipped manual without updating
a shared index. Test process creation, wait status, clocks and resource
usage on target. Missing counters can appear as zeros. Check command
ownership separately from the shell time keyword.

Follow the [shell utility contract](../../../../docs/contracts/PACKAGE-TREE.md#shell-utilities).
Source admission, GPL terms, safe extraction, SDK compatibility, target
execution and pkg-mgr integration remain open.
