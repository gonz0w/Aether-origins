# pyproject_hooks 1.3.3 Python build input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/python-pyproject-hooks
python3 -B tools/package_choices.py base/python-pyproject-hooks --profile lean
```

The held Python build 1.6.1 frontend declares pyproject_hooks. This draft
preserves its shipped module as an explicit offline build input. Configure
and build validate all five selected module files, including the empty
py.typed marker and the nested _in_process module, together with LICENSE.
They invoke no Python interpreter, backend, compiler or build tool. The owner
binds the pinned archive, extracted source, private staging root and the shell,
copy, chmod and directory tools used by the phases.

Stage the selected files unchanged under usr/share/origins/python/pyproject_hooks
with mode 0644. Keep LICENSE under usr/share/licenses/python-pyproject-hooks
in both profiles. The default also copies README.rst to
usr/share/doc/python-pyproject-hooks/README.rst. Lean omits only that overview.
Preserve the _in_process files and embedded notices in both profiles.

These Python files remain executable source code. The hooks implementation can
start backend subprocesses. Before use, the consumer must bind the interpreter,
module search paths, backend source and execution environment explicitly.
The upstream project requires Python >=3.8 and declares no runtime package
dependencies. This module tree supplies no installed distribution metadata
for frontend dependency checks. No site-packages path, wheel, bytecode or
generated distribution metadata is created. A later wheel build would require
the declared flit_core >=3.11,<5 backend and its approved execution closure.

Source admission, licensing, Python provider selection, stdlib coverage,
subprocess and import confinement, dependency checks and native behavior remain
open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
