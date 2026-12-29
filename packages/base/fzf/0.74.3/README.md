# fzf 0.74.3

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/fzf
python3 -B tools/package_choices.py base/fzf --profile lean
```

Use the root of fzf-0.74.3. Build the root command with the release
version and an empty revision, without calling Git. The command embeds
eight shell integration files and man/man1/fzf.1. Keep them even in lean
mode. Do not source the scripts, install completions or start a shell.
Verify terminal, process and signal behavior before native use.

Follow the [offline Go contract](../../../../docs/contracts/PACKAGE-TREE.md#go-shell-tools).
Bind the target wrapper, private modules and reviewed dependency notices
before building. Both profiles retain usr/bin/fzf, the original LICENSE
and dependency notices. Lean omits only the standalone README.md.
Recheck the archive, entry point, modules and license terms on updates.
Source admission, dependency closure and native support remain open.
Only synthetic tools exercise the draft.
