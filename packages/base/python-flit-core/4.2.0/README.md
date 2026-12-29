# Flit Core 4.2.0 Python build input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/python-flit-core
python3 -B tools/package_choices.py base/python-flit-core --profile lean
```

Flit Core is the declared wheel backend for the packaging, pyproject_hooks,
build and installer drafts. This selection preserves all 17 shipped files
under flit_core as explicit offline inputs. Configure and build validate
those files, every nested directory and the root LICENSE. The empty
vendor/__init__.py remains empty. The vendored tomli 1.2.3 tree retains its
LICENSE, METADATA, vendor README and nonempty py.typed marker in both profiles.

Stage the selected files unchanged under usr/share/origins/python/flit_core
with mode 0644. Keep the root LICENSE under
usr/share/licenses/python-flit-core. The default also copies README.rst to
usr/share/doc/python-flit-core/README.rst. Lean omits only that overview.
The owner binds the pinned archive, extracted source, private staging root
and the shell, copy, chmod and directory tools used by these phases.

The upstream project requires Python >=3.8 and declares no runtime package
dependencies. Its build metadata selects its own in-tree backend with no
build requirements. The shipped tomli copy remains part of the source and
license review. This recipe preserves the original bundled arrangement.

These files contain executable backend code. Staging supplies no wheel,
command, top-level distribution metadata, bytecode or import activation.
Before use, the consumer must approve the interpreter, stdlib coverage,
module paths, backend execution and private output policy. Source admission,
licensing and native behavior remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
