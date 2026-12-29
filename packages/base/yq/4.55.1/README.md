# yq 4.55.1

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/yq
python3 -B tools/package_choices.py base/yq --profile lean
```

Build the root command from yq-4.55.1. Keep the shipped v4.55.1
declaration in cmd/version.go and the default set of formats. Use no
custom build tags, generated version overrides or container tasks.
Lean mode affects only the standalone README.

Before native use, check standard input and output, file and environment
access, and permission preservation during in-place edits. The recipe
does not run expressions, edit configuration or install completions.

Follow the [offline Go contract](../../../../docs/contracts/PACKAGE-TREE.md#go-shell-tools).
Bind the target wrapper, private modules and reviewed dependency notices.
Both profiles stage usr/bin/yq, the original MIT license and dependency
notices. Lean omits only README.md. Recheck the archive, modules, entry
point, version and notices on updates. Only synthetic tools exercise this
draft. Native support, dependency closure and source admission remain open.
