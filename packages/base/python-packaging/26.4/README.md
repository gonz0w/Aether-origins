# packaging 26.4 Python build input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/python-packaging
python3 -B tools/package_choices.py base/python-packaging --profile lean
```

The held Python build 1.6.1 frontend declares packaging >=24.0. This draft
preserves the shipped packaging module as an explicit offline build input.
Configure and build validate its 23 module files, including the empty
py.typed marker and the nested licenses module, plus three license notices.
They invoke no Python interpreter, backend, compiler or build tool. The owner
binds the pinned archive, extracted source, private staging root and the shell,
copy, chmod and directory tools used by the phases.

Stage the selected module files unchanged under usr/share/origins/python/packaging
with mode 0644. Preserve LICENSE, LICENSE.APACHE and LICENSE.BSD under
usr/share/licenses/python-packaging in both profiles. The default also copies
README.rst to usr/share/doc/python-packaging/README.rst. Lean omits only that
overview. Nested modules and embedded notices stay intact in both profiles.

These Python files remain executable source code. A consumer must explicitly
bind this directory, interpreter and import policy before execution. The upstream
project requires Python >=3.10 and declares no runtime package dependencies.
The module tree alone does not supply installed distribution metadata for
importlib.metadata or satisfy a frontend's distribution dependency checks.
No site-packages path, wheel, bytecode or generated distribution metadata is
created. A later wheel build would require the declared flit_core >=3.12 backend
and its separately approved execution closure.

Source admission, licensing, Python provider selection, stdlib coverage, import
confinement, dependency checks and native behavior remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
