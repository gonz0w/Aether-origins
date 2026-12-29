# installer 1.1.0 Python build input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/python-installer
python3 -B tools/package_choices.py base/python-installer --profile lean
```

The installer module supplies wheel installation primitives. This draft
preserves 11 shipped Python module files, including the empty py.typed
marker and _scripts/__init__.py. Configure and build validate all selected
files together with LICENSE. They invoke no Python interpreter, backend,
compiler or build tool. The owner binds the pinned archive, extracted source,
private staging root and the shell, copy, chmod and directory tools used by
the phases.

Stage the selected files unchanged under usr/share/origins/python/installer
with mode 0644. Keep LICENSE under usr/share/licenses/python-installer in
both profiles. The default also copies README.md to
usr/share/doc/python-installer/README.md. Lean omits only that overview.
Preserve embedded notices in both profiles.

The original archive also contains eight Windows executable launcher
templates. This selection omits them while preserving _scripts/__init__.py.
Upstream scripts.py returns no launcher data for the posix launcher kind.
A consumer must explicitly select that kind and review native script
semantics before use. The archive and selected Python files remain unchanged.

These Python files can install wheel content and generate scripts. Before
use, the consumer must approve the interpreter, import paths, wheel inputs,
private destination and execution policy. Upstream requires Python >=3.10
and declares no runtime package dependencies. A later wheel build would
require the declared flit_core >=3.11,<5 backend and its approved execution
closure.

Staging supplies no distribution metadata, wheel, bytecode or site-packages
activation. Source admission, licensing, stdlib coverage, destination
confinement and native behavior remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
