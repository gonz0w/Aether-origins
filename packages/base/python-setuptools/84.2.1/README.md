# Setuptools 84.2.1 Python build input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/python-setuptools
python3 -B tools/package_choices.py base/python-setuptools --profile lean
```

Meson's wheel build declares setuptools>=42 and setuptools.build_meta.
This draft preserves 332 shipped files from setuptools and _distutils_hack
as explicit offline inputs. Configure and build validate every selected
file, all 53 parent directories and the root LICENSE. The 23 intentionally
empty files remain empty. The phase keeps paths containing spaces and
parentheses intact.

Stage both module trees unchanged under usr/share/origins/python with mode
0644. Keep LICENSE under usr/share/licenses/python-setuptools in both
profiles. The default also copies README.rst to
usr/share/doc/python-setuptools/README.rst. Lean omits only that overview.
The owner binds the pinned archive, extracted source, private staging root
and the shell, copy, chmod and directory tools used by the phases.

The selection retains 12 bundled distributions under setuptools/_vendor,
including their metadata and notices. Each bundled dependency needs source
and license review. Keep the config notices, schemas and script templates
in both profiles. Omit tests, vendor ruff.toml, eight Windows launcher
binaries and their launcher manifest. The original archive stays intact.

Upstream requires Python >=3.10 and declares no runtime package dependencies.
Its build metadata selects its own in-tree setuptools.build_meta backend
with no build requirements. Optional core dependencies and bundled imports
still need consumer review. This recipe preserves the bundled arrangement.

These files contain executable backend code and the _distutils_hack shim.
Upstream setup.py can install a .pth startup hook. This draft creates no
.pth file, command, wheel, top-level distribution metadata, bytecode or
import activation. Before use, the consumer must approve the interpreter,
stdlib coverage, module paths, import behavior, backend execution and
private output policy. Source admission, licensing and native behavior
remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
