# Zsh 5.9.2

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/zsh
python3 -B tools/package_choices.py base/zsh --profile lean
```

This draft builds the shell command with multibyte support and no dynamic
module loading. It disables the PCRE, GDBM and capabilities probes and
global startup paths. It packages no shell functions or site configuration.
The owner must check the linked module set and the
[shell roles](../../../SHELL-CORE.md) separately. It creates no sh alias.

Bind TINFO_PREFIX to the target [ncurses](../../ncurses/6.6/README.md)
stage's usr directory throughout the run. The draft adds its include path,
supplies its exact lib/libtinfo.a and checks the generated Config/defs.mk
and feature macros. Keep host curses libraries out of the SDK. Check
the final link map, terminal lookup, signal handling and job control on
Aether before use. The shell needs compatible terminal data at runtime.

Stage usr/bin/zsh, LICENCE and the linked ncurses notice. The default
also stages the upstream introductory Doc/zsh.1 under usr/share/man/man1.
Lean omits this manual. The rest of the manual set is outside the draft.

See the [owner contract](../../../../docs/contracts/PACKAGE-TREE.md#terminal-and-shell-tools).
The package is held. Only synthetic tools exercise the draft.
