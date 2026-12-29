# direnv 2.38.2

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/direnv
python3 -B tools/package_choices.py base/direnv --profile lean
```

Build the root command from direnv-2.38.2. Preserve stdlib.sh and
version.txt as embedded inputs even in lean mode. Require exactly
`2.38.2` followed by LF in version.txt. Do not run GNUmakefile or
source stdlib.sh.

Using direnv to load a directory environment requires Bash. This draft
leaves its path unbound and installs no shell hook. Before enabling it,
review the Bash provider, startup files, trust boundaries and approval
of individual .envrc files. No directory gains authorization here.

Follow the [offline Go contract](../../../../docs/contracts/PACKAGE-TREE.md#go-shell-tools).
Bind the target wrapper, private modules and reviewed dependency notices.
Both profiles stage usr/bin/direnv, the original MIT license and dependency
notices. Lean omits only README.md. Recheck the archive, modules, entry
point, version and notices on updates. Only synthetic tools exercise this
draft. Native support, dependency closure and source admission remain open.
