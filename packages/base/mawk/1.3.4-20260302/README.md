# mawk 1.3.4-20260302

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/mawk
python3 -B tools/package_choices.py base/mawk --profile lean
```

Keep the built-in regular expression engine and the release parse.c and
parse.h. Bind CC_FOR_BUILD and its flags separately from target CC.
Upstream Make uses BUILD_CC for makebits and makescan. These helpers run
on the build host. The owner must ensure their output matches target
types and configuration and verify the target math and runtime bindings.
Preserve release timestamps so that Make does not try to regenerate the
parser. The draft disables yacc regeneration.

Stage usr/bin/mawk and COPYING at usr/share/licenses/mawk/copying.txt.
The default adds usr/share/man/man1/mawk.1. Lean omits only the manual.
The draft provides no awk alias. Test the consumer's actual record and
field handling before selecting an [awk provider](../../../SHELL-CORE.md).

See the [owner contract](../../../../docs/contracts/PACKAGE-TREE.md#terminal-and-shell-tools).
The package is held. Only synthetic tools exercise the draft.
