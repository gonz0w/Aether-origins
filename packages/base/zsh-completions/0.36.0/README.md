# Zsh completions 0.36.0 developer definitions

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/zsh-completions
python3 -B tools/package_choices.py base/zsh-completions --profile lean
```

Select exactly the shipped _clang-check, _clang-format, _clang-tidy, _cmake and
_shellcheck definitions. Configure and build validate those files and LICENSE
without sourcing shell code or invoking a build tool. The owner binds the
original archive identity and extracted tree, private stage and the basic shell,
copy, chmod and directory tools used by these phases. No build directory or
completion cache is generated.

Stage the five definitions under usr/share/zsh-completions/src with mode 0644.
This package-specific directory is outside the automatic completion path. Keep
the release LICENSE at usr/share/licenses/zsh-completions/LICENSE with mode 0644
in both profiles. Each definition keeps its own embedded notice. The default
also copies README.md to usr/share/doc/zsh-completions/README.md with mode 0644.
Lean omits only that overview. Other definitions and framework adapters are
outside this selection.

Completion definitions are executable Zsh code when loaded. Shell owners must
review the selected Zsh provider, fpath ordering, directory ownership, compinit
security checks, cache behavior and each command that a definition may invoke
before activation. No fpath change, shell startup file, compinit invocation,
command alias or automatic loading is staged. The upstream README describes
broader installation methods outside this recipe's selected payload.

The definitions target specific upstream tool interfaces. Verify their arguments,
output parsing and any helper programs against the actual selected Clang tools,
CMake and ShellCheck releases. Staging a definition does not install its command.
The root Zsh license defers to individual-file terms. Preserve the selected MIT
and BSD notices and review distribution obligations before use. Source admission,
native Zsh compatibility, command compatibility and activation remain open.
Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic payloads and execute no upstream code.
