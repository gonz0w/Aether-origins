# shfmt 3.15.0

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/shfmt
python3 -B tools/package_choices.py base/shfmt --profile lean
```

Use the root of sh-3.15.0. Build only ./cmd/shfmt. Leave the module
and its generated files unchanged. Do not invoke stringer, run generators
or install editor hooks. A local build may report a development version.
Use the source receipt for identity. Verify file replacement, permissions
and formatting behavior before native use.

Follow the [offline Go contract](../../../../docs/contracts/PACKAGE-TREE.md#go-shell-tools).
Bind the target wrapper, private modules and reviewed dependency notices
before building. Both profiles retain usr/bin/shfmt, the original LICENSE
and dependency notices. Lean omits only the standalone README.md.
Recheck the archive, entry point, modules and license terms on updates.
Source admission, dependency closure and native support remain open.
Only synthetic tools exercise the draft.
