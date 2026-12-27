# GNU which 2.23

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/which
python3 -B tools/package_choices.py base/which --profile lean
```

Stage usr/bin/which and COPYING and AUTHORS under usr/share/licenses/which.
ORIGINS_DOCS=yes includes usr/share/man/man1/which.1.
Lean omits only that manual.

Bind target CXX and CXXFLAGS for configure probes. Exclude libiberty
from the SDK. Keep the normal probe because --disable-iberty skips
selection of the internal allocator. Require NEED_XMALLOC before building
or staging. Verify PATH, account lookup and executable permissions on
target. Check ownership against shell builtins and Toybox.

Follow the [shell utility contract](../../../../docs/contracts/PACKAGE-TREE.md#shell-utilities).
Source admission, GPL terms, safe extraction, SDK compatibility, target
execution and pkg-mgr integration remain open.
