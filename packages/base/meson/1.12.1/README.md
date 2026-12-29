# Meson 1.12.1 Python build input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/meson
python3 -B tools/package_choices.py base/meson --profile lean
```

Meson provides build configuration for developer packages and can drive
Ninja. This draft preserves 247 selected mesonbuild files as explicit
offline inputs, including the CMake preload and dependency data files.
Configure and build validate every selected file and nested directory,
seven required empty initializers and the root COPYING notice. They invoke
no Python interpreter, backend, compiler or build tool.

Stage the selected files unchanged under usr/share/origins/python/mesonbuild
with mode 0644. Keep COPYING under usr/share/licenses/meson in both profiles.
The default also copies README.md to usr/share/doc/meson/README.md. Lean
omits only that overview. The owner binds the pinned archive, extracted
source, private staging root and the shell, copy, chmod and directory tools
used by the phases.

The original archive also contains mesonbuild/scripts/cmd_or_ps.ps1. This
selection omits that Windows shell helper. The remaining module files and
CMake data retain their upstream bytes. The original archive stays intact.
The consumer must review the target platform branches before execution.

Upstream requires Python >=3.10. Its wheel build declares setuptools>=42
and setuptools.build_meta, so a future wheel build still needs that
separately approved backend. The optional Ninja dependency declares
ninja>=1.8.2. This draft selects no interpreter, command entry point,
manual, policy file or optional progress or typing package.

These files contain executable build-system code that can run tools and
installation steps. The consumer must approve import paths, provider
bindings, offline dependency behavior and output confinement before use.
Staging creates no wheel, top-level distribution metadata, bytecode or
import activation. Source admission, licensing and native behavior remain
open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
