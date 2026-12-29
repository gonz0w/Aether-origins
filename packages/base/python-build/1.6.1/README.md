# build 1.6.1 Python build input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/python-build
python3 -B tools/package_choices.py base/python-build --profile lean
```

The build frontend coordinates Python source and wheel builds. This draft
preserves its 14 shipped module files as explicit offline build inputs.
Configure and build validate every selected file, including the empty
py.typed marker and _compat/__init__.py, together with LICENSE. They invoke
no Python interpreter, backend, compiler or build tool. The owner binds the
pinned archive, extracted source, private staging root and the shell, copy,
chmod and directory tools used by the phases.

Stage the selected files unchanged under usr/share/origins/python/build
with mode 0644. Keep LICENSE under usr/share/licenses/python-build in both
profiles. The default also copies README.md to
usr/share/doc/python-build/README.md. Lean omits only that overview.
Preserve the nested _compat module and embedded notices in both profiles.

These files contain executable Python code. The frontend can invoke build
backends and prepare environments that install dependencies. Before use,
the consumer must approve the interpreter, import paths, backend sources,
dependency metadata and offline execution policy. Upstream requires
Python >=3.10, packaging >=24.0 and pyproject_hooks, with extra dependencies
for older Python versions and Windows. This draft selects no optional
virtualenv, uv or keyring provider. A later wheel build would require the
declared flit-core >=3.11 backend and its approved execution closure.

Staging supplies no pyproject-build command, distribution metadata, wheel,
bytecode or site-packages activation. Source admission, licensing, stdlib
coverage, dependency checks, subprocess confinement and native behavior
remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
